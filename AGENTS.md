# Projektgedächtnis

Diese Datei liest jeder Agent bei jedem Start. Sie beschreibt den **Zustand**, nie die Geschichte.
Höchstens 150 Zeilen. Kein Tagebuch, keine Bugfix-Notizen, kein „heute gemacht“.

## Das Projekt

- Produkt, Zielgruppe, MVP: `docs/produkt.md`
- Stack und Befehle (starten, testen, bauen): `docs/stack.md`
- Ist-Zustand (Teile, Datenmodell, Rechte): `docs/ist-zustand.md`
- Alle Features mit Status: `docs/features.md`

Lies diese vier Dateien, bevor du etwas vorschlägst oder änderst.

## Ablauf je Feature

Gearbeitet wird nie „Prompt für Prompt“, sondern in dieser Reihenfolge. Jeder Schritt hat einen Ablauf unter `.kit/ablauf/`:

| Schritt | Ablauf | Ergebnis | Freigabe |
| --- | --- | --- | --- |
| 1 Spezifikation | `spec.md` | `docs/features/F-NNN-name/spec.md` | D-Code: Prüftor (automatisch, F-025); sonst Mensch |
| 2 Architektur | `architektur.md` | `architektur.md` | D-Code: Prüftor (automatisch, F-025); sonst Mensch |
| 3 Plan | `plan.md` | `plan.md` | – |
| 4 Build | `build.md` | Code, Tests, Nachweise im Plan | – |
| 5 Prüfung | `pruefung.md` | `pruefbericht.md` | D-Code: Prüftor (automatisch, F-025); sonst Mensch |

Fehler aus der Prüfung gehen zurück in den Build. Weitere Abläufe: `start`, `bestand`, `aendern`, `stand`, `setup-pruefen`, `aufraeumen`, `livegang`, `eichen`.

## TTX Codex (Pflicht)

TTX-CODEX.md vollständig lesen und anwenden (`$DSH_HOME/TTX-CODEX.md`, Quelle `rezept/TTX-CODEX.md`). Keine Kurzfassung: der Codex wird bei Spezifikation und Architektur vollständig gelesen; die Architektur nennt je Codex-Teil, wie er erfüllt ist, und trägt die Baustein-Tabelle Teil 6/7. Rust + P-HEX + Single Binary für TTXTech-Produkte; Python nach Teil 2.2 in Pilot-, Prototyp- und Testbauten und wo es keinen anderen Weg gibt, nie im Produkt; Abweichungen nur mit Begründung.

Der Codex wird beim Start wie die Profile ins dsh-Home gespiegelt (eine Quelle, Prüfsumme). Eine Architektur ohne Abschnitt zu den Codex-Teilen oder ohne Baustein-Tabelle ist nicht bestanden.

## Entscheide der Geschäftsleitung (Pflicht)

Die Entscheide liegen im Wortlaut in `docs/entscheide.md`, mit Datum und Geltung. Bei jedem Auftrag vollständig lesen und anwenden. Aufträge werden im Wortlaut unter `docs/auftraege/` gespeichert; eine Zusammenfassung nur zusätzlich, nie anstelle. Neue Entscheide trägt D-Code mit Wortlaut, Datum und Geltung ein; eigene Ablage im Erfahrungsbuch und im Wissensgraph zusätzlich.

## Kennungen (roter Faden)

- Feature: `F-001`. Anforderung: `F-001-A01`. Aufgabe im Plan: `T01`.
- Eine Kennung wird nie umnummeriert und nie neu vergeben. Entfällt eine Anforderung, bleibt die Überschrift stehen und bekommt den Zusatz „(entfällt)“.
- Jede Anforderung steht in der Spezifikation, in mindestens einer Aufgabe, in mindestens einem Test (Kennung im Testnamen oder Kommentar) und im Prüfbericht.
- `kit pruefen` meldet jede Lücke in dieser Kette.

## Status eines Features

`idee` → `entwurf` → `spec-freigegeben` → `architektur-freigegeben` → `geplant` → `im-bau` → `gebaut` → `geprueft` → `freigegeben`

- Der Status steht nur in `docs/features.md`.
- `spec-freigegeben`, `architektur-freigegeben` und `freigegeben` setzt der Agent selbst, sobald die Prüfung grün ist: In D-Code bestätigt das Prüftor (Schicht 2, Pro, anderes Modell) an der Stelle des Menschen (F-025); ohne D-Code gibt der Mensch das Ja.
- Alle anderen Status setzt der Agent selbst, sobald der Schritt belegt abgeschlossen ist.

## Wer darf welches Dokument ändern

- `spec.md`: nur im Ablauf `spec` oder `aendern`. Während `im-bau`, `gebaut`, `geprueft` ist sie gesperrt. Passt sie nicht: stoppen und melden.
- `architektur.md`, `plan.md`: der bauende Agent, mit Begründung im Dokument.
- `pruefbericht.md`: nur aus dem Bericht des Prüfers, wörtlich.
- `docs/ist-zustand.md`: am Ende jedes Builds nachführen.

## Was nie passiert

1. Keine Zugangsdaten lesen (`.env`, Schlüssel, Zertifikate), auch nicht „kurz zum Prüfen“.
2. Nichts Unumkehrbares ohne den Menschen: keine Git-Historie überschreiben, keine Datenbanken, Tabellen oder Ordner löschen.
3. Kein „fertig“ ohne Nachweis: Ein Test war erst rot, dann grün. Null gelaufene Tests sind kein Grün.
4. Nichts bauen, was nicht in der Spezifikation steht. Extras kommen als offene Frage zurück.
5. Der Builder prüft nicht sein eigenes Feature. Der Prüfer repariert nicht.
6. Offene Fragen werden gestellt, nicht still beantwortet.

Ein Teil dieser Regeln wird vom Werkzeug erzwungen (`kit leitplanke`), der Rest wird befolgt. Die Liste steht in `.kit/ablauf/leitplanken.md`.

## Automatischer Ablauf in D-Code (F-025)

Läuft das Projekt in D-Code, ersetzt der Entscheid der Geschäftsleitung vom 23.11.2026 die Menschen-Schranken: Ein Auftrag läuft von selbst durch Spezifikation → Architektur → Plan → Bau (Test rot vor grün) → Prüfung → Freigabe → Push. Statt des Menschen bestätigt das Prüftor (Schicht 2, Modell Pro, anderes Modell als der Bau) Spezifikation, Architektur und Prüfbericht; D-Code schreibt die Freigabezeile selbst („automatisch (Prüftor)“, Bericht, Prüfsumme). Der Codex-Grundsatz bleibt. Bei „nicht bestanden“ geht es mit den Befunden zurück in den Bau, höchstens drei Runden; danach wird der Mensch gefragt. Gepusht wird nur über die Push-Bedingungen (Gates auf dem Kopf, PASS-Zeile, Namensprüfung, Autor TTXTech, Bündel, nur Fast-Forward, nie force). Der Mensch sieht alles live und kann jederzeit stoppen. In Projekten ohne D-Code bleibt es beim Ja des Menschen.

## Was der Agent ohne Rückfrage darf

Dateien im Projekt lesen und ändern, Tests und Build starten, lokal committen, Status nach den Regeln oben setzen, Bau-Ordner (`node_modules`, `dist`, `target` und ähnliche) löschen.

## Konventionen

- Arbeitssprache: Deutsch.
- Commit-Nachricht nennt die Kennung der Aufgabe und der Anforderung, zum Beispiel `F-001 T03 (A02): …`.
- Projekteigene Regeln stehen hier darunter, kurz:

<!-- Projekteigene Konventionen -->
