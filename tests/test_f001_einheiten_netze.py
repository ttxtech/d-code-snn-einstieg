"""In-Prozess-Tests der Netze und ihrer Schleifen zu F-001."""

import importlib.util
import unittest
from unittest import mock

_PAKETE_DA = all(
    importlib.util.find_spec(name) is not None for name in ("torch", "snntorch")
)

if _PAKETE_DA:
    import torch
    from torch import nn

    import ann
    import daten
    import snn
    from einstellungen import (
        BATCHGROESSE,
        EINGABEGROESSE,
        EPOCHEN_ANN,
        EPOCHEN_SNN,
        KLASSEN,
        LERNRATE_ANN,
        LERNRATE_SNN,
        STARTWERT,
        VERSTECKTE_NEURONEN,
        ZEITSCHRITTE_SNN,
    )

    _ADAM = torch.optim.Adam
    _RANDPERM = torch.randperm
    _RAND = torch.rand
    _MANUAL_SEED = torch.manual_seed
    _SET_THREADS = torch.set_num_threads
    _PERF_COUNTER = snn.time.perf_counter

    class _OptimiererSpion:
        def __init__(self, echt, protokoll):
            self._echt = echt
            self._protokoll = protokoll

        def zero_grad(self):
            self._protokoll.append("zero_grad")
            return self._echt.zero_grad()

        def step(self):
            self._protokoll.append("step")
            return self._echt.step()

    class _ModellSpion:
        def __init__(self, modell, protokoll, ausgaben=None):
            self._modell = modell
            self._protokoll = protokoll
            self._ausgaben = ausgaben

        def parameters(self):
            return self._modell.parameters()

        def forward(self, eingang):
            if eingang is None:
                raise AssertionError("Eingang fehlt")
            self._protokoll.append(tuple(eingang.shape))
            ausgabe = self._modell.forward(eingang)
            if self._ausgaben is not None:
                self._ausgaben.append(ausgabe.detach().clone())
            return ausgabe

    def _satz(train_x, train_y, test_x, test_y):
        return daten.Datensatz(train_x, train_y, test_x, test_y)

    def _stub_ausgabe(batch):
        ausgabe = torch.zeros((batch, 10), dtype=torch.float32)
        for j in range(batch):
            klasse = j % 10
            ausgabe[j, klasse] = 3.0
            ausgabe[j, (klasse + 5) % 10] = 1.0
        return ausgabe

    class _AnnStub:
        def __init__(self):
            self.batchgroessen = []

        def forward(self, bilder):
            if bilder is None:
                raise AssertionError("Bilder fehlen")
            batch = bilder.shape[0]
            self.batchgroessen.append(batch)
            return _stub_ausgabe(batch)

    class _SnnStub:
        def __init__(self):
            self.batchgroessen = []

        def forward(self, spk):
            if spk is None:
                raise AssertionError("Spikes fehlen")
            batch = spk.shape[1]
            self.batchgroessen.append(batch)
            return _stub_ausgabe(batch)

    class F001AnnEinheitTest(unittest.TestCase):
        def test_f001_a02_ann_netz_hat_erwartete_schichten_und_parameter(self):
            netz = ann.KlassischesNetz()
            self.assertIsInstance(netz.fc1, nn.Linear)
            self.assertIsInstance(netz.fc2, nn.Linear)
            self.assertIsInstance(netz.relu, nn.ReLU)
            self.assertEqual(netz.fc1.in_features, 784)
            self.assertEqual(netz.fc1.out_features, 128)
            self.assertEqual(netz.fc2.in_features, 128)
            self.assertEqual(netz.fc2.out_features, 10)
            parameter = netz.parameters()
            self.assertEqual(len(parameter), 4)
            erwartet = list(netz.fc1.parameters()) + list(netz.fc2.parameters())
            self.assertEqual([id(p) for p in parameter], [id(p) for p in erwartet])
            ausgabe = netz.forward(torch.zeros(2, 784))
            self.assertEqual(tuple(ausgabe.shape), (2, 10))

        def test_f001_a01_ann_trainiere_nutzt_batchgroesse_und_lernrate(self):
            torch.manual_seed(0)
            modell = ann.KlassischesNetz()
            train_x = torch.rand(40, 784)
            train_y = torch.arange(40) % 10
            datensatz = _satz(train_x, train_y, train_x[:1], train_y[:1])
            generator = torch.Generator().manual_seed(0)
            spion = _ModellSpion(modell, [])
            protokoll = []
            lernraten = []

            def adam_fabrik(*args, **kwargs):
                lernraten.append(kwargs.get("lr"))
                return _OptimiererSpion(_ADAM(*args, **kwargs), protokoll)

            with mock.patch.object(ann.torch.optim, "Adam", side_effect=adam_fabrik), \
                    mock.patch.object(ann.torch, "randperm", wraps=_RANDPERM) as perm:
                ann._trainiere(spion, datensatz, generator)
            self.assertEqual(
                spion._protokoll, [(32, 784), (8, 784)] * EPOCHEN_ANN
            )
            self.assertEqual(protokoll, ["zero_grad", "step"] * 2 * EPOCHEN_ANN)
            self.assertEqual(lernraten, [LERNRATE_ANN])
            self.assertEqual(perm.call_count, EPOCHEN_ANN)
            for ruf in perm.call_args_list:
                self.assertIs(ruf.kwargs.get("generator"), generator)

        def test_f001_a02_ann_werte_aus_zaehlt_treffer_ueber_alle_batches(self):
            stub = _AnnStub()
            datensatz = _satz(
                torch.zeros(1, 4),
                torch.zeros(1, dtype=torch.int64),
                torch.zeros(70, 4),
                torch.zeros(70, dtype=torch.int64),
            )
            genauigkeit = ann._werte_aus(stub, datensatz)
            self.assertEqual(stub.batchgroessen, [32, 32, 6])
            self.assertEqual(genauigkeit, 9 / 70)

        def test_f001_a02_ann_rechenoperationen_zaehlt_nach_formel(self):
            je_bild = 784 * 128 + 128 + 128 * 10 + 10
            self.assertEqual(ann._rechenoperationen(64), 64 * je_bild)
            self.assertEqual(ann._rechenoperationen(7), 7 * je_bild)
            self.assertIsInstance(ann._rechenoperationen(7), int)

        def test_f001_a01_ann_trainiert_und_liefert_kennzahlen(self):
            torch.manual_seed(0)
            datensatz = _satz(
                torch.rand(3, 784),
                torch.tensor([0, 1, 2]),
                torch.rand(2, 784),
                torch.tensor([0, 1]),
            )
            ergebnis = ann.trainiere_und_werte_aus(datensatz)
            self.assertEqual(
                set(ergebnis),
                {
                    "genauigkeit",
                    "rechenoperationen",
                    "trainingszeit_s",
                    "trainingsbilder",
                    "testbilder",
                },
            )
            self.assertIsInstance(ergebnis["genauigkeit"], float)
            self.assertGreaterEqual(ergebnis["genauigkeit"], 0.0)
            self.assertLessEqual(ergebnis["genauigkeit"], 1.0)
            self.assertEqual(
                ergebnis["rechenoperationen"], 2 * (784 * 128 + 128 + 128 * 10 + 10)
            )
            self.assertIsInstance(ergebnis["trainingszeit_s"], float)
            self.assertGreaterEqual(ergebnis["trainingszeit_s"], 0.0)
            self.assertEqual(ergebnis["trainingsbilder"], 3)
            self.assertEqual(ergebnis["testbilder"], 2)

        def test_f001_a02_ann_trainiere_und_werte_aus_rundet_und_seedet(self):
            datensatz = _satz(
                torch.zeros(3, 5),
                torch.zeros(3, dtype=torch.int64),
                torch.zeros(2, 5),
                torch.zeros(2, dtype=torch.int64),
            )
            gesehen = {}

            def train_fake(modell, ds, generator):
                self.assertIsInstance(modell, ann.KlassischesNetz)
                self.assertIs(ds, datensatz)
                self.assertIsInstance(generator, torch.Generator)
                self.assertEqual(generator.initial_seed(), STARTWERT)
                gesehen["modell"] = modell

            def werte_fake(modell, ds):
                self.assertIs(modell, gesehen["modell"])
                self.assertIs(ds, datensatz)
                return 5 / 7

            with mock.patch.object(ann.torch, "manual_seed", wraps=_MANUAL_SEED) as saat, \
                    mock.patch.object(ann.torch, "set_num_threads", wraps=_SET_THREADS) as faeden, \
                    mock.patch.object(ann.time, "perf_counter", side_effect=[100.0, 100.1234]), \
                    mock.patch.object(ann, "_trainiere", side_effect=train_fake), \
                    mock.patch.object(ann, "_werte_aus", side_effect=werte_fake):
                ergebnis = ann.trainiere_und_werte_aus(datensatz)
            saat.assert_called_once_with(STARTWERT)
            faeden.assert_called_once_with(1)
            erwartet = {
                "genauigkeit": 0.714286,
                "rechenoperationen": 2 * (784 * 128 + 128 + 128 * 10 + 10),
                "trainingszeit_s": 0.123,
                "trainingsbilder": 3,
                "testbilder": 2,
            }
            self.assertEqual(ergebnis, erwartet)

    class F001SnnEinheitTest(unittest.TestCase):
        def test_f001_a02_snn_netz_hat_lif_schichten_und_parameter(self):
            netz = snn.GepulstesNetz(5, 4, 3, 0.5, 3)
            self.assertIsInstance(netz.fc1, nn.Linear)
            self.assertIsInstance(netz.fc2, nn.Linear)
            self.assertEqual((netz.fc1.in_features, netz.fc1.out_features), (5, 4))
            self.assertEqual((netz.fc2.in_features, netz.fc2.out_features), (4, 3))
            for lif in (netz.lif1, netz.lif2):
                self.assertIsInstance(lif, snn.snn.Leaky)
                self.assertIs(lif.reset_delay, False)
                self.assertEqual(float(lif.beta.item()), 0.5)
            self.assertEqual(netz.versteckt, 4)
            self.assertEqual(netz.klassen, 3)
            self.assertEqual(netz.zeitschritte, 3)
            parameter = netz.parameters()
            erwartet = list(netz.fc1.parameters()) + list(netz.fc2.parameters())
            self.assertEqual(len(parameter), 4)
            self.assertEqual([id(p) for p in parameter], [id(p) for p in erwartet])

        def test_f001_a02_snn_forward_summiert_spikes_und_reicht_membran_durch(self):
            torch.manual_seed(5)
            netz = snn.GepulstesNetz(3, 4, 2, 0.5, 3)
            spk = (torch.rand(3, 2, 3) > 0.2).float()
            gesehen = []
            original1 = netz.lif1.forward
            original2 = netz.lif2.forward

            def spion1(strom, mem):
                self.assertIsNotNone(strom)
                self.assertIsNotNone(mem)
                gesehen.append(("lif1", tuple(strom.shape)))
                return original1(strom, mem)

            def spion2(strom, mem):
                self.assertIsNotNone(strom)
                self.assertIsNotNone(mem)
                gesehen.append(("lif2", tuple(strom.shape)))
                return original2(strom, mem)

            netz.lif1.forward = spion1
            netz.lif2.forward = spion2
            ausgabe = netz.forward(spk)
            self.assertEqual(ausgabe.tolist(), [[1.0, 0.0], [1.0, 0.0]])
            self.assertEqual(ausgabe.dtype, torch.float32)
            self.assertTrue((ausgabe >= 0).all())
            self.assertEqual(len(gesehen), 6)
            self.assertEqual(gesehen.count(("lif1", (2, 4))), 3)
            self.assertEqual(gesehen.count(("lif2", (2, 2))), 3)

        def test_f001_a02_snn_forward_legt_zustand_in_richtiger_form_an(self):
            torch.manual_seed(5)
            netz = snn.GepulstesNetz(3, 4, 2, 0.5, 3)
            spk = (torch.rand(3, 2, 3) > 0.2).float()
            with mock.patch.object(snn.torch, "zeros", wraps=torch.zeros) as nullen:
                netz.forward(spk)
            self.assertEqual(nullen.call_count, 3)
            erwartet = [((2, 4), {"dtype": torch.float32})]
            erwartet += [((2, 2), {"dtype": torch.float32})] * 2
            for ruf, (form, optionen) in zip(nullen.call_args_list, erwartet):
                self.assertEqual(ruf.args, form)
                self.assertEqual(ruf.kwargs, optionen)

        def test_f001_a01_snn_rate_codieren_trifft_schwelle_exakt(self):
            bilder = torch.tensor(
                [[0.0, 0.5, 1.0], [0.25, 0.75, 0.0]], dtype=torch.float32
            )
            zufall = torch.full((ZEITSCHRITTE_SNN, 2, 3), 0.5)
            with mock.patch.object(snn.torch, "rand", return_value=zufall):
                spk = snn._rate_codieren(bilder, torch.Generator().manual_seed(1))
            erwartet = torch.tensor(
                [[[0.0, 0.0, 1.0], [0.0, 1.0, 0.0]]] * ZEITSCHRITTE_SNN
            )
            self.assertEqual(spk.dtype, torch.float32)
            self.assertTrue(torch.equal(spk, erwartet))

        def test_f001_a03_snn_rate_codieren_nutzt_form_und_generator(self):
            bilder = torch.zeros(2, 3)
            generator = torch.Generator().manual_seed(3)
            with mock.patch.object(snn.torch, "rand", wraps=_RAND) as zufall:
                spk = snn._rate_codieren(bilder, generator)
            zufall.assert_called_once_with((25, 2, 3), generator=generator)
            self.assertEqual(tuple(spk.shape), (25, 2, 3))
            self.assertEqual(spk.dtype, torch.float32)

        def test_f001_a01_snn_trainiere_nutzt_rate_codierung_und_batchgroesse(self):
            modell = snn.GepulstesNetz(5, 4, 3, 0.5, 3)
            with torch.no_grad():
                for parameter in modell.parameters():
                    parameter.fill_(0.5)
                modell.fc1.bias.fill_(1.0)
                modell.fc2.bias.fill_(0.5)
            train_x = torch.rand(40, 5)
            train_y = torch.arange(40) % 3
            datensatz = _satz(train_x, train_y, train_x[:1], train_y[:1])
            generator = torch.Generator().manual_seed(0)
            formen = []
            ausgaben = []
            spion = _ModellSpion(modell, formen, ausgaben)
            protokoll = []
            lernraten = []
            generator_sichten = []
            verlust_eingaenge = []
            echt_ce = nn.CrossEntropyLoss()
            original_rate = snn._rate_codieren

            def adam_fabrik(*args, **kwargs):
                lernraten.append(kwargs.get("lr"))
                return _OptimiererSpion(_ADAM(*args, **kwargs), protokoll)

            def rate_spion(bilder, generator_arg):
                self.assertIsNotNone(bilder)
                generator_sichten.append(generator_arg)
                return original_rate(bilder, generator_arg)

            def ce_fabrik(*args, **kwargs):
                return lambda eingang, ziel: self._verlust_mit_spion(
                    echt_ce, verlust_eingaenge, eingang, ziel
                )

            with mock.patch.object(snn.torch.optim, "Adam", side_effect=adam_fabrik), \
                    mock.patch.object(snn.torch, "randperm", wraps=_RANDPERM) as perm, \
                    mock.patch.object(snn, "_rate_codieren", side_effect=rate_spion), \
                    mock.patch.object(snn.nn, "CrossEntropyLoss", side_effect=ce_fabrik):
                snn._trainiere(spion, datensatz, generator)
            self.assertEqual(
                formen, [(25, 32, 5), (25, 8, 5)] * EPOCHEN_SNN
            )
            self.assertEqual(protokoll, ["zero_grad", "step"] * 2 * EPOCHEN_SNN)
            self.assertEqual(lernraten, [LERNRATE_SNN])
            self.assertEqual(perm.call_count, EPOCHEN_SNN)
            for ruf in perm.call_args_list:
                self.assertIs(ruf.kwargs.get("generator"), generator)
            self.assertEqual(len(generator_sichten), 2 * EPOCHEN_SNN)
            for sicht in generator_sichten:
                self.assertIs(sicht, generator)
            self.assertEqual(len(verlust_eingaenge), 2 * EPOCHEN_SNN)
            self.assertEqual(len(ausgaben), 2 * EPOCHEN_SNN)
            for eingang, ausgabe in zip(verlust_eingaenge, ausgaben):
                self.assertEqual(eingang.abs().max().item() > 0.0, True)
                self.assertTrue(torch.allclose(eingang, ausgabe / ZEITSCHRITTE_SNN))
                self.assertLess(eingang.abs().max().item(), 1.0)

        def _verlust_mit_spion(self, echt, sammlung, eingang, ziel):
            if eingang is None or ziel is None:
                raise AssertionError("Verlust-Eingang fehlt")
            sammlung.append(eingang.detach().clone())
            return echt(eingang, ziel)

        def test_f001_a02_snn_werte_aus_zaehlt_spikes_und_treffer(self):
            stub = _SnnStub()
            datensatz = _satz(
                torch.zeros(1, 4),
                torch.zeros(1, dtype=torch.int64),
                torch.zeros(70, 4),
                torch.zeros(70, dtype=torch.int64),
            )
            gesehen = []
            original_rate = snn._rate_codieren

            def rate_spion(bilder, generator):
                self.assertIsNotNone(bilder)
                self.assertIsNotNone(generator)
                gesehen.append(generator)
                return original_rate(bilder, generator)

            with mock.patch.object(snn, "_rate_codieren", side_effect=rate_spion):
                genauigkeit, spikes = snn._werte_aus(stub, datensatz)
            self.assertEqual(stub.batchgroessen, [32, 32, 6])
            self.assertEqual(genauigkeit, 9 / 70)
            self.assertEqual(spikes, 280)
            self.assertEqual(len(gesehen), 3)
            for generator in gesehen:
                self.assertIsInstance(generator, torch.Generator)
                self.assertEqual(generator.initial_seed(), STARTWERT + 2)

        def test_f001_a01_snn_trainiert_und_liefert_kennzahlen(self):
            torch.manual_seed(0)
            datensatz = _satz(
                torch.rand(3, 784),
                torch.tensor([0, 1, 2]),
                torch.rand(2, 784),
                torch.tensor([0, 1]),
            )
            ergebnis = snn.trainiere_und_werte_aus(datensatz)
            self.assertEqual(
                set(ergebnis),
                {
                    "genauigkeit",
                    "spikes",
                    "trainingszeit_s",
                    "trainingsbilder",
                    "testbilder",
                },
            )
            self.assertIsInstance(ergebnis["genauigkeit"], float)
            self.assertGreaterEqual(ergebnis["genauigkeit"], 0.0)
            self.assertLessEqual(ergebnis["genauigkeit"], 1.0)
            self.assertIsInstance(ergebnis["spikes"], int)
            self.assertGreaterEqual(ergebnis["spikes"], 0)
            self.assertIsInstance(ergebnis["trainingszeit_s"], float)
            self.assertGreaterEqual(ergebnis["trainingszeit_s"], 0.0)
            self.assertEqual(ergebnis["trainingsbilder"], 3)
            self.assertEqual(ergebnis["testbilder"], 2)

        def test_f001_a02_snn_trainiere_und_werte_aus_rundet_und_seedet(self):
            datensatz = _satz(
                torch.zeros(3, 5),
                torch.zeros(3, dtype=torch.int64),
                torch.zeros(2, 5),
                torch.zeros(2, dtype=torch.int64),
            )
            echt_netz = snn.GepulstesNetz
            netz_aufrufe = []
            gesehen = {}

            def netz_fabrik(*args):
                netz_aufrufe.append(args)
                return echt_netz(*args)

            def train_fake(modell, ds, generator):
                self.assertIsInstance(modell, echt_netz)
                self.assertIs(ds, datensatz)
                self.assertIsInstance(generator, torch.Generator)
                self.assertEqual(generator.initial_seed(), STARTWERT)
                gesehen["modell"] = modell

            def werte_fake(modell, ds):
                self.assertIs(modell, gesehen["modell"])
                self.assertIs(ds, datensatz)
                return 5 / 7, 123

            with mock.patch.object(snn, "GepulstesNetz", side_effect=netz_fabrik), \
                    mock.patch.object(snn, "_trainiere", side_effect=train_fake), \
                    mock.patch.object(snn, "_werte_aus", side_effect=werte_fake), \
                    mock.patch.object(snn.torch, "manual_seed", wraps=_MANUAL_SEED) as saat, \
                    mock.patch.object(snn.torch, "set_num_threads", wraps=_SET_THREADS) as faeden, \
                    mock.patch.object(snn.time, "perf_counter", side_effect=[100.0, 100.1234]):
                ergebnis = snn.trainiere_und_werte_aus(datensatz)
            self.assertEqual(
                netz_aufrufe,
                [(EINGABEGROESSE, VERSTECKTE_NEURONEN, KLASSEN, 0.9, ZEITSCHRITTE_SNN)],
            )
            saat.assert_called_once_with(STARTWERT)
            faeden.assert_called_once_with(1)
            erwartet = {
                "genauigkeit": 0.714286,
                "spikes": 123,
                "trainingszeit_s": 0.123,
                "trainingsbilder": 3,
                "testbilder": 2,
            }
            self.assertEqual(ergebnis, erwartet)
