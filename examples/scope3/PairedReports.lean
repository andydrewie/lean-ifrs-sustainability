-- SPDX-License-Identifier: Apache-2.0
import ReviewLogic

/-! An independent reading for a single aggregate Scope 3 amount in a calendar-year
manufacturer's report. The source map, scope and review status are in evidence.md.
These definitions evaluate report inputs; substantive accounting judgments remain inputs. -/
namespace PairedReports

inductive Evidence where
  | yes | no | unknown
  deriving DecidableEq, Repr

structure Context where
  reportYear : Nat := 2026
  currentYear : Nat := 2026
  comparativeYear : Nat := 2025
  firstApplicationYear : Nat := 2025
  /-- Actual use of S2.C4(b) for this amount during the first annual period. -/
  usedRelief : Evidence := .yes
  /-- Decision to continue that relief for the corresponding comparative under C5. -/
  continueRelief : Evidence := .yes
  /-- Materiality conclusions for the respective information in the report. -/
  material : Evidence := .yes
  comparativeMaterial : Evidence := .yes
  practicable : Evidence := .yes
  otherRelief : Evidence := .no
  earlyAmendments : Evidence := .no
  deriving DecidableEq, Repr

def sourceEdition := "June 2023 as issued"
def sourceCutoff := "2026-12-11"
def continued : Context := {}
def noPriorUse : Context := { continued with usedRelief := .no }
def declined : Context := { continued with continueRelief := .no }
def unknownUse : Context := { continued with usedRelief := .unknown }
def firstUsed : Context := { continued with reportYear := 2025, currentYear := 2025, comparativeYear := 2024 }
def firstNotUsed : Context := { firstUsed with usedRelief := .no }
def laterComparative : Context := { continued with firstApplicationYear := 2024 }

structure Presentation where
  showCurrent : Bool
  showComparative : Bool
  deriving DecidableEq, Repr

def currentOnly : Presentation := ⟨true, false⟩
def neither : Presentation := ⟨false, false⟩
def bothShown : Presentation := ⟨true, true⟩
def comparativeOnly : Presentation := ⟨false, true⟩
def presentations := [currentOnly, neither, bothShown, comparativeOnly]

inductive Decision where
  | required | optional | notTriggered
  /-- Either required or optional, depending on a missing piece of evidence. -/
  | unknown
  /-- Unknown applicability of the supported branch, or a known unsupported branch. -/
  | scopeUnknown | outside
  deriving DecidableEq, Repr

structure Finding where
  decision : Decision
  reason : String
  deriving DecidableEq, Repr

inductive Action where
  | pass | fail | unresolved | outside
  deriving DecidableEq, Repr

/-- A missing election record can affect whether omission works. Supplying an amount
works under either relief choice. An unassessed edition/exception is different. -/
def Finding.action (f : Finding) (shown : Bool) : Action :=
  match f.decision with
  | .required => if shown then .pass else .fail
  | .optional | .notTriggered => .pass
  | .unknown => if shown then .pass else .unresolved
  | .scopeUnknown => .unresolved
  | .outside => .outside

def combine : Action → Action → Action
  | .fail, _ | _, .fail => .fail
  | .outside, _ | _, .outside => .outside
  | .unresolved, _ | _, .unresolved => .unresolved
  | .pass, .pass => .pass

inductive Edition where
  | original | amendedEarly | amendedMandatory | unknown
  deriving DecidableEq, Repr

/-- S2.C1B uses annual-period start and early application. This project assumes
a 1 January start. C1 initial-adoption and report-data validation are separate. -/
def applicableEdition (c : Context) : Edition :=
  if c.reportYear >= 2027 then .amendedMandatory
  else match c.earlyAmendments with
    | .yes => .amendedEarly | .no => .original | .unknown => .unknown

/-- C1/C1B edition and input gates. This review only evaluates the as-issued
international baseline, ordinary aggregate amounts and immediately preceding annual periods. -/
def scopeFinding (c : Context) : Option Finding := Id.run do
  if c.currentYear != c.reportYear || c.comparativeYear + 1 != c.reportYear then
    return some ⟨.outside, "Period inputs do not name the current and immediately preceding years"⟩
  if c.reportYear < c.firstApplicationYear then
    return some ⟨.outside, "Report precedes the entity's first application"⟩
  if c.firstApplicationYear < 2024 then
    return some ⟨.outside, "S2.C1: early initial application requires a separate review"⟩
  match applicableEdition c with
  | .amendedMandatory => return some ⟨.outside, "S2.C1B: amended edition is mandatory for this annual start"⟩
  | .amendedEarly => return some ⟨.outside, "S2.C1B: amendments applied early; review the amended edition"⟩
  | .unknown => return some ⟨.scopeUnknown, "S2.C1B: establish the edition used"⟩
  | .original => pure ()
  if c.otherRelief == .yes then
    return some ⟨.outside, "Assess the identified additional relief or exception"⟩
  if c.otherRelief == .unknown then
    return some ⟨.scopeUnknown, "Establish whether another relief or exception applies"⟩
  if c.practicable == .no then
    return some ⟨.outside, "S2.B57: assess reasonable efforts and alternative disclosures"⟩
  if c.practicable == .unknown then
    return some ⟨.scopeUnknown, "S2.B57: practicability of the estimate is unverified"⟩
  return none

private def currentFinding (c : Context) : Finding := Id.run do
  if c.material == .no then
    return ⟨.optional, "S1.B25: current amount assessed as immaterial"⟩
  if c.reportYear == c.firstApplicationYear then
    match c.usedRelief with
    | .yes => return ⟨.optional, "S2.C4(b): first-period relief used"⟩
    | .unknown => return ⟨.unknown, "S2.C4(b): first-period use unverified; confirm materiality if no relief"⟩
    | .no => pure ()
  if c.material == .unknown then
    return ⟨.unknown, "S1.17/B25: establish current materiality"⟩
  return ⟨.required, "S2.29(a)(i)(3): material current Scope 3 amount"⟩

private def comparativeFinding (c : Context) (p : Presentation) : Finding := Id.run do
  if c.reportYear == c.firstApplicationYear then
    return ⟨.optional, "S2.C3: comparative precedes initial application"⟩
  if !p.showCurrent then
    return ⟨.notTriggered, "S1.70/B49: no current amount presented to compare"⟩
  if c.comparativeMaterial == .no then
    return ⟨.optional, "S1.B25: comparative information assessed as immaterial"⟩
  if c.comparativeYear == c.firstApplicationYear then
    match c.usedRelief, c.continueRelief with
    | .yes, .yes => return ⟨.optional, "S2.C5: C4(b) use established and continued for this comparative"⟩
    | .no, _ | _, .no => pure ()
    | _, _ => return ⟨.unknown, "S2.C5: establish prior C4(b) use and continuation; confirm materiality if no relief"⟩
  if c.comparativeMaterial == .unknown then
    return ⟨.unknown, "S1.17/B25: establish comparative materiality"⟩
  return ⟨.required, "S1.70/B49: comparative for a disclosed current amount, no applicable C5 relief"⟩

structure Assessment where
  current : Finding
  comparative : Finding
  deriving DecidableEq, Repr

def assess (c : Context) (p : Presentation) : Assessment :=
  match scopeFinding c with
  | some f => ⟨f, f⟩
  | none => ⟨currentFinding c, comparativeFinding c p⟩

def outcome (c : Context) (p : Presentation) : Action :=
  let a := assess c p
  combine (a.current.action p.showCurrent) (a.comparative.action p.showComparative)

/-- The search and the CLI share the same two field findings. -/
def hasPassingChoice (c : Context) (choices : List Presentation) : Bool :=
  ReviewLogic.jointlyPossible choices
    (fun p => (assess c p).current.action p.showCurrent == .pass)
    (fun p => (assess c p).comparative.action p.showComparative == .pass)

theorem presentations_exhaustive (p : Presentation) : p ∈ presentations := by
  obtain ⟨x, y⟩ := p
  cases x <;> cases y <;> decide

private theorem shown_action_never_fails (f : Finding) : f.action true ≠ .fail := by
  obtain ⟨d, reason⟩ := f
  cases d <;> simp [Finding.action]

private theorem combine_nonfailure {a b : Action} (ha : a ≠ .fail) (hb : b ≠ .fail) :
    combine a b ≠ .fail := by
  cases a <;> cases b <;> simp_all [combine]

/-- Showing both amounts cannot violate the two modeled presence tests. Missing
scope evidence or an unmodeled edition can still prevent a passing result. -/
theorem both_shown_never_fails (c : Context) : outcome c bothShown ≠ .fail :=
  combine_nonfailure (shown_action_never_fails _) (shown_action_never_fails _)

inductive SearchResult where
  | witness (choice : Presentation)
  | allFail | unresolved | outside
  deriving DecidableEq, Repr

/-- Search the entire nonempty domain. A candidate conflict requires a definite
failure for every presentation. Missing evidence and unsupported branches stay visible. -/
def searchPresentations (c : Context) : SearchResult :=
  match presentations.find? (fun p => outcome c p == .pass) with
  | some p => .witness p
  | none =>
    if presentations.all (fun p => outcome c p == .fail) then .allFail
    else if presentations.any (fun p => outcome c p == .unresolved) then .unresolved
    else .outside

theorem candidate_conflict_requires_all_fail (c : Context)
    (h : searchPresentations c = .allFail) : ∀ p, outcome c p = .fail := by
  unfold searchPresentations at h
  split at h
  · contradiction
  · split at h
    · rename_i allFail
      intro p
      exact beq_iff_eq.mp ((List.all_eq_true.mp allFail) p (presentations_exhaustive p))
    · split at h <;> contradiction

theorem no_candidate_conflict_in_presence_model (c : Context) :
    searchPresentations c ≠ .allFail :=
  fun h => both_shown_never_fails c (candidate_conflict_requires_all_fail c h bothShown)

theorem search_controls :
    searchPresentations continued = .witness currentOnly ∧
    searchPresentations declined = .witness bothShown ∧
    searchPresentations unknownUse = .witness bothShown ∧
    searchPresentations { continued with earlyAmendments := .unknown } = .unresolved ∧
    searchPresentations { continued with earlyAmendments := .yes } = .outside := by decide

theorem continued_all_presentations (current comparative : Bool) :
    outcome continued ⟨current, comparative⟩ = (if current then .pass else .fail) := by
  cases current <;> cases comparative <;> decide

theorem no_prior_use_all_presentations (current comparative : Bool) :
    outcome noPriorUse ⟨current, comparative⟩ = (if current && comparative then .pass else .fail) := by
  cases current <;> cases comparative <;> decide

theorem declined_all_presentations (current comparative : Bool) :
    outcome declined ⟨current, comparative⟩ = (if current && comparative then .pass else .fail) := by
  cases current <;> cases comparative <;> decide

theorem real_case_witness :
    hasPassingChoice continued [currentOnly] = true ∧ outcome continued currentOnly = .pass ∧
    (assess continued currentOnly).comparative.decision = .optional ∧
    outcome continued neither = .fail ∧ (assess continued neither).comparative.decision = .notTriggered := by decide

theorem alternative_witness :
    outcome noPriorUse currentOnly = .fail ∧ outcome declined currentOnly = .fail ∧
    hasPassingChoice noPriorUse [bothShown] = true ∧ hasPassingChoice declined [bothShown] = true := by decide

theorem first_year_used :
    (assess firstUsed neither).current.decision = .optional ∧
    (assess firstUsed neither).comparative.decision = .optional ∧ outcome firstUsed neither = .pass := by decide

theorem first_year_not_used :
    (assess firstNotUsed neither).current.decision = .required ∧
    (assess firstNotUsed neither).comparative.decision = .optional ∧ outcome firstNotUsed neither = .fail ∧
    outcome firstNotUsed currentOnly = .pass := by decide

theorem unknown_use_omission :
    (assess unknownUse currentOnly).current.decision = .required ∧
    (assess unknownUse currentOnly).comparative.decision = .unknown ∧
    outcome unknownUse currentOnly = .unresolved ∧ outcome unknownUse bothShown = .pass ∧
    outcome unknownUse neither = .fail := by decide

theorem declined_makes_prior_use_irrelevant (use : Evidence) (p : Presentation) :
    assess { declined with usedRelief := use } p = assess declined p := by
  obtain ⟨x, y⟩ := p
  cases use <;> cases x <;> cases y <;> decide

theorem no_use_makes_continuation_irrelevant (continueChoice : Evidence) (p : Presentation) :
    assess { noPriorUse with continueRelief := continueChoice } p = assess noPriorUse p := by
  obtain ⟨x, y⟩ := p
  cases continueChoice <;> cases x <;> cases y <;> decide

theorem known_failure_survives_unknown (other : Action) :
    combine .fail other = .fail ∧ combine other .fail = .fail := by cases other <;> decide

theorem later_comparative_requires_own_basis :
    (assess laterComparative currentOnly).comparative.decision = .required ∧
    outcome laterComparative currentOnly = .fail ∧ outcome laterComparative bothShown = .pass := by decide

theorem edition_controls :
    applicableEdition continued = .original ∧ outcome continued bothShown = .pass ∧
    applicableEdition { continued with earlyAmendments := .yes } = .amendedEarly ∧
    applicableEdition { continued with earlyAmendments := .unknown } = .unknown ∧
    applicableEdition { continued with reportYear := 2027, currentYear := 2027, comparativeYear := 2026 } = .amendedMandatory ∧
    outcome { continued with earlyAmendments := .yes } bothShown = .outside ∧
    outcome { continued with earlyAmendments := .unknown } bothShown = .unresolved ∧
    outcome { continued with reportYear := 2027, currentYear := 2027, comparativeYear := 2026 } bothShown = .outside := by decide

theorem absence_of_trigger_is_separate_from_current_duty :
    (assess noPriorUse neither).comparative.decision = .notTriggered ∧
    (assess noPriorUse neither).current.action false = .fail := by decide

theorem voluntary_current_can_trigger_comparative :
    outcome { noPriorUse with material := .no } neither = .pass ∧
    outcome { noPriorUse with material := .no } currentOnly = .fail := by decide

end PairedReports
