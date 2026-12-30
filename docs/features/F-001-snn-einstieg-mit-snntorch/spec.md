# F-001 · SNN-Einstieg mit snnTorch

Die Spezifikation ist der Vertrag. Sie beschreibt das WAS. Nicht hinein gehören: Technik, Code, Status, Datum.

## Wer nutzt es und warum

Ein Mensch, der in Spiking Neural Networks einsteigen möchte, nutzt das Projekt, um ein gepulstes neuronales Netz an einem vertrauten Beispiel (handschriftliche Ziffern) zu trainieren und es anhand fester Kennzahlen mit einem klassischen neuronalen Netz zu vergleichen. Der Nutzen ist ein nachvollziehbarer und wiederholbarer Vergleich beider Ansätze auf einem handelsüblichen Rechner.

## Akzeptanzkriterien

Jedes Kriterium ist einzeln mit Ja oder Nein prüfbar.

### F-001-A01 · Ein Startbefehl führt Training und Vergleich aus

- Ausgangslage: Das Projekt ist eingerichtet, die Zifferndatenmenge steht bereit.
- Handlung: Der Benutzer führt den einen festgelegten Startbefehl aus.
- Erwartetes Ergebnis: Ein gepulstes neuronales Netz und ein klassisches neuronales Netz werden nacheinander trainiert und ausgewertet; der Lauf endet erfolgreich.

### F-001-A02 · Vergleichbare Kennzahlen je Modell

- Ausgangslage: Beide Modelle wurden trainiert und ausgewertet.
- Handlung: Der Benutzer betrachtet die Zusammenfassung des Laufs.
- Erwartetes Ergebnis: Für jedes Modell liegen drei Kennzahlen vor: Genauigkeit auf den Testdaten, ein Aufwandswert (Anzahl Spikes beim gepulsten Netz, Anzahl Rechenoperationen beim klassischen Netz) und die Trainingszeit. Beide Modelle wurden mit denselben Trainings- und Testdaten ausgewertet.

### F-001-A03 · Wiederholbarer Lauf

- Ausgangslage: Der Startbefehl wurde einmal erfolgreich ausgeführt.
- Handlung: Der Benutzer führt ihn mit unveränderten Einstellungen erneut aus.
- Erwartetes Ergebnis: Alle erzeugten Kennzahlen sind identisch mit denen des ersten Laufs.

### F-001-A04 · Ergebnisdatei

- Ausgangslage: Der Startbefehl wurde ausgeführt.
- Handlung: Der Benutzer prüft den Projektordner.
- Erwartetes Ergebnis: Nach erfolgreichem Abschluss liegt genau eine Ergebnisdatei vor und enthält die Kennzahlen beider Modelle; ein abgebrochener oder fehlgeschlagener Lauf hinterlässt keine Datei, die als vollständiges Ergebnis gilt.

### F-001-A05 · Dokumentation mit Zahlen und Startanleitung

- Ausgangslage: Der Startbefehl ist erfolgreich abgeschlossen.
- Handlung: Der Benutzer öffnet die Dokumentation.
- Erwartetes Ergebnis: Die Datei enthält eine Tabelle mit den gemessenen Kennzahlen beider Modelle und eine Startanleitung, die den Startbefehl nennt und beschreibt, wie die Ergebnisse entstehen.

### F-001-A06 · Tests sind grün

- Ausgangslage: Das Projekt enthält Tests für die Kernfunktionen.
- Handlung: Der Benutzer führt den festgelegten Testbefehl aus.
- Erwartetes Ergebnis: Mindestens ein Test läuft, alle Tests bestehen und kein Test schlägt fehl.

### F-001-A07 · Laufzeit auf der CPU

- Ausgangslage: Ein handelsüblicher Rechner ohne besondere Grafikbeschleunigung.
- Handlung: Der Benutzer führt den Startbefehl aus.
- Erwartetes Ergebnis: Training und Vergleich beider Modelle sind in wenigen Minuten abgeschlossen.

### F-001-A08 · Veröffentlichtes Repository

- Ausgangslage: Das Projekt ist als Repository angelegt, Training und Vergleich sind abgeschlossen.
- Handlung: Der Ablauf veröffentlicht das Repository.
- Erwartetes Ergebnis: Das Repository ist unter dem Namen d-code-snn-einstieg im Konto ttxtech öffentlich abrufbar und enthält Quelltext, Tests, die Dokumentation und die Ergebnisdatei.

### F-001-A09 · Verständliche Reaktion bei unzulässiger Eingabe oder fehlenden Daten

- Ausgangslage: Das Projekt ist eingerichtet.
- Handlung: Der Benutzer übergibt dem Startbefehl eine leere, eine nicht-numerische oder eine nicht-positive Eingabe, oder die Zifferndatenmenge ist nicht abrufbar.
- Erwartetes Ergebnis: Der Befehl meldet in verständlichen Worten, was falsch ist oder fehlt, und beendet sich ohne Absturz, ohne eine Ergebnisdatei als vollständig auszuweisen.

## Benutzerweg

Der Startbefehl nimmt eine optionale ganze Zahl entgegen: die Anzahl der Trainingsbilder. Ohne Angabe gilt ein fester Standardwert.

1. **F-001-A01 · Ein Startbefehl:** Befehl/Aufruf: `python main.py` · Eingabe: keine (Standardwert) · Erwartete Ausgabe: Der Lauf trainiert das gepulste und das klassische Netz und endet erfolgreich mit einer Zusammenfassung der Kennzahlen.
2. **F-001-A02 · Kennzahlen:** Befehl/Aufruf: `python main.py` · Eingabe: keine · Erwartete Ausgabe: In der Zusammenfassung stehen je Modell Genauigkeit, Aufwandswert und Trainingszeit; beide Modelle nutzten dieselben Trainings- und Testdaten.
3. **F-001-A03 · Wiederholung:** Befehl/Aufruf: `python main.py` (zweiter Lauf, unverändert) · Eingabe: keine · Erwartete Ausgabe: Alle Kennzahlen sind identisch mit dem ersten Lauf.
4. **F-001-A04 · Ergebnisdatei:** Befehl/Aufruf: `ergebnisse.json` im Projektordner öffnen · Eingabe: keine · Erwartete Ausgabe: Die Datei ist vorhanden und enthält die Kennzahlen beider Modelle.
5. **F-001-A05 · Dokumentation:** Befehl/Aufruf: `README.md` öffnen · Eingabe: keine · Erwartete Ausgabe: Tabelle mit den Kennzahlen beider Modelle und Startanleitung mit dem Startbefehl.
6. **F-001-A06 · Tests:** Befehl/Aufruf: `python -m unittest discover -s tests -v` · Eingabe: keine · Erwartete Ausgabe: Alle Tests grün, mindestens ein bestandener Test, kein Fehlschlag.
7. **F-001-A07 · Laufzeit:** Befehl/Aufruf: `python main.py` · Eingabe: keine · Erwartete Ausgabe: Der Lauf ist auf der CPU in wenigen Minuten abgeschlossen.
8. **F-001-A08 · Veröffentlichung:** Befehl/Aufruf: das Repository d-code-snn-einstieg im Konto ttxtech auf GitHub öffnen · Eingabe: keine · Erwartete Ausgabe: Das Repository ist abrufbar und enthält Quelltext, Tests, README und Ergebnisdatei.
9. **F-001-A09 · Unzulässige Eingabe:** Befehl/Aufruf: `python main.py` mit einem unzulässigen Wert · Eingabe: siehe „Unsinnige Eingaben“ · Erwartete Ausgabe: verständliche Meldung, kein Absturz, keine Ergebnisdatei.

### Unsinnige Eingaben

1. Leer: `python main.py ""` (leere Zeichenkette statt Zahl) → erwartete Reaktion: verständliche Meldung, dass eine ganze Zahl größer als null erwartet wird; der Lauf startet nicht und erzeugt keine Ergebnisdatei.
2. Falscher Typ: `python main.py zwanzig` (Text statt Zahl) → erwartete Reaktion: verständliche Meldung, dass „zwanzig“ keine ganze Zahl ist; der Lauf startet nicht.
3. Grenzwert: `python main.py 0` (null) → erwartete Reaktion: verständliche Meldung, dass die Anzahl mindestens 1 betragen muss; der Lauf startet nicht.

## Randfälle

- Fehlende Daten (Zifferndatenmenge nicht abrufbar): verständliche Meldung statt Absturz, keine als vollständig geltende Ergebnisdatei; geprüft unter F-001-A09.
- Wiederholter Lauf mit unveränderten Einstellungen: identische Kennzahlen, vorhandene Ergebnisdatei wird vollständig ersetzt; geprüft unter F-001-A03 und F-001-A04.
- Abbruch während des Laufs: keine halbfertige Ergebnisdatei, die als vollständig gilt; geprüft unter F-001-A04.

## Gehört ausdrücklich nicht dazu

- Kein Training auf der vollständigen Zifferndatenmenge; es wird nur eine festgelegte kleine Teilmenge verwendet.
- Keine Suche nach möglichst hoher Genauigkeit (keine Hyperparameter-Optimierung, keine Architektur-Suche).
- Keine grafische Oberfläche; die Bedienung erfolgt über die Befehlszeile.
- Keine Nutzung einer Grafikkarte; die Laufzeitangabe bezieht sich auf die CPU.
- Kein installierbares Produkt und kein dauerhafter Betrieb; es ist ein Einstiegs- und Lernprojekt.
- Keine anderen Daten als handgeschriebene Ziffern.
- Keine Speicherung oder Verteilung trainierter Modellgewichte als eigenständiges Artefakt.

## Freigabe

- Automatischer Ablauf (Prüftor) im Auftrag des Menschen.

## Offene Fragen

Keine.
