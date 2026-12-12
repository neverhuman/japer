## Learning Across a Data Firewall {#sec-13-10}

A team wants to learn from private failure traces. The owner needs to decide what an outside builder may see and where the final judgment will take place.

### The Firewall Problem {#sec-13-10-1}

Start by splitting the real records. Keep one set inside the boundary, untouched by fitting and candidate selection.

### Compiling a Table into a Small Program {#sec-13-10-2}

Figure 13-6 shows the handoff. Give the outside builder a representation fitted to the remainder. Return its model to the owner for scoring on real held-out cases [@esteban2017]. If the builder receives detailed feedback on that set and tries again, it has become development data.

![Figure 13-6. Trust-boundary workflow for compiling a private table inside a firewall and scoring returned models on real held-out rows.](../figures/ch13/fig-13-6-data-that-cannot-move.svg){#fig-13-6 alt="Two-zone diagram across an owner firewall showing split-before-fitting, compiling a compact program with zero raw rows, external training, and internal scoring on real rows."}

### Measuring Transfer {#sec-13-10-3}

Figure 13-7 shows both controls. <!-- E-8 --> The tabular pilot makes the choice of control concrete. Its compact program could beat a subsample limited to the same byte budget. Against full real training data, the reported ROC-AUC difference was −0.0008 (95% interval −0.0032 to +0.0022). <!-- E-8 --> That interval admits both a gain and a loss. Claiming equivalence requires a margin chosen before the comparison and a test against that margin [@lakens2017]. <!-- E-8 -->

![Figure 13-7. Open tabular split-before-fitting confirmation pilot (E-8, 6 public regimes × 2 evaluators = 12 paired cells, December 11, 2026), showing gains over matched-byte subsamples and exact paired deltas with 95% intervals against full training rather than unproven parity (experiments/e08_compiled_data/).](../figures/ch13/fig-13-7-open-tabular-confirmation.svg){#fig-13-7 alt="Two-panel forest plot comparing compiled tabular data against matched-byte real rows and full training across 12 paired cells, reporting exact ROC-AUC and Macro-F1 deltas with 95 percent bootstrap intervals and noting that DCR is not formal differential privacy."}

For a coding evaluation, make the same choice explicit: will the alternative train on the same number of bytes, or on every eligible trace? Those comparisons answer different purchasing decisions.

### Privacy, Stated Honestly {#sec-13-10-4}

A byte limit also says little about disclosure risk. A formal privacy claim needs its own mechanism and accounting [@dwork2017]. The companion’s `experiments/e08_compiled_data` directory contains the full control comparisons. <!-- E-8 -->

### Limits {#sec-13-10-5}

The evaluator can establish predictive performance on held-out cases. The owner still decides which artifacts may leave.

> **The Lab (constructed).** [LAB] After W-17 clears its fourteen-night observation window, the eval lead converts its trace, receipts, and incident log (joined by digest `D1`) into fourteen eval cases: ten visible regression cases and four hidden cases, including a fresh `deadline_revision` variant testing `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` while keeping the queue read-only and CSV bytes unchanged. <!-- illustrative -->
>
> Next, an external builder trains a miss predictor from a compiled tabular summary produced inside the firewall (carrying zero formal differential privacy) and scored inside on real rows. <!-- illustrative --> The candidate posts +0.012 ROC-AUC (95% confidence interval [−0.018, +0.042]), spanning zero without clearing a pre-registered noninferiority bound, so the verdict is HOLD. <!-- illustrative -->
>
> **Artifact:** eval pack W-17 and its HOLD data decision record. <!-- illustrative --> <!-- index: The Lab -->
