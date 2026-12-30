# Stack und Befehle

Der vorhandene Stack wird respektiert. Das Kit setzt keinen eigenen durch.

## Womit gebaut wird

<!-- Sprache, Framework, Datenbank, Hosting -->

## Befehle

| Zweck | Befehl | Woran man Erfolg erkennt |
| --- | --- | --- |
| App starten |  |  |
| Tests einer Datei |  | Anzahl gelaufener Tests > 0 |
| Alle Tests |  | Anzahl gelaufener Tests > 0 |
| Production-Build |  |  |
| Linter (Warnungen sind Fehler) |  |  |
| Format-Prüfung |  |  |
| Typprüfung |  |  |
| Sicherheitsprüfung |  |  |

Diese Befehle bilden das Tor aus automatischen Checks im Ablauf `build`. Hat der Stack einen Check nicht, steht dort „gibt es nicht“ mit Grund.

## Erlaubte Ausnahmen bei Checks

Nur mit dem Ja des Menschen, jede mit Begründung.

| Check und Regel | Wo | Begründung |
| --- | --- | --- |

## Gilt für diesen Stack immer

Regeln, die jede Architektur einhalten muss, damit sie nicht jedes Mal neu hergeleitet werden.

<!-- Beispiele: Zugriffsregeln auf Daten vor dem ersten Datensatz; Schutz gegen Ausprobieren von Passwörtern bei Login und Registrierung von Anfang an -->

## Stolpersteine dieses Stacks

Konfigurationsdetails, die schon einmal Zeit gekostet haben (Testwerkzeuge, die sich stören; Build, der trotz grüner Tests scheitert).

## Zerstörerische Befehle dieses Stacks

Jeder Eintrag hier gehört auch als Zeile in `.kit/leitplanken-projekt.txt`.
