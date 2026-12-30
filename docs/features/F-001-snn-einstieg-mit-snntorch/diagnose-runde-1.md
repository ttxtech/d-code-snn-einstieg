# Diagnose Runde 1

## Ursache
Der Test test_f001_a06_testbefehl_ist_gruen (tests/test_f001_snn_einstieg.py, Zeile 271) führt den festgelegten Testbefehl als Unterprozess aus und startet damit die gesamte Testreihe ein zweites Mal. Im roten Test-Stand scheitert dieser Unterlauf, und seine Abschlusszeile mit der Testzahl („Ran 19 tests“) gerät über die Fehlermeldung zusätzlich in die äußere Ausgabe; D-Code summiert beide Zeilen zu 38. Im grünen Bau-Stand besteht der Unterlauf und seine Ausgabe wird eingefangen statt gedruckt, sodass nur die äußere Zeile mit 19 gezählt wird; die Prüfung meldet deshalb 19 < 38.

## Reparaturschritt
Die Sitzung „test“ berichtigt test_f001_a06_testbefehl_ist_gruen so, dass er die Testreihe nicht mehr als Unterprozess vollständig erneut ausführt und keine zweite Testzahl-Zeile in die rote Ausgabe gelangen kann. Nachweis: der rote und der grüne Lauf melden dieselbe Testzahl.

## Ort
Test
