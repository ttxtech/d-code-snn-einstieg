"""MNIST-Teilmenge laden und deterministisch in Training und Test teilen."""

from dataclasses import dataclass

import torch
from torchvision import datasets


@dataclass
class Datensatz:
    train_x: torch.Tensor
    train_y: torch.Tensor
    test_x: torch.Tensor
    test_y: torch.Tensor


def _mnist_wurzel():
    import torch.hub

    return torch.hub.get_dir() + "/../mnist"


def _lade_rohdaten(wurzel):
    try:
        training = datasets.MNIST(root=wurzel, train=True, download=True)
        test = datasets.MNIST(root=wurzel, train=False, download=True)
    except Exception as fehler:
        raise OSError(
            "Die MNIST-Daten konnten nicht geladen werden; die Zifferndatenmenge ist nicht abrufbar."
        ) from fehler
    return training, test


def _waehle_teilmenge(rohdaten, anzahl, startwert):
    generator = torch.Generator().manual_seed(startwert)
    reihenfolge = torch.randperm(len(rohdaten), generator=generator)
    indizes = reihenfolge[:anzahl]
    bilder = rohdaten.data[indizes].to(torch.float32).reshape(anzahl, -1) / 255.0
    labels = rohdaten.targets[indizes].to(torch.int64)
    return bilder, labels


def lade_datensatz(anzahl_training, testbilder, startwert):
    wurzel = _mnist_wurzel()
    training, test = _lade_rohdaten(wurzel)
    train_x, train_y = _waehle_teilmenge(training, anzahl_training, startwert)
    test_x, test_y = _waehle_teilmenge(test, testbilder, startwert + 1)
    return Datensatz(train_x, train_y, test_x, test_y)
