-- F-001-A01: sum of 0..n and its closed form, proved without Mathlib.

namespace Sprachtest

/-- Sum of all natural numbers from `0` to `n` inclusive. -/
def summe : Nat -> Nat
  | 0 => 0
  | n + 1 => summe n + (n + 1)

/-- Twice the sum equals `n * (n + 1)`. -/
theorem summe_formel (n : Nat) : 2 * summe n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      simp only [summe]
      rw [Nat.mul_add, ih]
      calc
        n * (n + 1) + 2 * (n + 1) = (n + 2) * (n + 1) :=
          (Nat.add_mul n 2 (n + 1)).symm
        _ = (n + 1) * (n + 2) := Nat.mul_comm (n + 2) (n + 1)

end Sprachtest
