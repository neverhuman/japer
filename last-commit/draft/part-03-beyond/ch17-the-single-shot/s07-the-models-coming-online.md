## The Models Coming Online {#sec-17-7}

Public models emit tabular predictions or classifier weights alongside unpublished research pilots in Table 17-2.

### What Has Been Published {#sec-17-7-1}

TabPFN uses a 50/50 structural causal and Bayesian neural prior to emit in-context predictions for up to 1,000 rows, 100 numeric complete features, and 10 classes [@hollmann2023]. Ha, Dai, and Le coined *hypernetworks* using a smaller network to emit weights for a larger one, extending earlier fast-weight research [@ha2017]. Reversing that ratio, MotherNet's 89M-parameter model emits rank-32 weights for a two-layer, 512-unit classifier across 30 OpenML-CC18 sets under 2,000 rows and a 3,000-row TabZilla subsample, capped near 5,000 rows [@mueller2025-mothernet]. <!-- X-19 --> By contrast, the evolutionary tabular study noted in Chapter 16 runs search for thirty minutes to days across seven datasets. <!-- X-25 --> <!-- index: hypernetwork -->

Table: Table 17-2. Three classes of first-artifact output.

| Precedent | Output | Scope | Class |
| ---------------- | ---------------- | ---------------- | ---------------- |
| TabPFN | Predictions | `<=1,000` rows, `100` numeric | Published |
| MotherNet | Rank-32 MLP | `100` cols, `~5,000`-row cap | Published |
| Author pilots | Code or pick | `10` synthetic, `1,649` tasks | Unpublished |

### What the Author's Manuscripts Report {#sec-17-7-2}

One unpublished author manuscript reports about 13 ms median warm latency (13.26 ms exact) to fitted Rust source on ten synthetic regression tasks, ten of ten builds, and optimized compilation under half a second (0.394 s), while evaluating downstream utility under a separate experimental design. <!-- R-EZ-01 R-EZ-02 B-10 --> A related manuscript reports 353 of 1,649 wins (about 21%) against a 473-recipe ensemble, displaying a 600-task gallery of 353 wins and 247 closest losses selected by outcome. <!-- R-EZ-03 R-OT-08 -->

### What Is Not yet Shown {#sec-17-7-3}

Advancing from predictions to emitted classifier weights marks real progress, yet the unpublished code-emission manuscripts still lack public artifacts and independent replay, leaving full five-arm confirmation open beyond Section 17.6's automated pilot [@hollmann2023; @mueller2025-mothernet]. <!-- X-19 R-EZ-01 B-10 E-7 -->

> **Engine Room.** **Field reference:** Separating emission speed from held-out utility on one committed artifact (unpublished prototype records, reviewed December 2026). <!-- B-10 E-7 --> **What it is.** Two experimental weight-search tracks: warm fitted-source emission and learned first-move selection. <!-- R-EZ-01 R-EZ-03 --> **Wins.** One track emits compilable Rust on ten synthetic tasks in milliseconds, and the other beats a 473-recipe ensemble on 353 of 1,649 tasks. <!-- R-EZ-01 R-EZ-02 R-EZ-03 R-OT-08 --> **Gaps.** Open Edge: speed and utility ran on separate experimental designs without public code or independent replay. <!-- R-EZ-01 R-EZ-02 R-EZ-03 B-10 --> **Blocker.** No single manuscript artifact joins delivery, novelty, and held-out utility behind an external audit yet. <!-- B-10 --> **How it closes.** Adding the fifth human-expert arm to E-7, releasing immutable artifacts, and passing independent replay closes the gate. <!-- E-7 --> <!-- index: Engine Room; B-10 -->

> **Failure File.** An atlas selected by outcome. Filtering Section 17.7.2's 1,649-task denominator down to a 600-task display of all 353 wins plus the 247 narrowest misses drops 1,049 wider defeats from view. <!-- R-EZ-03 R-OT-08 --> Readers inspecting only that gallery see close contests with a slight edge and miss the tail of losses. Always print the full denominator beside every curated slice so performance reads honestly. <!-- spine --> <!-- index: Failure File; selected atlas -->
