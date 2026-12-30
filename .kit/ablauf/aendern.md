# Ablauf: aendern (Spezifikation erweitern oder ändern)

Ziel: Ein Feature behält genau eine Spezifikation, auch nach zehn Änderungen.

1. Finde das Feature in `docs/features.md`. Es gibt keine zweite Spezifikation und kein „F-012b“.
2. Ist der Status `im-bau`, `gebaut` oder `geprueft`: Der Build ist angehalten. Sage dem Menschen, was die Änderung für den laufenden Stand bedeutet, und warte auf sein Ja.
3. Nach dem Ja: Status in `docs/features.md` auf `entwurf` setzen. Erst dann ist die Spezifikation wieder änderbar.
4. Ändere die Spezifikation:
   - Neue Anforderung: nächste freie Nummer. Eine alte Nummer wird nie wiederverwendet.
   - Geänderte Anforderung: Die Kennung bleibt, der Text wird ersetzt. Ändert sich der Sinn grundlegend: alte auf „(entfällt)“ setzen, neue Kennung vergeben.
   - Entfallene Anforderung: Die Überschrift bleibt und bekommt den Zusatz „(entfällt)“, der Text entfällt.
   - Die Entscheidung kommt mit Begründung in die Tabelle.
5. Freigabe durch den Menschen wie im Ablauf `spec`.
6. Danach `architektur.md` und `plan.md` nachziehen: nur die betroffenen Teile, neue Aufgaben mit neuen Nummern. Erledigte Aufgaben und ihre Nachweise bleiben stehen.
7. `kit pruefen` zeigt, welche Anforderung jetzt keine Aufgabe, keinen Test oder keine Berichtszeile hat. Das ist die Arbeitsliste.

## Zusammenführen

Sind zwei Features in Wahrheit eines, wandern die Anforderungen des kleineren mit neuen Kennungen in das größere. Das kleinere bleibt als Zeile mit dem Namenszusatz „aufgegangen in F-NNN“ stehen, und alle seine Anforderungen bekommen „(entfällt)“.
