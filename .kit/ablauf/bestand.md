# Ablauf: bestand (bestehendes Projekt aufnehmen)

Ziel: Das Kit versteht, was schon da ist, und respektiert den vorhandenen Stack.

1. Ändere keinen Code. Dieser Ablauf schreibt nur Dokumente.
2. Lies Projektstruktur, Paketdateien, Konfiguration, Datenbank-Schema und vorhandene Tests. Lies keine Zugangsdaten.
3. Schreibe `docs/stack.md` aus dem, was du findest. Probiere die Befehle aus und trage ein, woran man Erfolg erkennt.
4. Schreibe `docs/ist-zustand.md`: Teile, Datenmodell mit Lese- und Änderungsrechten, wiederverwendbare Bausteine.
5. Schreibe `docs/produkt.md` als Entwurf und lass ihn vom Menschen bestätigen.
6. Gewinne die Features rückwärts aus dem Code. Je vorhandene Funktion eine Zeile in `docs/features.md` und eine `spec.md`:
   - Die Akzeptanzkriterien beschreiben das heutige Verhalten, so wie es der Code zeigt.
   - Was du nicht sicher aus dem Code lesen kannst, steht unter „Offene Fragen“.
   - Status `entwurf`. Erst nach dem Ja des Menschen `spec-freigegeben`.
7. Vermerke je Anforderung, ob es schon einen Test gibt. Fehlende Tests sind Aufgaben für einen Plan, kein Grund, die Anforderung zu streichen.
8. Führe `kit pruefen` aus und melde: was dokumentiert ist, was fehlt, welche Risiken du gesehen hast (zum Beispiel fehlende Zugriffsregeln).
