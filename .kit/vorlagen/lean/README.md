# Lean 4 · Starter der Kit-Vorlage

Diese Vorlage ist aus dem geprüften Lean-Sprachtest-Projekt `C:\d-code-erprobung\sprachtest\lean` übernommen (nur gelesen, nichts dort geändert). Sie ist ein vollständiges Lean-4.36-Projekt ohne Mathlib und dient als Startskelett für ein neues Projekt: Quellordner kopieren, Projektnamen und Fälle anpassen, dann die fünf Befehle unten laufen lassen.

## Was enthalten ist

- `lakefile.toml` mit `autoImplicit = false`, `warningAsError = true`, `testDriver = "test"` und den Zielen `format_pruefen`, `pruefe_verbote`, `test`.
- `Test.lean`: Testtreiber mit `--liste` und einer Zeile `Ergebnis: N Tests, N bestanden, N fehlgeschlagen`; null Tests enden mit 1.
- `Sprachtest/`: Beispielbibliothek (Summe, Listenumkehr, Dateien, Verbotsscan).
- `Scripts/FormatPruefen.lean`: Hausregeln (ASCII, LF, Zeilenende, keine Tabs, kein Leerraum am Zeilenende), weil Lean 4.36 keinen Formatter mitbringt.
- `Scripts/PruefeVerbot.lean`: Verbotsscan gegen `sorry`, `admit`, `axiom`; Fund endet mit 1.
- `lean-toolchain`: `leanprover/lean4:v4.36.0`.
- Kein `require mathlib`, kein `import Mathlib`; Mathlib ist ausgeschlossen.

## Die fünf Befehle

Alle Befehle laufen im Projektordner. Liegt das Toolchain-Verzeichnis nicht im `PATH`, einmal voranstellen:

```powershell
$env:PATH = "C:\Users\Terra\.elan\bin;$env:PATH"
```

| Zweck | Befehl | Erfolg |
| --- | --- | --- |
| Testen | `lake test` | `Ergebnis: N Tests, N bestanden, 0 fehlgeschlagen`, Ende-Code 0, N > 0 |
| Tests auflisten | `lake exe test --liste` | eine Zeile je Test mit Kennung, Ende-Code 0 |
| Linter | `lake lint --builtin-only --lint-only .all` | kein Befund, Ende-Code 0; Warnungen sind Fehler |
| Format | `lake exe format_pruefen` | `Format: N Lean-Dateien, 0 Verstoesse`, Ende-Code 0 |
| Bauen | `lake build` | `Build completed successfully`, Ende-Code 0 |

Zusätzlich: `lake pack` erzeugt ein Archiv der Bauartefakte, `lake exe pruefe_verbote .` prüft die verbotenen Beweismittel.

## Beleg aus dem übernommenen Projekt

Der Starter ist dort mit 23 Tests, dem Verbotsscan und der Formatprüfung belegt: `Ergebnis: 23 Tests, 23 bestanden, 0 fehlgeschlagen`, `Format: 8 Lean-Dateien, 0 Verstoesse`, `Verbotsscan: 8 Lean-Dateien, 0 Treffer`, `Build completed successfully (29 jobs).` (Stand 22.11.2026).

## Anpassen

- `lakefile.toml`: `name` und die Zielnamen ändern, `autoImplicit = false` und `warningAsError = true` behalten.
- `Test.lean`: die Fälle mit den eigenen Anforderungs-Kennungen füllen; `--liste` und die Zusammenfassung behalten.
- `Sprachtest/`: durch die eigenen Module ersetzen; `Sprachtest.lean` importiert sie.
- `Scripts/FormatPruefen.lean` und `Scripts/PruefeVerbot.lean` unverändert übernehmen; sie prüfen die Hausregeln und die verbotenen Beweismittel.
