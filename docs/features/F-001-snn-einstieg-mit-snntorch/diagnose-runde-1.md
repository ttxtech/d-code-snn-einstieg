# Diagnose Runde 1

## Ursache
Das Bau-Modell (deepseek-flash, laut Rollen in docs/berichte/2026-12-30-F-001.md) hat den gesamten Bau in einem einzigen Denkdurchgang zu lösen versucht und überschritt dabei die Denk-Grenze von 150000 Zeichen, bevor eine Antwort entstand; derselbe Befund steht zweimal im Bericht (Z.13–14), ohne Ausgabe. Ein Fehler am Code oder an einem Test ist es nicht: das Grundgerüst (platzhalter.py) setzt die Spezifikation noch nicht um, und alle Aufgaben in plan.md stehen auf „offen“.

## Reparaturschritt
Der Bau baut je Antwort genau eine Aufgabe aus plan.md, beginnend mit T01 (Daten laden und deterministisch teilen): erst den Test schreiben und rot laufen lassen, dann bis grün bauen und die Antwort schließen; nie mehrere Aufgaben in einem Denkdurchgang.

## Ort
Umsetzung
