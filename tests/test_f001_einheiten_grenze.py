"""In-Prozess-Tests der Adapter-Funktionen in grenze zu F-001."""

import gzip
import importlib.util
import os
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest import mock

_PAKETE_DA = importlib.util.find_spec("torch") is not None

if _PAKETE_DA:
    from grenze import dateisystem, mnist, prozess

    class _Stopp(Exception):
        pass

    class F001GrenzeEinheitTest(unittest.TestCase):
        def test_f001_a04_dateisystem_schreibt_atomar_und_raeumt_fehler_auf(self):
            with tempfile.TemporaryDirectory() as ordner:
                basis = Path(ordner)
                ziel = basis / "ziel.txt"
                ziel.write_text("alt", encoding="utf-8")
                dateisystem.atomar_ersetzen(str(ziel), "neu\nGröße")
                self.assertEqual(ziel.read_text(encoding="utf-8"), "neu\nGröße")
                self.assertEqual([p.name for p in basis.iterdir()], ["ziel.txt"])
                with mock.patch.object(
                    dateisystem.os, "replace", side_effect=OSError("ersetzen")
                ):
                    with self.assertRaises(OSError):
                        dateisystem.atomar_ersetzen(str(ziel), "kaputt")
                self.assertEqual(ziel.read_text(encoding="utf-8"), "neu\nGröße")
                self.assertEqual([p.name for p in basis.iterdir()], ["ziel.txt"])
                with mock.patch.object(
                    dateisystem.os, "fsync", side_effect=OSError("sichern")
                ):
                    with self.assertRaises(OSError):
                        dateisystem.atomar_ersetzen(str(ziel), "kaputt")
                self.assertEqual(ziel.read_text(encoding="utf-8"), "neu\nGröße")
                self.assertEqual([p.name for p in basis.iterdir()], ["ziel.txt"])

        def test_f001_a04_dateisystem_bestimmt_projektpfade(self):
            projekt = Path(dateisystem.__file__).resolve().parent.parent
            self.assertEqual(dateisystem.projekt_ordner(), projekt)
            self.assertEqual(
                dateisystem.ergebnisdatei_pfad("ergebnisse.json"),
                str(projekt / "ergebnisse.json"),
            )

        def test_f001_a09_mnist_liest_cache_und_liefert_vier_rohdateien(self):
            with tempfile.TemporaryDirectory() as ordner:
                basis = Path(ordner)
                cache = basis / "mnist" / "MNIST" / "raw"
                cache.mkdir(parents=True)
                (cache / "datei").write_bytes(b"Rohbytes")
                cache = cache.resolve()
                with mock.patch.object(
                    mnist.torch.hub, "get_dir", return_value=str(basis / "hub")
                ):
                    self.assertEqual(mnist._rohordner(), cache)
                    self.assertEqual(mnist._lade_rohdatei("datei"), b"Rohbytes")
            roh_mapping = {
                "train-images-idx3-ubyte": b"tb",
                "train-labels-idx1-ubyte": b"tl",
                "t10k-images-idx3-ubyte": b"xb",
                "t10k-labels-idx1-ubyte": b"xl",
            }
            erwartet = {
                "train_bilder": b"tb",
                "train_labels": b"tl",
                "test_bilder": b"xb",
                "test_labels": b"xl",
            }
            with mock.patch.object(
                mnist, "_lade_rohdatei", side_effect=lambda name: roh_mapping[name]
            ) as roh:
                self.assertEqual(mnist.lade_rohbytes(), erwartet)
            self.assertEqual(
                [ruf.args[0] for ruf in roh.call_args_list], list(roh_mapping)
            )

        def test_f001_a09_mnist_laedt_nach_und_meldet_fehler_als_os_fehler(self):
            with tempfile.TemporaryDirectory() as ordner:
                basis = Path(ordner)
                ziel = basis / "fehlt"
                aufrufe = []

                def herunterladen(pfad, name):
                    aufrufe.append((pfad, name))
                    pfad.write_bytes(b"geladen")

                with mock.patch.object(mnist, "_rohordner", return_value=basis), \
                        mock.patch.object(mnist, "_lade_herunter", side_effect=herunterladen):
                    self.assertEqual(mnist._lade_rohdatei("fehlt"), b"geladen")
                self.assertEqual(aufrufe, [(ziel, "fehlt")])
                with mock.patch.object(mnist, "_rohordner", return_value=basis), \
                        mock.patch.object(
                            mnist, "_lade_herunter", side_effect=RuntimeError("kein Netz")
                        ):
                    with self.assertRaises(OSError) as kontext:
                        mnist._lade_rohdatei("andere")
                self.assertEqual(
                    str(kontext.exception),
                    "Die MNIST-Daten konnten nicht geladen werden; die "
                    "Zifferndatenmenge ist nicht abrufbar.",
                )
                self.assertIsInstance(kontext.exception.__cause__, RuntimeError)

        def test_f001_a09_mnist_entpackt_und_schreibt_atomar(self):
            inhalt = b"MNIST-Rohdaten"
            gepackt = gzip.compress(inhalt)
            with tempfile.TemporaryDirectory() as ordner:
                basis = Path(ordner)
                ziel = basis / "unter" / "rohdatei"
                gesehen = []

                def laden(url, ziel_pfad, progress=False):
                    gesehen.append((url, Path(ziel_pfad), progress))
                    Path(ziel_pfad).write_bytes(gepackt)

                with mock.patch.object(
                    mnist.torch.hub, "download_url_to_file", side_effect=laden
                ):
                    mnist._lade_herunter(ziel, "name")
                self.assertEqual(ziel.read_bytes(), inhalt)
                self.assertEqual(
                    ziel.with_name("rohdatei.gz").read_bytes(), gepackt
                )
                self.assertEqual(
                    gesehen,
                    [
                        (
                            "https://ossci-datasets.s3.amazonaws.com/mnist/name.gz",
                            ziel.with_name("rohdatei.gz"),
                            False,
                        )
                    ],
                )
                atomar = basis / "atomar.bin"
                mnist._schreibe_atomar(atomar, b"eins")
                self.assertEqual(atomar.read_bytes(), b"eins")
                with mock.patch.object(
                    mnist.os, "replace", side_effect=OSError("ersetzen")
                ):
                    with self.assertRaises(OSError):
                        mnist._schreibe_atomar(atomar, b"zwei")
                self.assertEqual(atomar.read_bytes(), b"eins")
                self.assertEqual(
                    sorted(p.name for p in basis.iterdir() if p.is_file()),
                    ["atomar.bin"],
                )

        def test_f001_a01_prozess_pakete_normalisiert_und_interpreter_kandidaten(self):
            gesehen = []

            def spec(name):
                gesehen.append(name)
                return object()

            with mock.patch.object(prozess.importlib.util, "find_spec", side_effect=spec):
                self.assertTrue(prozess.pakete_vorhanden())
            self.assertEqual(gesehen, ["torch", "torchvision", "snntorch"])
            with mock.patch.object(prozess.importlib.util, "find_spec", return_value=None):
                self.assertFalse(prozess.pakete_vorhanden())
            self.assertEqual(
                prozess._normalisiert("a/b"),
                os.path.normcase(os.path.abspath("a/b")),
            )
            with mock.patch.dict(
                os.environ, {"SNN_VERSUCHTE_INTERPRETER": f"a{os.pathsep}b"}
            ):
                self.assertEqual(
                    prozess._versuchte_interpreter(),
                    {prozess._normalisiert("a"), prozess._normalisiert("b")},
                )
            with tempfile.TemporaryDirectory() as ordner:
                basis = Path(ordner)
                projekt = basis / "projekt"
                (projekt / "grenze").mkdir(parents=True)
                a = basis / "a"
                b = basis / "b"
                a.mkdir()
                b.mkdir()
                (a / "python.exe").write_bytes(b"")
                (a / "python3.exe").write_bytes(b"")
                (b / "python.exe").write_bytes(b"")
                versucht = {prozess._normalisiert(a / "python3.exe")}
                with mock.patch.object(
                    prozess, "__file__", str(projekt / "grenze" / "prozess.py")
                ), mock.patch.dict(
                    os.environ, {"PATH": f"{a}{os.pathsep}{b}"}
                ):
                    self.assertEqual(
                        prozess._kandidaten(versucht),
                        [str(a / "python.exe"), str(b / "python.exe")],
                    )
                (a / "python311.zip").write_bytes(b"")
                (a / "python312.zip").write_bytes(b"")
                self.assertEqual(
                    prozess._standard_pfade(a),
                    [
                        str(a / "python311.zip"),
                        str(a / "python312.zip"),
                        str(a / "DLLs"),
                        str(a / "Lib"),
                        str(a),
                    ],
                )

        def test_f001_a01_prozess_venv_und_kindpfade(self):
            with tempfile.TemporaryDirectory() as ordner:
                basis = Path(ordner)
                venv = basis / "venv"
                scripte = venv / "Scripts"
                scripte.mkdir(parents=True)
                python_home = basis / "python"
                python_home.mkdir()
                cfg = venv / "pyvenv.cfg"
                cfg.write_text("home = " + str(python_home) + "\n", encoding="utf-8")
                self.assertEqual(prozess._venv_basis(scripte), (venv, python_home))
                self.assertIsNone(prozess._venv_basis(venv))
                cfg.write_text("ohne Trenner\n", encoding="utf-8")
                self.assertIsNone(prozess._venv_basis(scripte))
                cfg.write_text("home =   \n", encoding="utf-8")
                self.assertIsNone(prozess._venv_basis(scripte))
                cfg.write_text("other = x\n", encoding="utf-8")
                self.assertIsNone(prozess._venv_basis(scripte))
                (scripte / "python.exe").write_bytes(b"")
                cfg.write_text("home = " + str(python_home) + "\n", encoding="utf-8")
                projekt = Path(prozess.__file__).resolve().parent.parent
                venv_res = venv.resolve()
                erwartet = [str(projekt)]
                erwartet.extend(prozess._standard_pfade(python_home))
                erwartet.extend(
                    [
                        str(venv_res),
                        str(venv_res / "Lib" / "site-packages"),
                        str(python_home / "Lib" / "site-packages"),
                    ]
                )
                self.assertEqual(
                    prozess._kind_sys_path(str(scripte / "python.exe")), erwartet
                )
                ohne_venv = basis / "normal"
                ohne_venv.mkdir()
                (ohne_venv / "python.exe").write_bytes(b"")
                ohne_venv = ohne_venv.resolve()
                erwartet = [str(projekt)]
                erwartet.extend(prozess._standard_pfade(ohne_venv))
                erwartet.append(str(ohne_venv / "Lib" / "site-packages"))
                self.assertEqual(
                    prozess._kind_sys_path(str(ohne_venv / "python.exe")), erwartet
                )

        def test_f001_a09_prozess_starte_kindprozess_meldet_fehlende_pakete(self):
            fehler = StringIO()
            with mock.patch.object(prozess, "_versuchte_interpreter", return_value=set()), \
                    mock.patch.object(prozess, "_kandidaten", return_value=[]), \
                    mock.patch.dict(os.environ, {}, clear=False), redirect_stderr(fehler):
                code = prozess.starte_kindprozess(lambda anzahl: None, 17)
                self.assertEqual(os.environ.get("SNN_IM_KINDPROZESS"), "1")
                versucht = os.environ.get("SNN_VERSUCHTE_INTERPRETER", "")
                self.assertIn(prozess._normalisiert(prozess.sys.executable), versucht)
            self.assertEqual(code, 1)
            self.assertEqual(
                fehler.getvalue(),
                "Fehler: Die benoetigten Pakete torch, torchvision und snntorch "
                "sind nicht verfuegbar.\n",
            )

        def test_f001_a01_prozess_starte_kindprozess_startet_und_meldet_startfehler(self):
            with tempfile.TemporaryDirectory() as ordner:
                kandidat = str(Path(ordner) / "python.exe")
                gesehen = []

                class ProzessAttrappe:
                    exitcode = 7

                    def start(self):
                        gesehen.append(("start", list(prozess.sys.path)))

                    def join(self):
                        gesehen.append(("join", None))

                kontext = mock.Mock()
                kontext.Process.return_value = ProzessAttrappe()
                vorher = list(prozess.sys.path)
                with mock.patch.object(prozess, "_versuchte_interpreter", return_value=set()), \
                        mock.patch.object(prozess, "_kandidaten", return_value=[kandidat]), \
                        mock.patch.object(prozess, "_kind_sys_path", return_value=["KIND"]), \
                        mock.patch.object(prozess.multiprocessing, "set_executable") as setzen, \
                        mock.patch.object(prozess.multiprocessing, "get_context", return_value=kontext), \
                        mock.patch.dict(os.environ, {}, clear=False):
                    code = prozess.starte_kindprozess(lambda anzahl: None, 17)
                    self.assertEqual(prozess.sys.path, vorher)
                self.assertEqual(code, 7)
                setzen.assert_called_once_with(kandidat)
                kontext.Process.assert_called_once_with(
                    target=kontext.Process.call_args.kwargs["target"], args=(17,)
                )
                self.assertEqual(
                    gesehen, [("start", ["KIND"]), ("join", None)]
                )
                fehler = StringIO()
                kontext2 = mock.Mock()
                kontext2.Process.return_value.start.side_effect = OSError("kein Start")
                with mock.patch.object(prozess, "_versuchte_interpreter", return_value=set()), \
                        mock.patch.object(prozess, "_kandidaten", return_value=[kandidat]), \
                        mock.patch.object(prozess, "_kind_sys_path", return_value=["KIND"]), \
                        mock.patch.object(prozess.multiprocessing, "set_executable"), \
                        mock.patch.object(prozess.multiprocessing, "get_context", return_value=kontext2), \
                        mock.patch.dict(os.environ, {}, clear=False), redirect_stderr(fehler):
                    code = prozess.starte_kindprozess(lambda anzahl: None, 17)
                    self.assertEqual(prozess.sys.path, vorher)
                self.assertEqual(code, 1)
                self.assertEqual(
                    fehler.getvalue(),
                    "Fehler: Der passende Python-Interpreter konnte nicht gestartet "
                    "werden: kein Start\n",
                )

        def test_f001_a09_prozess_elternwache_und_lebenszeichen(self):
            self.assertTrue(prozess._eltern_lebt(os.getpid()))
            with mock.patch.object(prozess, "_eltern_lebt", side_effect=[True, False]), \
                    mock.patch.object(prozess.time, "sleep") as schlafen, \
                    mock.patch.object(prozess.os, "_exit", side_effect=_Stopp) as beenden:
                with self.assertRaises(_Stopp):
                    prozess._wache(123)
            self.assertEqual(schlafen.call_args_list, [mock.call(0.2), mock.call(0.2)])
            beenden.assert_called_once_with(3)
            with mock.patch.dict(os.environ, {"SNN_IM_KINDPROZESS": "0"}), \
                    mock.patch.object(prozess.threading, "Thread") as faden:
                self.assertIsNone(prozess.starte_elternwache())
            faden.assert_not_called()
            with mock.patch.dict(os.environ, {"SNN_IM_KINDPROZESS": "1"}), \
                    mock.patch.object(prozess.os, "getppid", return_value=4242), \
                    mock.patch.object(prozess, "_eltern_lebt", return_value=False), \
                    mock.patch.object(prozess.os, "_exit", side_effect=_Stopp) as beenden, \
                    mock.patch.object(prozess.threading, "Thread") as faden:
                with self.assertRaises(_Stopp):
                    prozess.starte_elternwache()
            beenden.assert_called_once_with(3)
            faden.assert_not_called()
            with mock.patch.dict(os.environ, {"SNN_IM_KINDPROZESS": "1"}), \
                    mock.patch.object(prozess.os, "getppid", return_value=4242), \
                    mock.patch.object(prozess, "_eltern_lebt", return_value=True), \
                    mock.patch.object(prozess.threading, "Thread") as faden:
                self.assertIsNone(prozess.starte_elternwache())
            faden.assert_called_once_with(
                target=prozess._wache, args=(4242,), daemon=True
            )
            faden.return_value.start.assert_called_once_with()
