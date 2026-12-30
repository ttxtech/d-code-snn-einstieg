import atexit
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

PROJEKT = Path(__file__).resolve().parents[1]
NICHT_KOPIEREN = {
    ".git",
    ".kit",
    ".claude",
    ".hypothesis",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".venv",
    "venv",
    "__pycache__",
    "tests",
    "docs",
    "data",
    "datasets",
    "dataset",
    "MNIST",
    "mnist",
    "cache",
    ".cache",
    "node_modules",
    "build",
    "dist",
    "target",
}
_TEMPDIRS = []
_STANDARD = {}
_SCHUTZCODE = "\n".join(
    [
        "import socket",
        "def _blockiert(*args, **kwargs):",
        "    raise OSError('Netzwerk im Test nicht verfuegbar')",
        "socket.socket.connect = _blockiert",
        "socket.socket.connect_ex = _blockiert",
        "socket.create_connection = _blockiert",
        "",
    ]
)


@dataclass
class Lauf:
    ordner: Path
    returncode: int
    stdout: str
    stderr: str
    dauer: float

    @property
    def ausgabe(self):
        return (self.stdout or "") + "\n" + (self.stderr or "")


def _raeume_auf():
    while _TEMPDIRS:
        ordner = _TEMPDIRS.pop()
        if ordner.exists():
            shutil.rmtree(ordner)


atexit.register(_raeume_auf)


def erstelle_arbeitsordner():
    ordner = Path(tempfile.mkdtemp(prefix="f001_lauf_"))
    _TEMPDIRS.append(ordner)
    for eintrag in PROJEKT.iterdir():
        if eintrag.name in NICHT_KOPIEREN or eintrag.name.startswith("ergebnisse"):
            continue
        ziel = ordner / eintrag.name
        if eintrag.is_dir():
            shutil.copytree(eintrag, ziel)
        elif eintrag.is_file():
            shutil.copy2(eintrag, ziel)
    return ordner


def starte(ordner, argumente=(), timeout=420, umgebung=None):
    beginn = time.monotonic()
    ergebnis = subprocess.run(
        [sys.executable, "main.py", *argumente],
        cwd=str(ordner),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        env=umgebung,
    )
    dauer = time.monotonic() - beginn
    return Lauf(Path(ordner), ergebnis.returncode, ergebnis.stdout, ergebnis.stderr, dauer)


def lies_json(pfad):
    pfad = Path(pfad)
    if not pfad.is_file():
        raise AssertionError(f"Die Datei {pfad.name} fehlt.")
    try:
        return json.loads(pfad.read_text(encoding="utf-8"))
    except json.JSONDecodeError as fehler:
        raise AssertionError(f"Die Datei {pfad.name} enthaelt kein gueltiges JSON: {fehler}") from fehler


def lies_text(pfad):
    pfad = Path(pfad)
    if not pfad.is_file():
        raise AssertionError(f"Die Datei {pfad.name} fehlt.")
    return pfad.read_text(encoding="utf-8")


def _gueltiger_ordner():
    if "ordner" not in _STANDARD:
        _STANDARD["ordner"] = erstelle_arbeitsordner()
    return _STANDARD["ordner"]


def standard_lauf():
    if "lauf" not in _STANDARD:
        ordner = _gueltiger_ordner()
        lauf = starte(ordner)
        ergebnis = lies_json(ordner / "ergebnisse.json")
        _STANDARD["lauf"] = lauf
        _STANDARD["ergebnis"] = ergebnis
    return _STANDARD["lauf"], _STANDARD["ergebnis"]


def zweiter_standard_lauf():
    if "zweiter" not in _STANDARD:
        _STANDARD["zweiter"] = starte(_gueltiger_ordner())
    return _STANDARD["zweiter"]


def lauf_mit_argument(argument, timeout=420):
    return starte(_gueltiger_ordner(), (argument,), timeout=timeout)


def ungueltiger_lauf(wert):
    ordner = erstelle_arbeitsordner()
    return starte(ordner, (wert,), timeout=90)


def lauf_ohne_daten():
    ordner = erstelle_arbeitsordner()
    schutz = Path(tempfile.mkdtemp(prefix="f001_schutz_"))
    _TEMPDIRS.append(schutz)
    heim = Path(tempfile.mkdtemp(prefix="f001_heim_"))
    _TEMPDIRS.append(heim)
    (schutz / "sitecustomize.py").write_text(_SCHUTZCODE, encoding="utf-8")
    umgebung = dict(os.environ)
    bisher = umgebung.get("PYTHONPATH", "")
    umgebung["PYTHONPATH"] = str(schutz) + (os.pathsep + bisher if bisher else "")
    umgebung["HOME"] = str(heim)
    umgebung["USERPROFILE"] = str(heim)
    umgebung["TORCH_HOME"] = str(heim / "torch")
    umgebung["XDG_CACHE_HOME"] = str(heim / "cache")
    return starte(ordner, timeout=120, umgebung=umgebung)
