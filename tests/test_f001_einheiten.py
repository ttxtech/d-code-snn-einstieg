"""In-Prozess-Tests der Kernfunktionen von F-001."""

import importlib.util
import io
import json
import os
import struct
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

_PAKETE_DA = all(
    importlib.util.find_spec(name) is not None for name in ("torch", "snntorch")
)

if _PAKETE_DA:
    import torch

    import ann
    import auswertung
    import daten
    import main
    import snn

    _FEHLER_DATEN = "Die MNIST-Daten sind ungueltig oder unvollstaendig."


    def _bilder_roh(werte):
        anzahl = len(werte)
        zeilen = len(werte[0])
        spalten = len(werte[0][0])
        kopf = struct.pack(">IIII", 2051, anzahl, zeilen, spalten)
        rumpf = bytes(wert for bild in werte for zeile in bild for wert in zeile)
        return kopf + rumpf


    def _labels_roh(werte):
        return struct.pack(">II", 2049, len(werte)) + bytes(werte)


    class F001DatenEinheitTest(unittest.TestCase):
        def test_f001_a01_entpacke_bilder_liest_kopf_und_bilddaten(self):
            roh = _bilder_roh(
                [
                    [[7, 0, 255], [1, 2, 3]],
                    [[4, 5, 6], [7, 8, 9]],
                ]
            )
            daten_tensor = daten._entpacke_bilder(roh)
            self.assertEqual(tuple(daten_tensor.shape), (2, 2, 3))
            self.assertEqual(daten_tensor.dtype, torch.uint8)
            self.assertEqual(
                daten_tensor.tolist(),
                [[[7, 0, 255], [1, 2, 3]], [[4, 5, 6], [7, 8, 9]]],
            )

        def test_f001_a09_entpacke_bilder_lehnt_falschen_kopf_und_laenge_ab(self):
            faelle = (
                struct.pack(">IIII", 2052, 1, 1, 1) + b"\x07",
                struct.pack(">IIII", 2051, 1, 1, 1) + b"\x07\x08",
                b"\x00\x00\x08\x03",
            )
            for roh in faelle:
                with self.assertRaises(OSError) as kontext:
                    daten._entpacke_bilder(roh)
                self.assertEqual(str(kontext.exception), _FEHLER_DATEN)

        def test_f001_a09_entpacke_bilder_erkennt_leere_nutzdaten_nicht_als_bild(self):
            roh = struct.pack(">IIII", 2051, 1, 1, 0)
            with self.assertRaises(ValueError):
                daten._entpacke_bilder(roh)

        def test_f001_a01_entpacke_bilder_liest_auch_grosse_kopffelder(self):
            faelle = (
                (0x01020304, 0, 1),
                (1, 0x01000000, 0),
                (0, 1, 0x01020304),
            )
            leer = torch.empty(0, dtype=torch.uint8)
            with mock.patch.object(daten.torch, "frombuffer", return_value=leer):
                for anzahl, zeilen, spalten in faelle:
                    roh = struct.pack(">IIII", 2051, anzahl, zeilen, spalten)
                    tensor = daten._entpacke_bilder(roh)
                    self.assertEqual(tuple(tensor.shape), (anzahl, zeilen, spalten))

        def test_f001_a01_entpacke_labels_liefert_ganzzahlige_werte(self):
            roh = _labels_roh([7, 0, 255, 9, 12])
            labels = daten._entpacke_labels(roh)
            self.assertEqual(labels.dtype, torch.int64)
            self.assertEqual(labels.tolist(), [7, 0, 255, 9, 12])

        def test_f001_a09_entpacke_labels_lehnt_falschen_kopf_und_laenge_ab(self):
            faelle = (
                struct.pack(">II", 2050, 1) + b"\x07",
                struct.pack(">II", 2049, 2) + b"\x07",
                b"\x00\x00\x08\x01",
            )
            for roh in faelle:
                with self.assertRaises(OSError) as kontext:
                    daten._entpacke_labels(roh)
                self.assertEqual(str(kontext.exception), _FEHLER_DATEN)

        def test_f001_a09_entpacke_labels_erkennt_leere_nutzdaten_nicht_als_label(self):
            roh = struct.pack(">II", 2049, 0)
            with self.assertRaises(ValueError):
                daten._entpacke_labels(roh)

        def test_f001_a01_waehle_teilmenge_normalisiert_und_teilt_fest(self):
            bilder = torch.arange(15, dtype=torch.uint8).reshape(5, 3)
            labels = torch.tensor([4, 1, 3, 0, 2], dtype=torch.uint8)
            auswahl_x, auswahl_y = daten._waehle_teilmenge(bilder, labels, 3, 7)
            generator = torch.Generator().manual_seed(7)
            indizes = torch.randperm(5, generator=generator)[:3]
            erwartet_x = bilder[indizes].to(torch.float32).reshape(3, -1) / 255.0
            erwartet_y = labels[indizes].to(torch.int64)
            self.assertTrue(torch.equal(auswahl_x, erwartet_x))
            self.assertEqual(auswahl_x.dtype, torch.float32)
            self.assertEqual(tuple(auswahl_x.shape), (3, 3))
            self.assertTrue(torch.equal(auswahl_y, erwartet_y))
            self.assertEqual(auswahl_y.dtype, torch.int64)

        def test_f001_a03_waehle_teilmenge_erlaubt_genau_alle_bilder(self):
            bilder = torch.arange(15, dtype=torch.uint8).reshape(5, 3)
            labels = torch.tensor([4, 1, 3, 0, 2], dtype=torch.uint8)
            auswahl_x, auswahl_y = daten._waehle_teilmenge(bilder, labels, 5, 7)
            generator = torch.Generator().manual_seed(7)
            indizes = torch.randperm(5, generator=generator)
            erwartet_x = bilder[indizes].to(torch.float32).reshape(5, -1) / 255.0
            erwartet_y = labels[indizes].to(torch.int64)
            self.assertEqual(tuple(auswahl_x.shape), (5, 3))
            self.assertTrue(torch.equal(auswahl_x, erwartet_x))
            self.assertTrue(torch.equal(auswahl_y, erwartet_y))

        def test_f001_a03_waehle_teilmenge_achtet_auf_festes_startwert_argument(self):
            bilder = torch.arange(36, dtype=torch.uint8).reshape(12, 3)
            labels = torch.arange(12, dtype=torch.uint8)
            erste_x, erste_y = daten._waehle_teilmenge(bilder, labels, 4, 7)
            zweite_x, zweite_y = daten._waehle_teilmenge(bilder, labels, 4, 7)
            self.assertTrue(torch.equal(erste_x, zweite_x))
            self.assertTrue(torch.equal(erste_y, zweite_y))
            with mock.patch.object(daten.torch, "randperm", wraps=torch.randperm) as ruf:
                daten._waehle_teilmenge(bilder, labels, 4, 7)
            self.assertEqual(ruf.call_count, 1)
            self.assertIsNotNone(ruf.call_args.kwargs.get("generator"))

        def test_f001_a02_waehle_teilmenge_erzwingt_gleitkommazahlen(self):
            bilder = torch.tensor(
                [[255.0, 0.0], [127.0, 1.0], [10.0, 20.0]], dtype=torch.float64
            )
            labels = torch.tensor([2, 1, 0], dtype=torch.uint8)
            auswahl_x, auswahl_y = daten._waehle_teilmenge(bilder, labels, 2, 7)
            self.assertEqual(auswahl_x.dtype, torch.float32)
            self.assertEqual(auswahl_y.dtype, torch.int64)
            self.assertTrue(torch.isfinite(auswahl_x).all())

        def test_f001_a09_waehle_teilmenge_prueft_anzahl_und_labels(self):
            bilder = torch.arange(15, dtype=torch.uint8).reshape(5, 3)
            labels = torch.tensor([4, 1, 3, 0, 2], dtype=torch.uint8)
            faelle = (
                (bilder, labels, 6),
                (bilder, labels[:4], 3),
                (bilder, torch.cat((labels, labels[:2])), 3),
            )
            for bilder_fall, labels_fall, anzahl in faelle:
                with self.assertRaises(OSError) as kontext:
                    daten._waehle_teilmenge(bilder_fall, labels_fall, anzahl, 7)
                self.assertEqual(str(kontext.exception), _FEHLER_DATEN)

        def test_f001_a01_lade_datensatz_reicht_rohdaten_und_startwerte_durch(self):
            train_werte = [[[i, i + 1], [i + 2, i + 3]] for i in range(5)]
            test_werte = [[[20 + i, i], [i + 2, i + 3]] for i in range(6)]
            train_labels = [4, 1, 3, 0, 2]
            test_labels = [2, 0, 1, 3, 4, 5]
            roh = {
                "train_bilder": _bilder_roh(train_werte),
                "train_labels": _labels_roh(train_labels),
                "test_bilder": _bilder_roh(test_werte),
                "test_labels": _labels_roh(test_labels),
            }
            with mock.patch.object(daten, "lade_rohbytes", return_value=roh):
                datensatz = daten.lade_datensatz(3, 2, 7)
            train_tensor = torch.tensor(train_werte, dtype=torch.uint8)
            gen_train = torch.Generator().manual_seed(7)
            order_train = torch.randperm(5, generator=gen_train)[:3]
            erwartet_train_x = (
                train_tensor[order_train].to(torch.float32).reshape(3, -1) / 255.0
            )
            erwartet_train_y = torch.tensor(train_labels, dtype=torch.uint8)[
                order_train
            ].to(torch.int64)
            test_tensor = torch.tensor(test_werte, dtype=torch.uint8)
            gen_test = torch.Generator().manual_seed(8)
            order_test = torch.randperm(6, generator=gen_test)[:2]
            erwartet_test_x = (
                test_tensor[order_test].to(torch.float32).reshape(2, -1) / 255.0
            )
            erwartet_test_y = torch.tensor(test_labels, dtype=torch.uint8)[
                order_test
            ].to(torch.int64)
            self.assertTrue(torch.equal(datensatz.train_x, erwartet_train_x))
            self.assertEqual(datensatz.train_x.dtype, torch.float32)
            self.assertEqual(tuple(datensatz.train_x.shape), (3, 4))
            self.assertTrue(torch.equal(datensatz.train_y, erwartet_train_y))
            self.assertEqual(datensatz.train_y.dtype, torch.int64)
            self.assertTrue(torch.equal(datensatz.test_x, erwartet_test_x))
            self.assertEqual(datensatz.test_x.dtype, torch.float32)
            self.assertEqual(tuple(datensatz.test_x.shape), (2, 4))
            self.assertTrue(torch.equal(datensatz.test_y, erwartet_test_y))
            self.assertEqual(datensatz.test_y.dtype, torch.int64)


    class F001AuswertungEinheitTest(unittest.TestCase):
        def test_f001_a04_schreibe_ergebnis_atomar_ersetzt_mit_exakten_bytes(self):
            with tempfile.TemporaryDirectory() as ordner:
                ziel = Path(ordner) / "ergebnisse.json"
                ziel.write_bytes(b"alte Datei")
                ergebnis = {"z": "Größe", "a": {"wert": 1}, "m": [1, 2]}
                auswertung.schreibe_ergebnis_atomar(str(ziel), ergebnis)
                erwartet = (
                    json.dumps(
                        ergebnis, ensure_ascii=False, indent=2, sort_keys=True
                    )
                    + "\n"
                ).replace("\n", os.linesep).encode("utf-8")
                self.assertEqual(ziel.read_bytes(), erwartet)
                namen = [p.name for p in Path(ordner).iterdir()]
                self.assertEqual(namen, ["ergebnisse.json"])

        def test_f001_a03_lade_bisheriges_ergebnis_liest_utf8_und_lehnt_anderes_ab(self):
            with tempfile.TemporaryDirectory() as ordner:
                ordner_pfad = Path(ordner)
                gueltig = ordner_pfad / "gueltig.json"
                gueltig.write_bytes(
                    '{"name": "Größe", "wert": 1.5}'.encode("utf-8")
                )
                self.assertEqual(
                    auswertung.lade_bisheriges_ergebnis(str(gueltig)),
                    {"name": "Größe", "wert": 1.5},
                )
                kaputt = ordner_pfad / "kaputt.json"
                kaputt.write_bytes(b"{nicht json")
                self.assertIsNone(auswertung.lade_bisheriges_ergebnis(str(kaputt)))
                liste = ordner_pfad / "liste.json"
                liste.write_bytes(b"[1, 2, 3]")
                self.assertIsNone(auswertung.lade_bisheriges_ergebnis(str(liste)))
                self.assertIsNone(
                    auswertung.lade_bisheriges_ergebnis(str(ordner_pfad / "fehlt.json"))
                )

        def test_f001_a02_formatiere_zusammenfassung_hat_exaktes_format(self):
            ergebnis = {
                "snn": {
                    "genauigkeit": 0.875,
                    "spikes": 1234,
                    "trainingszeit_s": 1.25,
                    "trainingsbilder": 128,
                    "testbilder": 64,
                },
                "ann": {
                    "genauigkeit": 0.75,
                    "rechenoperationen": 98765,
                    "trainingszeit_s": 0.5,
                    "trainingsbilder": 128,
                    "testbilder": 64,
                },
            }
            erwartet = (
                "Zusammenfassung des Laufs\n"
                "Trainingsbilder: 128 | Testbilder: 64 "
                "(identische Daten fuer SNN und ANN)\n"
                "\n"
                "| Modell          | Genauigkeit | Aufwandswert                  | Trainingszeit |\n"
                "| --------------- | ----------- | ----------------------------- | ------------- |\n"
                "| SNN (gepulst)   | 0.8750      | 1234 Spikes        | 1.250 s       |\n"
                "| ANN (klassisch) | 0.7500      | 98765 Rechenoperationen | 0.500 s       |\n"
                "\n"
                "Ergebnisdatei: ergebnisse.json"
            )
            self.assertEqual(auswertung.formatiere_zusammenfassung(ergebnis), erwartet)


    def _vergleichsdaten():
        bisher = {
            "snn": {"trainingsbilder": 128, "testbilder": 64, "trainingszeit_s": 1.5},
            "ann": {"trainingsbilder": 128, "testbilder": 64, "trainingszeit_s": 0.0},
        }
        ergebnis = {
            "snn": {
                "trainingsbilder": 128,
                "testbilder": 64,
                "trainingszeit_s": 8.0,
                "genauigkeit": 0.5,
                "spikes": 7,
            },
            "ann": {
                "trainingsbilder": 128,
                "testbilder": 64,
                "trainingszeit_s": 9.0,
                "genauigkeit": 0.5,
                "rechenoperationen": 10,
            },
        }
        return bisher, ergebnis


    class F001MainEinheitTest(unittest.TestCase):
        def test_f001_a01_pruefe_eingabe_akzeptiert_standard_und_grenzen(self):
            self.assertEqual(main.pruefe_eingabe([]), 128)
            self.assertEqual(main.pruefe_eingabe(["1"]), 1)
            self.assertEqual(main.pruefe_eingabe(["64"]), 64)
            self.assertEqual(main.pruefe_eingabe([" 17 "]), 17)
            self.assertEqual(main.pruefe_eingabe(["60000"]), 60000)

        def test_f001_a09_pruefe_eingabe_meldet_zu_viele_argumente_exakt(self):
            with self.assertRaises(ValueError) as kontext:
                main.pruefe_eingabe(["1", "2"])
            self.assertEqual(
                str(kontext.exception),
                "Fehler: Es wird hoechstens eine Anzahl von Trainingsbildern erwartet.",
            )

        def test_f001_a09_pruefe_eingabe_meldet_text_null_negativ_und_groesse_exakt(self):
            faelle = (
                (
                    "zwanzig",
                    'Fehler: "zwanzig" ist keine ganze Zahl. Bitte eine ganze Zahl '
                    "groesser als null angeben (mindestens 1).",
                ),
                (
                    "0",
                    "Fehler: Die Anzahl der Trainingsbilder muss groesser als null "
                    "sein (mindestens 1).",
                ),
                (
                    "-3",
                    "Fehler: Die Anzahl der Trainingsbilder muss groesser als null "
                    "sein (mindestens 1).",
                ),
                (
                    "60001",
                    "Fehler: Die Anzahl der Trainingsbilder darf hoechstens 60000 "
                    "betragen.",
                ),
            )
            for wert, meldung in faelle:
                with self.assertRaises(ValueError) as kontext:
                    main.pruefe_eingabe([wert])
                self.assertEqual(str(kontext.exception), meldung)

        def test_f001_a02_gleiche_einstellungen_erkennt_gleiche_daten(self):
            bisher, ergebnis = _vergleichsdaten()
            self.assertTrue(main._gleiche_einstellungen(bisher, ergebnis))
            self.assertTrue(main._gleiche_einstellungen(bisher, dict(ergebnis)))
            for ungueltig in (None, [], "text", 5, True):
                self.assertFalse(main._gleiche_einstellungen(ungueltig, ergebnis))
            for modell in ("snn", "ann"):
                kaputt = {
                    "snn": dict(bisher["snn"]),
                    "ann": dict(bisher["ann"]),
                }
                kaputt[modell] = None
                self.assertFalse(main._gleiche_einstellungen(kaputt, ergebnis))

        def test_f001_a02_gleiche_einstellungen_prueft_beide_bildanzahlen(self):
            for modell, feld, wert in (
                ("snn", "trainingsbilder", 127),
                ("snn", "testbilder", 63),
                ("ann", "trainingsbilder", 127),
                ("ann", "testbilder", 63),
            ):
                bisher, ergebnis = _vergleichsdaten()
                ergebnis[modell][feld] = wert
                self.assertFalse(main._gleiche_einstellungen(bisher, ergebnis))

        def test_f001_a03_gleiche_einstellungen_prueft_bisherige_zeit(self):
            for ungueltig in (True, False, None, "1.5", [1], -0.1):
                bisher, ergebnis = _vergleichsdaten()
                bisher["snn"]["trainingszeit_s"] = ungueltig
                self.assertFalse(main._gleiche_einstellungen(bisher, ergebnis))
            for gueltig in (0, 0.5, 2):
                bisher, ergebnis = _vergleichsdaten()
                bisher["snn"]["trainingszeit_s"] = gueltig
                self.assertTrue(main._gleiche_einstellungen(bisher, ergebnis))

        def test_f001_a03_uebernehme_bisherige_zeiten_kopiert_nur_die_zeiten(self):
            bisher, ergebnis = _vergleichsdaten()
            erwartet = {
                "snn": {**ergebnis["snn"], "trainingszeit_s": 1.5},
                "ann": {**ergebnis["ann"], "trainingszeit_s": 0.0},
            }
            main._uebernehme_bisherige_zeiten(bisher, ergebnis)
            self.assertEqual(ergebnis, erwartet)

        def test_f001_a03_uebernehme_bisherige_zeiten_laesst_bei_abweichung_alles(self):
            for modell, feld, wert in (
                ("snn", "trainingsbilder", 127),
                ("ann", "testbilder", 63),
            ):
                bisher, ergebnis = _vergleichsdaten()
                ergebnis[modell][feld] = wert
                vorher = json.loads(json.dumps(ergebnis))
                main._uebernehme_bisherige_zeiten(bisher, ergebnis)
                self.assertEqual(ergebnis, vorher)
            bisher, ergebnis = _vergleichsdaten()
            vorher = json.loads(json.dumps(ergebnis))
            main._uebernehme_bisherige_zeiten(None, ergebnis)
            self.assertEqual(ergebnis, vorher)

        def test_f001_a01_fuehre_aus_verdrahtet_netze_und_schreibt_zusammenfassung(self):
            datensatz = object()
            erwartet = {
                "snn": {
                    "genauigkeit": 0.5,
                    "spikes": 7,
                    "trainingszeit_s": 0.2,
                    "trainingsbilder": 3,
                    "testbilder": 2,
                },
                "ann": {
                    "genauigkeit": 0.25,
                    "rechenoperationen": 10,
                    "trainingszeit_s": 0.1,
                    "trainingsbilder": 3,
                    "testbilder": 2,
                },
            }
            rufe = []

            def liefer_snn(ds):
                rufe.append(("snn", ds))
                return dict(erwartet["snn"])

            def liefer_ann(ds):
                rufe.append(("ann", ds))
                return dict(erwartet["ann"])

            ausgabe = io.StringIO()
            fehler = io.StringIO()
            with mock.patch.object(torch, "set_num_threads") as faeden, \
                    mock.patch.object(daten, "lade_datensatz", return_value=datensatz) as laden, \
                    mock.patch.object(snn, "trainiere_und_werte_aus", side_effect=liefer_snn), \
                    mock.patch.object(ann, "trainiere_und_werte_aus", side_effect=liefer_ann), \
                    mock.patch.object(main, "ergebnisdatei_pfad", return_value="ZIEL") as pfad, \
                    mock.patch.object(auswertung, "lade_bisheriges_ergebnis", return_value="BISHER") as alt, \
                    mock.patch.object(main, "_uebernehme_bisherige_zeiten") as uebernehmen, \
                    mock.patch.object(auswertung, "schreibe_ergebnis_atomar") as schreiben, \
                    mock.patch.object(auswertung, "formatiere_zusammenfassung", return_value="AUSGABE") as formatieren, \
                    redirect_stdout(ausgabe), redirect_stderr(fehler):
                code = main._fuehre_aus(17)
            self.assertEqual(code, 0)
            self.assertEqual(ausgabe.getvalue(), "AUSGABE\n")
            self.assertEqual(fehler.getvalue(), "")
            faeden.assert_called_once_with(1)
            laden.assert_called_once_with(17, 64, 42)
            self.assertEqual(rufe, [("snn", datensatz), ("ann", datensatz)])
            pfad.assert_called_once_with("ergebnisse.json")
            alt.assert_called_once_with("ZIEL")
            uebernehmen.assert_called_once_with("BISHER", erwartet)
            schreiben.assert_called_once_with("ZIEL", erwartet)
            formatieren.assert_called_once_with(erwartet)

        def test_f001_a09_fuehre_aus_meldet_fehlende_daten_verstaendlich(self):
            fehler = io.StringIO()
            with mock.patch.object(daten, "lade_datensatz", side_effect=OSError("Quelle fehlt")), \
                    redirect_stderr(fehler):
                code = main._fuehre_aus(17)
            self.assertEqual(code, 1)
            self.assertEqual(fehler.getvalue(), "Fehler: Quelle fehlt\n")

        def test_f001_a09_fuehre_aus_meldet_schreibfehler_verstaendlich(self):
            snn_wert = {"genauigkeit": 0.5, "spikes": 7, "trainingszeit_s": 0.2, "trainingsbilder": 3, "testbilder": 2}
            ann_wert = {"genauigkeit": 0.25, "rechenoperationen": 10, "trainingszeit_s": 0.1, "trainingsbilder": 3, "testbilder": 2}
            ausgabe = io.StringIO()
            fehler = io.StringIO()
            with mock.patch.object(torch, "set_num_threads"), \
                    mock.patch.object(daten, "lade_datensatz", return_value=object()), \
                    mock.patch.object(snn, "trainiere_und_werte_aus", return_value=dict(snn_wert)), \
                    mock.patch.object(ann, "trainiere_und_werte_aus", return_value=dict(ann_wert)), \
                    mock.patch.object(main, "ergebnisdatei_pfad", return_value="ZIEL"), \
                    mock.patch.object(auswertung, "lade_bisheriges_ergebnis", return_value=None), \
                    mock.patch.object(main, "_uebernehme_bisherige_zeiten"), \
                    mock.patch.object(auswertung, "schreibe_ergebnis_atomar", side_effect=OSError("Speicher voll")), \
                    redirect_stdout(ausgabe), redirect_stderr(fehler):
                code = main._fuehre_aus(17)
            self.assertEqual(code, 1)
            self.assertEqual(ausgabe.getvalue(), "")
            self.assertEqual(
                fehler.getvalue(),
                "Fehler: Die Ergebnisdatei konnte nicht geschrieben werden: Speicher voll\n",
            )

        def test_f001_a01_kindprozess_zweig_wacht_und_beendet_mit_rueckgabewert(self):
            with mock.patch.object(main, "starte_elternwache") as wache, \
                    mock.patch.object(main, "_fuehre_aus", return_value=7) as aus:
                with self.assertRaises(SystemExit) as kontext:
                    main._kindprozess_zweig(23)
            self.assertEqual(kontext.exception.code, 7)
            wache.assert_called_once_with()
            aus.assert_called_once_with(23)

        def test_f001_a01_main_direkter_pfad_nutzt_argumente_und_ausfuehrung(self):
            with mock.patch.object(main, "starte_elternwache") as wache, \
                    mock.patch.object(main, "pruefe_eingabe", return_value=17) as pruefen, \
                    mock.patch.object(main, "pakete_vorhanden", return_value=True) as pakete, \
                    mock.patch.object(main, "_fuehre_aus", return_value=5) as ausfuehren, \
                    mock.patch.object(main, "starte_kindprozess", side_effect=AssertionError("falscher Zweig")) as kind, \
                    mock.patch.object(sys, "argv", ["main.py", "17"]):
                self.assertEqual(main.main(), 5)
            wache.assert_called_once_with()
            pruefen.assert_called_once_with(["17"])
            pakete.assert_called_once_with()
            ausfuehren.assert_called_once_with(17)
            kind.assert_not_called()

        def test_f001_a09_main_meldet_eingabefehler_mit_ende_code_eins(self):
            fehler = io.StringIO()
            with mock.patch.object(main, "starte_elternwache") as wache, \
                    mock.patch.object(main, "pruefe_eingabe", side_effect=ValueError("Fehler: falsch")) as pruefen, \
                    mock.patch.object(main, "pakete_vorhanden") as pakete, \
                    mock.patch.object(main, "_fuehre_aus") as ausfuehren, \
                    mock.patch.object(sys, "argv", ["main.py"]), \
                    redirect_stderr(fehler):
                self.assertEqual(main.main(), 1)
            self.assertEqual(fehler.getvalue(), "Fehler: falsch\n")
            wache.assert_called_once_with()
            pruefen.assert_called_once_with([])
            pakete.assert_not_called()
            ausfuehren.assert_not_called()

        def test_f001_a01_main_startet_kindprozess_wenn_pakete_fehlen(self):
            with mock.patch.object(main, "starte_elternwache"), \
                    mock.patch.object(main, "pruefe_eingabe", return_value=17) as pruefen, \
                    mock.patch.object(main, "pakete_vorhanden", return_value=False) as pakete, \
                    mock.patch.object(main, "starte_kindprozess", return_value=9) as kind, \
                    mock.patch.object(main, "_fuehre_aus", side_effect=AssertionError("falscher Zweig")) as ausfuehren, \
                    mock.patch.object(sys, "argv", ["main.py", "17"]):
                self.assertEqual(main.main(), 9)
            pruefen.assert_called_once_with(["17"])
            pakete.assert_called_once_with()
            kind.assert_called_once_with(main._kindprozess_zweig, 17)
            ausfuehren.assert_not_called()
