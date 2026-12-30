# Ablauf: start (neues Projekt einrichten)

Ziel: Das Projektgedächtnis ist gefüllt, bevor das erste Feature beginnt.

1. Lies `AGENTS.md`. Prüfe, ob `docs/produkt.md` und `docs/stack.md` schon gefüllt sind. Wenn ja: nicht überschreiben, nur Lücken schließen.
2. Befrage den Menschen, eine Frage nach der anderen, bis diese Punkte feststehen:
   - Für wen ist das Produkt, welches Problem löst es?
   - Was gehört zum MVP, was ausdrücklich nicht?
   - Womit wird gebaut? Gibt es Vorgaben oder schon Code? (Gibt es Code: Ablauf `bestand`.)
3. Schreibe `docs/produkt.md` und `docs/stack.md`. Erfinde nichts. Was offen ist, steht als Frage im Dokument.
4. Probiere jeden Befehl aus `docs/stack.md` einmal aus (starten, testen, bauen) und trage ein, woran man Erfolg erkennt. Ein Testbefehl, der null Tests ausführt, gilt als nicht eingerichtet.
5. Trage zerstörerische Befehle des Stacks in `docs/stack.md` und in `.kit/leitplanken-projekt.txt` ein.
6. Schlage die ersten Features als Zeilen in `docs/features.md` vor (Status `idee`), das kleinste zuerst.
7. Führe `kit pruefen` aus. Melde das Ergebnis und frage, mit welchem Feature begonnen wird.
