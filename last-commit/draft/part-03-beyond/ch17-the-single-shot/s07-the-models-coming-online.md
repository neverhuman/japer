## The Models Coming Online {#sec-17-7}

Public models emit tabular predictions or classifier weights alongside unpublished research pilots in Table 17-2.

### What Has Been Published {#sec-17-7-1}

TabPFN uses a 50/50 structural causal and Bayesian neural prior to emit in-context predictions for up to 1,000 rows, 100 numeric complete features, and 10 classes [@hollmann2023]. Ha, Dai, and Le coined *hypernetworks* using a smaller network to emit weights for a larger one, extending earlier fast-weight research [@ha2017]. MotherNet generates a child classifier’s weights from a training set [@mueller2025-mothernet]. <!-- X-19 --> Ask for a new prediction problem, and you can check those weights directly. Generating executable source adds a second question. Can a fresh machine build what you received? <!-- index: hypernetwork -->

Table: Table 17-2. Three classes of first-artifact output.

| Precedent | Output | Scope | Class |
| ---------------- | ---------------- | ---------------- | ---------------- |
| TabPFN | Predictions | `<=1,000` rows, `100` numeric | Published |
| MotherNet | Rank-32 MLP | `100` cols, `~5,000`-row cap | Published |
| Author pilots | Code or pick | `10` synthetic, `1,649` tasks | Unpublished |

### What the Author's Manuscripts Report {#sec-17-7-2}

One unpublished author manuscript reports a median of 13.26 ms across warm case medians to fitted Rust source on ten synthetic regression tasks, ten of ten builds, and a median optimized compile time of 0.394 s, while evaluating downstream utility under a separate experimental design. <!-- R-EZ-01 R-EZ-02 B-10 -->

### What Is Not yet Shown {#sec-17-7-3}

Advancing from predictions to emitted classifier weights marks real progress, yet the unpublished code-emission manuscripts still lack public artifacts and independent replay, leaving full five-arm confirmation open beyond Section 17.6's automated pilot [@hollmann2023; @mueller2025-mothernet]. <!-- X-19 R-EZ-01 B-10 E-7 -->

> **Engine Room.** **Field reference:** Separating emission speed from held-out utility on one committed artifact (unpublished prototype records, reviewed December 2026). <!-- B-10 E-7 --> **What it is.** A source-return pilot with a separate utility study. <!-- R-EZ-01 --> **Wins.** The ten synthetic cases all produced compilable Rust. <!-- R-EZ-01 R-EZ-02 --> **Gaps.** Open Edge: speed and utility ran on separate experimental designs without public code or independent replay. <!-- R-EZ-01 R-EZ-02 B-10 --> **Blocker.** No single manuscript artifact joins delivery, novelty, and held-out utility behind an external audit yet. <!-- B-10 --> **How it closes.** Adding the fifth human-expert arm to E-7, releasing immutable artifacts, and passing independent replay closes the gate. <!-- E-7 --> <!-- index: Engine Room; B-10 -->

> **Failure File.** An atlas selected by outcome. In the constructed example in Figure 16-4, filtering a 1,649-task roster down to a 600-task display of all 353 wins plus the 247 narrowest misses drops 1,049 wider defeats from view. <!-- illustrative --> Readers inspecting only that gallery see close contests with a slight edge and miss the tail of losses. Always print the full denominator beside every curated slice so performance reads honestly. <!-- spine --> <!-- index: Failure File; selected atlas -->
