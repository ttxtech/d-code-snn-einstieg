# F-001 · SNN-Einstieg mit snnTorch

## Frage

Wie wird das Feature so gebaut, dass jede Anforderung der Spezifikation von genau einem Teil getragen wird, der vorhandene Python-Stack respektiert bleibt und der TTX Codex eingehalten ist?

## Befund (nur Gelesenes, mit Beleg)

- Gelesen: `docs/features/F-001-snn-einstieg-mit-snntorch/spec.md`, `docs/stack.md`, `docs/entscheide.md`, `docs/produkt.md`, `docs/ist-zustand.md`, `docs/features.md` und `TTX-CODEX.md`.
- spec.md legt neun Anforderungen F-001-A01 bis A09 fest; Startbefehl `python main.py` (spec.md Z.71), Ergebnisdatei `ergebnisse.json` (Z.74), Dokumentation `README.md` (Z.75), Testbefehl `python -m unittest discover -s tests -v` (Z.76), veröffentlichtes Repository d-code-snn-einstieg bei ttxtech (Z.78), Lauf auf der CPU in wenigen Minuten (Z.77).
- spec.md Z.95–99: nur eine kleine Teilmenge, keine GPU, keine GUI, „Kein installierbares Produkt und kein dauerhafter Betrieb; es ist ein Einstiegs- und Lernprojekt."
- stack.md Z.7–9: Python 3.13, snnTorch (Leaky Integrate-and-Fire) auf PyTorch, torchvision lädt MNIST, klassisches Netz mit ReLU als Vergleich, venv.
- stack.md Z.13–18 („Prüfungen (Gates)"): Tests `python -m unittest discover -s tests -v`; Linter, Format und Build „gibt es nicht".
- entscheide.md Z.3: „Noch keine Entscheide." — keine Entscheide der Geschäftsleitung anzuwenden.
- TTX-CODEX.md: Das Kit (Teil 1) gilt für jedes Projekt; Rust + P-HEX + Single Binary sind Pflicht für TTXTech-Produkte; Python ist nach Teil 2.2 in Pilot-, Prototyp- und Lernbauten erlaubt, nie im Produkt.

## Teile

| Teil | Aufgabe |
| --- | --- |
| main | Startbefehl `python main.py`, Eingabe prüfen, Ablauf steuern, Zusammenfassung ausgeben |
| daten | MNIST-Teilmenge laden, fest in Trainings- und Testdaten teilen, fehlende Daten melden |
| snn | Gepulstes Netz (snnTorch, Leaky Integrate-and-Fire) trainieren und auswerten, Spikes zählen |
| ann | Klassisches Netz (ReLU) trainieren und auswerten, Rechenoperationen zählen |
| auswertung | Kennzahlen sammeln, `ergebnisse.json` atomar schreiben |
| tests | unittest-Tests für die Kernfunktionen |
| dokumentation | `README.md` mit Kennzahlen-Tabelle und Startanleitung |

## TTX Codex: je Teil, wie er erfüllt ist

| Codex-Teil | Erfüllung |
| --- | --- |
| 0 Rollen | D-Code baut; Prüftor (Schicht 1) und unabhängiger Prüfer (Schicht 2, anderes Modell) prüfen; in D-Code bestätigt das Prüftor an der Stelle des Menschen. |
| 1 Kit | Voller Ablauf Spezifikation → Architektur → Plan → Build (Test erst rot, dann grün) → Prüfung → Freigabe → Push; keine Abkürzung, jeder Schritt mit Beleg. |
| 2 Sprache und Werkzeuge | Python 3.13 nach Codex 2.2 (Lern-/Pilotbau, kein Produkt); snnTorch, PyTorch, torchvision; Abweichung von Rust ist begründet (siehe Entscheidungen). |
| 3 P-HEX-Zelle | Nicht genutzt: kein Produkt, keine ersetzbaren Zellen (siehe Baustein-Tabelle). |
| 4 radix-101 | Nicht genutzt: keine Signale, keine Träger mit Richtung (siehe Baustein-Tabelle). |
| 5 Geometrie, Algebra, Frequenz, Modelle | Nicht genutzt: harte deterministische Klassen, kein Phasen- oder Wahrscheinlichkeitsbau (siehe Baustein-Tabelle). |
| 6 Bausteine | siehe Baustein-Tabelle |
| 7 Code-Karte | siehe unten |

## Baustein-Tabelle (Codex Teil 6/7)

Berührte Code-Karte-Gebiete (Teil 7): „AI-Entscheidungen mit Unsicherheit" (harte Klassen) und „große Zahlenarbeit" (Bild-Mathematik); beide ohne die dort genannten Blöcke, weil Lernprojekt auf kleiner Teilmenge ohne Produktlauf.

| Baustein | Entscheidung (genutzt / nicht genutzt / später prüfen) | Begründung und Messung |
| --- | --- | --- |
| Rust, Standardbibliothek, Verbot unsicheren Codes | nicht genutzt | spec.md nennt das Projekt „Einstiegs- und Lernprojekt", stack.md legt Python 3.13 fest; Codex 2.2 erlaubt Python im Lern-/Pilotbau. Abweichung begründet. |
| P-HEX-Zelle | nicht genutzt | Kein Produkt, kein Austausch einzelner Zellen; die Module sind einfache Skriptteile. |
| Single Binary | nicht genutzt | Python wird direkt ausgeführt, es wird kein einziges Programm ausgeliefert; kein Produkt. |
| radix-101 / Millirail | nicht genutzt | Keine gerichteten Signale, kein Transport mit Trägerausfall-Erkennung; Kennzahlen sind Zahlen, keine Signale. |
| Frequenz und Phase | nicht genutzt | Keine Zeitreihen, Rhythmen oder Sensoren; Spikes modelliert snnTorch zeitlich, nicht als radix-101-Wellen. |
| Latenz | nicht genutzt | Keine Vorhersage oder Ereigniskette mit bedeutungstragender Verzögerung; eine Entscheidung je Bild. |
| Born-Kopf | nicht genutzt | Harte deterministische Klassen (Ziffern); Codex 5.8 misst, dass hier die übliche Ausgabe gewinnt. |
| Clifford-Rotor | nicht genutzt | Keine strukturierten Rotationen oder Phasen; dichte Abbildungen über Standardschichten. |
| Fibonacci-Gitter | nicht genutzt | Wenige Klassen (zehn Ziffern), kein Trennen vieler Prototypen nötig. |
| p-adische Zahlen | nicht genutzt | Keine exakte Hierarchie oder Versionierung; Mengen ohne Hierarchie. |
| Topologische Datenanalyse | nicht genutzt | Kleine, saubere Daten; keine Überwachung gegen Angriffe gefordert. |
| Mamba-3 | nicht genutzt | Kurze Eingaben (einzelne Bilder), keine langen Kontexte oder Ströme. |
| BitLinear / Quantisierung | nicht genutzt | Kein Modelllauf beim Kunden, kein Speicherzwang; Referenztraining. |
| Pfad-Lernen | nicht genutzt | Feste regelbasierte Abläufe, kein Routing, das sich durch Nutzung verstärkt. |
| Gedächtnis | nicht genutzt | Zustandsloses Werkzeug, kein Assistent mit Langzeitkontext. |

## Abdeckung der Anforderungen

| Anforderung | Teil der Architektur |
| --- | --- |
| F-001-A01 | main |
| F-001-A02 | snn, ann, auswertung |
| F-001-A03 | daten, auswertung |
| F-001-A04 | auswertung |
| F-001-A05 | dokumentation |
| F-001-A06 | tests |
| F-001-A07 | daten, snn, ann |
| F-001-A08 | Ablauf (Push), kein Codeteil |
| F-001-A09 | main, daten |

## Daten und Rechte

- `ergebnisse.json`: genau eine Ergebnisdatei, vom Lauf erzeugt, atomar geschrieben und bei Wiederholung ersetzt; gehört dem ausführenden lokalen Benutzer.
- MNIST-Teilmenge: nur lesend genutzt; nicht abrufbar → verständliche Meldung (F-001-A09).
- `README.md`: Dokumentation im Repository, von D-Code geschrieben.
- Kein Mehrbenutzer-System, keine Anmeldung, keine Rollen; alles läuft als der aufrufende Benutzer. Keine Zugangsdaten, keine Schlüssel.

## Grenzen

- Eingabe leer, Text, null oder negativ → verständliche Meldung, kein Start, keine Ergebnisdatei (F-001-A09).
- MNIST-Teilmenge nicht abrufbar → verständliche Meldung, kein Absturz, keine als vollständig geltende Ergebnisdatei (F-001-A09).
- Wiederholter Lauf → identische Kennzahlen, vorhandene Ergebnisdatei wird vollständig ersetzt (F-001-A03, A04).
- Abbruch während des Laufs → keine halbe Ergebnisdatei; atomarer Schreibweg (F-001-A04).
- Nur kleine Teilmenge, CPU, wenige Minuten; keine GPU, keine GUI, kein Produkt, keine trainierten Gewichte als eigenes Artefakt (spec.md Z.95–101).

## Entscheidungen

| Entscheidung | Begründung |
| --- | --- |
| Python 3.13 statt Rust | spec.md: Lernprojekt, kein Produkt; stack.md legt Python fest; Codex 2.2 erlaubt Python im Lern-/Pilotbau. |
| snnTorch (Leaky Integrate-and-Fire) statt eigenem Spiking-Kern | stack.md legt snnTorch fest; vorhandenes nutzen statt neu bauen (Codex Regel 1). |
| Deterministischer Lauf | Fester Startwert und feste Teilmenge erfüllen F-001-A03 (identische Kennzahlen). |
| Atomares Schreiben der Ergebnisdatei | Erst Zwischendatei, dann Umbenennen; erfüllt F-001-A04 (kein halber Zustand). |
| unittest als Testrahmen | Gate-Befehl aus stack.md lautet `python -m unittest discover -s tests -v`. |
| Feste Standard-Anzahl Trainingsbilder | Ohne Eingabe gilt ein fester, CPU-tauglicher Wert; genauer Wert im Plan/Build. |
| Prüfbefehle | Die vier aus docs/stack.md (Abschnitt „Prüfungen (Gates)") gelten unverändert und stehen dort: Tests `python -m unittest discover -s tests -v`; Linter: gibt es nicht (kein Linter im Projekt eingerichtet); Format: gibt es nicht (kein Formatierer im Projekt eingerichtet); Build: gibt es nicht (Python wird direkt ausgeführt, kein Übersetzungsbefehl). |

## Offene Fragen

Keine.

Wunsch (weiterer Prüfbefehl): Ein Formatierer und Linter für Python (zum Beispiel ruff) würde die Gates vervollständigen; die Gates von docs/stack.md sind gesperrt, daher hier als Wunsch geführt und im Bericht gezeigt.
