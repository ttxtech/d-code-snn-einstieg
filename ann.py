"""Klassisches Vergleichsnetz mit ReLU."""

import time

import torch
from torch import nn

from einstellungen import (
    BATCHGROESSE,
    EINGABEGROESSE,
    EPOCHEN_ANN,
    KLASSEN,
    LERNRATE_ANN,
    STARTWERT,
    VERSTECKTE_NEURONEN,
)


class KlassischesNetz:
    """Zwei lineare Schichten mit ReLU dazwischen."""

    def __init__(self):
        self.fc1 = nn.Linear(EINGABEGROESSE, VERSTECKTE_NEURONEN)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(VERSTECKTE_NEURONEN, KLASSEN)

    def parameters(self):
        return list(self.fc1.parameters()) + list(self.fc2.parameters())

    def forward(self, eingang):
        versteckt = self.relu(self.fc1(eingang))
        return self.fc2(versteckt)


def _trainiere(modell, datensatz, generator):
    optimierer = torch.optim.Adam(modell.parameters(), lr=LERNRATE_ANN)
    verlust_fn = nn.CrossEntropyLoss()
    anzahl = datensatz.train_x.shape[0]
    for _epoche in range(EPOCHEN_ANN):
        reihenfolge = torch.randperm(anzahl, generator=generator)
        for start in range(0, anzahl, BATCHGROESSE):
            indizes = reihenfolge[start : start + BATCHGROESSE]
            optimierer.zero_grad()
            ausgabe = modell.forward(datensatz.train_x[indizes])
            verlust = verlust_fn(ausgabe, datensatz.train_y[indizes])
            verlust.backward()
            optimierer.step()


def _werte_aus(modell, datensatz):
    richtig = 0
    with torch.no_grad():
        for start in range(0, datensatz.test_x.shape[0], BATCHGROESSE):
            bilder = datensatz.test_x[start : start + BATCHGROESSE]
            labels = datensatz.test_y[start : start + BATCHGROESSE]
            vorhersage = modell.forward(bilder).argmax(dim=1)
            richtig += int((vorhersage == labels).sum().item())
    return richtig / datensatz.test_x.shape[0]


def _rechenoperationen(testbilder):
    eingabe_zu_versteckt = EINGABEGROESSE * VERSTECKTE_NEURONEN + VERSTECKTE_NEURONEN
    versteckt_zu_ausgabe = VERSTECKTE_NEURONEN * KLASSEN + KLASSEN
    return int(testbilder) * (eingabe_zu_versteckt + versteckt_zu_ausgabe)


def trainiere_und_werte_aus(datensatz):
    torch.manual_seed(STARTWERT)
    torch.set_num_threads(1)
    modell = KlassischesNetz()
    generator = torch.Generator().manual_seed(STARTWERT)
    beginn = time.perf_counter()
    _trainiere(modell, datensatz, generator)
    dauer = time.perf_counter() - beginn
    genauigkeit = _werte_aus(modell, datensatz)
    return {
        "genauigkeit": round(float(genauigkeit), 6),
        "rechenoperationen": _rechenoperationen(datensatz.test_x.shape[0]),
        "trainingszeit_s": round(float(dauer), 3),
        "trainingsbilder": int(datensatz.train_x.shape[0]),
        "testbilder": int(datensatz.test_x.shape[0]),
    }
