"""Gepulstes Netz mit Leaky-Integrate-and-Fire-Neuronen aus snnTorch."""

import time

import snntorch as snn
import torch
from torch import nn

from einstellungen import (
    BATCHGROESSE,
    BETA_SNN,
    EINGABEGROESSE,
    EPOCHEN_SNN,
    KLASSEN,
    LERNRATE_SNN,
    STARTWERT,
    VERSTECKTE_NEURONEN,
    ZEITSCHRITTE_SNN,
)


class GepulstesNetz:
    """Zwei lineare Schichten mit LIF-Neuronen und Rate Coding."""

    def __init__(self, eingabe, versteckt, klassen, beta, zeitschritte):
        self.fc1 = nn.Linear(eingabe, versteckt)
        self.lif1 = snn.Leaky(beta=beta, reset_delay=False)
        self.fc2 = nn.Linear(versteckt, klassen)
        self.lif2 = snn.Leaky(beta=beta, reset_delay=False)
        self.versteckt = versteckt
        self.klassen = klassen
        self.zeitschritte = zeitschritte

    def parameters(self):
        return list(self.fc1.parameters()) + list(self.fc2.parameters())

    def forward(self, spk_eingang):
        batch = spk_eingang.shape[1]
        mem1 = torch.zeros(batch, self.versteckt, dtype=spk_eingang.dtype)
        mem2 = torch.zeros(batch, self.klassen, dtype=spk_eingang.dtype)
        summe = torch.zeros(batch, self.klassen, dtype=spk_eingang.dtype)
        for schritt in range(self.zeitschritte):
            strom1 = self.fc1(spk_eingang[schritt])
            spk1, mem1 = self.lif1(strom1, mem1)
            strom2 = self.fc2(spk1)
            spk2, mem2 = self.lif2(strom2, mem2)
            summe = summe + spk2
        return summe


def _rate_codieren(bilder, generator):
    zufall = torch.rand((ZEITSCHRITTE_SNN, *bilder.shape), generator=generator)
    return (zufall < bilder.unsqueeze(0)).to(torch.float32)


def _trainiere(modell, datensatz, generator):
    optimierer = torch.optim.Adam(modell.parameters(), lr=LERNRATE_SNN)
    verlust_fn = nn.CrossEntropyLoss()
    anzahl = datensatz.train_x.shape[0]
    for _epoche in range(EPOCHEN_SNN):
        reihenfolge = torch.randperm(anzahl, generator=generator)
        for start in range(0, anzahl, BATCHGROESSE):
            indizes = reihenfolge[start : start + BATCHGROESSE]
            bilder = datensatz.train_x[indizes]
            labels = datensatz.train_y[indizes]
            spk = _rate_codieren(bilder, generator)
            optimierer.zero_grad()
            ausgabe = modell.forward(spk)
            verlust = verlust_fn(ausgabe / ZEITSCHRITTE_SNN, labels)
            verlust.backward()
            optimierer.step()


def _werte_aus(modell, datensatz):
    generator = torch.Generator().manual_seed(STARTWERT + 2)
    richtig = 0
    spikes = 0
    gesamt = datensatz.test_x.shape[0]
    with torch.no_grad():
        for start in range(0, gesamt, BATCHGROESSE):
            bilder = datensatz.test_x[start : start + BATCHGROESSE]
            labels = datensatz.test_y[start : start + BATCHGROESSE]
            spk = _rate_codieren(bilder, generator)
            ausgabe = modell.forward(spk)
            vorhersage = ausgabe.argmax(dim=1)
            richtig += int((vorhersage == labels).sum().item())
            spikes += int(ausgabe.sum().item())
    return richtig / gesamt, spikes


def trainiere_und_werte_aus(datensatz):
    torch.manual_seed(STARTWERT)
    torch.set_num_threads(1)
    modell = GepulstesNetz(
        EINGABEGROESSE, VERSTECKTE_NEURONEN, KLASSEN, BETA_SNN, ZEITSCHRITTE_SNN
    )
    generator = torch.Generator().manual_seed(STARTWERT)
    beginn = time.perf_counter()
    _trainiere(modell, datensatz, generator)
    dauer = time.perf_counter() - beginn
    genauigkeit, spikes = _werte_aus(modell, datensatz)
    return {
        "genauigkeit": round(float(genauigkeit), 6),
        "spikes": int(spikes),
        "trainingszeit_s": round(float(dauer), 3),
        "trainingsbilder": int(datensatz.train_x.shape[0]),
        "testbilder": int(datensatz.test_x.shape[0]),
    }
