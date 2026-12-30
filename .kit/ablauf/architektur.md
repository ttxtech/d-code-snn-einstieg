# Ablauf: architektur

Ziel: Das WIE steht fest, bevor Code entsteht, und der Mensch kann es lesen und freigeben.

Voraussetzung: Status `spec-freigegeben`.

1. Lies die Spezifikation, `docs/stack.md` und `docs/ist-zustand.md` vollständig. Prüfe im Code nach, ob der Ist-Zustand dort noch stimmt, wo das Feature ihn berührt.
2. Nutze, was es gibt. Eine neue Tabelle, Bibliothek oder Struktur braucht eine Begründung, warum das Vorhandene nicht reicht.
3. Schreibe `architektur.md` nach der Vorlage:
   - Teile und Zusammenhang.
   - Datenmodell: jedes Feld mit Art und Pflicht, dazu wer lesen und wer ändern darf.
   - Verhalten: Zustände, Abläufe, Fehlerfälle.
   - Abdeckung: eine Zeile je Anforderung. Eine Anforderung ohne Zeile ist eine Lücke.
   - Entscheidungen mit Alternativen und Begründung.
   - Was nur der Mensch tun kann: Schlüssel, Dashboards, Domains. Was, wo, welcher Wert.
4. Maßstab für die Genauigkeit: Zwei verschiedene Builder würden nach diesem Dokument dasselbe Datenmodell und dieselben Rechte bauen. Kein Code.
5. Sicherheit von Anfang an: Zugriffsregeln stehen im Datenmodell, nicht in einem späteren Schritt.
6. Merkst du, dass die Spezifikation nicht stimmt oder etwas fehlt: stoppen, melden, Ablauf `aendern`.
7. `kit pruefen` ausführen. Dann dem Menschen in einfachen Worten zusammenfassen und fragen: „Ist diese Architektur so freigegeben?“
8. Nach dem Ja: Status `architektur-freigegeben`.
