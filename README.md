# SNN-Einstieg mit snnTorch

Dieses Projekt trainiert ein gepulstes neuronales Netz (SNN) mit snnTorch auf einer kleinen Teilmenge des MNIST-Datensatzes handschriftlicher Ziffern und vergleicht es mit einem klassischen neuronalen Netz (ANN) mit ReLU.

## Startanleitung

Voraussetzung ist Python 3.13 mit den Paketen aus `requirements.txt` (torch, snntorch, hypothesis). Optional laesst sich eine virtuelle Umgebung anlegen (`python -m venv .venv`, danach `.venv\Scripts\python -m pip install -r requirements.txt`); die Befehle in dieser Anleitung laufen auch ohne virtuelle Umgebung, wenn die Pakete im verwendeten Python installiert sind.

Der Startbefehl lautet:

```
python main.py
```

Optional nimmt der Befehl eine ganze Zahl groesser als null entgegen: die Anzahl der Trainingsbilder.

```
python main.py 256
```

Ohne Angabe werden 128 Trainingsbilder verwendet. Beide Modelle nutzen dieselben Trainings- und Testdaten (64 Testbilder), denselben festen Startwert und laufen auf der CPU. Die MNIST-IDX-Rohdaten werden ueber den Adapter aus dem lokalen Cache gelesen (Elternordner des torch.hub-Verzeichnisses, Unterordner mnist/MNIST/raw) und bei Bedarf aus dem Netz nachgeladen; ohne Netz und ohne Cache erscheint eine verstaendliche Fehlermeldung. Zuerst wird das SNN trainiert (Rate Coding, 25 Zeitschritte, Leaky Integrate-and-Fire-Neuronen), danach das klassische ANN. Anschliessend werden die Kennzahlen beider Modelle in `ergebnisse.json` atomar geschrieben und als Tabelle ausgegeben. Ein erneuter Lauf mit unveraenderten Einstellungen liefert identische Kennzahlen; eine vorhandene Ergebnisdatei wird vollstaendig ersetzt. Unzulaessige Eingaben und fehlende Daten werden mit einer verstaendlichen Meldung und einem Fehler-Ende-Code beantwortet, ohne eine Ergebnisdatei zu erzeugen.

## Gemessene Kennzahlen

| Modell | Genauigkeit | Aufwandswert | Trainingszeit |
| --- | --- | --- | --- |
| SNN (gepulst) | 0.578125 | 3196 Spikes | 0.106 s |
| ANN (klassisch) | 0.609375 | 6513280 Rechenoperationen | 0.007 s |

Die Genauigkeit ist der Anteil richtig erkannter Testbilder, der Aufwandswert ist die Anzahl der Spikes des SNN beziehungsweise die Anzahl der Rechenoperationen des ANN auf den Testdaten, die Trainingszeit ist die gemessene Trainingsdauer in Sekunden auf der CPU. Die vollstaendigen Werte stehen in `ergebnisse.json`.

## Tests

```
python -m unittest discover -s tests -v
```

Die Suite umfasst 75 Tests: Ende-zu-Ende-Tests des Startbefehls sowie In-Prozess-Tests der Kernfunktionen (Datenaufbereitung, Netze, Auswertung, Eingabepruefung und Adapter). Sie laeuft in etwa 15 Sekunden.

Zur Qualitaetsmessung ist in `setup.cfg` die Mutationspruefung mit `mutmut` eingerichtet (Quelle: die Module `main.py`, `snn.py`, `ann.py`, `daten.py`, `auswertung.py`, `einstellungen.py`, `platzhalter.py`; Testauswahl ueber die In-Prozess-Tests). Mit `mutmut run` werden 674 von 685 Mutanten gefangen (Quote 98,4 %).
