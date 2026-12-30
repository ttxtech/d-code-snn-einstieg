# Test-Einwand F-001-A08

Testdatei: tests/test_f001_snn_einstieg.py
Begründung: Der Test test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt liest in den Zeilen 305 bis 306 die Datei .git/config des Projektordners und verlangt darin den Text ttxtech/d-code-snn-einstieg. Die Gegenprobe des Prüftors misst die Tests aber in einer frischen Kopie, die als Klon angelegt wird; deren .git/config nennt als origin die lokale Quelle C:/aio-leitung/d-code/projekte/p-snn-einstieg und enthält die Remote-Adresse des Original-Repositorys nicht. Die Zusicherung ist damit unabhängig von der Umsetzung in jeder frischen Kopie falsch. Nachgestellt mit einer frischen Kopie des Arbeitsstands ohne die ignorierten Ordner, in der .git/config wie bei einem frischen Klon die lokale Quelle als origin nennt; alle übrigen 18 Tests bestehen dort, nur dieser Test scheitert und zieht über den geschachtelten Testlauf auch test_f001_a06_testbefehl_ist_gruen mit. Der Test sollte den Veröffentlichungsinhalt prüfen, ohne die lokale Klon-Konfiguration zu verlangen.
Befehl: python -m unittest discover -s tests -v
Ausgabe:
test_f001_a01_optionale_anzahl_wird_angenommen (test_f001_snn_einstieg.F001AblaufTest.test_f001_a01_optionale_anzahl_wird_angenommen) ... ok
test_f001_a01_startbefehl_trainiert_beide_netze (test_f001_snn_einstieg.F001AblaufTest.test_f001_a01_startbefehl_trainiert_beide_netze) ... ok
test_f001_a02_ergebnis_hat_drei_kennzahlen_je_modell (test_f001_snn_einstieg.F001AblaufTest.test_f001_a02_ergebnis_hat_drei_kennzahlen_je_modell) ... ok
test_f001_a02_zusammenfassung_nennt_kennzahlen_beider_modelle (test_f001_snn_einstieg.F001AblaufTest.test_f001_a02_zusammenfassung_nennt_kennzahlen_beider_modelle) ... ok
test_f001_a03_zweiter_lauf_hat_identische_kennzahlen (test_f001_snn_einstieg.F001AblaufTest.test_f001_a03_zweiter_lauf_hat_identische_kennzahlen) ... ok
test_f001_a04_abgebrochener_lauf_hinterlaesst_keine_ergebnisdatei (test_f001_snn_einstieg.F001AblaufTest.test_f001_a04_abgebrochener_lauf_hinterlaesst_keine_ergebnisdatei) ... ok
test_f001_a04_fehlgeschlagener_lauf_hinterlaesst_keine_ergebnisdatei (test_f001_snn_einstieg.F001AblaufTest.test_f001_a04_fehlgeschlagener_lauf_hinterlaesst_keine_ergebnisdatei) ... ok
test_f001_a04_nach_erfolg_genau_eine_ergebnisdatei (test_f001_snn_einstieg.F001AblaufTest.test_f001_a04_nach_erfolg_genau_eine_ergebnisdatei) ... ok
test_f001_a07_standardlauf_auf_cpu_unter_fuenf_minuten (test_f001_snn_einstieg.F001AblaufTest.test_f001_a07_standardlauf_auf_cpu_unter_fuenf_minuten) ... ok
test_f001_a09_fehlende_daten_werden_verstaendlich_gemeldet (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_fehlende_daten_werden_verstaendlich_gemeldet) ... ok
test_f001_a09_leere_eingabe_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_leere_eingabe_wird_erklaert) ... ok
test_f001_a09_negative_anzahl_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_negative_anzahl_wird_erklaert) ... ok
test_f001_a09_null_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_null_wird_erklaert) ... ok
test_f001_a09_text_statt_zahl_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_text_statt_zahl_wird_erklaert) ... ok
test_f001_a05_readme_hat_tabelle_und_startanleitung (test_f001_snn_einstieg.F001ProjektTest.test_f001_a05_readme_hat_tabelle_und_startanleitung) ... ok
test_f001_a05_readme_tabelle_zeigt_gemessene_kennzahlen (test_f001_snn_einstieg.F001ProjektTest.test_f001_a05_readme_tabelle_zeigt_gemessene_kennzahlen) ... ok
test_f001_a06_testbefehl_ist_gruen (test_f001_snn_einstieg.F001ProjektTest.test_f001_a06_testbefehl_ist_gruen) ... FAIL
test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt (test_f001_snn_einstieg.F001ProjektTest.test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt) ... FAIL
test_unveraendert_gibt_jeden_wert_zurueck (test_platzhalter.PlatzhalterTest.test_unveraendert_gibt_jeden_wert_zurueck) ... ok

======================================================================
FAIL: test_f001_a06_testbefehl_ist_gruen (test_f001_snn_einstieg.F001ProjektTest.test_f001_a06_testbefehl_ist_gruen)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\MICAAB~1\AppData\Local\Temp\f001_frisch_lauf\tests\test_f001_snn_einstieg.py", line 287, in test_f001_a06_testbefehl_ist_gruen
    self.assertEqual(ergebnis.returncode, 0, ausgabe[-3000:])
AssertionError: 1 != 0 : _lauf_hinterlaesst_keine_ergebnisdatei) ... ok
test_f001_a04_fehlgeschlagener_lauf_hinterlaesst_keine_ergebnisdatei (test_f001_snn_einstieg.F001AblaufTest.test_f001_a04_fehlgeschlagener_lauf_hinterlaesst_keine_ergebnisdatei) ... ok
test_f001_a04_nach_erfolg_genau_eine_ergebnisdatei (test_f001_snn_einstieg.F001AblaufTest.test_f001_a04_nach_erfolg_genau_eine_ergebnisdatei) ... ok
test_f001_a07_standardlauf_auf_cpu_unter_fuenf_minuten (test_f001_snn_einstieg.F001AblaufTest.test_f001_a07_standardlauf_auf_cpu_unter_fuenf_minuten) ... ok
test_f001_a09_fehlende_daten_werden_verstaendlich_gemeldet (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_fehlende_daten_werden_verstaendlich_gemeldet) ... ok
test_f001_a09_leere_eingabe_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_leere_eingabe_wird_erklaert) ... ok
test_f001_a09_negative_anzahl_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_negative_anzahl_wird_erklaert) ... ok
test_f001_a09_null_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_null_wird_erklaert) ... ok
test_f001_a09_text_statt_zahl_wird_erklaert (test_f001_snn_einstieg.F001AblaufTest.test_f001_a09_text_statt_zahl_wird_erklaert) ... ok
test_f001_a05_readme_hat_tabelle_und_startanleitung (test_f001_snn_einstieg.F001ProjektTest.test_f001_a05_readme_hat_tabelle_und_startanleitung) ... ok
test_f001_a05_readme_tabelle_zeigt_gemessene_kennzahlen (test_f001_snn_einstieg.F001ProjektTest.test_f001_a05_readme_tabelle_zeigt_gemessene_kennzahlen) ... ok
test_f001_a06_testbefehl_ist_gruen (test_f001_snn_einstieg.F001ProjektTest.test_f001_a06_testbefehl_ist_gruen) ... ok
test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt (test_f001_snn_einstieg.F001ProjektTest.test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt) ... FAIL
test_unveraendert_gibt_jeden_wert_zurueck (test_platzhalter.PlatzhalterTest.test_unveraendert_gibt_jeden_wert_zurueck) ... ok

======================================================================
FAIL: test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt (test_f001_snn_einstieg.F001ProjektTest.test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\MicaAbdusevic\AppData\Local\Temp\f001_frisch_lauf\tests\test_f001_snn_einstieg.py", line 306, in test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt
    self.assertIn("ttxtech/d-code-snn-einstieg", gittext)
AssertionError: 'ttxtech/d-code-snn-einstieg' not found in '[core]\n\trepositoryformatversion = 0\n\tfilemode = true\n\tbare = false\n\tlogallrefupdates = true\n\tignorecase = true\n[remote "origin"]\n\turl = C:/aio-leitung/d-code/projekte/p-snn-einstieg\n\tfetch = +refs/heads/*:refs/remotes/origin/*\n[branch "main"]\n\tremote = origin\n\tmerge = refs/heads/main\n'

----------------------------------------------------------------------
Ran 19 tests in 16.257s

FAILED (failures=1)


======================================================================
FAIL: test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt (test_f001_snn_einstieg.F001ProjektTest.test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Users\MICAAB~1\AppData\Local\Temp\f001_frisch_lauf\tests\test_f001_snn_einstieg.py", line 306, in test_f001_a08_repository_ziel_und_veroeffentlichungsinhalt
    self.assertIn("ttxtech/d-code-snn-einstieg", gittext)
AssertionError: 'ttxtech/d-code-snn-einstieg' not found in '[core]\n\trepositoryformatversion = 0\n\tfilemode = true\n\tbare = false\n\tlogallrefupdates = true\n\tignorecase = true\n[remote "origin"]\n\turl = C:/aio-leitung/d-code/projekte/p-snn-einstieg\n\tfetch = +refs/heads/*:refs/remotes/origin/*\n[branch "main"]\n\tremote = origin\n\tmerge = refs/heads/main\n'

----------------------------------------------------------------------
Ran 19 tests in 32.836s

FAILED (failures=2)
