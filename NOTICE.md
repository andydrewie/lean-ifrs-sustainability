# Copyright and licensing

Copyright 2026 lean-ifrs-sustainability contributors.

The Apache License, Version 2.0 covers the contributors’ original public software, diagrams, film, fictional cases, review materials and research notes in this repository. The grant extends to rights the contributors can license. The downloadable reviewer brief includes its font notices. Font notices for the film and attribution for the reference study accompany those materials. [License](LICENSE) · [Film font notices](media/FONT-NOTICES.txt) · [Reference study](study/lean-us-law/README.md)

## Public reading and evidence

Start with the dated official paragraph references and the assumptions for the worked case. The public example states the project’s interpretation and shows what its Lean proof checks under that reading. Readers may reuse these original public materials under the Apache license. Publisher texts, trademarks and other third-party materials retain their own terms. This independent project claims no publisher endorsement. [Case evidence](examples/scope3/evidence.md) · [Public proof and reproduction instructions](examples/scope3/README.md) · [IFRS Foundation terms](https://www.ifrs.org/legal/terms-and-conditions/) · [Sustainability licensing](https://www.ifrs.org/products-and-services/sustainability-products-and-services/ifrs-sustainability-licensing/) · [GHG Protocol terms](https://ghgprotocol.org/terms-use)

## Separate research implementation

The separate research tag `v0.2.1`, commit `08727d343bc466c44232ed7091e6a31646ab56e9`, identifies an earlier runnable implementation for reviewers with authorized access. Its notice recorded an unresolved distribution question. That tag carried no Apache license. A later notice in that separate project granted Apache-2.0 prospectively to specified build and review infrastructure. The grant there excludes its standards-specific model, interpretations, result records, presentation scripts, graphics and film. Those materials remain outside this public distribution. The evidence and proof links above lead to the separately authored public case.

During this revision we inspected the exact tag and ran its verification target in an isolated checkout with Lean 4.35.0. It already represented the first and second reporting periods, the relation between a figure’s role and its year, prior relief history, joint satisfaction and a failing report. It compiled its proofs and reproduced its case exports. Its media check verified recorded file hashes. Readers of this repository cannot use that commit alone to inspect or rerun those separate artifacts.

The earlier public [pilot at 13abd02](https://github.com/andydrewie/lean-ifrs-sustainability/tree/13abd0247958c6f1fc72bf94c966de270ffed4fc) supplied the two final treatments. This revision reuses its publicly licensed finite-search code, scenario and source research. The public fact-driven rules and controls were authored here and compile from this checkout alone. No private checkout, result file or publisher text is a build input. [Public rules](examples/scope3/PairedReports.lean) · [Source-to-rule trace](examples/scope3/evidence.md) · [Executable controls](tests/README.md)
