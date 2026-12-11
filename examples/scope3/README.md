# Reproduce the Scope 3 investigation

The unit of analysis is one manufacturer’s aggregate Scope 3 amount. The same 2025 emissions figure was current in its 2025 report and becomes comparative in 2026. The distinction determines which transition provision applies. [Investigation records](investigation.md) · [Paragraph-by-paragraph evidence](evidence.md)

## Change a reporting fact

Use the version in [lean-toolchain](../../lean-toolchain). From the repository root:

```sh
sh examples/scope3/run.sh
sh examples/scope3/run.sh --used-relief no
sh examples/scope3/run.sh --used-relief unknown
sh examples/scope3/run.sh --continue-relief no
sh examples/scope3/run.sh --search --used-relief unknown
sh examples/scope3/run.sh --matrix
```

Compare the row that shows the 2026 current amount and omits the 2025 comparative. The default passes. Changing only actual first-year use to `no` makes that same row fail the comparative duty. Setting use to `unknown` leaves that omission unresolved. Showing both still works under either relief history. [Published baseline output](sample-output.md) · [Scenario matrix](scenario-matrix.tsv)

## What the definitions do

| In the [public Lean source](PairedReports.lean) | Question answered |
| --- | --- |
| [`Context`](PairedReports.lean#L13) and [`Presentation`](PairedReports.lean#L40) | Which periods, adoption events, elections and judgments are given? Which of the two amounts does the report show? |
| [`applicableEdition`](PairedReports.lean#L90) | Selects the June 2023 baseline, early-applied amendments, mandatory amendments or an unresolved election. Both the evaluator and the printed edition use this selection. |
| [`scopeFinding`](PairedReports.lean#L97) | Are the calendar years coherent? Which edition applies on this annual start and adoption history? Are measurement practicability and other exceptions within the researched case? An unknown adoption decision leaves scope unsettled. Early or mandatory application of the amended edition calls for separate review. |
| [`currentFinding`](PairedReports.lean#L119) | Does materiality and actual first-year use allow omission of the current amount under the project’s reading of S2.29 and C4(b)? |
| [`comparativeFinding`](PairedReports.lean#L131) | Is the information pre-adoption under C3? Is there a disclosed current amount under S1.70? Is the comparative material, for the first-application year, and eligible for continued relief under C5? |
| [`assess`](PairedReports.lean#L152), [`Finding.action`](PairedReports.lean#L70), [`outcome`](PairedReports.lean#L157) | What applies to each field, which source or missing fact explains it, and does the proposed action pass, fail, remain unresolved or fall outside the model? |
| [`presentations_exhaustive`](PairedReports.lean#L167) | Do the listed pairs cover all ways to show or omit these two amounts? |

The pilot fixes one reporting entity, calendar-year periods, an international as-issued basis and a manufacturer outside the financed-emissions case. A person supplies materiality, practicability, actual elections and evidence of other applicable relief. The program derives its decisions from those facts. The scope gate refers the whole case for further review when the selected edition or another relevant exception is outside the evaluator. Checking a presentation assumes the figures shown are valid. A first-year hypothetical can pass without establishing what the real entity elected in 2025; the next report needs separate evidence of actual use.

The ordinary runner prints the two original choices. Use `--all` for four, or `--help` for the edition, year, materiality, evidence and presentation options. The seven named contexts in the matrix use the same evaluator as a custom run.

## What the kernel checked

| Theorem | Proposition |
| --- | --- |
| [`first_year_used`](PairedReports.lean#L242) and [`first_year_not_used`](PairedReports.lean#L246) | The initial-year current treatment responds to actual C4(b) use. The pre-adoption comparative has its own C3 basis. |
| [`continued_all_presentations`](PairedReports.lean#L221) and [`real_case_witness`](PairedReports.lean#L233) | For the baseline, showing current suffices and omitting current fails, for either value of the comparative flag. One witness shows only 2026. |
| [`no_prior_use_all_presentations`](PairedReports.lean#L225), [`declined_all_presentations`](PairedReports.lean#L229) and [`alternative_witness`](PairedReports.lean#L238) | With no actual use, or with continuation declined, the only passing combination on these facts shows both. |
| [`absence_of_trigger_is_separate_from_current_duty`](PairedReports.lean#L283) | Omitting current switches off the numeric comparative trigger while failing the separate current duty. |
| [`unknown_use_omission`](PairedReports.lean#L251) and [`known_failure_survives_unknown`](PairedReports.lean#L267) | Missing prior-use evidence can leave an omission unresolved; a definite failure is decisive for that presentation. |
| [`later_comparative_requires_own_basis`](PairedReports.lean#L270) and [`edition_controls`](PairedReports.lean#L274) | Changing the first-application year changes C5 eligibility; early adoption, unknown adoption and a mandatory amended period have distinct scope consequences. |

**Can this model find a contradiction?** [`searchPresentations`](PairedReports.lean#L191) searches all four choices. It returns a witness when one exists, distinguishes missing evidence from an unsupported case, and reserves an all-fail result for definite failure of every choice. [`candidate_conflict_requires_all_fail`](PairedReports.lean#L199) proves that last condition. In this particular IFRS model [`both_shown_never_fails`](PairedReports.lean#L181) and [`no_candidate_conflict_in_presence_model`](PairedReports.lean#L210) establish an important limit: its rules can require or permit an amount, so showing both valid amounts can never be a definite failure of these presence checks. An unknown edition can still leave every choice unresolved.

The domain is four presentations under one interpretation. A witness establishes compatibility for a given context. An unresolved case needs more evidence or another interpretation. A single failed presentation cannot show that all possible presentations fail. [Finite-search theorems](../../ReviewLogic.lean) · [Synthetic controls](../../tests/README.md)

For the project’s previous worksheet and the separate research implementation, see the [distribution and verification history](../../NOTICE.md).
