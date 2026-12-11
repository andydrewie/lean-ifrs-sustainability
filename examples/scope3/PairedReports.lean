-- SPDX-License-Identifier: Apache-2.0
import ReviewLogic

/-! A reviewer supplies two independent verdicts for each of two report choices. -/
namespace PairedReports

inductive Choice where
  | discloseCurrent
  | omitCurrent
  deriving DecidableEq, Repr

def Choice.id : Choice → String
  | .discloseCurrent => "Y2-PAIR-A"
  | .omitCurrent => "Y2-PAIR-B"

structure ReportFacts where
  reportYear : Nat
  currentYear : Nat
  comparativeYear : Nat
  currentDisclosed : Bool
  comparativeDisclosed : Bool
  deriving DecidableEq, Repr

def facts : Choice → ReportFacts
  | .discloseCurrent => ⟨2026, 2026, 2025, true, false⟩
  | .omitCurrent => ⟨2026, 2026, 2025, false, false⟩

theorem only_current_changes :
    facts .omitCurrent = { facts .discloseCurrent with currentDisclosed := false } ∧
    (facts .discloseCurrent).currentDisclosed = true := by decide

structure Verdicts where
  currentAccepted : Bool
  comparativeAccepted : Bool
  deriving Repr

abbrev Review := Choice → Verdicts

/-- The two predicates come entirely from the supplied review. -/
def compatible (review : Review) (choices : List Choice) : Bool :=
  ReviewLogic.jointlyPossible choices (fun c => (review c).currentAccepted) (fun c => (review c).comparativeAccepted)

theorem reversal_iff (review : Review) :
    (compatible review [.discloseCurrent] = true ∧ compatible review [.omitCurrent] = false) ↔
    ((review .discloseCurrent).currentAccepted = true ∧ (review .discloseCurrent).comparativeAccepted = true) ∧
    ((review .omitCurrent).currentAccepted = false ∨ (review .omitCurrent).comparativeAccepted = false) := by
  cases h : (review .omitCurrent).currentAccepted <;> simp [compatible, ReviewLogic.jointlyPossible, h]

def pair : List Choice := [.discloseCurrent, .omitCurrent]

/-- The search covers both named choices in this comparison. -/
theorem neither_choice_works_iff (review : Review) :
    compatible review pair = false ↔ ¬ ∃ c, (review c).currentAccepted = true ∧ (review c).comparativeAccepted = true :=
  ReviewLogic.no_solution_iff_of_exhaustive pair _ _ (fun c => by cases c <;> decide)

/-- Treatment of one amount under a supplied reading. -/
inductive Treatment where
  | mustPresent
  | mayOmit

def Treatment.accepts : Treatment → Bool → Bool
  | .mustPresent, present => present
  | .mayOmit, _ => true

structure FieldTreatments where
  current : Treatment
  comparative : Treatment

def FieldTreatments.evaluate (rule : FieldTreatments) (current comparative : Bool) : Verdicts :=
  ⟨rule.current.accepts current, rule.comparative.accepts comparative⟩

/-- Project reading of the single fact pattern in evidence.md, pending
independent review. These two treatments are the editorial inputs. -/
def projectTreatments : FieldTreatments := ⟨.mustPresent, .mayOmit⟩

def projectReading (choice : Choice) : Verdicts :=
  let report := facts choice
  projectTreatments.evaluate report.currentDisclosed report.comparativeDisclosed

/-- Across all four presentations, the comparative can be omitted or supplied.
The two tests are satisfied together exactly when the 2026 amount is present. -/
theorem project_all_presentations (current comparative : Bool) :
    let v := projectTreatments.evaluate current comparative
    v.comparativeAccepted = true ∧
      (ReviewLogic.jointlyPossible [v] Verdicts.currentAccepted Verdicts.comparativeAccepted = true ↔
        current = true) := by
  cases current <;> cases comparative <;> decide

theorem project_compatible_witnesses :
    (projectTreatments.evaluate true false).currentAccepted = true ∧
    (projectTreatments.evaluate true false).comparativeAccepted = true ∧
    (projectTreatments.evaluate true true).currentAccepted = true ∧
    (projectTreatments.evaluate true true).comparativeAccepted = true := by decide

theorem project_reading_inputs :
    (projectReading .discloseCurrent).currentAccepted = true ∧
    (projectReading .discloseCurrent).comparativeAccepted = true ∧
    (projectReading .omitCurrent).currentAccepted = false ∧
    (projectReading .omitCurrent).comparativeAccepted = true := by decide

theorem example_reversal :
    compatible projectReading [.discloseCurrent] = true ∧
    compatible projectReading [.omitCurrent] = false := by decide

private def verdict (flag : Bool) : String := if flag then "yes" else "no"
private def disclosure (flag : Bool) : String := if flag then "disclosed" else "omitted"

def table (review : Review) : String :=
  let header := ["| Choice | Report year | Current figure | Comparative figure | Current test | Comparative test | Meets both |",
                 "| --- | --- | --- | --- | --- | --- | --- |"]
  let rows := pair.map fun c =>
    let f := facts c
    let v := review c
    s!"| {c.id} | {f.reportYear} | {f.currentYear} {disclosure f.currentDisclosed} | {f.comparativeYear} {disclosure f.comparativeDisclosed} | {verdict v.currentAccepted} | {verdict v.comparativeAccepted} | {verdict (compatible review [c])} |"
  String.intercalate "\n" (header ++ rows)

private def parseVerdict : String → Option Bool
  | "yes" => some true
  | "no" => some false
  | _ => none

def readInputs : List String → Option Review
  | [] => some projectReading
  | [a, b, c, d] => do
    let a ← parseVerdict a
    let b ← parseVerdict b
    let c ← parseVerdict c
    let d ← parseVerdict d
    return fun
      | .discloseCurrent => ⟨a, b⟩
      | .omitCurrent => ⟨c, d⟩
  | _ => none

end PairedReports

def main (args : List String) : IO UInt32 := do
  match PairedReports.readInputs args with
  | some review =>
    if args.isEmpty then
      IO.println "**Project reading, pending independent review.** [Evidence and assumptions](./evidence.md)"
    else
      IO.println "**Reviewer-supplied inputs.**"
    IO.println ""
    IO.println (PairedReports.table review)
    return 0
  | none =>
    IO.eprintln "Supply four yes/no verdicts in order: A current, A comparative, B current, B comparative. Omit arguments for the project reading."
    return 2
