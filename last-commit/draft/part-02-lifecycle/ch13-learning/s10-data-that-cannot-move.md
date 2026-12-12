## Data That Cannot Move {#sec-13-10}

When regulation or customer contracts pin private tables behind a firewall, treat cross-boundary transfer as a narrow, privacy-honest interface rather than a sprawling detour from software engineering.

### The Firewall Problem {#sec-13-10-1}

Regulated teams hold sensitive tables inside private subnets while external builders work outside. Prefer clean-room compute or aggregates first, and compile a synthetic representation only when raw rows cannot leave the boundary.

### Compiling a Table into a Small Program {#sec-13-10-2}

*Compiled data*{.def} is a compact fit-only program holding statistical summaries and schema of a private table so outside teams can sample synthetic rows without viewing raw records. Split untouched real held-out rows *before* fitting (Figure 13-6). DOPE, our reference tabular compiler, caps output at 2,048 bytes storing "fitted statistical summaries and schema," enforcing fit-only construction, a 10-row support floor, and zero raw-value echo [@dope-ceo-brief; @dope-roadmap]. <!-- R-DP-01 R-DP-04 R-DP-06 -->

![Figure 13-6. Trust-boundary workflow for compiling a private table inside a firewall and scoring returned models on real held-out rows.](../figures/ch13/fig-13-6-data-that-cannot-move.svg){#fig-13-6 alt="Two-zone diagram across an owner firewall showing split-before-fitting, compiling a compact program with zero raw rows, external training, and internal scoring on real rows."}

### Measuring Transfer {#sec-13-10-3}

**Privacy-Preserving Compiled Data (Compact Reference).** Following Esteban, Hyland, and Rätsch's (2017) "Train on Synthetic, Test on Real" (TSTR) protocol [@esteban2017], DOPE v3 at 4x sampling reached 87.9 points (median 1,787 bytes) against 96.1 for real rows and 77.2 for uncapped ARF on selection-exposed development splits. <!-- L-92 R-DP-02 R-DP-07 --> Its +10.8-point lead over ARF crosses zero (Figure 13-3), and full benchmark tables live in the companion repository and Appendix C [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 -->

Our December 11, 2026 split-before-fitting pilot (`E-8`, 6 public regimes × 2 evaluators = 12 paired cells, 25 KB zlib cap, archived in `experiments/e08_compiled_data/`, Figure 13-7) compared compiled artifacts (1.5 to 16.9 KB) against matched-byte real subsamples and full 70% training splits (7 of 10 rows). <!-- E-8 --> Compiled 4x beat matched-byte real rows in 12 of 12 ROC-AUC cells (+0.0239 ROC-AUC, 95% confidence interval [+0.0096, +0.0395]) and gained +0.0500 Macro-F1 (95% confidence interval [+0.0112, +0.0994], 9 wins, 1 tie, 2 losses). <!-- E-8 -->

Against full real training data, compiled 4x posted −0.0008 ROC-AUC (95% confidence interval [−0.0032, +0.0022]) and −0.0074 Macro-F1 (95% confidence interval [−0.0155, +0.0016], worst cell −0.0314 on breast cancer / LogReg). <!-- E-8 --> Apply Lakens's (2017) equivalence discipline strictly [@lakens2017]. Never call a zero-crossing interval statistical "PARITY," because failing to reject zero difference never establishes equivalence [@lakens2017]. Establishing equivalence or noninferiority requires a pre-registered equivalence margin (such as `delta = ±0.01` ROC-AUC) tested with two one-sided tests (TOST) so both interval bounds sit strictly inside that margin [@lakens2017]. Here, ROC-AUC shows no detected difference within `[−0.0032, +0.0022]` (inside an illustrative `±0.01` bound), while Macro-F1's `[−0.0155, +0.0016]` crosses `−0.01`. <!-- E-8 -->

![Figure 13-7. Open tabular split-before-fitting confirmation pilot (E-8, 6 public regimes × 2 evaluators = 12 paired cells, December 11, 2026), showing gains over matched-byte subsamples and exact paired deltas with 95% intervals against full training rather than unproven parity (experiments/e08_compiled_data/).](../figures/ch13/fig-13-7-open-tabular-confirmation.svg){#fig-13-7 alt="Two-panel forest plot comparing compiled tabular data against matched-byte real rows and full training across 12 paired cells, reporting exact ROC-AUC and Macro-F1 deltas with 95 percent bootstrap intervals and noting that DCR is not formal differential privacy."}

### Privacy, Stated Honestly {#sec-13-10-4}

Small byte caps are not formal differential privacy. Dwork and colleagues require "that neighboring datasets lead to very similar distributions on transcripts" [@dwork2017; @dwork2006a]. <!-- L-93 --> DOPE explicitly reports "no formal differential privacy mechanism and not HIPAA de-identification" [@dope-readme], and E-8's Distance to Closest Record metric serves strictly as a leakage diagnostic. <!-- R-DP-03 E-8 -->

### Limits {#sec-13-10-5}

DOPE remains tabular-only (never code, traces, or speech), hits 0.967 boosted-tree discriminator AUC on exposed splits, and holds at v4 pending sealed enterprise panels [@dope-readme; @dope-roadmap; @dope-scoreboard-v4]. <!-- R-DP-01 R-DP-05 R-DP-08 E-8 B-08 spine --> Full DOPE diagnostic tables live in the companion repository and Appendix C. <!-- R-DP-01 --> <!-- index: compiled data; DOPE; Train on Synthetic, Test on Real; differential privacy; HIPAA de-identification -->

> **Engine Room.** Field Reference: Privacy-Preserving Compiled Tabular Transfer (DOPE v3.0.0, reviewed December 2026) [@dope-readme; @dope-engine-cargo; @dope-status]. <!-- R-DP-01 -->
>
> **What it is.** A compact fit-only tabular compiler demonstrating split-before-fitting synthetic transfer under a strict 2,048-byte artifact cap without moving raw rows across a firewall [@dope-readme; @dope-ceo-brief]. <!-- R-DP-01 R-DP-04 spine -->
>
> **Wins.** Enforces predeclared decision bars, prints selection-exposure tags and zero-crossing intervals upfront, and validates split-before-fitting transfer on open tabular regimes under E-8 [@dope-readme; @dope-status]. <!-- R-DP-02 R-DP-07 E-8 -->
>
> **Gaps.** Open Edge: scope is tabular-only (not coding agents), development rows remain selection-exposed with no formal differential privacy, and synthetic rows remain separable (0.967 discriminator AUC) [@dope-readme; @dope-roadmap]. <!-- R-DP-03 R-DP-05 R-DP-07 -->
>
> **Blocker.** Sealed private enterprise confirmation and formal differential-privacy mechanisms remain open at scientific status HOLD. <!-- B-08 R-DP-08 -->
>
> **How it closes.** Run pre-registered sealed private panels with explicit TOST equivalence margins [@lakens2017], add formal privacy accounting, and track full tables and pinned commits in the companion repository. <!-- E-8 B-08 --> <!-- index: Engine Room -->

> **The Lab (constructed).** [LAB] After W-17 clears its fourteen-night observation window, the eval lead converts its trace, receipts, and incident log (joined by digest `D1`) into fourteen eval cases: ten visible regression cases and four hidden cases, including a fresh `deadline_revision` variant testing `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` while keeping the queue read-only and CSV bytes unchanged. <!-- illustrative -->
>
> Next, an external builder trains a miss predictor from a compiled tabular summary produced inside the firewall (carrying zero formal differential privacy) and scored inside on real rows. <!-- illustrative --> The candidate posts +0.012 ROC-AUC (95% confidence interval [−0.018, +0.042]), spanning zero without clearing a pre-registered noninferiority bound, so the verdict is HOLD. <!-- illustrative -->
>
> **Artifact:** eval pack W-17 and its HOLD data decision record. <!-- illustrative --> <!-- index: The Lab -->
