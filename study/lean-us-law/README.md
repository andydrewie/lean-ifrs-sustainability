# What lean-us-law checks

Lexifina’s **lean-us-law** records candidate findings, tracks which ones survive review and publishes an evidence basis for each surviving finding. The examples below trace a rejected candidate, a rule proved impossible and a search whose result changes when an exception is made explicit. The 10 December 2026 revision, `07d1dc154aefdea4e156a0fdb794ed8ac71d43cc`, was still the tip of upstream `main` when checked on 11 December. [Pinned repository](https://github.com/lexifina/lean-us-law/tree/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc)

## The rent-approval case

**Can agency silence approve a rent increase when the same regulation calls for written approval?** In 7 CFR § 3560.303(e)(3)(ii), the first reading flagged those two sentences as a contradiction. The recorded second reading rejected the candidate. Under that reading, agency silence for 30 days triggers an exception to the general approval rule. The following clauses specify which budgets remain ineligible for automatic approval. [Dated eCFR paragraph and clauses (A)–(B)](https://www.ecfr.gov/on/2026-12-03/title-7/section-3560.303#p-3560.303(e)(3)(ii)) · [GPO annual edition](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol15/xml/CFR-2025-title7-vol15-sec3560-303.xml)

Consider two otherwise eligible budgets, both on time, with no agency response within 30 days. An increase of exactly **$25 per unit** falls within the automatic-approval route. An increase of **$30 per unit** exceeds the threshold in clause (A) and requires written approval. Clause (B) separately covers late submissions and missed agency deadlines. The boundary matters because the original candidate quoted only the two introductory sentences.

**Source audit.** Decompressed line **27,249** of the project’s CFR review archive records the candidate key `/us/cfr/t7/s3560.303##2`, its original reason, the `rejected` verdict and the second reader’s reason. The generator retains confirmed reading candidates and derives their short IDs from the first 12 hexadecimal characters of the SHA-1 hash of the key. Applying that calculation gives `852d35f2e4f7`. We checked all 65,233 distinct IDs in the pinned federal CSV and found zero matches. The archive therefore preserves a review decision that the published findings table alone cannot show. The independent IFRS review in this repository remains open. [Review archive](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/data/verify/verify_cfr.jsonl.zst) · [Review fields](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/results/SCHEMA.md#L38-L51) · [Verdict filter and ID calculation](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/tools/gen_faults.py#L1124-L1141) · [IFRS review evidence](../../examples/scope3/evidence.md)

## From a legal reading to a Lean theorem

In the separate `Logic` library, a rule has a citation, a predicate selecting cases and an outcome for each case. A law specifies which outcomes clash. A body adds duties, definitions and stated intent. Its `Sound` predicate requires consistency, coverage on the chosen domain, reachability of each rule, achievable duties, satisfiable and determinate definitions, and fidelity to the modeled intent. The theorem `sound_iff_no_fault` connects those seven tests to seven defined fault constructors. The reader chooses the facts, outcomes, domain and admissible readings. [Rule and law](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Kernel/Law.lean#L24-L52) · [Soundness and faults](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Kernel/Sound.lean#L20-L82) · [Admissible readings](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Kernel/Reading.lean#L23-L37)

**The impossible tax year.** In 26 CFR § 1.6038-2(a)(3), the taxable year must end **on or after December 31, 1982, and before December 31, 1963** for the clause to apply. The original CSV labels finding `b3e6ce0c0219` as `reading`. Its later Lean declaration represents the date as a natural number in YYYYMMDD order. It proves that no number can satisfy `19821231 ≤ yearEnd ∧ yearEnd < 19631231`. The theorem `Logic.Faults.Fb3e6ce0c0219.fault` establishes that this rule is unreachable. The adjacent `.unsound` establishes the consequence for the one-rule body. Choosing an intended replacement date would require separate evidence. [Dated eCFR](https://www.ecfr.gov/on/2026-12-03/title-26/section-1.6038-2#p-1.6038-2(a)(3)) · [Original CSV row](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/results/logical.csv#L1211) · [Original reading record](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/UsLaw/Faults/Cfr/ImpossibleRule/F0.lean#L160-L161) · [Case, rule and both proofs](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Faults/Impossible/B006.lean#L439-L458)

**A search with a control.** For 33 CFR § 165.791(c), the authors encode a departure duty and permission to remain. They enumerate all four combinations of two yes/no facts and prove the list covers their vessel type. The search finds one case, a permitted vessel over 500 GT, listed twice because the rules can be paired in either order. In the authors’ proposed repair, the general duty explicitly excludes a permitted vessel. The same search then finds zero clashes. Lean proves the repaired rules consistent for every modeled vessel and complete for those over 500 GT. A second control finds the gap at exactly 2 mph between two strict thresholds in 33 CFR § 207.187(c). Including the boundary in the upper band restores coverage across every modeled speed. [Vessel search and repair](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Discovery.lean#L22-L62) · [Speed boundary](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Discovery.lean#L64-L88) · [Why exhaustive search suffices](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Kernel/Search.lean#L42-L85) · [General controls](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/Controls.lean#L28-L66)

**Scope of the results.** Upstream reports re-reading 1,516 originally reading-based logic findings, with a blind second reading and a third reader for disagreements. It reports 1,143 proved, 362 that failed on the text and 11 dependent on vague terms, outside facts or unfilled placeholders. Of the 1,143, 1,106 required no supplied witness. These include exhaustive searches, arithmetic proofs and 67 candidate searches with no completeness guarantee. The remaining 37 used a reader-supplied witness. The earlier rent-approval ledger above documents a separate review stage. [Review results and methods](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/README.md#L60-L95)

**Comparison with the IFRS pilot.** The first public checker took the current and comparative treatments as editorial inputs. It proved that two of the four presentations satisfied both under those inputs. This revision derives each field’s treatment from the modeled report, including the period it represents, materiality and the history of the election. Showing 2026 and omitting 2025 passes on the baseline facts. Change only actual first-year relief use to “no” and that same presentation fails. Showing both still works. If evidence of first-year use is missing, omission of the comparative remains unresolved. As in the vessel search, a conflict claim would require showing that the requirements cannot be met together on the same facts. Independent review of the IFRS reading remains open. [Earlier public checker](https://github.com/andydrewie/lean-ifrs-sustainability/blob/13abd0247958c6f1fc72bf94c966de270ffed4fc/examples/scope3/PairedReports.lean#L72-L98) · [Current proof](../../examples/scope3/PairedReports.lean) · [Investigated interactions](../../examples/scope3/investigation.md) · [Sources and open review](../../examples/scope3/evidence.md)

### Replay the benchmark

Run these commands from the upstream checkout at the pinned revision with Lean 4.35.0. We verified the Lean sources against the pinned Git blobs and ran the `Logic` target successfully (87 build jobs, with linter warnings). The two date theorems reported only `propext` and `Quot.sound` as axioms. The two search evaluations returned `2` and `0`. [Toolchain](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/lean-toolchain) · [Lake targets](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/lakefile.toml#L1-L14) · [Logic imports](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic.lean#L20-L24)

```sh
lake build Logic
lake env lean --stdin <<'LEAN'
import Logic.Discovery
import Logic.Faults.Impossible.B006

#check Logic.Faults.Fb3e6ce0c0219.fault
#check Logic.Faults.Fb3e6ce0c0219.unsound
#print axioms Logic.Faults.Fb3e6ce0c0219.fault
#print axioms Logic.Faults.Fb3e6ce0c0219.unsound
open Logic.Discovery
#eval (asWritten.contradictions vessels).length
#eval (repaired.contradictions vessels).length
example : (asWritten.contradictions vessels).length = 2 ∧
    (repaired.contradictions vessels).length = 0 := by decide
LEAN
```

## Recreate the federal evidence chart

![How the 65,233 published federal findings were established: 26,188 proved in Lean, 7,538 mechanical and 31,507 from reading.](evidence.png)

The bar groups each **published federal finding** by its original `basis` field. Its three segments account for 40%, 12% and 48% of the export, rounded. The rejected rent candidate contributes no row. This is a count of published evidence classifications. The separate `Logic/` library tracks later formal proofs of some findings first identified by reading. [Upstream README chart and counts](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/README.md#L58-L80) · [Logic review dispositions](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/README.md#L60-L80)

From the repository root, run the following with Python 3. The script downloads the pinned CSV, verifies its Git blob ID `f6873d13567a0d2e47dc1684aadf1e08b6539a93`, and emits the SVG and its caption. For offline use, supply a local copy of the pinned CSV as the script’s first argument. We regenerated the figure from the verified CSV and compared it byte-for-byte with the included SVG. [Chart script](recreate-readme-chart.py) · [Pinned input CSV](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/results/faults.csv)

```sh
python3 study/lean-us-law/recreate-readme-chart.py -o study/lean-us-law/evidence.svg
```

Lexifina dedicates its upstream work to the public domain under CC0 1.0. The US regulation is credited to its official publishers. The chart script and SVG here are the reference study’s reconstruction from the upstream CSV. [Upstream licence](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/LICENSE)
