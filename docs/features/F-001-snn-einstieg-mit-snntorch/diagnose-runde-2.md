# Diagnose Runde 2

## Ursache
Drei unabhängige Befunde: pip-audit meldet Pillow 13.0.0 als verletzlich (CVE-2026-137940, alle Fassungen bis 13.0.0 betroffen, keine Fix-Fassung); Pillow kommt ausschließlich über torchvision herein. main.py Zeile 16 ist eine Vererbungsstelle im Kern: eine eigene Fehlerklasse erbt von einer Basisklasse. mutmut liest die einzeiligen Listen in `setup.cfg` nicht als Liste („0 files mutated") und kopiert `platzhalter.py` sowie `grenze/` nicht, daher bricht die Testsammlung mit dem Importfehler „No module named 'platzhalter'" ab.

## Reparaturschritt
Der Bau behebt in einer Runde: (1) torchvision und Pillow aus `requirements.txt` und dem Code entfernen und MNIST ohne Pillow laden — IDX-Rohdaten im Adapter `grenze/` laden und cachen, in `daten.py` mit torch parsen, Cache-Wurzel wie bisher der Elternordner von `torch.hub.get_dir()`. (2) Die Fehlerklasse aus main.py Zeile 16 in den Adapter `grenze/` verschieben oder ohne eigene Klasse lösen. (3) In `setup.cfg` `source_paths` und `also_copy` mehrzeilig schreiben und `also_copy` um `platzhalter.py` und `grenze/` ergänzen. Nachweis: pip-audit, mutmut und die Typregeln melden jeweils Ende-Code 0.

## Ort
Umsetzung
