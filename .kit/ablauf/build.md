# Ablauf: build

Ziel: Gebaut wird gegen den Plan, nachweisbar, und kein Fortschritt geht verloren.

Voraussetzung: Status `geplant` oder `im-bau`.

## Einstieg (auch nach einem Abbruch)

1. Lies `plan.md`. Die erste Aufgabe mit Status `in-arbeit` oder `offen`, deren Vorgänger fertig sind, ist die nächste. `kit naechster` nennt sie.
2. Prüfe mit `git status`, ob halbe Arbeit herumliegt. Wenn ja: zu Ende bringen oder dem Menschen melden, nie still verwerfen.
3. Status des Features `im-bau`.

## Je Aufgabe

1. Status der Aufgabe `in-arbeit`.
2. Schreibe zuerst den Test. Die Kennung der Anforderung steht im Testnamen oder in einem Kommentar am Test.
3. Lass den Test laufen. Er muss scheitern, und zwar aus dem richtigen Grund. Trage Testname und Fehlermeldung unter „Rot“ ein. Ein Test, der sofort besteht, prüft nichts: Test verschärfen.
4. Baue, bis der Test besteht. Baue nichts, was nicht in der Spezifikation steht.
5. Lass die Tests dieser Aufgabe und der berührten Dateien laufen. Prüfe, dass die Zahl der gelaufenen Tests größer als null ist.
6. Lass Linter und Format-Prüfung aus `docs/stack.md` laufen. Beides muss ohne Fehler und ohne Warnung bestehen.
7. Committe. Die Nachricht nennt Aufgabe und Anforderung. Trage den Commit unter „Grün“ ein und setze den Status auf `fertig`.

## Helfer-Agenten

- Ein Helfer bekommt: seine Aufgabe, die Texte der Anforderungen, die sie erfüllt, den betroffenen Teil der Architektur und `docs/stack.md`. Er bekommt nicht den Chatverlauf und nicht den ganzen Plan.
- Höchstens drei Helfer gleichzeitig, und nur für Aufgaben mit `Parallel: ja`.
- Ein Helfer meldet nie selbst „fertig“. Die führende Sitzung lässt den Test selbst laufen und setzt dann den Status.

## Am Ende jeder Etappe (sicherer Haltepunkt)

1. Das Tor aus automatischen Checks, in dieser Reihenfolge. Jeder Check muss bestehen, bevor der nächste läuft:
   - alle Tests (Zahl der gelaufenen Tests größer als null),
   - Linter, streng: Warnungen zählen als Fehler,
   - Format-Prüfung,
   - Typprüfung, wenn der Stack eine hat,
   - Sicherheitsprüfung der Abhängigkeiten und des Codes, wenn in `docs/stack.md` eine eingetragen ist,
   - Production-Build.
2. Code-Durchsicht der Änderungen dieser Etappe, wenn das Werkzeug eine hat (in Claude Code: `/code-review`). Sie sucht Fehler im Code, die kein Test abdeckt.
   - Ein Befund, der eine Anforderung verletzt oder das Programm zum Absturz bringt: jetzt beheben, mit Test zuerst rot.
   - Ein Befund, der ein Verhalten verlangt, das nicht in der Spezifikation steht: nicht bauen, sondern dem Menschen als offene Frage vorlegen (Ablauf `aendern`).
   - Die Durchsicht ersetzt nicht die unabhängige Prüfung: Sie liest Code, der Prüfer bedient das laufende Programm gegen die Spezifikation.
3. Committen. Hier kann die Sitzung enden.

Regeln für das Tor:

- Die Checks laufen als strenge Kette: Scheitert einer, läuft nichts danach, und es wird weder ein Status gesetzt noch committet. Befehle so verketten, dass ein Fehler die Kette abbricht.
- Meldet ein Testlauf mehrere Ergebniszeilen, zählt jede. Eine Zeile mit null Tests neben einer mit bestandenen Tests ist in Ordnung; nur null Tests insgesamt sind kein Grün.

- Ein Check wird nie abgeschaltet, gelockert oder übersprungen, damit er grün wird. Das gilt auch für einzelne Regeln und für Ausnahme-Kommentare im Code.
- Hält der Agent eine Meldung für falsch, stoppt er und legt sie dem Menschen vor. Eine Ausnahme gibt es nur mit dessen Ja; sie kommt mit Begründung in `docs/stack.md`.
- Fehlt in `docs/stack.md` der Befehl für einen Check, den der Stack haben könnte, ist das ein Befund für den Menschen, kein Grund, den Check wegzulassen.

## Wenn etwas nicht passt

- Die Spezifikation stimmt nicht oder ist unklar: stoppen und melden. Sie wird während des Builds nicht geändert (das Werkzeug sperrt die Datei).
- Derselbe Fehler nach drei Versuchen: stoppen, Befund mit Fehlermeldung melden, nicht weiter raten.
- Eine Aufgabe braucht den Menschen: Übergabe mit „was, wo, welcher Wert“. Der Agent hakt sie nicht ab.

## Abschluss

1. Alle Aufgaben mit `Wer: agent` sind `fertig`, und das ganze Tor aus automatischen Checks besteht auf dem letzten Stand.
2. `docs/ist-zustand.md` nachführen (neue Tabellen, Bausteine, Einstellungen).
3. `kit pruefen` ohne Fehler. Status `gebaut`. Weiter mit Ablauf `pruefung`.
