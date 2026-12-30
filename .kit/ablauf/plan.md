# Ablauf: plan

Ziel: Die Arbeit ist in Aufgaben zerlegt, die jeweils in einen frischen Kontext passen.

Voraussetzung: Status `architektur-freigegeben`.

1. Lies Spezifikation und Architektur. Schreibe `plan.md` nach der Vorlage.
2. Größe einer Aufgabe:
   - Untergrenze: ein Ergebnis, das ein Test prüfen kann. Kleinkram ist keine eigene Aufgabe.
   - Obergrenze: etwa fünf Dateien und ein bis drei Anforderungen. „Baue das Dashboard“ ist keine Aufgabe.
3. Reihenfolge: zuerst, worauf anderes aufbaut (Datenmodell und Zugriffsregeln, dann Logik, dann Oberfläche). Das Feld „Nach“ nennt die Vorgänger.
4. Parallel: „ja“ nur, wenn die Dateiliste mit keiner anderen gleichzeitig laufenden Aufgabe überlappt und keine auf die andere wartet.
5. Alles, was nur der Mensch tun kann, ist eine eigene Aufgabe mit `Wer: mensch`.
6. Fasse Aufgaben zu Etappen zusammen. Am Ende jeder Etappe läuft alles, und man kann aufhören, ohne etwas zu verlieren.
7. Lückenprobe vor dem Bau: `kit pruefen` meldet jede Anforderung ohne Aufgabe und jede Aufgabe, die auf eine unbekannte Anforderung zeigt.
8. Status `geplant`.
