-- Shared read-only directory walk for the project tooling.

namespace Sprachtest

/-- All Lean source files below `wurzel`, without build and Git directories. -/
def leanDateien (wurzel : System.FilePath) : IO (List System.FilePath) := do
  let pfade <- wurzel.walkDir (enter := fun p => do
    let name := p.fileName.getD ""
    pure (name != ".lake" && name != ".git"))
  pure <| pfade.toList.filter fun p => p.extension == some "lean"

end Sprachtest
