### Did the first committed artifact pass all three gates?

The ledger contained a commitment before evaluation for every one of the 48 selected artifacts. Independent scoring reproduced all eight recorded fields on each artifact, including delivery, novelty against the catalog, and utility on held-out instances. The twelve matched families supply the denominator for each arm. <!-- E-7 -->

| Arm | Delivered | Novel | Held-out utility passed | All three |
| --- | ---: | ---: | ---: | ---: |
| Single emission (frontier) | 12 | 12 | 12 | 12 |
| Catalog retrieval | 12 | 0 | 0 | 0 |
| Best of four (mid tier) | 12 | 12 | 12 | 12 |
| Iterative refinement (mid tier) | 12 | 12 | 11 | 11 |

Table: Outcomes on twelve task families per arm. Each column scores the same hash-committed file.

The one iterative miss delivered a novel program. Its 9.25% utility gain fell below the registered 10% threshold. Single emission exceeded iterative refinement by one family in twelve, a paired difference of 8.3 percentage points (95% interval, −16.9 to 35.4 points). The two arms changed both model tier and generation strategy, so the difference cannot isolate either effect. The archive contained 120 candidates. Independent replay recovered the selected bytes in all 48 cases. The best-of-four selector fell back to ranking valid entries by length when its diversity calculation was unavailable. The as-run comparison is limited by that selector. The full protocol still requires a human comparator and independent generation with enforced feedback isolation. <!-- E-7 -->

A sensitivity analysis reused the four archived emissions for each family. Restoring the diversity calculation changed the selected program in two of twelve families. The analyst committed all twelve selections before rescoring them. Both the original selector and the repaired selector passed all three measures on twelve of twelve families. The held-out instances had already been used. This comparison isolates the change in ranking and leaves independent confirmation open. <!-- E-7 -->
