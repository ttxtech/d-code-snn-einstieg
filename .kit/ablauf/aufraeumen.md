# Ablauf: aufraeumen

Ziel: Das Setup ist nach Feature 20 so sauber wie nach Feature 2.

1. `AGENTS.md`: alles streichen, was Geschichte ist. Über 150 Zeilen: Einzelheiten nach `docs/` auslagern und nur verweisen.
2. `docs/features.md`: nur Kennung, Name, Status, Abhängigkeit. Notizen wandern in die Spezifikation (Entscheidungen) oder entfallen.
3. Spezifikationen: Gibt es zwei für dasselbe Feature, nach Ablauf `aendern` zusammenführen. Beantwortete offene Fragen in Entscheidungen umwandeln.
4. Pläne freigegebener Features bleiben als Nachweis stehen, werden aber nicht mehr geändert.
5. Tote Dateien, alte Zwischenstände und Sicherungskopien auflisten. Gelöscht wird nur nach dem Ja des Menschen.
6. `docs/ist-zustand.md` und `docs/stack.md` mit dem Code abgleichen.
7. `kit pruefen` ohne Fehler und ohne Warnungen.
