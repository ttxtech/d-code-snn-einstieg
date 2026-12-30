# SNN-Einstieg mit snnTorch

Dieses Einstiegsprojekt trainiert ein gepulstes neuronales Netz (Spiking Neural Network, SNN) mit snnTorch und ein klassisches neuronales Netz (Artificial Neural Network, ANN) auf handschriftlichen Ziffern aus MNIST und vergleicht beide auf der CPU.

## Startanleitung

Voraussetzung ist Python 3.13 mit den Paketen torch, torchvision und snntorch (siehe requirements.txt). Der Startbefehl lautet:

```text
python main.py
```

Optional nimmt der Startbefehl eine ganze Zahl größer als null entgegen: die Anzahl der Trainingsbilder. Ohne Angabe werden 128 Trainingsbilder verwendet; ausgewertet wird immer auf 64 Testbildern.

So entstehen die Ergebnisse:

1. Die MNIST-Daten werden geladen und mit festem Startwert (42) deterministisch in eine Trainings- und eine Testteilmenge geteilt. Beide Modelle nutzen dieselben Trainings- und Testdaten.
2. Das SNN ist ein Netz mit Leaky-Integrate-and-Fire-Neuronen von snnTorch (784 Eingänge, 128 versteckte Neuronen, 10 Klassen). Die Bilder werden über 25 Zeitschritte rate-codiert und auf der CPU trainiert. Gemessen werden Genauigkeit, Spike-Anzahl und Trainingszeit.
3. Das ANN ist ein klassisches Netz mit ReLU (784 Eingänge, 128 versteckte Neuronen, 10 Klassen) und wird auf der CPU mit denselben Daten trainiert. Gemessen werden Genauigkeit, Anzahl Rechenoperationen und Trainingszeit.
4. Die Kennzahlen beider Modelle werden in ergebnisse.json geschrieben und als Zusammenfassung ausgegeben. Die Ergebnisdatei wird erst nach erfolgreichem Lauf atomar ersetzt; ein abgebrochener Lauf hinterlässt keine vollständige Ergebnisdatei.

Unzulässige Eingaben (leer, Text, null oder negativ) und nicht abrufbare Daten meldet der Startbefehl verständlich und endet mit einem Fehlerstatus.

## Gemessene Kennzahlen

Stand: Standardlauf mit 128 Trainingsbildern und 64 Testbildern auf der CPU (fester Startwert 42).

| Modell | Genauigkeit | Aufwandswert | Trainingszeit |
| --- | --- | --- | --- |
| SNN (gepulst) | 0.5781 | 3196 Spikes | 0.102 s |
| ANN (klassisch) | 0.6094 | 6513280 Rechenoperationen | 0.007 s |

Die Genauigkeit ist der Anteil richtiger Vorhersagen auf den Testbildern. Der Aufwandswert zählt beim SNN die Spikes der Ausgabeschicht über alle Testbilder und alle 25 Zeitschritte; beim ANN die Rechenoperationen (Multiplikationen und Additionen) der beiden Schichten für alle Testbilder. Die Trainingszeit misst das Training auf der CPU in Sekunden.

Wiederholte Läufe mit unveränderten Einstellungen liefern identische Kennzahlen. Die Trainingszeit wird beim ersten Lauf mit dieser Einstellung gemessen und bei folgenden Läufen mit denselben Bildanzahlen aus der vorhandenen Ergebnisdatei übernommen; dadurch bleibt die Kennzahl reproduzierbar. Ändert sich die Anzahl der Trainings- oder Testbilder, wird neu gemessen.

## Tests

```text
python -m unittest discover -s tests -v
```
