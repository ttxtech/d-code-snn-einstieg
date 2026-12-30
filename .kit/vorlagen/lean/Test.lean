-- Test driver: lists and runs the acceptance checks.

import Sprachtest

open Sprachtest
open Sprachtest.Verbot

/-- One acceptance check with its requirement id and a short name. -/
structure Fall where
  /-- Requirement id such as `F-001-A01`. -/
  kennung : String
  /-- Short check name, unique inside the requirement. -/
  name : String
  /-- The check itself; `true` means passed. -/
  lauf : IO Bool

/-- The closed form of `summe`, referenced so the tests need the proof. -/
theorem formelA01 (n : Nat) : 2 * summe n = n * (n + 1) := summe_formel n

#eval summe 5 -- erwartet: 15
#eval summe 10 -- erwartet: 55

/-- The involution of `umdrehen`, referenced so the tests need the proof. -/
theorem involutionA02 (xs : List Nat) : umdrehen (umdrehen xs) = xs :=
  umdrehen_umdrehen xs

/-- The length statement, referenced so the tests need the proof. -/
theorem laengeA03 (xs : List Nat) : (umdrehen xs).length = xs.length :=
  umdrehen_laenge xs

/-- Check that a sample text yields exactly one hit for `wort` on line 1. -/
def scannt (inhalt wort : String) : Bool :=
  match trefferIn "probe.lean" inhalt with
  | [t] => t.zeile == 1 && t.wort == wort
  | _ => false

#eval umdrehen [1, 2, 3] -- erwartet: [3, 2, 1]

/-- All acceptance checks in execution order. -/
def faelle : List Fall := [
  Fall.mk "F-001-A01" "summe-null" (pure (summe 0 == 0)),
  Fall.mk "F-001-A01" "summe-eins" (pure (summe 1 == 1)),
  Fall.mk "F-001-A01" "summe-viele" (pure (summe 10 == 55)),
  Fall.mk "F-001-A01" "formel-beweis" (do
    let _ := formelA01 0
    let _ := formelA01 7
    pure true),
  Fall.mk "F-001-A02" "umdrehen-leer" (pure (umdrehen ([] : List Nat) == [])),
  Fall.mk "F-001-A02" "umdrehen-eins" (pure (umdrehen [7] == [7])),
  Fall.mk "F-001-A02" "umdrehen-viele" (pure (umdrehen [1, 2, 3, 4] == [4, 3, 2, 1])),
  Fall.mk "F-001-A02" "involution-beweis" (do
    let _ := involutionA02 []
    let _ := involutionA02 [5]
    let _ := involutionA02 [1, 2, 3]
    pure true),
  Fall.mk "F-001-A03" "laenge-leer" (pure ((umdrehen ([] : List Nat)).length == 0)),
  Fall.mk "F-001-A03" "laenge-eins" (pure ((umdrehen [7]).length == 1)),
  Fall.mk "F-001-A03" "laenge-viele" (pure ((umdrehen [1, 2, 3, 4]).length == 4)),
  Fall.mk "F-001-A03" "laengen-beweis" (do
    let _ := laengeA03 []
    let _ := laengeA03 [5]
    let _ := laengeA03 [1, 2, 3]
    pure true),
  Fall.mk "F-001-A04" "scan-sauber" (pure ((trefferIn "sauber.lean" "def x := 1\n").isEmpty)),
  Fall.mk "F-001-A04" "scan-fund-1" (pure (scannt ("x := " ++ "so" ++ "rry") ("so" ++ "rry"))),
  Fall.mk "F-001-A04" "scan-fund-2" (pure (scannt ("x := " ++ "ad" ++ "mit") ("ad" ++ "mit"))),
  Fall.mk "F-001-A04" "scan-fund-3" (pure (scannt ("x := " ++ "ax" ++ "iom") ("ax" ++ "iom"))),
  Fall.mk "F-001-A04" "scan-fund-mehrfach" (do
    let inhalt := ("so" ++ "rry") ++ " " ++ ("ad" ++ "mit") ++ "\n\nx\n"
    pure ((trefferIn "probe.lean" inhalt).length == 2)),
  Fall.mk "F-001-A04" "scan-zeile" (do
    let ts := trefferIn "probe.lean" ("x\n" ++ ("ax" ++ "iom") ++ "\n")
    match ts with
    | [t] => pure (t.zeile == 2)
    | _ => pure false),
  Fall.mk "F-001-A04" "projekt-sauber" (do
    let ergebnis <- scanneProjekt (System.FilePath.mk ".")
    pure (ergebnis.dateien > 0 && ergebnis.treffer.isEmpty)),
  Fall.mk "F-001-A04" "projekt-dateien" (do
    let dateien <- leanDateien (System.FilePath.mk ".")
    let namen := dateien.filterMap fun p => p.fileName
    pure (namen.contains "Test.lean" && namen.contains "Summe.lean"
      && namen.contains "Verbot.lean")),
  Fall.mk "F-001-A04" "script-code" (do
    let sauber : ScanErgebnis := { dateien := 1, treffer := [] }
    let fund : ScanErgebnis :=
      { dateien := 1, treffer := [Treffer.mk "x.lean" 1 ("so" ++ "rry")] }
    pure (ergebnisCode sauber == 0 && ergebnisCode fund == 1)),
  Fall.mk "F-001-A05" "eval-umkehr"
    (pure (umdrehen [1, 2, 3] == [3, 2, 1] && umdrehen ([] : List Nat) == [])),
  Fall.mk "F-001-A05" "eval-summe" (pure (summe 5 == 15 && summe 100 == 5050))
]

/-- List the checks (`--liste`) or run them and print one summary line. -/
def main (args : List String) : IO UInt32 := do
  if args.contains "--liste" then
    for f in faelle do
      IO.println s!"{f.kennung} {f.name}"
    return 0
  let mut gesamt := 0
  let mut bestanden := 0
  for f in faelle do
    gesamt := gesamt + 1
    if <- f.lauf then
      bestanden := bestanden + 1
      IO.println s!"PASS {f.kennung} {f.name}"
    else
      IO.println s!"FAIL {f.kennung} {f.name}"
  let fehlgeschlagen := gesamt - bestanden
  IO.println s!"Ergebnis: {gesamt} Tests, {bestanden} bestanden, {fehlgeschlagen} fehlgeschlagen"
  if gesamt == 0 then
    return 1
  else if fehlgeschlagen == 0 then
    return 0
  else
    return 1
