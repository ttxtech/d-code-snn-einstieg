# Ablauf: pruefung (unabhängige Prüfung)

Ziel: Jemand prüft das Feature, der beim Bauen nicht dabei war.

Voraussetzung: Status `gebaut`.

## Unabhängigkeit herstellen

Der Prüfer ist ein eigener Agent mit eigenem, leerem Kontext (in Claude Code der Agent `pruefer`, in anderen Werkzeugen eine neue Sitzung). Eine andere Rolle im selben Chat reicht nicht.

Der Prüfer bekommt genau dies, sonst nichts:

- den Pfad zur `spec.md`,
- `docs/stack.md` (wie man die App startet und Tests laufen lässt),
- den Commit, der geprüft wird,
- ab Runde 2: die Liste der Anforderungen, die neu zu prüfen sind.

Er bekommt nicht: den Chatverlauf, den Plan, die Rot-Grün-Nachweise, Erklärungen des Builders.

## Was der Prüfer tut

1. Die App starten wie in `docs/stack.md` beschrieben. Geht das nicht, sind alle Anforderungen, die die laufende App brauchen, „nicht prüfbar“ mit diesem Grund.
2. Jede Anforderung einzeln prüfen: Ausgangslage herstellen, Handlung ausführen, Ergebnis vergleichen.
3. Sicherheit: mit zwei Nutzern prüfen, ob A Daten von B sehen oder ändern kann, auch direkt am Server, an der Oberfläche vorbei.
4. Was vorher lief: alle Tests laufen lassen und die Kernwege benachbarter Features kurz durchgehen.
5. Je Anforderung genau ein Ergebnis: `bestanden`, `nicht bestanden` (mit Weg zum Nachstellen) oder `nicht prüfbar` (mit Grund).
6. Der Prüfer ändert keinen Code und repariert nichts.

## Danach

1. Den Bericht wörtlich nach `pruefbericht.md` übernehmen. Nichts glätten. Eine spätere Runde wird unter einer eigenen Überschrift unten angehängt; frühere Runden bleiben stehen. `kit pruefen` wertet je Anforderung die letzte Zeile.
2. Gibt es „nicht bestanden“: zurück in den Build. Je Befund eine neue Aufgabe im Plan mit Bezug auf die Anforderung, Status des Features `im-bau`. Nach dem Fix prüft ein **neuer** Prüfer nur die betroffenen Anforderungen und lässt alle Tests laufen (Runde hochzählen).
3. Nach drei Runden ohne Bestehen: stoppen und dem Menschen den Befund vorlegen.
4. Ist alles geprüft: Status `geprueft`. Dem Menschen den Bericht zeigen und fragen: „Ist das Feature freigegeben?“
5. Nach dem Ja und nur wenn jede Zeile `bestanden` ist: Status `freigegeben`.
