# IFRS S1 and S2 in Lean 4

We use Lean 4 to test whether a company can meet IFRS S1 and S2 requirements together, and to distinguish exceptions and ambiguous readings from genuine contradictions.

[Film and narration](#film) · [300-paragraph source map](COVERAGE.md) · [Standards landscape](LANDSCAPE.md)

[![June 2023 coverage and first finding. S1 has 187 numbered paragraphs and S2 has 113. The 2026 current amount and the 2025 comparative have different treatments.](visuals/coverage.png)](examples/scope3/evidence.md)

## Worked Example 01 · Scope 3 transition relief

**Disclose the material 2026 amount. The 2025 comparative may be omitted.** Our case is a calendar-year manufacturer that first applied S1/S2 in 2025, used Scope 3 relief that year and continues it for the comparative in its second report.

| Basis | Result |
| --- | --- |
| **Edition and period** | June 2023 baseline · year ending 31 December 2026 · evidence through **11 December 2026** · **no early adoption**. The December 2025 amendment becomes mandatory for periods beginning on or after 1 January 2027. |
| **Why both duties can be met** | S2.29(a)(i)(3) governs current emissions. S1.70 and S2.C4(b)–C5 allow the prior-year relief to carry into the comparative. |
| **What Lean checked** | All four presentations. Both that show 2026 pass. Both that omit it fail. The interpretation awaits independent practitioner review. |

[Trace the official evidence](examples/scope3/evidence.md) · [Inspect the proof](examples/scope3/README.md) · [Challenge the finding](.github/ISSUE_TEMPLATE/source-review.md)

## Film

See the same 2025 figure change columns between reports.

[![Animated 36-second film. The 2025 figure moves into the comparative column. Omitting the current 2026 figure fails the test.](media/scope3-review.gif)](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-1/scope3-narrated.mp4)

[Narrated film · MP4](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-1/scope3-narrated.mp4) · [Audio only · MP3](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-1/scope3-narrated.mp3) · [Transcript](media/scope3-narrated-transcript.md)

## How the standards fit together

[![One purchased lot contributes to an emissions inventory. The diagram compares potential uses in investor and impact reporting, local law and assurance.](visuals/landscape.png)](LANDSCAPE.md)

One supplier estimate of **12,500 kg CO₂e** becomes **12.5 t CO₂e** for a single purchase. Its uncertainty and boundary travel with it. Using that row as the company’s Scope 3 total fails the hand-off. [Try the inventory example](examples/inventory/README.md) · [Read the four-week research plan](LANDSCAPE.md#a-four-week-pilot)

## Verify and extend

Run `make check` with [Lean 4.35.0](lean-toolchain) and Python 3 to verify the proofs, figures and inventory controls. [Source register](SOURCES.md) · [Amendment review](MONITOR.md) · [Review method](METHOD.md)

The project follows *lean-us-law* from source to finding to proof. Our [reference study](study/lean-us-law/README.md) traces a candidate its reviewers dismissed and rebuilds a README chart from pinned data.

[Download the searchable explorer](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-1/ifrs-s1-s2-explorer.html) · [Apache 2.0 license](LICENSE) · [Third-party rights](NOTICE.md)
