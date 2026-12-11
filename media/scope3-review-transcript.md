# Scope 3 across two annual reports

One company's 2025 emissions appear in two different places when a reviewer looks across two annual reports. The film asks which of two proposed 2026 reports a reviewer could support. The two reports differ in exactly one choice. [Watch the silent film, 36 seconds](scope3-review.mp4) · [Play the full animation as a GIF](scope3-review.gif) · [View the poster](scope3-review-poster.png)

**Recording context.** The original film was published on 11 December 2026. Its final card describes the public checker at that revision. The current investigation derives duties from the report facts and the stated reading of the elections. The captions below preserve the film as shown. [Original release commit](https://github.com/andydrewie/lean-ifrs-sustainability/commit/4d996f14b7cc0045baea4b4bf4ae8820627a257d) · [Current investigation](../examples/scope3/investigation.md)

| Time | Picture and on-screen captions |
| --- | --- |
| 00:00–00:05.5 | An amber ticket marked **2025** sits in the current-figure column of a fictional manufacturer's 2025 report. The amount was omitted. “The company first applies S1 and S2 in 2025.” “It uses first-year relief for its material Scope 3 amount.” |
| 00:05.5–00:11 | The report year changes to **2026**. The same amber ticket moves to the comparative column. A blue **2026** ticket appears in the current column. The tickets identify emissions years. “2025 has a different role in the 2026 report.” “The company seeks to continue relief for that comparative.” |
| 00:11–00:16.2 | Candidate A shows **Present amount** for 2026 and **Omit amount** for 2025. “Candidate A presents the current amount.” “It omits the 2025 comparative.” |
| 00:16.2–00:21 | Candidate B changes the 2026 choice to **Omit amount**. The 2025 comparative still reads **Omit amount**. “Candidate B omits the current amount.” “The comparative choice and all case facts stay the same.” |
| 00:21–00:28 | Four paragraph references light up in order, covering the current metric, comparatives, the first-year election and later comparatives. “Trace each decision to its source.” “Record the paragraph, edition and facts in your finding.” |
| 00:28–00:36 | **Our reading for this case.** The 2026 amount is material. Disclose the 2026 current amount. The company may omit the 2025 comparative under the relief it used in 2025. The public Lean proof checks two supplied tests. Independent practitioner review is pending. “Do you reach the same conclusion?” “Cite the paragraph or changed fact in the review record.” |

## Make the comparison

Assume the same reporting entity in both calendar years. The company used the S2 C4(b) election in 2025 and seeks to continue that treatment for its 2025 comparative. The amount is material, measurement is practicable and publication is legally permitted. The manufacturer has no asset management, commercial banking or insurance activities. No other relief or exception affects the amount. Use the ISSB standards as issued, without local modifications or early adoption of subsequent amendments. The review of the prospective 2026 report uses publications available on 11 December 2026. [Full case and edition sources](../README.md)

1. Identify the current Scope 3 metric and the general comparative provision. [June 2023 IFRS S2 29(a)(i)(3)](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_29__IFRS-S2_29_a_i_3) · [June 2023 IFRS S1 70](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs1.html#IFRS-S1_70)
2. Read the first-year election and the later comparative provision together. Which applies to each emissions year in the 2026 report? [June 2023 IFRS S2 C4(b)](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C4) · [June 2023 IFRS S2 C5](https://www.ifrs.org/content/dam/ifrs/publications/html-standards-issb/english/2023/issued/issbs2.html#IFRS-S2_C5)
3. Record your conclusion for each candidate and cite the premise or paragraph that explains any difference. Use the investigation to compare the model’s inputs and outputs with your own reading. Independent practitioner review remains open. [Finding template](../.github/ISSUE_TEMPLATE/source-review.md) · [Investigation register](../examples/scope3/investigation.md)

## Reproduce the film

From the repository root, run the following command. It renders the poster, MP4 and animated GIF into `media/`. Use `--output-dir` to choose another directory and `--font-dir` to locate the DejaVu font files on another system.

```sh
python3 tools/render_review_film.py
```

The published render used Python 3.12.14, Pillow 13.0.0, FFmpeg 7.1.5 with libx264, and DejaVu 2.37. The generator draws each frame locally. The film is silent H.264, 960 × 768 pixels at 24 frames per second. The 640 × 512 looping GIF carries the same 36-second story using a shared 192-color palette and holds for static frames. [Generator](../tools/render_review_film.py)

Original script, illustrations, animation, captions and poster by the sustainability reporting review index contributors, distributed under Apache License 2.0. DejaVu fonts are rasterized in the media. Their font programs and license have separate terms. The IFRS Foundation material is accessible through the official links above under the publisher's terms. [Project license](../LICENSE) · [Font notices](FONT-NOTICES.txt) · [Publisher permissions](https://www.ifrs.org/products-and-services/sustainability-products-and-services/ifrs-sustainability-licensing/)
