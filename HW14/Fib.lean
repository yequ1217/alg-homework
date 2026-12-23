-- HW14: Fibonacci in Lean 4

def fib : Nat -> Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fib (n + 1) + fib n

theorem fib_zero : fib 0 = 0 := rfl
theorem fib_one : fib 1 = 1 := rfl

theorem fib_two : fib 2 = 1 := by
  simp [fib]

theorem fib_add_two (n : Nat) : fib (n + 2) = fib (n + 1) + fib n := by
  rfl

theorem fib_pos : (n : Nat) -> 0 < n -> 0 < fib n
  | 0, h => by cases h
  | 1, _ => by simp [fib]
  | n + 2, _ => by
    have h1 : 0 < fib (n + 1) := fib_pos (n + 1) (Nat.succ_pos n)
    simp [fib]
    exact Nat.lt_of_lt_of_le h1 (Nat.le_add_right _ _)

#eval fib 10
#check fib_add_two
#check fib_pos
