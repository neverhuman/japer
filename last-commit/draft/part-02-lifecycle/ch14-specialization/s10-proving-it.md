## Proving It {#sec-14-10}

A tuned checkpoint that looks crisp in interactive demos can still lose money or memorize repo names. Experiment E-4 tests Thesis T-06 under rules strict enough to return a clean null. <!-- E-4 T-06 --> Unlike static leaderboard snapshots, its protocol measures forward-in-time transfer under real repository churn and charges every training bill back to validated outcomes. <!-- index: E-4; factorial design; held-out families; time split -->

### Canon by Tuning {#sec-14-10-1}

Experiment E-4 post-trains one open-weight coder in the 30 to 100 billion class on licensed, deduplicated canonical repositories and accepted trajectories. <!-- E-4 --> Its design builds a two-by-two crossing of code layout against model state, pairing canonical versus legacy code (where "legacy" is the E-4 protocol's arm label) with base versus tuned weights. <!-- E-4 --> Figure 14-4 lays out all four cells and what each cell isolates, so you won't credit tuning for gains that canonical cleanup (cell C, paired with E-3) already captured.

Fix the planner tier and register a general hosted comparator before starting. Stop immediately under B-09's stop rules if eval leakage appears, training terms turn unauditable, or retrieval explains the gain. <!-- B-09 --> I also flag an omitted generic-trajectory control arm at matched rights and budget, separating narrow canonical fit from broad post-training polish [AUTHOR: approve]. <!-- E-4 -->

![Figure 14-4. Two-by-two factorial experiment design comparing code type against model state, with cell interpretations.](../figures/ch14/fig-14-4-e4-factorial-matrix.svg){#fig-14-4 alt="A two-by-two factorial matrix diagram with columns labeled base 30 to 100 billion model and canon-tuned 30 to 100 billion model, and rows labeled legacy code, E-4 protocol arm, and canonical code. Every cell is marked not run and carries no numeric result. Top-left cell A, baseline, states reference pass rate and cost on older layout. Top-right cell B, tuning alone, states tests transfer and notes a gain here suggests general tuning instead of canon fit. Bottom-left cell C, canon alone, states isolates repository-standard effect and notes it may win alone. Bottom-right cell D, canon plus tuning, carries a heavy border, corner hatching, and a star tag, stating target interaction that must beat cells A, B, C, and a named baseline after amortizing training cost. A shaded footer strip lists outcomes on held-out repository families and a later time split: pass rate, fault checks, and amortized cost per validated outcome. A dashed lower strip lists stop rules for leakage, unauditable terms, or retrieval-explained gains, and notes that a generic-trajectory tuning arm is not part of E-4."}

### Held-Out Families and Time Splits {#sec-14-10-2}

Random file splits flatter weak models because helper signatures leak across sibling modules. E-4 withholds entire repository families and scores strictly on issues authored after the training cutoff, exposing dependency and API drift over time. <!-- E-4 --> You wait longer for verdicts and train on slightly fewer leaves, yet weaker splits confuse recall with transfer. Compare two canonical patches in a transfer repository with renamed modules where only one preserves an export receipt across restart. <!-- illustrative --> Matching layout conventions while dropping the restart behavior still fails the oracle.

### Amortizing Training Cost {#sec-14-10-3}

Raw inference pricing tilts the table toward self-hosting because it hides engineering setup, curation pipelines, training runs, evaluation compute, and discarded sweeps. Divide that full outlay across the checkpoint's realistic service life, add reserved hosting rent, and add variable serving plus escalation spend per validated outcome. <!-- E-4 --> Only then can you judge whether a specialist beats your hosted baseline on money instead of vanity metrics. <!-- index: Run the Numbers; break-even analysis -->

> **Run the Numbers.** Illustrative monthly break-even calculation (no observed production billing): <!-- illustrative -->
>
> - Tune, eval, and qualification including failed trials: $3,600 over 3 months, or $1,200 per month. <!-- illustrative -->
> - Reserved GPU hosting: $600 per month ($1,800 total fixed overhead). <!-- illustrative -->
> - Cheapest hosted tier: $0.18 per accepted leaf. <!-- illustrative -->
> - Tuned variable serving plus retry escalation: $0.06 per accepted leaf ($0.12 saved). <!-- illustrative -->
> - Break-even volume: $1,800 divided by $0.12 equals 15,000 eligible accepted leaves per month. <!-- illustrative -->
> - Shorter lifetime sensitivity: dropping useful life from 3 months to 1.5 months lifts fixed overhead to $3,000 per month and break-even to 25,000 leaves per month (Figure 14-5). <!-- illustrative -->
>
> All numbers are illustrative. <!-- illustrative -->

![Figure 14-5. Illustrative amortized cost per accepted leaf versus monthly eligible volume across two tune lifetimes.](../figures/ch14/fig-14-6-breakeven-volume.svg){#fig-14-5 alt="An illustrative line chart whose axes start at zero. The horizontal axis shows eligible accepted leaves per month from 0 to 40 thousand, and the vertical axis shows illustrative cost per accepted leaf in US dollars from 0.00 to 0.50. A flat dotted horizontal line at 0.18 dollars represents the hosted cheapest tier. A solid curve with a circle marker, representing a tuned tier with a 3-month useful life, slopes downward toward a 0.06-dollar variable floor and crosses the hosted line at 15 thousand leaves per month. A dashed curve with a square marker, representing a 1.5-month useful life, lies higher and crosses the hosted line at 25 thousand leaves per month. Dashed vertical drop-lines mark both crossings, and an inset box lists illustrative assumptions of 3,600 dollars per tune, 600 dollars per month hosting, and 0.06 dollars variable cost per leaf."}

A reproducible GPU-ready drop-in validation harness (`experiments/e04_canon_coder/`) exercises the license allowlist filter, family-and-time leakage alarm, 2x2 stop rules, and break-even math (15,000 leaves per month at 3-month payback, 25,000 at 1.5-month payback) offline before cluster allocation. <!-- E-4 illustrative --> Actual 30B to 100B weight fine-tuning remains hardware-blocked on multi-GPU capacity [EXPERIMENT NOT RUN]. <!-- E-4 -->
