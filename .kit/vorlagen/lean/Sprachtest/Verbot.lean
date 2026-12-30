-- F-001-A04: find forbidden proof shortcuts in Lean sources.

import Sprachtest.Dateien

open Sprachtest

namespace Sprachtest.Verbot

/-- One hit: file, one-based line and the forbidden word. -/
structure Treffer where
  /-- Path of the file that contains the hit. -/
  datei : String
  /-- One-based line number. -/
  zeile : Nat
  /-- The forbidden word that was found. -/
  wort : String
  deriving Repr, BEq

/-- Result of scanning a project tree. -/
structure ScanErgebnis where
  /-- Number of Lean files that were read. -/
  dateien : Nat
  /-- All hits in file order. -/
  treffer : List Treffer
  deriving Repr

/-- The forbidden words, assembled so this file does not match itself. -/
def verboteneWoerter : List String := [
  "so" ++ "rry",
  "ad" ++ "mit",
  "ax" ++ "iom"
]

/-- All hits in one line, one per forbidden word. -/
def trefferInZeile (datei : String) (nummer : Nat) (zeile : String) : List Treffer :=
  verboteneWoerter.filterMap fun wort =>
    if (zeile.splitOn wort).length > 1 then
      some { datei := datei, zeile := nummer, wort := wort }
    else
      none

/-- One hit per forbidden word and line, with one-based line numbers. -/
def trefferIn (datei inhalt : String) : List Treffer :=
  (inhalt.splitOn "\n").zipIdx.flatMap fun (zeile, i) =>
    trefferInZeile datei (i + 1) zeile

/-- Read every Lean file below the root and collect all hits. -/
def scanneProjekt (wurzel : System.FilePath) : IO ScanErgebnis := do
  let dateien <- leanDateien wurzel
  let mut treffer : List Treffer := []
  for datei in dateien do
    let inhalt <- IO.FS.readFile datei
    treffer := treffer ++ trefferIn datei.toString inhalt
  pure { dateien := dateien.length, treffer := treffer }

/-- Exit code of the check: 0 for a clean result, 1 for any hit. -/
def ergebnisCode (ergebnis : ScanErgebnis) : UInt32 :=
  if ergebnis.treffer.isEmpty then 0 else 1

end Sprachtest.Verbot
