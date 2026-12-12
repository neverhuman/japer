# Appendix C: Experiment Protocols {.unnumbered}

These 10 protocols, plus the dated public readiness scan (`GAP-09`), extend the counting and gap overview in Chapter 3 and define the evidence required to test the book's open empirical claims and close its ranked blockers in Appendix D. Prior to execution on December 11, 2026, all protocols were pre-registered in the companion repository (`experiments/PREREGISTRATION.md`) with fixed denominators, frozen sealed test suites, deterministic seeds (`20261211`), and explicit disconfirming criteria. Eight controlled public pilots (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-7`, `E-8`, `E-9`, `E-10`) and three unit-tested drop-in harnesses (`E-4`, `E-5`, `E-6`) are archived in companion `experiments/RESULTS_SUMMARY.md`.

Controlled public pilots and local replays test mechanisms under fixed harnesses, yet they do not close live production fleet cohorts, multi-GPU 30B to 100B training runs, edge power-meter hardware measurements, human-expert fifth arms, or jurisdictional legal counsel reviews. In every protocol below, Day-0 task check passes stay strictly separated from production 14-day validated outcomes, and each open production, hardware, or external gate is stated in plain English beside its archived pilot summary.

## Summary Index {.unnumbered}

Table: Table C-1. Summary index of experiment protocols E-1 through E-10 and public scan GAP-09 (December 11, 2026).

| ID | Name | Unlocks | Ch. | Open gate and archived pilot status |
| -------- | -------------------------------- | ---------------- | ------ | ------------------------------------------------------------ |
| GAP-09 | Public-repository readiness scan | GAP-09 | 6 | **Public scan complete.** 43/60 OSS repos score >= 8/10, 14/60 have `AGENTS.md` (Fig. 6-6). Enterprise private repos remain open. |
| E-1 | The cheapest-tier cohort | T-04, B-01, B-02 | 3, 10 | **Open production gate** (awaiting multi-week live telemetry and 14-day survival). Day-0 retrospective pilot: 16/30 small first-pass to 30/30 Day-0 task check passes after mid escalation (Fig. 3-5). |
| E-2 | Planner by worker, fleet vs. single | T-03, B-04 | 8, 10 | **Open production gate** (awaiting matched-spend fleet cohort). Public 60-run pilot: `fP-mW` 10/12, `fP-sW` 4/12 strict, 10/12 suffix-norm (Fig. 8-7). |
| E-3 | Does the canon predict outcomes? | T-01, T-02, B-05 | 4, 6 | **Open production gate** (awaiting live migration cohort). Public 36-run pilot: 12/12 canon vs. 9/12 comparators, CI spans 0 (Fig. 6-7). |
| E-4 | A canon-tuned coder | T-01, T-06, B-09 | 4, 14 | **Open compute gate** (awaiting multi-GPU training capacity). Verified drop-in training harness (21/21 unit tests). |
| E-5 | The forge parity matrix | T-05, B-06 | 5, 12 | **Open production gate** (awaiting live client matrix and migration rehearsal). Local HTTP 501 probe and Git mirror/restore harness (16/16 tests). |
| E-6 | Voice power and acoustic waterfall | T-08, B-11, B-12 | 18 | **Open hardware gate** (awaiting wall-plug power meter and acoustic loopback). Verified unit harness (26/26 tests, 7 fixtures). |
| E-7 | The first-artifact test | T-07, T-10, B-10, B-13 | 16, 17 | **Open review gate** (awaiting fifth human-expert arm and third-party replay). 4-arm SHA-256 pilot: 12/12 single vs. 11/12 iter-4 (Fig. 17-5). |
| E-8 | Compiled data confirmation | B-08 | 13 | **Open data gate** (awaiting sealed private panels and privacy audit). Open tabular pilot (12 cells): +0.0239 ROC-AUC and +0.0500 Macro-F1 vs. matched bytes (Fig. 13-7). |
| E-9 | The regeneration drill | T-09, B-07 | 20 | **Open production and legal gate** (awaiting live capability drill and counsel review). 3-attempt W-17 drill: Attempt 1 FAIL, Attempt 2 audit catch, Attempt 3 PARTIAL HOLD and Closure #2 (Fig. 20-6). |
| E-10 | One day on an incumbent platform | T-05, B-06 | 12 | **Open production gate** (awaiting live one-day forge telemetry). Local 120-PR Git replay: speculative K=4 p95 wait 0.01 min vs. serial 23.64 min (Fig. 12-4). |

Recommended commissioning sequence for live production validation starts with E-1, followed by E-10, E-5, and E-9, then E-2 and E-3, while E-4, E-6, E-7, and E-8 wait on multi-GPU capacity, edge measurement hardware, independent external reviewers, or sealed private panels.

## Protocol Cards {.unnumbered}

Each protocol card defines the empirical question, cohort, controls, measures, decision rule, and open gate alongside a scannable summary of its December 11, 2026 public pilot or harness. Full per-cell logs, bootstrap and Newcombe intervals, and reproducible scripts live in companion `experiments/RESULTS_SUMMARY.md`.

### C.0 GAP-09: Dated Public-Repository Agent-Readiness Scan {.unnumbered}

Table: Table C-2. Summary card for public scan GAP-09.

| Field | Specification and archived scan summary |
| -------------- | -------------------------------------------------------------- |
| Question | What share of real public repositories already clear baseline structural hygiene versus explicit agent-readiness checks? |
| Cohort | 60 public open-source GitHub repositories cloned December 11, 2026 (10 each across Python, Rust, TypeScript, Go, Java, and C++). |
| Measures | 10 structural readiness checks, overall >= 8/10 pass share, p95 file size <= 600 lines, dedicated agent and architecture maps, and language pass shares. |
| Pilot summary | On December 11, 2026, 43/60 repositories (71.7%, 95% Wilson CI [59.2%, 81.5%]) scored at least 8/10. CI (60/60) and test directories (60/60) were universal, whereas dedicated `AGENTS.md` files (14/60), architecture maps (2/60), and p95 file size <= 600 lines (25/60) lagged. Rust scored 3/10 because library crates omit `Cargo.lock` and keep long cohesive modules (Figure 6-6). Full language intervals live in `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Public OSS sample only. Enterprise private-repository readiness remains unmeasured. |

### C.1 E-1: The Cheapest-Tier Cohort {.unnumbered}

Table: Table C-3. Protocol card for E-1.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Coverage, first-pass rate, and tokens per validated outcome when eligible orders start at the cheapest tier. |
| Cohort | Fixed roster of incoming orders across task classes, locked before routing for a stated window and followed through a 14-day observation window. |
| Controls | Start every eligible order at the cheapest tier. Record requested and served model, hard token budget, measured tokens, escalations, and declined orders. An independent verifier judges a sample. Never compare a hand-selected leaf cohort with an unfiltered workload. |
| Measures | Coverage, first-pass rate with interval by class, escalations, declined orders, measured tokens, 14-day outcomes, and tokens per validated outcome. |
| Decision rule | Evaluate against Thesis T-04 (Chapter 10) using pre-set cutoffs and sample fraction. Keep leaves, attempts, and parent orders separate. |
| Unlocks | Thesis T-04. Chapters 3, 10. Blockers B-01, B-02. Gaps GAP-02, GAP-17. |
| Pilot summary | A Day-0 pilot on 30 unseen Python tasks across 5 classes (n = 6 each, paired small and mid runs, Figure 3-5) cleared 16 of 30 Day-0 sealed `pytest` checks (53.3%, 95% Wilson CI [36.1%, 69.8%]) on the small tier, ranging from 5 of 6 on parser edge cases to 1 of 6 on data transforms. Retrospective single-step escalation to mid recovered all 14 remaining tasks to reach 30 of 30 Day-0 task check passes. Because the initial embedded runtime lacked `pytest`, escalation accounting is retrospective over paired runs. Day-0 check passes are not 14-day validated outcomes. Granular logs live in `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open experimental gate: pre-registered production protocol awaiting multi-week live telemetry, 14-day post-release survival, and runtime-gated billing. |

### C.2 E-2: Planner by Worker, and Fleet Against a Single Agent {.unnumbered}

Table: Table C-4. Protocol card for E-2.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | How planner and worker tier pairings compare against one another and against a single agent at matched spend. |
| Cohort | Frozen unseen multi-file parent orders across three task types. |
| Controls | Cross two planner tiers with two worker tiers (2×2), plus a single-agent arm, at matched spend. |
| Measures | Integrated parent-order outcome, repair cost, and blocking questions asked. |
| Decision rule | Evaluate against Thesis T-03 (Chapter 8) using pre-set cutoffs. Score integrated parent orders rather than leaf pass rates. |
| Unlocks | Thesis T-03. Chapters 8, 10. Blocker B-04. Gap GAP-01. |
| Pilot summary | Across 12 unseen multi-file Python orders and 5 arms (60 sealed runs, Figure 8-7), strict primary scores ranked frontier+mid at 10/12 (83.3%) and single-agent mid at 9/12 (75.0%), while frontier+small hit 4/12 and small+small hit 2/12 (p = 0.0156). Post-hoc forensics traced most small-worker misses to omitted `.py` JSON key suffixes (8/12 and 10/12 runs). Normalizing suffixes lifted frontier+small to 10/12, though frontier+mid minus single-mid spans zero. See `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open production gate: pre-registered matched-spend fleet evaluation awaiting live multi-team telemetry. |

### C.3 E-3: Does the Canon Predict Outcomes? {.unnumbered}

Table: Table C-5. Protocol card for E-3.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Does canon conformance predict localization, first-pass acceptance, and cost beyond language count? |
| Cohort | Matched tasks across repository families at different conformance levels, or the same repositories before and after canon adoption. |
| Controls | Hold model, context, hidden tests, and budget fixed. Include a language-count arm. Non-canonical comparators must be competent repositories, never contrived wrecks. |
| Measures | Localization accuracy, first-pass acceptance, and cost across conformance levels and the language-count arm. |
| Decision rule | Evaluate against Theses T-01 (Chapter 4) and T-02 (Chapter 6). Language count is a descriptor rather than a universal entropy score. Allow a canon forcing an inferior rewrite to lose. |
| Unlocks | Theses T-01, T-02. Chapters 4, 6. Blocker B-05. Gap GAP-10. |
| Pilot summary | Across 12 matched tasks on 3 competent repositories (canonical typed Python, untyped Python, and a Python/C11/Node polyglot repo, 36 mid-tier runs, Figure 6-7), canonical passed 12/12 (100.0%) versus 9/12 (75.0%) on both comparators, with 6/6 failures caused by localization misses. Paired Newcombe intervals (+25.0 pp [-4.1, +53.2], p = 0.25) cross zero at n = 12, making this directional only. Full metrics live in `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open production gate: pre-registered live repository migration cohort awaiting multi-week telemetry. |

### C.4 E-4: A Canon-Tuned Coder {.unnumbered}

Table: Table C-6. Protocol card for E-4.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Does tuning one open-weight coder in the 30 to 100 billion parameter class on canonical code lower amortized cost per validated outcome? |
| Cohort | Tune on licensed, deduplicated canonical repositories and accepted trajectories. Split evaluation strictly by repository family and time. |
| Controls | Cross canonical versus non-canonical repositories against base versus tuned checkpoints, separating environment gains from weight gains. |
| Measures | Validated outcomes across all four cells and cost per validated outcome with training cost amortized. |
| Decision rule | Evaluate against Theses T-01 (Chapter 4) and T-06 (Chapter 14). A tuned checkpoint never inherits the prior policy's qualification. |
| Unlocks | Theses T-01, T-06. Chapters 4, 14. Blocker B-09. Gap GAP-11. |
| Harness summary | Drop-in GPU-ready harness verified by 21/21 unit tests covering license allowlist filtering, family-and-time split leakage alarms, 2×2 stop rules, and exact Chapter 14 break-even arithmetic (15,000 tasks/month at 3-month payback, 25,000 at 1.5-month payback). Fine-tuning 30B to 100B weights remains blocked on a single 24 GB GPU. See `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open compute gate: 30B to 100B fine-tuning and 2×2 evaluation await multi-GPU training capacity. |

### C.5 E-5: The Forge Parity Matrix {.unnumbered}

Table: Table C-7. Protocol card for E-5.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Which surfaces and client versions conform on the reference forge under a frozen workload, and how migration and restore behave. |
| Cohort | One frozen consumer workload and one frozen client-version matrix. |
| Controls | Generate a compatibility matrix by surface and client version from capabilities probes and conformance tests. Implement the costliest missing operation. Rehearse migration and restore. |
| Measures | Parity table by surface and client version, costliest missing operation implemented, unsupported journeys, and migration/restore outcomes. |
| Decision rule | Evaluate against Thesis T-05 (Chapter 12) using pre-set criteria. Implementation language never proves compatibility, and unsupported journeys stay in the denominator. |
| Unlocks | Thesis T-05. Chapters 5, 12. Blocker B-06. Gap GAP-08. |
| Harness summary | Local parity and migration rehearsal harness verified by 16/16 unit tests. Executes a live local HTTP 501 fail-closed capability probe alongside bit-exact bare Git mirror, bundle, and restore SHA-256 checks. Live production client matrices and forge migration rehearsals remain open. See `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open production gate: live forge client compatibility matrix and migration rehearsal await production execution. |

### C.6 E-6: Voice: Whole-Device Power and an Acoustic Waterfall {.unnumbered}

Table: Table C-8. Protocol card for E-6.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Paired whole-device speech power over equal elapsed audio (E-6a), and stage latency plus action correctness under interruption (E-6b). |
| Cohort | E-6a: paired runs over equal elapsed audio. E-6b: the Lab's constructed read-only scenario with overlapping speech and an interruption after dispatch. |
| Controls | E-6a pins device, mode, comparator, duty cycle, and thermal state with pre-set accuracy and latency limits, separating live and final passes. E-6b requires hardware acoustic loopback. |
| Measures | E-6a: paired whole-device power, accuracy, and latency. E-6b: median and tail latency per stage, plus action correctness. |
| Decision rule | Evaluate against Thesis T-08 (Chapter 18). Joules per audio-second are not watts or whole-device power, and a software demo does not qualify an acoustic action loop. |
| Unlocks | Thesis T-08. Chapter 18. Blockers B-11, B-12. Gap GAP-18. |
| Harness summary | Hardware-ready drop-in harness verified by 26/26 unit tests across 7 fixtures. Enforces Joules-versus-Watts separation, CPU-register-versus-wall-plug distinction, and fail-closed rejection of unsplit barge-in latencies across six acoustic lanes. Live wall-plug power and hardware loopback measurements remain hardware-blocked. See `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open hardware gate: live wall-plug power meter and acoustic loopback measurements await bench hardware runs. |

### C.7 E-7: The First-Artifact Test {.unnumbered}

Table: Table C-9. Protocol card for E-7.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | How a single emission compares with four baselines when delivery, novelty, and held-out utility are measured on the same artifact. |
| Cohort | Unseen task families under a strict forbidden-feedback boundary. |
| Controls | Compare single emission, retrieval, best-of-many, an agent loop, and a human expert under declared budgets. Hash the first artifact before protected evaluation, with independent replay. |
| Measures | Delivery, novelty, and held-out utility on the same bytes. Keep every failed and invalid candidate in first-candidate denominators. |
| Decision rule | Evaluate against Theses T-07 (Chapter 17) and T-10 (Chapter 3) using pre-set cutoffs. A loop's own report never closes novelty or utility. |
| Pilot summary | A 4-arm cryptographic pilot across 12 unseen Python algorithmic families (48 SHA-256 pre-committed evaluations, 0 ledger errors, Figure 17-5) scored frontier single-shot at 12/12 (+65.37% mean margin, AST distance 0.955) versus 0/12 for catalog retrieval (p = 0.0005). Four-call mid best-of-4 reached 12/12 (+66.43%), while four-turn iteration reached 11/12. On `E7-10`, the first submission scored +17.5% versus +9.3% for the iterative arm. Candidate hashes support a ledger audit. A full rerun requires corresponding program bytes. Note the tier-versus-strategy mix. Full intervals live in `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open review gate: fifth human-expert baseline arm and independent third-party replay remain open. |

### C.8 E-8: Compiled Data: A Sealed Confirmation {.unnumbered}

Table: Table C-10. Protocol card for E-8.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Whether compiled samples reach a pre-set utility target against real-data arms on a sealed panel at matched fit budgets. |
| Cohort | A sealed, family-disjoint panel. Split real source data before fitting any representation. |
| Controls | Compare full real data, matched-byte real rows, and compiled samples at matched fit budgets. |
| Measures | Downstream utility on the sealed panel across all three arms at the matched fit budget. |
| Decision rule | Judge against a pre-set utility target. Nearest-neighbor distance checks are diagnostic only, never formal differential-privacy bounds. |
| Unlocks | Chapter 13. Blocker B-08. |
| Pilot summary | Across 6 public tabular regimes and 2 evaluators (12 paired cells, strict split-before-fitting on exact decoded matched bytes, Figure 13-7), compiled 4x artifacts beat matched-byte real subsamples by +0.0239 ROC-AUC (12W/0T/0L) and +0.0500 Macro-F1 (9W/1T/2L), showing -0.0008 ROC-AUC difference (worst cell -0.0314, no formal equivalence margin tested yet) against full training splits (70/30 train-test split) at 1.5 to 16.9 KB. Nearest-neighbor DCR stays diagnostic only, not formal differential privacy. Bootstrap CIs live in `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open data and audit gate: sealed private enterprise panels and formal differential-privacy audits remain open. |

### C.9 E-9: The Regeneration Drill {.unnumbered}

Table: Table C-11. Protocol card for E-9.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Whether a second team can lawfully regenerate a shipped capability after one interface changes and one input grant is withdrawn. |
| Cohort | One shipped capability, its asset and rights inventory, and its lineage graph. |
| Controls | Change one interface and withdraw one input grant. An independent team regenerates the capability from a sealed dossier, and qualified counsel reviews lawfulness across relevant jurisdictions. |
| Measures | Regeneration outcome, counsel's lawfulness findings, and any closure list of missing contracts or interfaces. |
| Decision rule | Evaluate against Thesis T-09 (Chapter 20) using pre-set criteria. A failed drill is a valid diagnostic result yielding a closure list. |
| Unlocks | Thesis T-09. Chapter 20. Blocker B-07. Gap GAP-20. |
| Pilot summary | A 3-attempt clean-room technical drill on executable W-17 withdrew `zone_resolver.py` (`grant-tz-helper-v1`) and upgraded sink delivery to Webhook v2 (Figure 20-6). Attempt 1 failed at import (Closure #1). Attempt 2 passed 11/11 local checks, yet audit caught two stop-use derivatives in the manifest. Attempt 3 purged all tainted files (9 pinned non-tainted inputs, 0 derivatives), passing live v2 dispatch, 10/11 service tests, and 7/9 oracle checks (`PARTIAL HOLD`, Closure #2 on `DeniedAction`). See `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open production and legal gate: live shipped-capability regeneration drill and jurisdictional clean-room counsel review remain open. |

### C.10 E-10: One Day on an Incumbent Platform {.unnumbered}

Table: Table C-12. Protocol card for E-10.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Integration friction and human review time per merged change for the same one-day workload on an incumbent platform versus the reference forge. |
| Cohort | One day of agent-heavy work captured on an incumbent platform. |
| Controls | Measure the live one-day workload on an incumbent platform, then replay the identical workload through the reference forge. |
| Measures | Per merged change: rebases, re-run gates, queue time, and human review time. |
| Decision rule | Evaluate against Thesis T-05 (Chapter 12) using pre-set criteria. Unsupported journeys remain failures or explicit exclusions. |
| Unlocks | Thesis T-05. Chapter 12. Blocker B-06. Gap GAP-08. |
| Pilot summary | A local Git replay of 120 pull requests (108 valid, 6 conflict, 6 test-fail) over an 8-hour Zipf(1.2) workload on 40 modules (Figure 12-4) merged 108/108 valid across all arms. Ungated rebase wasted 261/375 gates (69.6%, p95 wait 15.62 min). Serial exact-head cut waste to 0/114 yet raised p95 wait to 23.64 min via head-of-line blocking. Speculative batching (K = 4) hit 6/120 wasted gates and 0.01 min p95 wait. See `experiments/RESULTS_SUMMARY.md`. |
| Open gate | Open production gate: live one-day production forge telemetry and human review time measurements remain open. |

## Reproducing the October 18 routing count {.unnumbered}

Admiralty's export holds 1,126 rows from 02:50:00Z to 17:22:35Z on October 18, 2026, back-filled after the default changed near 03:43Z [@admiralty-usage-csv; @admiralty-history-readme]. <!-- R-AD-18 R-AD-20 --> Real logs are uneven: 327 rows lack a task ID and 306 carry no outcome [@admiralty-usage-csv]. <!-- R-AD-18 --> Keeping judged events (`pass`, `fail`, `loop`, `timeout`, or `escalated`) leaves 351 judged task labels across five projects and one lead's bucket [@admiralty-usage-csv]. <!-- R-AD-18 S-16 -->

Out of those entries, 223 of 351 judged task labels (63.5%) received their first judgment on the cheapest hosted tier [@admiralty-usage-csv]. <!-- R-AD-18 S-16 --> File order yields 216 pass, 5 fail, and 2 escalated [@admiralty-usage-csv]. <!-- R-AD-18 --> A tied pair at one timestamp could read as 7 fail and 0 escalated, though this tally keeps file order [@admiralty-usage-csv]. <!-- R-AD-18 --> Five of those seven non-passes later passed on that same tier, leaving two without a recorded pass [@admiralty-usage-csv]. <!-- R-AD-18 --> By project, cheapest-tier counts ran 61/61, 47/47, 39/41, 35/36, and 33/36, while a sixth pair (1/2) came from a lead's own label [@admiralty-usage-csv]. <!-- R-AD-18 --> Wilson's 1927 interval stays sensible near zero and one, spanning 93.7% to 98.5% on 216 of 223 (96.86%) while ignoring project clustering [@wilson1927]. <!-- R-AD-24 L-08 --> Figure 10-2 shows the denominator, project split, interval, and warning together. <!-- index: Figure 10-2; Wilson interval; S-16 -->

Admiralty's timeseries export holds 350 snapshots from 04:17:32Z to 17:21:45Z on October 18, 2026 [@admiralty-history-csv]. <!-- R-AD-17 --> Its README calls readings before about 05:00Z "artificially low, around 11% instead of ~90%+" because the collector counted a task's first event, including `started` [@admiralty-history-readme]. <!-- R-AD-17 S-15 --> Readings jumped from 7.3 at 04:55:28Z to 97.1 at 04:58:09Z near the 05:00Z schema unification [@admiralty-history-csv; @admiralty-history-readme]. <!-- R-AD-17 S-15 --> Dropping events before 05:00Z before taking first judgments gives 145 of 149 passes (97.3%), distinct from the alternative 144 of 148 reading [@admiralty-usage-csv]. <!-- R-AD-18 R-AD-24 --> The files do not say the fleet stayed unchanged across that hour, nor when counting `started` stopped [@admiralty-history-readme]. <!-- R-AD-17 S-15 --> I always inspect the collector first whenever a live dashboard jumps overnight. <!-- index: S-15; schema unification -->

## Pre-Registration and Reporting Rules {.unnumbered}

> **Pre-registration and reporting rules.** Four binding rules govern every run once commissioned:
>
> - **Null and negative results printed identically to positive results.** Null, inconclusive, and unfavorable outcomes appear in the same table format and prominence as wins, paired with the relevant Thesis falsification criterion.
> - **Denominators and exclusions fixed before dispatch.** Rosters, task families, sample sizes, budgets, arms, acceptance cutoffs, unsupported journeys, and exclusions are frozen before execution opens. Failed and invalid candidates remain in the record.
> - **Judge independent from runner.** Verification labels, artifact replays, and legal reviews come from a verifier or party independent of the team or loop that produced the output. Self-generated loop reports never close a protocol.
> - **Full protocol deviation log.** Every change to a pre-registered window, sample, environment, checkpoint, budget, or client version is logged with timestamp and scope and archived alongside the result.
