-- House style gate: ASCII, LF, final newline, no tabs, no trailing space.

import Sprachtest.Dateien

open Sprachtest

namespace FormatPruefen

/-- White-space findings for one source line. -/
def zeilenFehler (datei : String) (nummer : Nat) (zeile : String) : List String :=
  let mitTab :=
    if (zeile.splitOn "\t").length > 1 then
      [s!"{datei}:{nummer}: Tabulator"]
    else
      []
  let mitLeerraum :=
    if zeile.endsWith " " || zeile.endsWith "\t" then
      [s!"{datei}:{nummer}: Leerraum am Zeilenende"]
    else
      []
  mitTab ++ mitLeerraum

/-- All house-style findings for one source file. -/
def inhaltFehler (datei inhalt : String) : List String :=
  let crlf :=
    if (inhalt.splitOn "\r").length > 1 then [s!"{datei}: CRLF statt LF"] else []
  let ascii :=
    if inhalt.toList.all (fun c => c.toNat < 128) then
      []
    else
      [s!"{datei}: Nicht-ASCII-Zeichen"]
  let ende :=
    if inhalt.endsWith "\n" then [] else [s!"{datei}: Kein Zeilenende am Dateiende"]
  let zeilen := (inhalt.splitOn "\n").zipIdx.flatMap fun (zeile, i) =>
    zeilenFehler datei (i + 1) zeile
  crlf ++ ascii ++ ende ++ zeilen

end FormatPruefen

open FormatPruefen

/-- Check every Lean file below the given directory; exit 1 on any finding. -/
def main (args : List String) : IO UInt32 := do
  let wurzel := System.FilePath.mk (args.headD ".")
  let dateien <- leanDateien wurzel
  if dateien.isEmpty then
    IO.println "Format: keine Lean-Dateien gefunden"
    return 1
  let mut fehler : List String := []
  for datei in dateien do
    let inhalt <- IO.FS.readFile datei
    fehler := fehler ++ inhaltFehler datei.toString inhalt
  if fehler.isEmpty then
    IO.println s!"Format: {dateien.length} Lean-Dateien, 0 Verstoesse"
    return 0
  for f in fehler do
    IO.println f
  IO.println s!"Format: {dateien.length} Lean-Dateien, {fehler.length} Verstoesse"
  return 1
