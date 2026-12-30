import math
import os
import re
import subprocess
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from f001_hilfen import (
    PROJEKT,
    erstelle_arbeitsordner,
    lauf_mit_argument,
    lauf_ohne_daten,
    lies_json,
    lies_text,
    standard_lauf,
    starte,
    ungueltiger_lauf,
    zweiter_standard_lauf,
)


def _ist_zahl(wert):
    return isinstance(wert, (int, float)) and not isinstance(wert, bool) and math.isfinite(wert)


def _modell(ergebnis, name):
    if not isinstance(ergebnis, dict) or not isinstance(ergebnis.get(name), dict):
        raise AssertionError(f"Modell {name} fehlt in ergebnisse.json: {ergebnis}")
    return ergebnis[name]


def _pruefe_kennzahlen(pruefung, modell, aufwand):
    genauigkeit = modell.get("genauigkeit")
    pruefung.assertTrue(_ist_zahl(genauigkeit), f"genauigkeit fehlt oder ist keine Zahl: {modell}")
    pruefung.assertGreaterEqual(genauigkeit, 0)
    pruefung.assertLessEqual(genauigkeit, 1)
    aufwandswert = modell.get(aufwand)
    pruefung.assertTrue(
        isinstance(aufwandswert, int) and not isinstance(aufwandswert, bool),
        f"{aufwand} fehlt oder ist keine ganze Zahl: {modell}",
    )
    pruefung.assertGreaterEqual(aufwandswert, 0)
    zeit = modell.get("trainingszeit_s")
    pruefung.assertTrue(_ist_zahl(zeit), f"trainingszeit_s fehlt oder ist keine Zahl: {modell}")
    pruefung.assertGreaterEqual(zeit, 0)


def _beende(prozess):
    if prozess.poll() is not None:
        return
    prozess.terminate()
    try:
        prozess.wait(timeout=10)
    except subprocess.TimeoutExpired:
        prozess.kill()
        prozess.wait(timeout=10)


def _tabellenzeilen(text):
    zeilen = []
    for zeile in text.splitlines():
        gestrichen = zeile.strip()
        if gestrichen.startswith("|") and gestrichen.endswith("|"):
            zeilen.append(gestrichen)
    return zeilen


def _wert_varianten(wert):
    if isinstance(wert, bool) or not isinstance(wert, (int, float)):
        return set()
    if isinstance(wert, int):
        return {str(wert), f"{wert:,}".replace(",", "."), f"{wert:,}".replace(",", " ")}
    varianten = {str(wert), f"{wert:.4f}", f"{wert:.3f}", f"{wert:.2f}", f"{wert:.1f}"}
    varianten |= {v.replace(".", ",") for v in list(varianten)}
    if 0 <= wert <= 1:
        prozent = wert * 100
        varianten |= {f"{prozent:.2f}", f"{prozent:.1f}", f"{prozent:.2f} %", f"{prozent:.1f} %"}
        varianten |= {f"{prozent:.2f}%", f"{prozent:.1f}%"}
        varianten |= {v.replace(".", ",") for v in list(varianten)}
    return varianten


def _wert_kommt_vor(wert, text):
    return any(variante in text for variante in _wert_varianten(wert) if variante)


class F001AblaufTest(unittest.TestCase):
    def test_f001_a01_startbefehl_trainiert_beide_netze(self):
        lauf, _ = standard_lauf()
        self.assertEqual(lauf.returncode, 0, lauf.ausgabe[-3000:])
        text = lauf.ausgabe.lower()
        self.assertTrue("snn" in text or "gepulst" in text, text[-2000:])
        self.assertTrue("ann" in text or "klassisch" in text, text[-2000:])
        self.assertIn("train", text)
        self.assertTrue("zusammenfassung" in text or "ergebnis" in text, text[-2000:])

    def test_f001_a01_optionale_anzahl_wird_angenommen(self):
        lauf = lauf_mit_argument("64")
        self.assertEqual(lauf.returncode, 0, lauf.ausgabe[-3000:])
        ergebnis = lies_json(lauf.ordner / "ergebnisse.json")
        snn = _modell(ergebnis, "snn")
        ann = _modell(ergebnis, "ann")
        self.assertEqual(snn.get("trainingsbilder"), 64)
        self.assertEqual(ann.get("trainingsbilder"), 64)
        self.assertGreater(snn.get("testbilder", 0), 0)
        self.assertEqual(snn.get("testbilder"), ann.get("testbilder"))

    def test_f001_a02_ergebnis_hat_drei_kennzahlen_je_modell(self):
        lauf, ergebnis = standard_lauf()
        self.assertEqual(lauf.returncode, 0, lauf.ausgabe[-3000:])
        self.assertIsNotNone(ergebnis, "ergebnisse.json wurde nicht geschrieben.")
        snn = _modell(ergebnis, "snn")
        ann = _modell(ergebnis, "ann")
        _pruefe_kennzahlen(self, snn, "spikes")
        _pruefe_kennzahlen(self, ann, "rechenoperationen")
        for feld in ("trainingsbilder", "testbilder"):
            self.assertGreater(snn.get(feld, 0), 0)
            self.assertEqual(snn.get(feld), ann.get(feld))

    def test_f001_a02_zusammenfassung_nennt_kennzahlen_beider_modelle(self):
        lauf, _ = standard_lauf()
        self.assertEqual(lauf.returncode, 0, lauf.ausgabe[-3000:])
        text = lauf.stdout.lower()
        self.assertTrue("snn" in text or "gepulst" in text, text[-3000:])
        self.assertTrue("ann" in text or "klassisch" in text, text[-3000:])
        self.assertIn("genauigkeit", text)
        self.assertIn("spike", text)
        self.assertTrue("rechenoperation" in text or "operation" in text, text[-3000:])
        self.assertIn("zeit", text)

    def test_f001_a03_zweiter_lauf_hat_identische_kennzahlen(self):
        erster, ergebnis_eins = standard_lauf()
        self.assertEqual(erster.returncode, 0, erster.ausgabe[-3000:])
        self.assertIsNotNone(ergebnis_eins, "erster Lauf hat kein Ergebnis geschrieben.")
        zweiter = zweiter_standard_lauf()
        self.assertEqual(zweiter.returncode, 0, zweiter.ausgabe[-3000:])
        ergebnis_zwei = lies_json(zweiter.ordner / "ergebnisse.json")
        self.assertEqual(ergebnis_zwei, ergebnis_eins)

    def test_f001_a04_nach_erfolg_genau_eine_ergebnisdatei(self):
        lauf, ergebnis = standard_lauf()
        self.assertEqual(lauf.returncode, 0, lauf.ausgabe[-3000:])
        self.assertIsNotNone(ergebnis, "ergebnisse.json wurde nicht geschrieben.")
        _modell(ergebnis, "snn")
        _modell(ergebnis, "ann")
        namen = sorted(p.name for p in lauf.ordner.iterdir())
        ergebnis_dateien = [name for name in namen if "ergebnis" in name.lower()]
        self.assertEqual(ergebnis_dateien, ["ergebnisse.json"])
        self.assertFalse(any(name.endswith((".tmp", ".part")) for name in namen), namen)

    def test_f001_a04_fehlgeschlagener_lauf_hinterlaesst_keine_ergebnisdatei(self):
        ordner = erstelle_arbeitsordner()
        vorlauf = starte(ordner, ("16",), timeout=300)
        self.assertEqual(vorlauf.returncode, 0, vorlauf.ausgabe[-3000:])
        pfad = ordner / "ergebnisse.json"
        self.assertTrue(pfad.is_file(), "Der erfolgreiche Lauf hat keine Ergebnisdatei geschrieben.")
        pfad.unlink()
        fehl = starte(ordner, ("0",), timeout=90)
        self.assertNotEqual(fehl.returncode, 0, fehl.ausgabe[-2000:])
        self.assertFalse(pfad.exists(), "Fehlgeschlagener Lauf hinterlaesst eine Ergebnisdatei.")
        self.assertFalse(any("ergebnis" in p.name.lower() for p in ordner.iterdir()))

    def test_f001_a04_abgebrochener_lauf_hinterlaesst_keine_ergebnisdatei(self):
        ordner = erstelle_arbeitsordner()
        prozess = subprocess.Popen(
            [sys.executable, "main.py"],
            cwd=str(ordner),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            time.sleep(0.6)
            self.assertIsNone(prozess.poll(), "Der Lauf hat vor dem Abbruch schon geendet.")
        finally:
            _beende(prozess)
        self.assertFalse((ordner / "ergebnisse.json").exists())

    def test_f001_a07_standardlauf_auf_cpu_unter_fuenf_minuten(self):
        lauf, _ = standard_lauf()
        self.assertEqual(lauf.returncode, 0, lauf.ausgabe[-3000:])
        self.assertLess(lauf.dauer, 300.0, f"Der Standardlauf brauchte {lauf.dauer:.1f} Sekunden.")

    def test_f001_a09_leere_eingabe_wird_erklaert(self):
        lauf = ungueltiger_lauf("")
        text = lauf.ausgabe.lower()
        self.assertNotEqual(lauf.returncode, 0, "Unzulaessige Eingabe darf nicht erfolgreich sein.")
        self.assertNotIn("traceback", text)
        self.assertIn("ganze zahl", text)
        self.assertTrue(
            any(w in text for w in ("größer als null", "groesser als null", "mindestens 1", "mindestens eins")),
            text[-2000:],
        )
        self.assertFalse((lauf.ordner / "ergebnisse.json").exists())

    def test_f001_a09_text_statt_zahl_wird_erklaert(self):
        lauf = ungueltiger_lauf("zwanzig")
        text = lauf.ausgabe.lower()
        self.assertNotEqual(lauf.returncode, 0, "Unzulaessige Eingabe darf nicht erfolgreich sein.")
        self.assertNotIn("traceback", text)
        self.assertIn("zwanzig", text)
        self.assertTrue(
            any(w in text for w in ("keine ganze zahl", "nicht um eine ganze zahl", "nicht als ganze zahl")),
            text[-2000:],
        )
        self.assertFalse((lauf.ordner / "ergebnisse.json").exists())

    def test_f001_a09_null_wird_erklaert(self):
        lauf = ungueltiger_lauf("0")
        text = lauf.ausgabe.lower()
        self.assertNotEqual(lauf.returncode, 0, "Unzulaessige Eingabe darf nicht erfolgreich sein.")
        self.assertNotIn("traceback", text)
        self.assertIn("anzahl", text)
        self.assertTrue(re.search(r"mindestens\s+(1|eins)\b", text) is not None, text[-2000:])
        self.assertFalse((lauf.ordner / "ergebnisse.json").exists())

    def test_f001_a09_negative_anzahl_wird_erklaert(self):
        lauf = ungueltiger_lauf("-3")
        text = lauf.ausgabe.lower()
        self.assertNotEqual(lauf.returncode, 0, "Unzulaessige Eingabe darf nicht erfolgreich sein.")
        self.assertNotIn("traceback", text)
        self.assertIn("anzahl", text)
        self.assertTrue(
            any(w in text for w in ("größer als null", "groesser als null", "mindestens 1", "mindestens eins")),
            text[-2000:],
        )
        self.assertFalse((lauf.ordner / "ergebnisse.json").exists())

    def test_f001_a09_fehlende_daten_werden_verstaendlich_gemeldet(self):
        lauf = lauf_ohne_daten()
        text = lauf.ausgabe.lower()
        self.assertNotEqual(lauf.returncode, 0, "Ohne Daten darf der Lauf nicht erfolgreich sein.")
        self.assertNotIn("traceback", text)
        self.assertIn("daten", text)
        self.assertTrue(any(w in text for w in ("nicht", "fehl", "abruf", "gelad", "laden")), text[-2000:])
        self.assertFalse((lauf.ordner / "ergebnisse.json").exists())


class F001ProjektTest(unittest.TestCase):
    def test_f001_a05_readme_hat_tabelle_und_startanleitung(self):
        readme = lies_text(PROJEKT / "README.md")
        self.assertIn("python main.py", readme)
        tabellen = _tabellenzeilen(readme)
        self.assertGreaterEqual(len(tabellen), 3, "README enthaelt keine Tabelle.")
        tabelle = "\n".join(tabellen).lower()
        self.assertIn("---", tabelle)
        self.assertTrue("snn" in tabelle or "gepulst" in tabelle, tabelle)
        self.assertTrue("ann" in tabelle or "klassisch" in tabelle, tabelle)
        text = readme.lower()
        self.assertIn("mnist", text)
        self.assertIn("train", text)
        self.assertIn("test", text)

    def test_f001_a05_readme_tabelle_zeigt_gemessene_kennzahlen(self):
        ergebnis = lies_json(PROJEKT / "ergebnisse.json")
        readme = lies_text(PROJEKT / "README.md")
        tabelle = "\n".join(_tabellenzeilen(readme))
        self.assertGreaterEqual(len(tabelle), 1, "README enthaelt keine Tabelle.")
        snn = _modell(ergebnis, "snn")
        ann = _modell(ergebnis, "ann")
        for modell, aufwand in ((snn, "spikes"), (ann, "rechenoperationen")):
            for feld in ("genauigkeit", aufwand, "trainingszeit_s"):
                self.assertTrue(
                    _wert_kommt_vor(modell.get(feld), tabelle),
                    f"Wert {feld}={modell.get(feld)} fehlt in der README-Tabelle.",
                )

    def test_f001_a06_testbefehl_ist_gruen(self):
        if os.environ.get("SNN_TESTLAUF_INNEN") == "1":
            return
        umgebung = dict(os.environ)
        umgebung["SNN_TESTLAUF_INNEN"] = "1"
        ergebnis = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
            cwd=str(PROJEKT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=umgebung,
            timeout=1800,
        )
        ausgabe = (ergebnis.stdout or "") + "\n" + (ergebnis.stderr or "")
        self.assertEqual(ergebnis.returncode, 0, ausgabe[-3000:])
        treffer = re.search(r"Ran (\d+) tests?", ausgabe)
        self.assertIsNotNone(treffer, ausgabe[-3000:])
        self.assertGreater(int(treffer.group(1)), 0)
        self.assertIn("OK", ausgabe)

    def test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt(self):
        quelldateien = (
            "main.py",
            "daten.py",
            "snn.py",
            "ann.py",
            "auswertung.py",
            "einstellungen.py",
        )
        for name in quelldateien:
            datei = PROJEKT / name
            self.assertTrue(datei.is_file(), f"Quelltext {name} fehlt.")
            self.assertGreater(datei.stat().st_size, 0, f"Quelltext {name} ist leer.")
        testdateien = [p for p in (PROJEKT / "tests").glob("test_*.py") if p.is_file()]
        self.assertGreater(len(testdateien), 0, "Tests fehlen.")
        readme = PROJEKT / "README.md"
        self.assertTrue(readme.is_file(), "Dokumentation README.md fehlt.")
        self.assertGreater(readme.stat().st_size, 0, "Dokumentation README.md ist leer.")
        ergebnis = lies_json(PROJEKT / "ergebnisse.json")
        snn = _modell(ergebnis, "snn")
        ann = _modell(ergebnis, "ann")
        _pruefe_kennzahlen(self, snn, "spikes")
        _pruefe_kennzahlen(self, ann, "rechenoperationen")
