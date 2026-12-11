# Lean for sustainability reporting

This independent project studies how IFRS S1 and S2 requirements interact. The public index takes you from a map of both Standards to one reporting question. A reviewer can examine the official paragraphs, identify a missing premise and record a conclusion before seeing anyone else’s analysis. **Independent practitioner review is pending.**

**Start here:** [Download the two-page fillable reviewer brief](reviewer-brief.pdf) · [Browse the S1/S2 paragraph map](COVERAGE.md) · [Open the finding template](.github/ISSUE_TEMPLATE/source-review.md)

```mermaid
flowchart LR
    M["June 2023 S1 and S2 map"] --> P["Official paragraph"]
    P --> Q["2026 report: current and comparative"]
    Q --> R["Record your reading and one changed fact"]
```

## Worked Example 01 · Scope 3 across two reporting years

**A manufacturer used the Scope 3 transition relief in its first report. In its next report, how should it treat the current-year amount and the prior-year comparative?**

The company has a 31 December year end. It first applies IFRS S1 and IFRS S2 for the year beginning 1 January 2025. Its second annual reporting period begins 1 January 2026. The reporting entity is the same in both periods.

For this question, assume the Scope 3 amount is material, a measurement is practicable, and the entity can legally publish it. The manufacturer has no asset management, commercial banking or insurance activities. It used the election in S2 C4(b) for 2025 and seeks to continue that treatment for the corresponding comparative. No other relief or exception affects the amount. It uses the standards as issued by the ISSB, with no local modifications or early adoption of subsequent amendments. Assess the prospective 2026 report using publications available on **11 December 2026**.

## Source route

| Question to investigate | Official sources |
| --- | --- |
| Which entity and reporting period does the disclosure cover? What role does materiality play? | June 2023 IFRS S1 [paragraph 20](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_20), [64](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_64), [17–18](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_17) and [B25](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_B25) |
| Which metric is at issue? Where would you check how the amount was measured? | June 2023 IFRS S2 [paragraph 29(a)(i)(3)](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_29__IFRS-S2_29_a_i_3) and [guidance beginning at B38](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_B38) |
| What is the starting point for comparative information? | June 2023 IFRS S1 [paragraph 70](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_70) |
| How do initial application, the first-year election and later comparatives fit together? | June 2023 IFRS S2 [C1–C2](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C1), [C3](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C3), [C4(b)](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C4) and [C5](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C5) |
| Which edition applies to the year beginning 1 January 2026? | [December 2025 final amendments](https://www.ifrs.org/content/dam/ifrs/publications/amendments/english/2025/issb-2025-1-amendments-ifrs-s2.pdf), [amended S2 effective date, C1B](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026/issued/issbs2.html#ISSB-S2-2025-1_C1B) and the [2026 required edition](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026/required/issbs2.html#IFRS-S2_C4) |

## Record an independent finding

**Compare two choices in the same 2026 report.** First, present the 2026 amount and omit the 2025 comparative. Then omit both amounts. Keep every other fact fixed. Does your conclusion change? Identify which paragraph, premise or interpretation explains the difference. Record the report year and emissions year separately. [File a finding on GitHub](https://github.com/andydrewie/lean-ifrs-sustainability/issues/new?template=source-review.md) · [Fillable brief](reviewer-brief.pdf)

The publisher links support a review of the reporting question and the edition dates. The separate implementation, its proofs and its outputs are held outside this index pending a distribution decision. For reviewers who already have authorized access, the implementation baseline is tag `v0.2.1`, commit `08727d343bc466c44232ed7091e6a31646ab56e9`. Compare `git rev-parse HEAD` in that checkout with the full identifier before following its verification instructions. Record any implementation check separately from your reading of the standards.

The IFRS Foundation publishes the authoritative material and its reuse terms. This index supplies original scenario facts, reviewer prompts and references. [IFRS Foundation website terms](https://www.ifrs.org/legal/terms-and-conditions/) · [Sustainability licensing and permissions](https://www.ifrs.org/products-and-services/sustainability-products-and-services/ifrs-sustainability-licensing/)

## What is checked here?

The public Lean checker takes a list of possible choices and two independently supplied tests. It checks whether a choice satisfies both. To rule out every possible choice, the list must be exhaustive. The public theorem verifies that general method. A reporting-specific conclusion also needs an interpretation that a practitioner can challenge. [Generic Lean checker and proof](ReviewLogic.lean)

Public CI runs `make check` on a clean checkout with the pinned Lean version. It compiles that generic proof and checks the source references, baseline identifier, review form and coverage map. The full Scope 3 Lean audit uses a separate checkout. [Public workflow](.github/workflows/review.yml) · [Next research question and source roles](RESEARCH.md)

The public pack’s original content and tools use Apache License 2.0. [License](LICENSE) · [Attribution and scope](NOTICE.md)
