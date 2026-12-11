-- SPDX-License-Identifier: Apache-2.0
import PairedReports

open PairedReports

namespace Scope3CLI

def scenarios : List (String × Context) :=
  [("continued", continued), ("no-prior-use", noPriorUse), ("declined-continuation", declined),
   ("unknown-use", unknownUse), ("first-used", firstUsed), ("first-not-used", firstNotUsed),
   ("later-comparative", laterComparative)]

def evidenceLabel : Evidence → String
  | .yes => "yes" | .no => "no" | .unknown => "unknown"

def decisionLabel : Decision → String
  | .required => "required" | .optional => "optional" | .notTriggered => "not-triggered"
  | .unknown | .scopeUnknown => "unknown" | .outside => "outside"

def actionLabel : Action → String
  | .pass => "pass" | .fail => "fail" | .unresolved => "unresolved" | .outside => "outside"

def readEvidence : String → Except String Evidence
  | "yes" => .ok .yes | "no" => .ok .no | "unknown" => .ok .unknown
  | x => .error s!"Expected yes, no, or unknown; received {x}."

def readPresentation : String → Except String Bool
  | "shown" => .ok true | "omitted" => .ok false
  | x => .error s!"Expected shown or omitted; received {x}."

def readYear (s : String) : Except String Nat := do
  let some year := s.toNat? | throw s!"Expected a four-digit calendar year; received {s}."
  unless s.length == 4 && year >= 1000 do throw s!"Expected a four-digit calendar year; received {s}."
  return year

structure Options where
  scenario : String := "continued"
  tsv : Bool := false
  search : Bool := false
  all : Bool := false
  showCurrent : Option Bool := none
  showComparative : Option Bool := none
  reportYear : Option Nat := none
  currentYear : Option Nat := none
  comparativeYear : Option Nat := none
  adjust : Context → Context := id

def Options.applyEvidence (o : Options) (key value : String) : Except String Options := do
  let ev ← readEvidence value
  let update ← match key with
    | "--used-relief" => pure fun c : Context => { c with usedRelief := ev }
    | "--continue-relief" => pure fun c => { c with continueRelief := ev }
    | "--material" => pure fun c => { c with material := ev }
    | "--comparative-material" => pure fun c => { c with comparativeMaterial := ev }
    | "--practicable" => pure fun c => { c with practicable := ev }
    | "--other-relief" => pure fun c => { c with otherRelief := ev }
    | "--early-amendments" => pure fun c => { c with earlyAmendments := ev }
    | _ => throw s!"Unknown option {key}."
  return { o with adjust := update ∘ o.adjust }

def parse : List String → Options → Except String Options
  | [], o => .ok o
  | "--search" :: rest, o => parse rest { o with search := true }
  | "--all" :: rest, o => parse rest { o with all := true }
  | "--tsv" :: rest, o => parse rest { o with tsv := true }
  | key :: value :: rest, o => do
    let next ← match key with
      | "--scenario" => pure { o with scenario := value }
      | "--current" => pure { o with showCurrent := some (← readPresentation value) }
      | "--comparative" => pure { o with showComparative := some (← readPresentation value) }
      | "--report-year" => pure { o with reportYear := some (← readYear value) }
      | "--current-year" => pure { o with currentYear := some (← readYear value) }
      | "--comparative-year" => pure { o with comparativeYear := some (← readYear value) }
      | "--first-year" =>
        let y ← readYear value
        pure { o with adjust := fun c => { o.adjust c with firstApplicationYear := y } }
      | _ => o.applyEvidence key value
    parse rest next
  | [key], _ => .error s!"Missing value or unknown option {key}."

def Options.context (o : Options) : Except String Context := do
  let some (_, base) := scenarios.find? (fun (key, _) => key == o.scenario)
    | throw s!"Unknown scenario {o.scenario}. See --help."
  let base := o.adjust base
  let y := o.reportYear.getD base.reportYear
  return { base with reportYear := y, currentYear := o.currentYear.getD y,
                     comparativeYear := o.comparativeYear.getD (y - 1) }

/-- Keep ad hoc evidence runs distinct from the frozen named matrix. -/
def Options.runName (o : Options) (c : Context) : String :=
  if scenarios.contains (o.scenario, c) then o.scenario else o.scenario ++ "+overrides"

def Options.choices (o : Options) : List Presentation :=
  if o.all || o.showCurrent.isSome || o.showComparative.isSome then
    presentations.filter fun p =>
      (o.showCurrent.all (· == p.showCurrent)) && (o.showComparative.all (· == p.showComparative))
  else [currentOnly, neither]

def choiceId (c : Context) (p : Presentation) : String :=
  if p.showComparative then
    if p.showCurrent then "both-shown" else "comparative-only"
  else if c.reportYear == c.firstApplicationYear + 1 then
    if p.showCurrent then "Y2-PAIR-A" else "Y2-PAIR-B"
  else if p.showCurrent then "current-only" else "neither"

def matrixHeader := "scenario\tchoice\tcurrentDecision\tcurrentAction\tcomparativeDecision\tcomparativeAction\toverall"

def matrixRow (name : String) (c : Context) (p : Presentation) : String :=
  let a := assess c p
  String.intercalate "\t"
    [name, choiceId c p, decisionLabel a.current.decision, actionLabel (a.current.action p.showCurrent),
     decisionLabel a.comparative.decision, actionLabel (a.comparative.action p.showComparative),
     actionLabel (outcome c p)]

def matrix : String :=
  String.intercalate "\n" (matrixHeader ::
    scenarios.flatMap (fun (name, c) => presentations.map (matrixRow name c)))

def editionLabel (c : Context) : String :=
  match applicableEdition c with
  | .amendedMandatory => "December 2025 amendments mandatory (S2.C1B); outside this evaluator"
  | .amendedEarly => "December 2025 amendments applied early (S2.C1B); outside this evaluator"
  | .unknown => "unresolved: establish early application of the amendments (S2.C1B)"
  | .original => sourceEdition

def searchLabel (c : Context) : String :=
  match searchPresentations c with
  | .witness p => s!"witness ({choiceId c p})"
  | .allFail => "candidate conflict (every presentation definitely fails)"
  | .unresolved => "unresolved (required scope evidence missing)"
  | .outside => "outside the modeled scope"

private def shown (p : Bool) : String := if p then "shown" else "omitted"

def markdown (name : String) (c : Context) (choices : List Presentation) : String :=
  let origin := if let some base := name.dropSuffix? "+overrides" then
    s!"Base scenario `{base}` with fact overrides; the effective facts are below."
    else s!"Scenario `{name}` with its recorded facts."
  let summary :=
    [s!"**Project reading, pending independent review.** [Evidence and assumptions](./evidence.md)",
     "", s!"{origin} Edition for the supplied facts: {editionLabel c}. Source check: {sourceCutoff}.",
     s!"First application {c.firstApplicationYear}; calendar report {c.reportYear}. Actual first-year C4(b) use: {evidenceLabel c.usedRelief}. C5 continuation: {evidenceLabel c.continueRelief}.",
     s!"Current material: {evidenceLabel c.material}. Comparative material: {evidenceLabel c.comparativeMaterial}. Estimation practicable: {evidenceLabel c.practicable}. Other relief: {evidenceLabel c.otherRelief}. Early application of amendments: {evidenceLabel c.earlyAmendments}.",
     s!"Search across all four presentations: {searchLabel c}.",
     "", "| Choice | Current amount | Current finding | Comparative amount | Comparative finding | Combined |",
     "| --- | --- | --- | --- | --- | --- |"]
  let rows := choices.map fun p =>
    let a := assess c p
    let field := fun (f : Finding) (b : Bool) => s!"{decisionLabel f.decision} / {actionLabel (f.action b)} · {f.reason}"
    s!"| {choiceId c p} | {c.currentYear} {shown p.showCurrent} | {field a.current p.showCurrent} | {c.comparativeYear} {shown p.showComparative} | {field a.comparative p.showComparative} | **{actionLabel (outcome c p)}** |"
  String.intercalate "\n" (summary ++ rows)

def help := String.intercalate "\n"
  ["sh examples/scope3/run.sh [--scenario NAME] [fact overrides] [--all] [--tsv]",
   "sh examples/scope3/run.sh --matrix  (all seven named scenarios × four presentations, TSV)",
   "Scenarios: " ++ String.intercalate ", " (scenarios.map Prod.fst),
   "Facts (yes|no|unknown): --used-relief --continue-relief --material --comparative-material",
   "                        --practicable --other-relief --early-amendments",
   "--search reports only the full four-presentation search (no presentation filters).",
   "Years (YYYY): --first-year --report-year --current-year --comparative-year",
   "Changing the report year also sets the metric years unless explicitly overridden.",
   "Presentation filters (shown|omitted): --current --comparative",
   "The default prints the current-only and neither presentations. --all prints the four combinations.",
   "Results assess presence of one aggregate amount and its comparative; see evidence.md."]

end Scope3CLI

def main (args : List String) : IO UInt32 := do
  if args == ["--help"] then IO.println Scope3CLI.help; return 0
  if args == ["--matrix"] then IO.println Scope3CLI.matrix; return 0
  let result := do
    let o ← Scope3CLI.parse args {}
    let c ← o.context
    let name := o.runName c
    if o.search then
      if o.showCurrent.isSome || o.showComparative.isSome || o.tsv then
        throw "--search always checks all four presentations. Use it without filters or --tsv."
      return s!"Scenario {name}. Edition: {Scope3CLI.editionLabel c}. Search across all four presentations: {Scope3CLI.searchLabel c}."
    if o.tsv then return String.intercalate "\n" (Scope3CLI.matrixHeader :: o.choices.map (Scope3CLI.matrixRow name c))
    return Scope3CLI.markdown name c o.choices
  match result with
  | .ok output => IO.println output; return 0
  | .error message => IO.eprintln message; IO.eprintln "See --help."; return 2
