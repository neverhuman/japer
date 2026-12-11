## Data That Cannot Move {#sec-13-10}

When contracts or regulation pin private tables inside a firewall, treat data access as an interface problem with explicit limits.

### The Firewall Problem {#sec-13-10-1}

Regulated teams keep sensitive tables, like a carrier's nightly claims records, inside private subnets while external builders work outside. Hand-written fake schemas drop joint feature relationships, and exporting raw rows breaks custody. Clean-room compute sending code to the data, aggregate features, or licensed tables skip lossy encoding. Compile a table only when neither raw rows nor external training environments can cross your wall.

### Compiling a Table into a Small Program {#sec-13-10-2}

*Compiled data*{.def} is a compact, fit-only program storing statistical summaries and schema of a private table so synthetic rows can be drawn outside without moving raw rows. Always partition untouched real held-out rows before fitting. DOPE encodes a table and declared prediction target under a 2,048-byte cap storing "fitted statistical summaries and schema" [@dope-ceo-brief]. <!-- R-DP-01 R-DP-04 --> Three of its five evidence-bank invariants are fit-only construction, a 10-row support floor, and zero raw-value echo [@dope-roadmap]. <!-- R-DP-06 --> Figure 13-6 traces that workflow.

![Figure 13-6. Trust-boundary workflow for compiling a private table inside a firewall and scoring returned models on real held-out rows.](../figures/ch13/fig-13-6-data-that-cannot-move.svg){#fig-13-6 alt="A two-zone architecture diagram split vertically by a thick dashed wall labeled Owner firewall, trust boundary. On the left, shaded Inside owner boundary, a box labeled Raw private table divides at Split before fitting into an upper Training split and a lower Untouched real held-out split. The upper branch moves through step 1, Compile fit-only, and step 2, Inspect artifact, then sends an arrow rightward across the firewall labeled Compact compiled program, no raw rows. On the right, unshaded Outside boundary, step 3 samples synthetic rows and trains a candidate, returning an arrow leftward across the firewall labeled Trained candidate model into step 4, Score on real rows, which combines it with the untouched held-out split and leads to Promote or HOLD. A bordered note below states this is a tabular workflow only and keeping raw rows inside is not formal differential privacy without a separate mechanism."}

### Measuring Transfer {#sec-13-10-3}

Esteban, Hyland, and Rätsch (2017, Section 3.1.2, page 4) describe "Train on Synthetic, Test on Real" (TSTR) for medical time series, applied here to tabular transfer [@esteban2017]. <!-- L-92 --> DOPE scales 100 to match a second real training sample [@dope-readme]. <!-- R-DP-02 --> Table 13-2 lists DOPE v3's 4x-sampling development scores beside uncapped library defaults (imposing the 2,048-byte cap unrefitted scores 0.0) [@dope-readme]. <!-- R-DP-02 --> Both qualifiers apply throughout. Twenty-nine of 33 status-file rows carry the selection-exposed label, and the README paired difference over ARF (+10.8 points, 95% interval −3.5 to +29.5) includes zero [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 -->

Table: Table 13-2. DOPE v3 development-panel scores at 4x sampling, selection-exposed (R-DP-02, R-DP-03, R-DP-07, DOPE repository read December 10, 2026). <!-- R-DP-02 R-DP-03 R-DP-07 -->

| Method or reference | Artifact size (bytes) | Score (points) | Category |
| --------------------- | --------------------- | -------------- | ---------- |
| Real training rows | Uncapped | 96.1 | Reference |
| Bootstrap resample | Uncapped | 91.2 | Reference |
| DOPE v3 (4x sampling) | Median 1,787 | 87.9 | Compiled |
| ARF (defaults) | Uncapped | 77.2 | Baseline (+10.8 diff, crosses zero) |
| Gaussian copula | Uncapped | 40.2 | Baseline |
| TVAE | Uncapped | −3.9 | Baseline |
| Label shuffle | Uncapped | −16.4 | Control |
| Independent marginals | Uncapped | −22.2 | Control |
| CTGAN | Uncapped | −69.2 | Baseline |

### Privacy, Stated Honestly {#sec-13-10-4}

Tiny byte budgets and zero raw-row echo aren't formal differential privacy. Dwork, McSherry, Nissim, and Smith (2006) formulated that property as indistinguishability, renamed differential privacy at Michael Schroeder's suggestion in Dwork's later 2006 paper, requiring adjacent datasets that differ by one person's data to yield output distributions bounded by privacy loss epsilon [@dwork2006a]. <!-- L-93 --> Their journal text puts the requirement directly: "Differential privacy requires that neighboring datasets lead to very similar distributions on transcripts" [@dwork2017]. <!-- L-93 --> DOPE reports "no formal differential privacy mechanism and not HIPAA de-identification" [@dope-readme] [COUNSEL]. <!-- R-DP-03 -->

### Limits {#sec-13-10-5}

Three boundaries restrict DOPE today. <!-- R-DP-05 R-DP-08 spine --> Scope stays tabular, with no repository bridge to code, traces, or speech [@dope-readme]. <!-- R-DP-01 spine --> On those selection-exposed development splits (with ARF's paired 95% interval crossing zero), boosted-tree discriminator AUC hits 0.967, "so synthetic rows remain easy to distinguish from real rows" [@dope-roadmap]. <!-- R-DP-03 R-DP-05 R-DP-07 --> ARF leads on regression (92.9 versus 86.3) and the held-out MLP auditor (77.0 versus 65.1) [@dope-roadmap]. <!-- R-DP-05 --> Of six displayed panels, two development panels read PROMOTE under the scoreboard's own rule and four read HOLD, while the official actuarial split "was already exposed, so it is a diagnostic only" [@dope-scoreboard-v4]. <!-- R-DP-08 --> No panel meets the frozen v4 bar, keeping HOLD [@dope-scoreboard-v4]. <!-- R-DP-08 --> Sealed confirmation remains unrun [E-8] [EXPERIMENT NOT RUN]. <!-- E-8 B-08 --> Downstream role beyond tabular comparisons stays open [A-15]. <!-- spine --> <!-- index: compiled data; DOPE; Train on Synthetic, Test on Real; differential privacy; HIPAA de-identification -->

> **Engine Room.** DOPE (reference data compiler), README release label signed v3.0.0 (engine manifest 4.0.1), revision 3808969b45fa, read December 10, 2026 [@dope-readme; @dope-engine-cargo]. <!-- R-DP-01 -->
>
> **What it is.** A signed MIT-licensed Rust tool for Linux x86-64 (built from its Cargo manifest at 4.0.1) that compiles sensitive tabular data and a target column into a 2,048-byte-maximum binary program, letting external builders sample synthetic training rows [@dope-readme; @dope-engine-cargo; @dope-ceo-brief]. <!-- R-DP-01 R-DP-04 spine -->
>
> **Wins.** Using 4x synthetic sampling on development splits, DOPE v3 reaches 87.9 at median size 1,787 bytes, ranking above three uncapped generators [@dope-readme; @dope-status]. <!-- R-DP-02 R-DP-07 --> Decision rules are fixed beforehand, with limits printed on the front page [@dope-readme; @dope-status]. <!-- R-DP-07 spine -->
>
> **Gaps.** Versus ARF, the paired gap (+10.8 points, crossing zero from −3.5 to +29.5 on its 95% interval) stays unestablished, and 29 of 33 status rows are tagged selection-exposed [@dope-readme; @dope-status]. <!-- R-DP-03 R-DP-07 --> It provides no formal differential privacy and isn't HIPAA de-identification. <!-- R-DP-03 --> Boosted-tree discriminator AUC equals 0.967, and scope stops at tables, with no link to code, traces, or speech [@dope-roadmap; @dope-readme]. <!-- R-DP-05 spine -->
>
> **Blocker.** B-08 (no sealed downstream confirmation, status HOLD under the frozen v4 bar) [@dope-scoreboard-v4]. <!-- B-08 R-DP-08 -->
>
> **How it closes.** Experiment E-8 runs a sealed, family-disjoint confirmation panel at matched fit budgets against a predeclared utility target [E-8] [EXPERIMENT NOT RUN]. <!-- E-8 B-08 --> <!-- index: Engine Room -->

> **The Lab (constructed).** In Station 13, after order W-17 closes its fourteen-night observation window, the eval lead converts its execution trace, independent receipts, and operational history, joined by the deployed release digest, into an illustrative pack of fourteen eval cases [DECISION: D-21]. <!-- illustrative --> One case replays the deadline-revision failure from Station 11, checking that a real change to `deadline_revision` updates the (`export_attempt_id`, `deadline_revision`, `subscribed_recipient`) tuple while a forecast update or queue poll doesn't. <!-- illustrative --> As an illustrative split, ten cases enter the visible partition for regression checks during harness edits, and four, including a withheld deadline-revision variant, enter the hidden partition outside any worker's read or write scope. <!-- illustrative --> All fourteen run an executable pass-fail oracle while keeping the nightly queue read-only and the legacy CSV bytes unchanged. <!-- illustrative --> Next, the data owner asks an external builder to improve W-17's miss predictor, keeping the customer's delivery history inside the owner's boundary. <!-- illustrative --> The team compiles a compact tabular artifact inside the firewall, records that it carries no formal differential-privacy claim, and scores the returned predictor inside on untouched real rows. <!-- illustrative --> Its illustrative paired 95% interval includes zero. <!-- illustrative --> Under the predeclared rule, the decision is HOLD. <!-- illustrative -->
>
> **Artifact:** eval pack W-17 and a data decision record. <!-- illustrative --> <!-- index: The Lab -->
