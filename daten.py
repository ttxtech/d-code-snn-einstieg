"""MNIST-Teilmenge laden und deterministisch in Training und Test teilen."""

from dataclasses import dataclass

import torch

from grenze.mnist import lade_rohbytes

_BILDER_MAGIC = 2051
_LABELS_MAGIC = 2049
_FEHLER = "Die MNIST-Daten sind ungueltig oder unvollstaendig."


@dataclass
class Datensatz:
    train_x: torch.Tensor
    train_y: torch.Tensor
    test_x: torch.Tensor
    test_y: torch.Tensor


def _entpacke_bilder(roh):
    if len(roh) < 16 or int.from_bytes(roh[0:4], "big") != _BILDER_MAGIC:
        raise OSError(_FEHLER)
    anzahl = int.from_bytes(roh[4:8], "big")
    zeilen = int.from_bytes(roh[8:12], "big")
    spalten = int.from_bytes(roh[12:16], "big")
    if len(roh) != 16 + anzahl * zeilen * spalten:
        raise OSError(_FEHLER)
    daten = torch.frombuffer(bytearray(roh[16:]), dtype=torch.uint8)
    return daten.reshape(anzahl, zeilen, spalten)


def _entpacke_labels(roh):
    if len(roh) < 8 or int.from_bytes(roh[0:4], "big") != _LABELS_MAGIC:
        raise OSError(_FEHLER)
    anzahl = int.from_bytes(roh[4:8], "big")
    if len(roh) != 8 + anzahl:
        raise OSError(_FEHLER)
    daten = torch.frombuffer(bytearray(roh[8:]), dtype=torch.uint8)
    return daten.to(torch.int64)


def _waehle_teilmenge(bilder, labels, anzahl, startwert):
    if anzahl > bilder.shape[0] or labels.shape[0] != bilder.shape[0]:
        raise OSError(_FEHLER)
    generator = torch.Generator().manual_seed(startwert)
    reihenfolge = torch.randperm(bilder.shape[0], generator=generator)
    indizes = reihenfolge[:anzahl]
    auswahl = bilder[indizes].to(torch.float32).reshape(anzahl, -1) / 255.0
    return auswahl, labels[indizes].to(torch.int64)


def lade_datensatz(anzahl_training, testbilder, startwert):
    roh = lade_rohbytes()
    train_bilder = _entpacke_bilder(roh["train_bilder"])
    train_labels = _entpacke_labels(roh["train_labels"])
    test_bilder = _entpacke_bilder(roh["test_bilder"])
    test_labels = _entpacke_labels(roh["test_labels"])
    train_x, train_y = _waehle_teilmenge(train_bilder, train_labels, anzahl_training, startwert)
    test_x, test_y = _waehle_teilmenge(test_bilder, test_labels, testbilder, startwert + 1)
    return Datensatz(train_x, train_y, test_x, test_y)
