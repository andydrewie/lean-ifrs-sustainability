# IFRS S1 and S2 in Lean 4

Can a company satisfy two reporting requirements at once? This project traces an apparent conflict from the official paragraphs to executable rules, then looks for a reporting choice that meets both.

## Worked Example 01 · Scope 3 transition relief

**Finding: compatible.** A calendar-year manufacturer first applied S1/S2 in 2025, used Scope 3 relief and continues it for the comparative. In its second report it must show the material **2026 current amount** and may omit the **2025 comparative**. Showing both also works. Omitting 2026 fails the current duty.

**Basis:** June 2023 issuance · year ending 31 December 2026 · sources reviewed through 11 December 2026 · no early adoption. The December 2025 amendments first become mandatory for periods starting on or after 1 January 2027. [Official paragraphs and edition comparison](examples/scope3/evidence.md)

[![Scope 3 decision. When the company shows 2026, S1.70 ordinarily calls for 2025. Continuing relief actually used for 2025 permits omission. Declining that relief makes omission fail. Missing election evidence leaves the omission unresolved.](visuals/reasoning.png)](examples/scope3/investigation.md)

**Change one fact.** Keep the same report and remove the prior use of relief. The program now requires the comparative. Set prior use to unknown and the same omission becomes unresolved. The facts and the paragraph reading are open to review; Lean checks the consequences across all four show/omit combinations.

```sh
sh examples/scope3/run.sh --used-relief no
sh examples/scope3/run.sh --used-relief unknown
```

[Investigation records and dispositions](examples/scope3/investigation.md) · [Definitions, proofs and reproduction](examples/scope3/README.md) · [Challenge the reading](.github/ISSUE_TEMPLATE/source-review.md)

## Coverage

| Indexed | Formalized and checked | Independent interpretation reviews |
| --- | --- | --- |
| [300 numbered paragraphs and two glossaries](COVERAGE.md) | [Five operative provisions, two interactions, one worked question](examples/scope3/investigation.md). Both apparent tensions resolve on the stated facts. | 0 completed |

Lean also proves [why these presence rules cannot produce a definite contradiction](examples/scope3/README.md#what-the-kernel-checked): showing both valid amounts never fails them. The model leaves the emissions estimate, narrative disclosures and whole-report compliance open. A [synthetic conflict and compatible control](tests/README.md) demonstrate what an exhaustive search can establish. The [lean-us-law benchmark](study/lean-us-law/README.md) follows the same question from date bounds to an impossibility proof.

## Film and further research

[![Animated film showing the 2025 amount moving from the current column to the comparative column.](media/scope3-review.gif)](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-2/scope3-narrated.mp4)

[Narrated film · 38 seconds](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-2/scope3-narrated.mp4) · [Transcript](media/scope3-narrated-transcript.md) · [Download the paragraph explorer](https://github.com/andydrewie/lean-ifrs-sustainability/releases/download/public-pilot-2/ifrs-s1-s2-explorer.html)

The [standards landscape](LANDSCAPE.md) distinguishes measurement, disclosure, local law and assurance. The [inventory example](examples/inventory/README.md) uses Python to validate a supplier data transfer. [Institutional responsibilities](RESEARCH.md) · [How saved source observations are monitored](MONITOR.md)

Run `make check` with [Lean 4.35.0](lean-toolchain) and Python 3. [Public and separate implementation scope](NOTICE.md) · [Apache 2.0](LICENSE)
