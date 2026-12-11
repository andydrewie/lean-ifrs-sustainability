-- SPDX-License-Identifier: Apache-2.0
/-! Finite search for a choice that satisfies two Boolean predicates. -/
namespace ReviewLogic

variable {α : Type}

def jointlyPossible (choices : List α) (first second : α → Bool) : Bool :=
  choices.any (fun choice => first choice && second choice)

/-- A positive result has a witness in the supplied list. -/
theorem jointlyPossible_iff (choices : List α) (first second : α → Bool) :
    jointlyPossible choices first second = true ↔
    ∃ x ∈ choices, first x = true ∧ second x = true := by
  simp only [jointlyPossible, List.any_eq_true, Bool.and_eq_true]

/-- A negative result rules out every witness when the list covers the domain. -/
theorem no_solution_iff_of_exhaustive (choices : List α) (first second : α → Bool)
    (exhaustive : ∀ x, x ∈ choices) :
    jointlyPossible choices first second = false ↔
    ¬ ∃ x, first x = true ∧ second x = true := by
  constructor
  · intro absent ⟨x, hx⟩
    have present := (jointlyPossible_iff choices first second).2 ⟨x, exhaustive x, hx⟩
    simp [absent] at present
  · intro absent
    cases h : jointlyPossible choices first second with
    | false => rfl
    | true =>
      obtain ⟨x, _, hx⟩ := (jointlyPossible_iff choices first second).1 h
      exact False.elim (absent ⟨x, hx⟩)

end ReviewLogic
