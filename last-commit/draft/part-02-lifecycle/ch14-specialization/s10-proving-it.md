## Proving It {#sec-14-10}

A tuned checkpoint that shines in interactive demos can still lose money or memorize filenames. Experiment E-4 tests Thesis T-06 under rules strict enough to emit a clean null. <!-- E-4 T-06 --> <!-- index: E-4; factorial design; held-out families; time split -->

### Canon by Tuning {#sec-14-10-1}

Experiment E-4 post-trains an open-weight coder (tested across the experimental 30 to 100 billion bracket) on licensed, deduplicated canonical repositories and accepted trajectories. <!-- E-4 --> Its two-by-two design crosses code layout (canonical versus legacy) against weights (base versus tuned) so you never credit fine-tuning for gains canonical cleanup alone (cell C, paired with E-3) already won (Figure 14-4). <!-- E-4 --> Fix the planner tier, name a hosted comparator upfront, and stop immediately if eval leakage, unauditable terms, or retrieval-explained gains appear. <!-- B-09 E-4 -->

![Figure 14-4. Two-by-two factorial experiment design comparing code type against model state, with cell interpretations.](../figures/ch14/fig-14-4-e4-factorial-matrix.svg){#fig-14-4 alt="Two-by-two factorial matrix crossing legacy versus canonical code against base versus canon-tuned weights on held-out families and later time splits, with stop rules for leakage or retrieval-explained lift."}

### Held-Out Families and Time Splits {#sec-14-10-2}

Random file splits let helper signatures leak across sibling modules. E-4 withholds whole repository families and evaluates strictly on issues authored after the training cutoff, exposing API and dependency drift over time. <!-- E-4 --> Matching local style while dropping restart behavior still fails the contract gate.

### Amortizing Training Cost {#sec-14-10-3}

Raw inference pricing flatters self-hosting by hiding curation, training compute, eval runs, and failed sweeps. Divide full training spend across realistic checkpoint lifetime, add reserved GPU rent, and add variable serving plus escalation cost per validated outcome (Figure 14-5). <!-- E-4 -->

> **Run the Numbers.** [MODEL] Monthly break-even math for a tuned specialist: <!-- illustrative -->
>
> - Tune, eval, and qualification including failed trials: $3,600 over 3 months ($1,200/month). <!-- illustrative -->
> - Reserved GPU hosting: $600/month ($1,800 total fixed overhead). <!-- illustrative -->
> - Cheapest hosted tier: $0.18 per accepted leaf versus $0.06 variable tuned serving plus escalation ($0.12 saved). <!-- illustrative -->
> - Break-even volume: $1,800 / $0.12 = 15,000 eligible accepted leaves per month. <!-- illustrative -->
> - Shorter lifetime sensitivity: cutting useful life from 3 to 1.5 months raises fixed load to $3,000/month and break-even to 25,000 leaves/month (Figure 14-5). <!-- illustrative -->

![Figure 14-5. [MODEL] Amortized cost per accepted leaf versus monthly eligible volume across two tune lifetimes.](../figures/ch14/fig-14-6-breakeven-volume.svg){#fig-14-5 alt="Line chart crossing flat $0.18 hosted leaf cost against declining amortized tuned-tier curves at 15,000 leaves/month (3-month lifetime) and 25,000 leaves/month (1.5-month lifetime)."}

Our offline harness (`experiments/e04_canon_coder/`) verifies rights filtering, family-and-time leakage alarms, stop rules, and break-even math ahead of multi-GPU training, which remains open on hardware capacity. <!-- E-4 illustrative -->
