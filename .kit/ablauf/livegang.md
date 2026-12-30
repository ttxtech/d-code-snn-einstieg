# Ablauf: livegang

Ziel: Vor dem Livegang ist alles eingesammelt, was unterwegs liegen blieb.

1. `kit pruefen` ohne Fehler. Jedes Feature, das live geht, hat den Status `freigegeben`.
2. Sammle aus allen `architektur.md` und `plan.md`, was nur der Mensch tun kann, in einer Liste: was, wo, welcher Wert, erledigt ja oder nein. Dazu `docs/ist-zustand.md`, Abschnitt „Externe Einstellungen“.
3. Umgebungsvariablen: Liste der Namen, die der Code erwartet (aus dem Code, nicht aus `.env`), und wo jede in der Live-Umgebung gesetzt wird. Die Werte liest der Agent nicht.
4. Alle Tests und der Production-Build laufen auf genau dem Stand, der live geht.
5. Sicherheit: Zugriffsregeln auf allen Tabellen, Schutz gegen Ausprobieren von Passwörtern bei Login und Registrierung, keine Zugangsdaten im Repository, Fehlermeldungen ohne interne Einzelheiten.
6. Datenschutz, bevor echte Nutzer echte Daten eingeben. Liste für den Menschen:
   - welche personenbezogenen Daten gespeichert werden, wozu und wie lange,
   - welche Dienste Dritter Daten erhalten und wo sie sitzen,
   - Auskunft, Berichtigung und Löschung: gibt es jeweils einen Weg,
   - Datenschutzerklärung und, wo nötig, Einwilligung,
   - setzt das Produkt KI ein: Kennzeichnung gegenüber den Nutzern.
   Diese Liste ersetzt keine Rechtsberatung. Offene Punkte entscheidet der Mensch.
7. Rückweg: Wie kommt man auf den vorigen Stand zurück, wenn etwas schiefgeht? Aufschreiben, bevor es losgeht.
8. Den Livegang selbst startet der Mensch, oder der Agent nach dessen ausdrücklichem Ja.
