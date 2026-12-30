"""Adapter: MNIST-IDX-Rohdaten aus dem lokalen Cache laden und bei Bedarf nachladen."""

import gzip
import os
import tempfile
from pathlib import Path

import torch.hub

_QUELLE = "https://ossci-datasets.s3.amazonaws.com/mnist/"
_FEHLER = "Die MNIST-Daten konnten nicht geladen werden; die Zifferndatenmenge ist nicht abrufbar."


def _rohordner():
    wurzel = Path(torch.hub.get_dir()).resolve().parent
    return wurzel / "mnist" / "MNIST" / "raw"


def _schreibe_atomar(ziel, inhalt):
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=str(ziel.parent),
            prefix=".mnist-",
            suffix=".tmp",
            delete=False,
        ) as datei:
            temp_name = datei.name
            datei.write(inhalt)
            datei.flush()
            os.fsync(datei.fileno())
        os.replace(temp_name, ziel)
    except BaseException:
        if temp_name is not None:
            rest = Path(temp_name)
            if rest.exists():
                rest.unlink()
        raise


def _lade_herunter(ziel, name):
    ziel.parent.mkdir(parents=True, exist_ok=True)
    gepackt_pfad = ziel.with_name(ziel.name + ".gz")
    torch.hub.download_url_to_file(_QUELLE + name + ".gz", str(gepackt_pfad), progress=False)
    _schreibe_atomar(ziel, gzip.decompress(gepackt_pfad.read_bytes()))


def _lade_rohdatei(name):
    ziel = _rohordner() / name
    try:
        if not ziel.is_file():
            _lade_herunter(ziel, name)
        return ziel.read_bytes()
    except Exception as fehler:
        raise OSError(_FEHLER) from fehler


def lade_rohbytes():
    return {
        "train_bilder": _lade_rohdatei("train-images-idx3-ubyte"),
        "train_labels": _lade_rohdatei("train-labels-idx1-ubyte"),
        "test_bilder": _lade_rohdatei("t10k-images-idx3-ubyte"),
        "test_labels": _lade_rohdatei("t10k-labels-idx1-ubyte"),
    }
