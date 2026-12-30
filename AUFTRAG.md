# Auftrag: Spiking Neural Network (SNN) – Einstieg mit snnTorch

**Ziel:** Ein kleines, lauffähiges Python-Projekt, das ein gepulstes neuronales Netz (Spiking Neural Network, SNN) auf handschriftliche Ziffern (MNIST) trainiert und mit einem klassischen neuronalen Netz (ANN) vergleicht.

## Anforderungen

1. **Umgebung:** Python 3.13 mit virtueller Umgebung; Pakete `torch`, `torchvision`, `snntorch`, `matplotlib`, `pytest`.
2. **SNN (snnTorch):** Leaky Integrate-and-Fire (LIF)-Netz, 28×28 → 128 → 10, 25 Zeitschritte, Rate Coding, feste Zufallsseeds.
3. **Vergleich ANN vs. SNN:** gleiche Architektur und gleiche Daten; verglichen werden Genauigkeit (Test), Anzahl Spikes (SNN) bzw. Rechenoperationen (ANN) und Trainingszeit.
4. **Klein halten:** kleine MNIST-Teilmenge (z. B. 2.000 Training / 500 Test) oder wenige Epochen; Laufzeit auf CPU wenige Minuten.
5. **Ergebnisse:** `ergebnisse.json` und `README.md` mit Ergebnistabelle und Startanleitung.
6. **Tests:** `pytest` für Kernfunktionen (z. B. Spike-Zählung, Datenaufbereitung).
7. **Git/GitHub:** Am Ende Git-Repository anlegen und auf GitHub veröffentlichen (Konto `ttxtech`, vorgeschlagener Repo-Name `d-code-snn-einstieg`).

## Abnahme

- Ein Befehl (in der README dokumentiert) startet Training und Vergleich und erzeugt die Ergebnisse.
- Tests grün, README mit Zahlen, `ergebnisse.json` vorhanden.
