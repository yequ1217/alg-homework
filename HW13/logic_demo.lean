-- HW13: minilib/Logic 風格的基礎命題證明範例

theorem and_swap (P Q : Prop) : P ∧ Q -> Q ∧ P := by
  intro h
  cases h with
  | intro hp hq =>
    constructor
    · exact hq
    · exact hp

theorem or_swap (P Q : Prop) : P ∨ Q -> Q ∨ P := by
  intro h
  cases h with
  | inl hp =>
    right
    exact hp
  | inr hq =>
    left
    exact hq

theorem imp_trans (P Q R : Prop) : (P -> Q) -> (Q -> R) -> (P -> R) := by
  intro hpq hqr hp
  apply hqr
  apply hpq
  exact hp

#check and_swap
#check or_swap
#check imp_trans
