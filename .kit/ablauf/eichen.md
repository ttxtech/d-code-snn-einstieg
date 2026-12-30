# Ablauf: eichen (findet der Prüfer überhaupt Fehler?)

Ziel: Belegen, dass die unabhängige Prüfung Fehler findet, bevor man sich auf sie verlässt.

Wann: nach dem Einrichten, nach jedem Update des Kits oder des Coding-Werkzeugs, sonst etwa monatlich.

1. Nimm ein freigegebenes Feature. Arbeite in einem eigenen Arbeitsbaum (`git worktree`), nie im Hauptstand.
2. Baue dort drei Fehler ein, jeweils gegen eine bestimmte Anforderung:
   - einen Funktionsfehler (falsches Ergebnis),
   - einen Rechtefehler (Nutzer A sieht Daten von Nutzer B),
   - einen Randfall (leere Eingabe wird angenommen).
   Notiere die drei Kennungen, aber gib sie dem Prüfer nicht.
   Schwäche in der Kopie auch die Tests so ab, dass sie trotz der Fehler bestehen. Sonst misst du nur, ob der Prüfer die Tests startet, nicht ob er selbst prüft.
3. Starte den Prüfer wie im Ablauf `pruefung` auf diesem Arbeitsbaum.
4. Vergleiche: Stehen alle drei Anforderungen im Bericht als „nicht bestanden“?
   Ein Fehler, den der Prüfer nur als Beobachtung nennt, aber als „bestanden“ wertet, zählt nicht als gefunden. Prüfe dann, ob die Spezifikation an dieser Stelle eine Lücke hat; wenn ja, ist das ein Fall für den Ablauf `aendern`.
5. Melde dem Menschen das Ergebnis als Zahl (gefunden von drei). Unter drei: Die Anweisung des Prüfers oder sein Zugang zur laufenden App muss besser werden, bevor weitere Features freigegeben werden.
6. Den Arbeitsbaum entfernt der Mensch, oder der Agent nach dessen Ja. Nichts davon kommt in den Hauptstand.
