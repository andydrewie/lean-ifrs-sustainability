# How a suspected contradiction disappeared on review

Lexifina’s **lean-us-law** records candidate findings, tracks which ones survive review and publishes an evidence basis for each surviving finding. This appendix follows one rejected candidate and recreates one chart from the 10 December 2026 revision, `07d1dc154aefdea4e156a0fdb794ed8ac71d43cc`. [Pinned repository](https://github.com/lexifina/lean-us-law/tree/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc)

## The rent-approval case

**Can agency silence approve a rent increase when the same regulation calls for written approval?** In 7 CFR § 3560.303(e)(3)(ii), the first reading flagged those two sentences as a contradiction. The recorded second reading rejected the candidate. Under that reading, agency silence for 30 days triggers an exception to the general approval rule. The following clauses specify which budgets remain ineligible for automatic approval. [Dated eCFR paragraph and clauses (A)–(B)](https://www.ecfr.gov/on/2026-12-03/title-7/section-3560.303#p-3560.303(e)(3)(ii)) · [GPO annual edition](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol15/xml/CFR-2025-title7-vol15-sec3560-303.xml)

Consider two otherwise eligible budgets, both on time, with no agency response within 30 days. An increase of exactly **$25 per unit** falls within the automatic-approval route. An increase of **$30 per unit** exceeds the threshold in clause (A) and requires written approval. Clause (B) separately covers late submissions and missed agency deadlines. The boundary matters because the original candidate quoted only the two introductory sentences.

**Source audit.** Decompressed line **27,249** of the project’s CFR review archive records the candidate key `/us/cfr/t7/s3560.303##2`, its original reason, the `rejected` verdict and the second reader’s reason. The generator retains confirmed reading candidates and derives their short IDs from the first 12 hexadecimal characters of the SHA-1 hash of the key. Applying that calculation gives `852d35f2e4f7`. We checked all 65,233 distinct IDs in the pinned federal CSV and found zero matches. The archive therefore preserves a review decision that the published findings table alone cannot show. The independent IFRS review in this repository remains open. [Review archive](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/data/verify/verify_cfr.jsonl.zst) · [Review fields](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/results/SCHEMA.md#L38-L51) · [Verdict filter and ID calculation](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/tools/gen_faults.py#L1124-L1141) · [IFRS review evidence](../../examples/scope3/evidence.md)

## Recreate the federal evidence chart

![How the 65,233 published federal findings were established: 26,188 proved in Lean, 7,538 mechanical and 31,507 from reading.](evidence.png)

The bar groups each **published federal finding** by its original `basis` field. Its three segments account for 40%, 12% and 48% of the export, rounded. The rejected rent candidate contributes no row. This is a count of published evidence classifications. The separate `Logic/` library tracks later formal proofs of some findings first identified by reading. [Upstream README chart and counts](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/README.md#L58-L80) · [Logic review dispositions](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/Logic/README.md#L60-L80)

From the repository root, run the following with Python 3. The script downloads the pinned CSV, verifies its Git blob ID `f6873d13567a0d2e47dc1684aadf1e08b6539a93`, and emits the SVG and its caption. For offline use, supply a local copy of the pinned CSV as the script’s first argument. We regenerated the figure from the verified CSV and compared it byte-for-byte with the included SVG. [Chart script](recreate-readme-chart.py) · [Pinned input CSV](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/results/faults.csv)

```sh
python3 study/lean-us-law/recreate-readme-chart.py -o study/lean-us-law/evidence.svg
```

Lexifina dedicates its upstream work to the public domain under CC0 1.0. The US regulation is credited to its official publishers. The chart script and SVG here are the reference study’s reconstruction from the upstream CSV. [Upstream licence](https://github.com/lexifina/lean-us-law/blob/07d1dc154aefdea4e156a0fdb794ed8ac71d43cc/LICENSE)
