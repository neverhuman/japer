## Learning Across Data Firewalls {#sec-13-10}

When regulation or customer contracts lock private tables inside a subnet, treat cross-firewall learning as a narrow, privacy-honest boundary rather than a detour from software engineering. Prefer clean-room compute or SQL aggregates first. Compile a synthetic summary only when raw rows cannot cross the wall.

*Compiled data*{.def} is a compact fit-only program holding statistical summaries and schema of a private table so outside builders can sample synthetic rows without seeing raw records. Split untouched real held-out rows *before* fitting (Figure 13-6). DOPE, a reference tabular compiler, caps output at 2,048 bytes storing "fitted statistical summaries and schema," enforcing fit-only construction, a 10-row support floor, and zero raw-value echo [@dope-ceo-brief; @dope-roadmap]. <!-- R-DP-01 R-DP-04 R-DP-06 -->

![Figure 13-6. Trust-boundary workflow for compiling a private table inside a firewall and scoring returned models on real held-out rows.](../figures/ch13/fig-13-6-data-that-cannot-move.svg){#fig-13-6 alt="Two-zone diagram across an owner firewall showing split-before-fitting, compiling a compact program with zero raw rows, external training, and internal scoring on real rows."}

Following Esteban, Hyland, and Rätsch's (2017) "Train on Synthetic, Test on Real" protocol [@esteban2017], the split-before-fitting open tabular pilot (`experiments/e08_compiled_data/`, 12 paired cells across 6 public regimes and 2 evaluators, Figure 13-7) showed compiled 4x artifacts beating matched-byte real subsamples in 12 of 12 ROC-AUC cells (+0.0239, 95% confidence interval [+0.0096, +0.0395]). <!-- L-92 E-8 --> Against full real training data, compiled 4x posted −0.0008 ROC-AUC (95% confidence interval [−0.0032, +0.0022]) and −0.0074 Macro-F1 (95% confidence interval [−0.0155, +0.0016]). <!-- E-8 --> Applying Lakens's TOST discipline [@lakens2017], ROC-AUC falls inside an illustrative `±0.01` margin while Macro-F1 crosses `−0.01`, blocking any blanket parity claim. <!-- E-8 -->

State privacy limits plainly. Small byte caps are not formal differential privacy, which Dwork and colleagues define as requiring "that neighboring datasets lead to very similar distributions on transcripts" [@dwork2017; @dwork2006a]. <!-- L-93 --> DOPE explicitly carries "no formal differential privacy mechanism and not HIPAA de-identification" [@dope-readme], stays tabular-only (never code or agent traces), and holds detailed tables in Appendix C and the companion repository [@dope-roadmap; @dope-scoreboard-v4]. <!-- R-DP-01 R-DP-03 R-DP-05 R-DP-08 E-8 B-08 --> <!-- index: compiled data; DOPE; Train on Synthetic, Test on Real; differential privacy; HIPAA de-identification -->

![Figure 13-7. Open tabular split-before-fitting confirmation pilot (6 public regimes × 2 evaluators = 12 paired cells), showing gains over matched-byte subsamples and exact paired deltas with 95% intervals against full training rather than unproven parity (experiments/e08_compiled_data/). <!-- E-8 -->](../figures/ch13/fig-13-7-open-tabular-confirmation.svg){#fig-13-7 alt="Two-panel forest plot comparing compiled tabular data against matched-byte real rows and full training across 12 paired cells, reporting exact ROC-AUC and Macro-F1 deltas with 95 percent bootstrap intervals and noting that DCR is not formal differential privacy."}

> **Engine Room.** Field Reference: Cross-Firewall Compiled Tabular Transfer (DOPE v3.0.0, reviewed December 2026) [@dope-readme; @dope-engine-cargo; @dope-status]. <!-- R-DP-01 -->
>
> **What it is.** A compact fit-only tabular compiler demonstrating split-before-fitting synthetic transfer under a 2,048-byte cap without exporting raw rows [@dope-readme; @dope-ceo-brief]. <!-- R-DP-01 R-DP-04 spine -->
>
> **Wins.** Enforces predeclared decision bars, prints selection-exposure tags beside zero-crossing intervals, and verifies split-before-fitting transfer on open tabular regimes [@dope-readme; @dope-status]. <!-- R-DP-02 R-DP-07 E-8 -->
>
> **Gaps.** Open Edge: strictly tabular (not coding agents), development rows are selection-exposed with zero formal differential privacy, and synthetic rows stay separable (0.967 discriminator AUC) [@dope-readme; @dope-roadmap]. <!-- R-DP-03 R-DP-05 R-DP-07 -->
>
> **Blocker.** Sealed private enterprise confirmation and formal differential-privacy accounting stay at scientific status HOLD. <!-- B-08 R-DP-08 -->
>
> **How it closes.** Run pre-registered sealed private panels with explicit TOST bounds [@lakens2017], add formal privacy accounting, and archive full tables in the companion repository. <!-- E-8 B-08 --> <!-- index: Engine Room -->

> **The Lab (constructed).** After W-17 clears its fourteen-night observation window, the eval lead turns its trace, receipts, and incident log (joined by digest `D1`) into fourteen eval cases: ten visible regression cases and four hidden cases, including a fresh `deadline_revision` variant checking `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` while keeping the queue read-only and CSV bytes unchanged. <!-- illustrative -->
>
> Next, an external builder trains a miss predictor from a compiled tabular summary produced inside the firewall (with zero formal differential privacy) and scored inside on real rows. <!-- illustrative --> The candidate posts +0.012 ROC-AUC (95% confidence interval [−0.018, +0.042]), spanning zero without clearing a pre-registered noninferiority bound, so the verdict is HOLD. <!-- illustrative -->
>
> **Artifact:** eval pack W-17 and its HOLD data decision record. <!-- illustrative --> <!-- index: The Lab -->
