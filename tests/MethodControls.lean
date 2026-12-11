-- SPDX-License-Identifier: Apache-2.0
import ReviewLogic

/-! Synthetic calibration fixture. Two labelled lamps are observed at one instant. -/
namespace SyntheticLampPanel

inductive Lamp where
  | left
  | right
  deriving DecidableEq

structure Panel where
  leftLit : Bool
  rightLit : Bool
  deriving DecidableEq

def lit : Lamp → Panel → Bool
  | .left, panel => panel.leftLit
  | .right, panel => panel.rightLit

def dark (lamp : Lamp) (panel : Panel) : Bool := !(lit lamp panel)

def panels : List Panel :=
  [⟨false, false⟩, ⟨false, true⟩, ⟨true, false⟩, ⟨true, true⟩]

theorem panels_exhaustive (panel : Panel) : panel ∈ panels := by
  obtain ⟨left, right⟩ := panel
  cases left <;> cases right <;> decide

/-- On one lamp at one instant, “lit” and “dark” admit no possible panel. -/
theorem same_lamp_no_witness (lamp : Lamp) :
    ¬ ∃ panel, lit lamp panel = true ∧ dark lamp panel = true :=
  (ReviewLogic.no_solution_iff_of_exhaustive panels (lit lamp) (dark lamp)
    panels_exhaustive).1 (by cases lamp <;> decide)

/-- Changing only the second lamp gives a concrete witness. -/
theorem different_lamps_witness :
    ∃ panel ∈ panels, lit .left panel = true ∧ dark .right panel = true :=
  ⟨⟨true, false⟩, by decide, rfl, rfl⟩

theorem different_lamps_search_succeeds :
    ReviewLogic.jointlyPossible panels (lit .left) (dark .right) = true :=
  (ReviewLogic.jointlyPossible_iff panels (lit .left) (dark .right)).2 different_lamps_witness

end SyntheticLampPanel

open SyntheticLampPanel in
def main : IO Unit := do
  IO.println s!"Synthetic lamp states searched: {panels.length}"
  IO.println s!"Left lit and left dark at the same instant: {ReviewLogic.jointlyPossible panels (lit .left) (dark .left)}"
  IO.println s!"Left lit and right dark at the same instant: {ReviewLogic.jointlyPossible panels (lit .left) (dark .right)}"
