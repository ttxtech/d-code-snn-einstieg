# Ist-Zustand

Was es heute gibt. Wird am Ende jedes Builds nachgeführt. Die Architektur eines neuen Features baut darauf auf und erfindet nichts doppelt.

## Teile

| Teil | Ort | Aufgabe |
| --- | --- | --- |
| Startbefehl | main.py | optionale Anzahl Trainingsbilder prüfen, beide Netze nacheinander trainieren, Zusammenfassung ausgeben |
| Daten | daten.py | MNIST-IDX-Rohdaten mit torch parsen, mit festem Startwert laden und deterministisch in Trainings- und Testmenge teilen |
| Gepulstes Netz | snn.py | snnTorch-LIF-Netz (784 → 128 → 10, 25 Zeitschritte, Rate Coding) auf der CPU trainieren und auswerten |
| Klassisches Netz | ann.py | ReLU-Netz (784 → 128 → 10) auf der CPU trainieren und auswerten |
| Auswertung | auswertung.py | Kennzahlen sammeln und ergebnisse.json atomar schreiben |
| Einstellungen | einstellungen.py | fester Startwert, Bildanzahlen, Epochen und Lernraten |
| Adapter-Zelle | grenze/ | Interpreterwechsel mit Elternwache (prozess.py), atomarer Dateizugriff (dateisystem.py) und MNIST-Rohdaten aus dem Cache laden und nachladen (mnist.py); in docs/stack.md als Adapter-Zelle genannt |

## Datenmodell

| Tabelle / Sammlung | Felder (Kurzform) | Wer darf lesen | Wer darf ändern | Seit Feature |
| --- | --- | --- | --- | --- |
| ergebnisse.json | snn: genauigkeit, spikes, trainingszeit_s, trainingsbilder, testbilder; ann: genauigkeit, rechenoperationen, trainingszeit_s, trainingsbilder, testbilder | lokaler Benutzer | lokaler Benutzer | F-001 |

## Wiederverwendbare Bausteine

| Baustein | Ort | Wofür | Seit Feature |
| --- | --- | --- | --- |
| Atomarer Ergebnis-Schreibweg | auswertung.py | zuerst Zwischendatei mit fsync, dann os.replace | F-001 |
| Deterministische Datenaufbereitung | daten.py | feste MNIST-Teilmenge für Training und Test | F-001 |
| Gepulstes LIF-Netz | snn.py | Rate Coding und Spike-Zählung | F-001 |
| Klassisches ReLU-Netz | ann.py | Vergleichsnetz und Zählung der Rechenoperationen | F-001 |

## Externe Einstellungen (nur der Mensch)

| Was | Wo | Erledigt |
| --- | --- | --- |
