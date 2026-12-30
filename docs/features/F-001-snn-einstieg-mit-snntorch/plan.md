# F-001 · Plan

### T01 · Daten laden und deterministisch teilen

- Erfüllt: F-001-A03, F-001-A07, F-001-A09
- Wer: agent
- Status: fertig
- Tun: MNIST-Teilmenge mit festem Startwert laden, in feste Trainings- und Testdaten teilen und nicht abrufbare Daten verständlich melden.

### T02 · Gepulstes Netz trainieren und auswerten

- Erfüllt: F-001-A02, F-001-A07
- Wer: agent
- Status: fertig
- Tun: snnTorch-Netz mit Leaky-Integrate-and-Fire-Neuronen auf der CPU bauen, trainieren und Genauigkeit, Spike-Anzahl und Trainingszeit messen.

### T03 · Klassisches Netz trainieren und auswerten

- Erfüllt: F-001-A02, F-001-A07
- Wer: agent
- Status: fertig
- Tun: klassisches ReLU-Netz auf der CPU bauen, trainieren und Genauigkeit, Anzahl Rechenoperationen und Trainingszeit messen.

### T04 · Kennzahlen sammeln und atomar schreiben

- Erfüllt: F-001-A02, F-001-A03, F-001-A04
- Wer: agent
- Status: fertig
- Tun: die Kennzahlen beider Modelle zu einer Ergebnisdatei zusammenführen, atomar schreiben und bei Abbruch keine halbe Datei hinterlassen.

### T05 · Startbefehl verdrahten und Eingabe prüfen

- Erfüllt: F-001-A01, F-001-A09
- Wer: agent
- Status: fertig
- Tun: Startbefehl `python main.py` bereitstellen, die optionale Anzahl Trainingsbilder prüfen, beide Modelle nacheinander ausführen und die Zusammenfassung ausgeben.

### T06 · Tests schreiben

- Erfüllt: F-001-A06
- Wer: agent
- Status: fertig
- Tun: unittest-Tests für die Kernfunktionen schreiben, sodass mindestens ein Test läuft, alle bestehen und keiner fehlschlägt.

### T07 · Dokumentation schreiben

- Erfüllt: F-001-A05
- Wer: agent
- Status: fertig
- Tun: README.md mit der Kennzahlen-Tabelle beider Modelle und der Startanleitung samt Startbefehl schreiben.

### T08 · Veröffentlichungsinhalt sicherstellen

- Erfüllt: F-001-A08
- Wer: agent
- Status: fertig
- Tun: sicherstellen, dass das Repository Quelltext, Tests, README und Ergebnisdatei enthält, damit der Ablauf es veröffentlichen kann.

## Änderungen

- 2026-12-31: T01 bis T05, T07 und T08 nach Befund der Diagnose Runde 1 auf offen gesetzt, weil die Umsetzung wieder auf einen ladbaren Platzhalter zurückgesetzt ist; T06 auf in-arbeit, weil der Test zu F-001-A06 berichtigt wird.
- 2026-12-31: T01 bis T08 nach dem Reparatur-Bau auf fertig gesetzt; die Umsetzung ist vollstaendig vorhanden, alle 19 Tests sind gruen und die Wirknachweise sind auf den aktuellen Testlauf gebracht.
