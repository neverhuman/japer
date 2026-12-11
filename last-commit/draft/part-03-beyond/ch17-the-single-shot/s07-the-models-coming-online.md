## The Models Coming Online {#sec-17-7}

Public models emit predictions or classifier weights, shown beside unpublished pilots (`†`) in Table 17-2.

### What Has Been Published {#sec-17-7-1}

TabPFN uses a 50/50 structural causal (SCM) and Bayesian neural (BNN) prior to emit in-context predictions for up to 1,000 rows, 100 purely numeric complete features, and 10 classes [@hollmann2023]. <!-- L-63b --> Ha, Dai, and Le coined *hypernetworks* using a smaller net to emit weights for a larger one, following earlier fast-weight work [@ha2017]. <!-- L-63d --> Reversing that ratio, MotherNet's 89M-parameter model emits rank-32 predicted-plus-fixed weights for a two-layer, 512-unit classifier across 30 OpenML-CC18 sets under 2,000 rows (with categoricals and missing values) and a 3,000-row TabZilla subsample, capped near 5,000 rows [@mueller2025-mothernet] [VERIFY]. <!-- X-19 --> By contrast, the author's group's self-reported, unreproduced [public study](https://veox.ai/resources/unnatural-selection) uses evolutionary search (thirty minutes to days) across seven tabular benchmarks, detailed in Chapter 16 [VERIFY]. <!-- X-25 --> <!-- index: hypernetwork -->

Table: Table 17-2. Three classes of one-pass output.

| Precedent | Output | Scope | Class |
| ---------------- | ---------------- | ---------------- | ---------------- |
| TabPFN | Predictions | `<=1,000` rows, `100` numeric | Published |
| MotherNet | Rank-32 MLP | `100` cols, `~5,000`-row cap | Published |
| Pilots (`†`) | Code / pick | `10` synthetic, `1,649` tasks | Unpublished |

### What the Author's Manuscripts Report {#sec-17-7-2}

The author's manuscript (`†`, sanitized pending release) reports about 13 ms median warm latency (13.26 ms unrounded) to fitted Rust on ten synthetic regression tasks, ten of ten builds, and optimized compile under half a second (0.394 s), yet separate pilot designs leave speed and utility unlinked on one artifact [DECISION: D-06] [DECISION: D-24] [A-18] [A-07] [VERIFY]. <!-- R-EZ-01 R-EZ-02 B-10 -->

A related author manuscript (`†`) reports 353 of 1,649 wins (about 21%) against a 473-recipe ensemble, with its 600-task atlas (353 wins, 247 closest losses) selected by outcome [A-07] [VERIFY]. <!-- R-EZ-03 R-OT-08 -->

### What Is Not yet Shown {#sec-17-7-3}

Advancing from 2023 predictions to 2025 weights marks steady narrow-domain progress, yet the manuscript's code link was unavailable earlier, and joint testing (`B-10`) plus independent replay remain open [@hollmann2023; @mueller2025-mothernet] [E-7] [EXPERIMENT NOT RUN] [A-07] [VERIFY]. <!-- L-63b X-19 R-EZ-01 B-10 E-7 -->

> **Engine Room.** Author single-shot research prototypes (unpublished, snapshot reviewed December 10, 2026, codenames held pending release) [A-18] [A-07]. <!-- B-10 E-7 --> <!-- index: Engine Room; B-10 -->
>
> **What it is.** Two unpublished author-manuscript tracks (`†`): a single-pass fitted-source pilot and a learned first-move model [VERIFY]. <!-- R-EZ-01 R-EZ-03 -->
>
> **Wins.** First pilot delivers fitted Rust at a 13.26 ms warm median across ten synthetic benchmarks (all ten compile cleanly, 0.394 s optimized median) [VERIFY]. <!-- R-EZ-01 R-EZ-02 --> Second beats a 473-recipe ensemble on 353 of 1,649 matched tasks, roughly 21% [VERIFY]. <!-- R-EZ-03 R-OT-08 -->
>
> **Gaps.** Delivery and utility pilots use separate designs, covering ten synthetic tasks only, with an earlier unavailable code link, an outcome-selected 600-task atlas, and nothing public or replayed [VERIFY]. <!-- R-EZ-01 R-EZ-02 R-EZ-03 B-10 -->
>
> **Blocker.** B-10 (P2), leaving the joint claim untested on one committed artifact. <!-- B-10 -->
>
> **How it closes.** Experiment E-7 and gate A-07 require one hash-committed artifact clearing novelty and held-out utility with zero selection feedback, independently replayed [A-07] [E-7] [EXPERIMENT NOT RUN]. <!-- E-7 -->

> **Failure File.** An atlas selected by outcome (`†`). A related author manuscript builds a 600-task gallery from 353 of 1,649 task wins (about 21% overall) paired with the 247 narrowest misses [A-07] [VERIFY]. <!-- R-EZ-03 R-OT-08 --> That gallery omits 1,049 wider losses [VERIFY]. <!-- R-EZ-03 R-OT-08 --> Readers inspecting only the atlas see close contests with a slight edge, missing the long tail of defeats. Outcome-filtered displays skew judgment immediately. Always print the full denominator beside every curated slice so performance reads honestly. <!-- spine --> <!-- index: Failure File; selected atlas -->
