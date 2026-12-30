-- F-001-A02/A03: own list reversal with involution and length proof.

namespace Sprachtest

universe u

/-- Reverse a list by moving the head behind the reversed tail. -/
def umdrehen {alpha : Type u} : List alpha -> List alpha
  | [] => []
  | x :: xs => umdrehen xs ++ [x]

/-- Reversal distributes over append in the opposite order. -/
theorem umdrehen_append {alpha : Type u} (xs ys : List alpha) :
    umdrehen (xs ++ ys) = umdrehen ys ++ umdrehen xs := by
  induction xs with
  | nil => simp [umdrehen]
  | cons z zs ih => simp [umdrehen, ih, List.append_assoc]

/-- Reversing twice returns the original list. -/
theorem umdrehen_umdrehen {alpha : Type u} (xs : List alpha) : umdrehen (umdrehen xs) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
      simp [umdrehen, umdrehen_append, ih]

/-- Reversal preserves the length. -/
theorem umdrehen_laenge {alpha : Type u} (xs : List alpha) :
    (umdrehen xs).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
      simp [umdrehen, List.length_append, ih]

end Sprachtest
