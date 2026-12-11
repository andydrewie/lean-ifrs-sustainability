<!-- SPDX-License-Identifier: Apache-2.0 -->
# Monitoring the sources for the Scope 3 case

**Next source review is due 10 January 2027 on the initial record.** The first observation was made on 11 December 2026. The public Actions workflow compares a dated observation with the accepted baseline every Monday at 08:23 UTC. It also runs when the records or checker change, and on manual dispatch. The run summary gives the last observation date, its current due date, any affected paragraph and the part of the case to revisit. A green run means the recorded observations match and are less than 30 days old. [Actions runs](https://github.com/andydrewie/lean-ifrs-sustainability/actions/workflows/sources.yml) · [Case and publisher links](README.md)

On the initial check, a second set of locally held publisher copies produced the same 21 fingerprints. The source review itself is manual. The Foundation’s website terms restrict automated collection. The workflow makes no requests to the Foundation and has read-only repository permissions. A scheduled run cannot detect a revision published since the last manual observation. The 30-day interval is this project’s review cadence. [Foundation terms](https://www.ifrs.org/legal/terms-and-conditions/) · [Source licensing](NOTICE.md)

| Local observation filename | June 2023 Standards in the publisher’s 2026 collections | Selected locations |
|---|---|---|
| `s1-issued.html` | [S1, issued collection](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026/issued/issbs1.html) | 17, B25, 70 and E1 |
| `s2-required.html` | [S2, required collection](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026/required/issbs2.html) | 29(a)(i)(3), B57 and C1–C5 |
| `s2-issued.html` | [S2, issued collection](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026/issued/issbs2.html) | Same seven, plus the later amendment register C1A, effective date C1B and comparative transition C6 |

The three initial documents contain 21 selected locations counting each edition separately. The issued and required versions of S2 C4 have different fingerprints because the issued edition extends a financed-emissions cross-reference. Each edition has its own baseline. A differing fingerprint identifies text for review; it gives no automatic accounting verdict. [Amendment register](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2026/issued/issbs2.html#ISSB-S2-2025-1_C1A)

## Refresh the evidence

1. Visit the publisher’s standards register, amendments and editorial notices. Check for a new edition or development relevant to the reporting period. Read the surrounding provisions as well. For example, the fingerprint of item 29(a)(i)(3) covers that item; wording higher up in paragraph 29 supplies the reporting duty and can change independently. Edition-specific URLs can continue working after a newer edition is published. [Standards register](https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/) · [Editorial corrections](https://www.ifrs.org/issued-standards/editorial-corrections/)
2. If you have the necessary rights to process local HTML, confirm the three source editions above and place those files in a private local directory. Use the date you actually obtained or rechecked the texts. Keep the source files outside the repository. When access is unavailable, leave the corresponding file absent.
3. Generate a candidate observation and inspect the comparison. Substitute the real observation date for `YYYY-MM-DD`.

   ```sh
   python3 tools/monitor_sources.py observe --source-dir /path/to/private/copies \
     --observed-on YYYY-MM-DD > /tmp/ifrs-observation.json
   python3 tools/monitor_sources.py check --observation /tmp/ifrs-observation.json
   ```

4. Submit the fingerprint-only observation as `sources/latest.json`. An unavailable document remains visible even if other documents matched. A changed or missing paragraph requires review of the publisher location, implications for the example, and any affected review prompts. Keep `sources/baseline.json` unchanged while the question is unresolved. To accept newly verified fingerprints, record the reviewer’s rationale and affected edition in the change review and update the baseline through that reviewed change.

**Interpreting the run.** *Changed* means that the selected element's text fingerprint differs. *Missing anchor* means its address disappeared from recognizable Standard HTML. *Unavailable* includes missing local files, inaccessible pages, and HTML that could not be recognized. *Review due* means the observation has reached 30 days of age. Any of these gives a failing run with next steps. A malformed receipt gives an invalid-observation result. A change arriving in a different URL, an unselected paragraph or a new edition requires manual discovery; add a checked register entry and baseline when scope changes.

The tool compares SHA-256 fingerprints over the selected HTML element's decoded text after Unicode NFC and whitespace normalization. It discards the text after processing. Markup that affects visible spacing or changes the publisher’s anchors can still require inspection. Baseline and observation records contain source identifiers, dates, statuses and digests. CI does not update the records, publish findings, open issues or send email.

Run `python3 tools/test_monitor_sources.py` to replay controls built from invented HTML. Run `python3 tools/monitor_sources.py check --as-of 2026-12-11` against the original records to reproduce the release-date check. Use the default current-date check for ongoing monitoring.
