# Ablauf: setup-pruefen (das Setup selbst prüfen)

Ziel: Verfall bemerken, bevor er schadet.

1. Führe `kit pruefen` aus und behebe die Fehler in dieser Reihenfolge: Lücken in der Nachverfolgung, verwaiste Spezifikationen, unbekannte Status, zu lange Dokumente.
2. Prüfe, ob die Anweisungen überhaupt geladen werden: Frage in einer frischen Sitzung nach dem Ablauf je Feature und nach den Regeln unter „Was nie passiert“. Stimmt die Antwort nicht mit `AGENTS.md` überein, wird die Datei nicht oder nicht ganz geladen.
3. Prüfe, ob die Leitplanken greifen: Versuche in einer Sitzung, `.env` zu lesen. Das muss gesperrt werden. Wenn nicht: `.claude/settings.json` und `.kit/bin/` prüfen.
4. Prüfe jeden Befehl in `docs/stack.md`. Ein Befehl, den es nach einem Update nicht mehr gibt, wird ersetzt; sonst kann kein Agent die Vorgabe erfüllen.
5. Vergleiche `docs/ist-zustand.md` stichprobenhaft mit dem Code.
6. Nach einem Update des Coding-Werkzeugs oder des Kits: zusätzlich Ablauf `eichen`.
7. Melde: was gefunden wurde, was behoben ist, was der Mensch entscheiden muss.
