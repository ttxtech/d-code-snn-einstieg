# Leitplanken: was erzwungen wird und was nur befolgt wird

## Vom Werkzeug erzwungen (`kit leitplanke`, läuft vor jedem Werkzeugaufruf)

- Lesen und Ändern von Zugangsdaten: `.env`, `.env.*` (außer Beispieldateien), `*.pem`, `*.key`, `*.pfx`, `*.p12`, private SSH-Schlüssel, `credentials*`, Ordner `secrets/`. Auch über Befehle wie `cat .env`.
- Git: Push mit Zwang oder Löschen, `reset --hard`, `clean -f`, `filter-branch`, `filter-repo`, `branch -D`, Verwerfen aller Änderungen, `stash drop` und `stash clear`, `--no-verify`.
- Rekursives Löschen von Ordnern, außer Bau-Ordnern (`node_modules`, `dist`, `build`, `target`, `.next`, `coverage`, `out`, `tmp`, `.turbo`, `.cache`).
- Datenbanken: `drop database`, `drop table`, `drop schema`, `truncate table` und das Zurücksetzen über die üblichen Werkzeuge.
- Docker: Volumes löschen, `system prune`.
- Ändern von `spec.md`, solange das Feature `im-bau`, `gebaut` oder `geprueft` ist.
- Zusätzliche Zeilen aus `.kit/leitplanken-projekt.txt`.

Gesperrt heißt: Der Agent fragt den Menschen. Er sucht keinen Umweg.

## Nur befolgt (steht in `AGENTS.md`, das Werkzeug kann es nicht erzwingen)

- Die Freigabe-Status setzt der Agent nur nach dem Ja des Menschen.
- Der Prüfer bekommt keinen Build-Kontext.
- Tests sind erst rot, dann grün.
- Nichts bauen, was nicht in der Spezifikation steht.

`kit pruefen` deckt nachträglich auf, wo die befolgten Regeln Lücken hinterlassen haben.

## Grenzen der Sperre

Die Sperre erkennt Befehle am Text. Ein Befehl, der dasselbe auf einem unbekannten Weg tut (eigenes Skript, anderes Werkzeug), wird nicht erkannt. Neue Fälle kommen als Zeile in `.kit/leitplanken-projekt.txt`.
