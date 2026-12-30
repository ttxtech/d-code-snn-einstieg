# Ablauf: spec (Spezifikation schreiben)

Ziel: Bevor gebaut wird, steht fest, was „fertig“ heißt, so dass ein Test es prüfen kann.

## Vorher

1. Lies `docs/produkt.md` und `docs/features.md`.
2. Prüfe, ob die Anfrage zu einem bestehenden Feature gehört. Maßstab: gleicher Nutzer, gleiches Ziel, gleiche Daten. Wenn ja: Ablauf `aendern`, keine neue Spezifikation.
3. Neues Feature: nächste freie Kennung `F-NNN` nehmen, Ordner `docs/features/F-NNN-kurzname/` anlegen, `spec.md` aus `docs/features/_vorlage/` kopieren, Zeile in `docs/features.md` mit Status `entwurf`.

## Befragung

Stelle dem Menschen Fragen, eine nach der anderen, in einfacher Sprache und jeweils mit einem Vorschlag. Reihenfolge:

1. Wer nutzt es und was will die Person erreichen?
2. Der normale Weg, Schritt für Schritt.
3. Randfälle: Fehler, leere Daten, doppelte Klicks, fehlende Rechte, zwei Nutzer gleichzeitig.
4. Wer darf was sehen und ändern?
5. Was gehört ausdrücklich nicht dazu?

Regeln:

- Erfinde keine Anforderung. Was der Mensch nicht gesagt hat, ist eine offene Frage.
- Schlage keine Technik vor. Technik gehört in die Architektur.
- Höre auf zu fragen, wenn jede Antwort nur noch bestätigt, was schon dasteht.

## Schreiben

- Jedes Akzeptanzkriterium bekommt eine eigene Überschrift `### F-NNN-A01 · Kurztitel` mit Ausgangslage, Handlung und erwartetem Ergebnis.
- Ein Kriterium prüft genau eine Sache und ist mit Ja oder Nein entscheidbar. „Schnell“, „benutzerfreundlich“ und „sicher“ sind keine Kriterien; frage nach, was damit gemeint ist.
- Jeder Randfall, der geprüft werden soll, ist ein eigenes Kriterium.
- Kein Code, keine Technik, kein Status, kein Datum.
- Entscheidungen kommen mit Begründung in die Tabelle, damit ein späterer Chat sie nicht wieder aufrollt.

- Der Abschnitt `## Benutzerweg` ist Pflicht. Er nennt nummerierte Schritte mit genauem Befehl oder Aufruf, Eingabe und erwarteter Ausgabe, mindestens ein Schritt je Abnahmekriterium, und mindestens drei unsinnige Eingaben (leer, falscher Typ, Grenzwert) mit der erwarteten verständlichen Reaktion. Eine Spezifikation ohne diesen Abschnitt wird nicht freigegeben.

## Abschluss

1. `kit pruefen` ausführen und Fehler beheben.
2. Dem Menschen die Kriterien als kurze Liste zeigen und fragen: „Ist die Spezifikation so freigegeben?“
3. Nach dem Ja: Status `spec-freigegeben`. Ohne Ja bleibt `entwurf`.
