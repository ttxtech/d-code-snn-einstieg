"""Adapter: Projektpfad und atomares Schreiben der Ergebnisdatei."""

import os
import tempfile
from pathlib import Path


def projekt_ordner():
    return Path(__file__).resolve().parent.parent


def ergebnisdatei_pfad(name):
    return str(projekt_ordner() / name)


def atomar_ersetzen(ziel, inhalt):
    ziel_pfad = Path(ziel)
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=str(ziel_pfad.parent),
            prefix=".schreiben-",
            suffix=".tmp",
            delete=False,
        ) as datei:
            temp_name = datei.name
            datei.write(inhalt)
            datei.flush()
            os.fsync(datei.fileno())
        os.replace(temp_name, ziel_pfad)
    except BaseException:
        if temp_name is not None:
            rest = Path(temp_name)
            if rest.exists():
                rest.unlink()
        raise
