# Scope 3 investigation register

**One reporting question, two interactions examined.** A calendar-year manufacturer first applied IFRS S1/S2 in 2025 and used Scope 3 relief. In the 2026 report, can it satisfy the current-amount duty and the comparative duty together? We selected this question because the **same 2025 emissions** change reporting role between the two reports. The investigation tests a project interpretation as of **11 December 2026**. Independent practitioner review is open.

| Record | Apparent tension | What the investigation found |
| --- | --- | --- |
| **I-01 · current metric and first application** | S2.29(a)(i)(3) calls for the Scope 3 metric. C4(b) permits first-year relief. Could the manufacturer omit the current amount again in 2026? | **First-year exception; second-year omission fails.** In 2025 the election can cover the current amount. In 2026 the new current amount is outside that election. With material emissions, practicable measurement and the other case premises, each presentation omitting 2026 fails the current duty. S2.C3 separately addresses pre-adoption comparatives. |
| **I-02 · current disclosure and prior comparative** | S1.70 ordinarily calls for the preceding-period amount when the current amount is disclosed. Must the company now reconstruct the 2025 amount it previously omitted? | **Compatible through a comparative exception.** S2.C5 permits continuation for the comparative corresponding to actual first-year use. Showing 2026 and omitting 2025 is a witness. Showing both also works. The project rejects the candidate conflict on these facts. |

**Edition gate for both records.** The June 2023 issuance is the baseline. S2.C1B applies the December 2025 amendments for annual periods beginning on or after 1 January 2027, with early application permitted. No early application in the pilot means the 2026 *required* edition governs. The published change to C4(b)’s financed-emissions cross-reference does not alter this manufacturer’s result. [Dated source comparison and provision-by-provision trace](evidence.md)

We followed the references governing this metric, confined the search to the as-issued reporting entity and the two annual amount fields, and varied one relevant condition at a time. The two records above share provisions. The case matrix tests their boundaries; its seven named fact patterns and 28 presentation rows are controls for the same two interactions.

## Controls that distinguish the explanations

Hold the same entity, measure, report period and assumptions fixed unless a row says otherwise. “Show” means that the figure is present; accuracy, completeness of the inventory and accompanying disclosures are separate questions.

| Control | Presentation | Result and explanation |
| --- | --- | --- |
| Baseline | Show 2026; omit 2025 | **Compatible**. S1.70 is engaged; actual 2025 use and continuation allow the corresponding comparative omission. |
| Change only the presentation | Omit both | **Reporting failure**. S2.29’s current duty fails. With no current figure shown, S1.70’s numeric comparative trigger is inactive. |
| Change only prior use | Show 2026; omit 2025 | **Reporting failure**. Holding the intent to continue fixed cannot create first-year eligibility. The comparative is due. Showing both supplies a witness. |
| Change only continuation | Show 2026; omit 2025 | **Reporting failure**. Eligible first-year use does not itself continue the relief. |
| Evidence of 2025 use missing | Show 2026; omit 2025 | **Insufficient evidence**. The fact needed to decide C5 eligibility is missing. Showing both would satisfy the two numeric tests under either history. |
| Change only the first-application year to 2024 | 2026 report; show 2026 and omit 2025 | **Reporting failure**. The 2025 comparative is no longer the first-year information. Holding the 2026 edition and presentation fixed isolates the C5 condition. |

The [28-row matrix](scenario-matrix.tsv) contains four choices for each of the seven named contexts. The public runner prints both field-level reasons and the combined result. Use the commands and theorem index in the [case guide](README.md) to repeat an individual row or inspect the executable matrix. [Published default output](sample-output.md)

## What was searched?

Each presentation is a pair of independent presence flags for the **same entity’s aggregate Scope 3 amount** in the current period and its immediate predecessor. The four pairs exhaust that representation. Two field checks can be jointly satisfied by a single witness. Failure of one pair identifies a reporting choice that misses a duty. A conflict would require every admissible pair to fail on the same known facts. An unknown fact is a reason to request evidence. If two defensible readings give different answers on the same facts, record the readings separately for interpretation review; this investigation encodes one reading.

The Lean theorem [`no_candidate_conflict_in_presence_model`](PairedReports.lean#L210) establishes the model’s expressive limit. The IFRS rules used here permit or require presence. They introduce no ban on presenting a valid amount. A separate synthetic test uses the same lamp at the same instant to demonstrate genuinely inconsistent predicates and changes the second lamp to demonstrate compatibility. It exercises the search library and contributes zero IFRS findings. [Synthetic controls and proof](../../tests/README.md)

## How the counts work

| Unit | Extent in this revision |
| --- | --- |
| Navigation | 300 numbered June 2023 paragraph addresses plus two glossaries. |
| Implemented presentation rules | Five operative provisions: S2.29(a)(i)(3), C3, C4(b), C5 and S1.70. Effective dates, materiality and scope premises are identified separately in the evidence trace. This counts distinct provision references used for duties or exceptions, not the number of obligations in the Standards. |
| Investigated interactions | Two, I-01 and I-02 above, within one worked question. Each has a reconciliation. |
| Checked outcomes for the 2026 baseline | Two compatible presentations and two failures of the current-amount duty. Zero mutually unsatisfiable sets of IFRS requirements identified in these records. |
| Independent interpretation reviews | Zero completed. Lean verification and the project's own source checks are separately reproducible. |
| Beyond the model | Narrative comparatives, the amount or quality of the emissions estimate, wider disclosure duties, local adoption, competing interpretations and the balance of S1/S2. No whole-standard formalization percentage is available. |

[Source locations](../../COVERAGE.md) · [Submit evidence or a competing reading](../../.github/ISSUE_TEMPLATE/source-review.md)
