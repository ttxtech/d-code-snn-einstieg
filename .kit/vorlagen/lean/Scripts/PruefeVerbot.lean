-- F-001-A04: scan Lean sources and exit 1 on any forbidden word.

import Sprachtest.Verbot

open Sprachtest.Verbot

/-- Scan a directory and end with 1 if a forbidden word is found. -/
def main (args : List String) : IO UInt32 := do
  let wurzel := System.FilePath.mk (args.headD ".")
  let ergebnis <- scanneProjekt wurzel
  if ergebnis.treffer.isEmpty then
    IO.println s!"Verbotsscan: {ergebnis.dateien} Lean-Dateien, 0 Treffer"
  else
    for t in ergebnis.treffer do
      IO.println s!"{t.datei}:{t.zeile}: {t.wort}"
    IO.println s!"Verbotsscan: {ergebnis.dateien} Lean-Dateien, {ergebnis.treffer.length} Treffer"
  return ergebnisCode ergebnis
