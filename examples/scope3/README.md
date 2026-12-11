# Two choices for the 2026 report

**Project reading, pending independent review.** The manufacturer used C4(b) in 2025 and continues that relief for the corresponding comparative. Its 2026 Scope 3 amount is material. **Y2-PAIR-A** discloses that current amount and omits the 2025 comparative. A meets both tests under the project reading. **Y2-PAIR-B** also omits the 2026 amount. That omission fails the current-period test. Its omission of the comparative remains permitted under the same C5 election. [Evidence and assumptions](./evidence.md) · [Checked table](sample-output.md)

**Read the sources first.** Trace your current-figure judgment to the metric and the first-application conditions. Trace your comparative judgment to the comparative requirement, the 2025 election and the treatment of the corresponding 2025 figure in 2026. Record the two judgments and any missing fact separately. An unresolved judgment can remain open in the issue template until there is enough evidence to select yes or no. [S2 29(a)(i)(3)](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_29__IFRS-S2_29_a_i_3) · [S2 C4](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C4) · [S2 C5](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C5) · [S1 70](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_70) · [Finding template](../../.github/ISSUE_TEMPLATE/source-review.md)

## Run the comparison

Use the repository’s pinned Lean version. From the repository root, run the default example.

```sh
sh examples/scope3/run.sh
```

The default computes all four verdicts from two editorial inputs for this fact pattern: the current amount must be present, and the comparative may be omitted. To try a **hypothetical alternative**, supply four arguments in the order **A current, A comparative, B current, B comparative**. For example, four yes values make both rows pass. The program labels a custom run as reviewer-supplied.

```sh
sh examples/scope3/run.sh yes yes yes yes
```

## What the proof establishes

`only_current_changes` checks the fixed report facts. `project_all_presentations` covers all four combinations of current and comparative presence. Under the stated treatments, both combinations with the current amount pass and both without it fail. `project_compatible_witnesses` exhibits a compatible presentation with the comparative and another without it. `project_reading_inputs` pins the four derived verdicts in the table individually, including the accepted comparative for B. `example_reversal` checks their combined effect. `reversal_iff` proves, for **any** reviewer inputs, exactly when A satisfies both tests and B fails at least one. `neither_choice_works_iff` applies exhaustive search over the two named choices. [Paired report definitions and proofs](PairedReports.lean) · [Generic search theorem](../../ReviewLogic.lean)

For the default run, people supply the two field treatments from their reading of the cited paragraphs. Lean evaluates them on the disclosure facts. A custom run accepts alternative reviewer verdicts directly. The checks address these two amounts under the stated election and assumptions. A result of “yes” applies to the two tests for one choice. The separate restricted implementation at `v0.2.1` encodes reporting-specific predicates and has its own baseline and verification process. [Implementation baseline and scope](../../NOTICE.md)
