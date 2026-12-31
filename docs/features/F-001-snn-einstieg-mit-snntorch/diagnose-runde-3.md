# Diagnose Runde 3

## Ursache
Die beiden neuen Testdateien tests/test_f001_einheiten_grenze.py und tests/test_f001_einheiten_netze.py stehen im Test-Stand nicht rot, sondern grün (0 gescheiterte Tests), weil die Umsetzung dort nicht auf Platzhalter zurückgesetzt wurde: snn.py, ann.py, daten.py, auswertung.py, main.py und grenze/ sind noch die Runde-2-Implementierung (git status zeigt keine Änderung an den Quelldateien). Die neuen Tests prüfen deshalb gegen fertigen Code statt gegen Platzhalter und können im Test-Stand nicht rot werden.

## Reparaturschritt
Die Sitzung „test“ behält die drei neuen Testmodule und die bestehenden E2E-Tests unverändert und setzt im Test-Stand alle Implementierungsdateien auf ladbare Platzhalter zurück: main.py, daten.py, snn.py, ann.py, auswertung.py, einstellungen.py, platzhalter.py sowie grenze/ (dateisystem.py, mnist.py, prozess.py; Funktionen mit raise NotImplementedError). Dann sind alle neuen Tests im Test-Stand rot (Fehler zählen als gescheitert), der Test-Stand wird committet, und der Bau implementiert alles neu; die Tests werden nicht abgeschwächt oder entfernt.

## Ort
Test
