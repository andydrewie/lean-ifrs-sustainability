# lean-ifrs-sustainability

Use Lean 4 to check how IFRS S1 and S2 reporting requirements interact, when a reporting choice can satisfy them together, and where exceptions, ambiguities or contradictions arise. Start with a real reporting decision, follow it to the official paragraphs, then change one fact and see whether the answer holds.

[Watch the 36-second film](#film) · [Read the worked finding](examples/scope3/evidence.md) · [Browse the paragraph map](COVERAGE.md) · [See how the standards fit together](LANDSCAPE.md)

[![How one purchased lot reaches an inventory, investor disclosure and impact reporting. The map also shows where local law and assurance enter.](visuals/landscape.png)](LANDSCAPE.md)

## Worked Example 01 · Scope 3 across two reporting years

**Can a manufacturer leave Scope 3 out of its second report because it used relief in its first?** Our reading is that the manufacturer must disclose its material **2026 current amount**. It may omit the **2025 comparative** if it continues the relief it actually used in 2025. Both requirements can be met in the same report. Independent practitioner review is open. [Evidence and official paragraphs](examples/scope3/evidence.md)

| Basis for this result | Worked case |
| --- | --- |
| Edition and cutoff | June 2023 ISSB issuance baseline. Texts and amendments reviewed as of **11 December 2026**. |
| Reporting period | Calendar-year manufacturer, same entity both years. First applies S1 and S2 in **2025**, uses S2.C4(b) that year, and prepares its **second report for 2026**. |
| Adoption and facts | ISSB standards as issued. **No early application** of later amendments. The amount is material, can be estimated and may be disclosed. No other exception affects it. The entity has no asset management, commercial banking or insurance activities. |
| Amendment | The December 2025 amendments changed C4(b), including its financed-emissions cross-reference. C1B sets mandatory application for periods beginning on or after **1 January 2027**. The original treatment governs this 2026 period. [Compare the issued and required editions](examples/scope3/evidence.md#which-edition-governs-the-2026-report) |

| In the 2026 report | 2026 current | 2025 comparative | Result under the project reading |
| --- | --- | --- | --- |
| Choice A | Disclosed | Omitted | **Meets both tests.** S2.29(a)(i)(3) governs the current amount. S1.70 accommodates the S2.C5 permission for the comparative. |
| Choice B | Omitted | Omitted | **Fails the current-period test.** The election for the comparative still applies. |

A reader supplies the interpretation of the paragraphs. Lean then evaluates each presentation against two field requirements. It checks all four combinations, including the option to present both amounts. Change the interpretation or the election history and the case needs to be checked again. [Checked table](examples/scope3/sample-output.md) · [Runnable example and theorems](examples/scope3/README.md) · [Challenge a premise](.github/ISSUE_TEMPLATE/source-review.md)

## Film

The 2025 amount moves from the current column of the first report to the comparative column of the second. Watch what happens when only the **2026** amount is removed. The on-screen text carries the full story.

[![Animated film showing how the same 2025 Scope 3 amount changes role and why omitting the 2026 amount fails the case.](media/scope3-review.gif)](media/scope3-review.mp4)

[Download the MP4](https://github.com/andydrewie/lean-ifrs-sustainability/raw/refs/heads/main/media/scope3-review.mp4) · [Read the illustrated film’s transcript and sources](media/scope3-review-transcript.md)

## Sources and coverage

[![June 2023 source map of 187 numbered S1 paragraphs and 113 numbered S2 paragraphs. The worked example distinguishes a material 2026 amount from the 2025 comparative.](visuals/coverage.png)](COVERAGE.md)

| Source | Coverage in this release | Reader’s route |
| --- | --- | --- |
| IFRS S1 · General Requirements for Disclosure of Sustainability-related Financial Information | 187 numbered paragraphs and the Appendix A glossary, June 2023 | [S1 topic and paragraph map](COVERAGE.md#ifrs-s1) |
| IFRS S2 · Climate-related Disclosures | 113 numbered paragraphs and the Appendix A glossary, June 2023 | [S2 topic and paragraph map](COVERAGE.md#ifrs-s2) |
| Later editions and amendments | Required and issued texts bearing on Worked Example 01 | [Source register](SOURCES.md) · [Amendment analysis](examples/scope3/evidence.md) |
| GHG Protocol · inventory measurement | One fictional Category 1 purchase. Convert a source line from kg to tonnes and retain its boundary, allocation and uncertainty. | [Inventory hand-off and eight reasons to stop](examples/inventory/README.md) |

The 300 numbered paragraphs are a navigation count. The public accounting finding covers one interaction. Download the searchable [paragraph explorer](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-1/ifrs-s1-s2-explorer.html) and open it in a browser, or open `docs/index.html` in a checkout.

## From a suspected conflict to a finding

This project follows the publication method of *lean-us-law*. The reader can move from the corpus to a candidate, inspect the source and review decision, then identify the exact claim the checker proves. The [reference study](study/lean-us-law/README.md) traces a suspected U.S. regulatory contradiction that reviewers dismissed and reproduces an upstream README chart from pinned data. [lean-us-law at the studied revision](https://github.com/lexifina/lean-us-law/tree/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc)

1. **Fix the facts and the authority.** Record the entity, jurisdiction, edition, reporting period, elections and source paragraphs. A standard setter can issue a standard before a jurisdiction requires its use. [Source register](SOURCES.md)
2. **Make the reading challengeable.** Write down which choices a rule permits, the best competing reading and the evidence that would decide between them. A missing premise stays open. [Method and review record](METHOD.md)
3. **Test the choices.** One jointly satisfying choice resolves an apparent conflict for that case. A contradiction finding requires applicable duties on the same facts and an exhaustive demonstration that every admissible choice fails. [Finite-search proof](ReviewLogic.lean)
4. **Preserve the disposition.** Keep the evidence for dismissed candidates, changed interpretations and older editions. Date the next review and reopen affected cases when sources change. [Edition monitoring](MONITOR.md) · [Fillable review brief](reviewer-brief.pdf)

## Beyond the pilot

A tonne of CO₂e can enter an emissions inventory, an investor disclosure and an impact report. Whether the same number travels across all three depends on whose activities it covers, when they occurred and what each receiving standard asks. Start with the [visual guide to the landscape](LANDSCAPE.md). It sets out the stakes, a four-week research scope, and what evidence would justify raising an apparent discrepancy with a standard setter. The [research register](RESEARCH.md) also identifies a connected financial-reporting question under IAS 36.

## Reproduce

With Python 3, Make and the Lean version in [lean-toolchain](lean-toolchain), run these commands from the repository root.

```sh
make check
sh examples/scope3/run.sh
python3 tools/overview.py --check
python3 examples/inventory/handoff.py --check
```

[Public verification workflow](.github/workflows/review.yml) · [Figure generator](tools/overview.py) · [Film generator and typography notices](media/scope3-review-transcript.md)

## License

Apache License 2.0 covers the project’s original public work. IFRS Foundation, GHG Protocol and other linked publications retain their own terms. This is an independent research project. [License](LICENSE) · [Attribution and distribution scope](NOTICE.md)
