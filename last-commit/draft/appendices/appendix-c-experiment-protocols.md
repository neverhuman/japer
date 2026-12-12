# Appendix C: Experiment Protocols {.unnumbered}

These 10 protocols, plus the dated public readiness scan (`GAP-09`), extend the counting and gap overview in Chapter 3 and define the evidence required to test the book's open empirical claims and close its ranked blockers in Appendix D. Prior to execution on December 11, 2026, all protocols were pre-registered in the companion repository (`experiments/PREREGISTRATION.md`) with fixed denominators, frozen sealed test suites, deterministic seeds (`20261211`), and explicit disconfirming criteria. Notice one strict methodological boundary: same-day registration by the authoring team organizes denominators and stop rules for exploratory pilots, yet production confirmation studies must be registered with an independent third party days ahead of execution.

This appendix strictly separates **eight executed public pilots** (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-7`, `E-8`, `E-9`, `E-10`) from **three unrun experiments whose drop-in harness code passed offline unit tests** (`E-4`, `E-5`, `E-6`). Unit tests on `E-4`, `E-5`, and `E-6` confirm that the experimental scripts parse inputs and enforce accounting guards, never that an empirical run took place. Never lump those three unrun harnesses with the eight executed pilots as "11 experiments." Full logs are archived in companion `experiments/RESULTS_SUMMARY.md`.

Controlled public pilots and local replays test mechanisms under fixed harnesses, yet they do not close live production fleet cohorts, multi-GPU 30B to 100B training runs, edge power-meter hardware measurements, human-expert fifth arms, or jurisdictional legal counsel reviews. In every protocol below, Day-0 task check passes stay strictly separated from production 14-day validated outcomes, and each open production, hardware, or external gate is stated in plain English beside its archived status.

## Summary Index {.unnumbered}

Table C-1 separates the eight executed public pilots from the three unrun experiments whose harness code has been unit-tested offline.

Table: Table C-1. Summary index separating the eight executed public pilots from the three unit-tested unrun experiment harnesses (December 11, 2026).

| ID | Name | Status class | Ch. | Archived status and open production gate |
| -------- | -------------------------------- | ---------------- | ------ | ------------------------------------------------------------ |
| GAP-09 | Public-repository readiness scan | Executed public pilot | 6 | 43/60 OSS repos score >= 8/10, 14/60 have `AGENTS.md` (Fig. 6-6). Enterprise private repos remain open. |
| E-1 | The cheapest-tier cohort | Executed public pilot | 3, 10 | Day-0 retrospective pilot: 16/30 small first-pass to 30/30 Day-0 check passes after mid escalation (Fig. 3-5). Open production gate: multi-week live telemetry and 14-day survival. |
| E-2 | Planner by worker, fleet vs. single | Executed public pilot | 8, 10 | Public 60-run pilot: strict `fP-mW` 10/12, `single-mid` 9/12, `fP-sW` 4/12, `sP-sW` 2/12 (post-hoc `.py` norm 10/12, Fig. 8-7). Open production gate: matched-spend fleet cohort. |
| E-3 | Does the canon predict outcomes? | Executed public pilot | 4, 6 | Public 36-run pilot: 12/12 canon vs. 9/12 comparators, CI spans 0 (Fig. 6-7). Open production gate: 100–150 task migration cohort across repository families. |
| E-7 | The first-artifact test | Executed public pilot | 16, 17 | 4-arm SHA-256 pilot: 12/12 frontier first-artifact vs. 11/12 iter-4 mid (tier confounded, Fig. 17-5). Open review gate: matched-tier arms, fifth human-expert arm, and third-party replay. |
| E-8 | Compiled data confirmation | Executed public pilot | 13 | Open tabular pilot (12 cells): +0.0239 ROC-AUC and +0.0500 Macro-F1 vs. matched bytes (Fig. 13-7). Open data gate: sealed private panels and privacy audit. |
| E-9 | The regeneration drill | Executed public pilot | 20 | 3-attempt W-17 drill: Attempt 1 FAIL, Attempt 2 audit catch, Attempt 3 PARTIAL HOLD and Closure #2 (Fig. 20-6). Open production and legal gate: live capability drill and counsel review. |
| E-10 | One day on an incumbent platform | Executed public pilot | 12 | Local 120-PR Git replay: speculative K=4 pre-gate p95 wait 0.01 min vs. serial 23.64 min (Fig. 12-4). Open production gate: live one-day forge telemetry. |
| E-4 | A canon-tuned coder | Unrun (unit-tested harness) | 4, 14 | **Zero empirical runs.** Drop-in training harness passed 21/21 offline unit tests. Open compute gate: multi-GPU 30B to 100B training capacity. |
| E-5 | The forge parity matrix | Unrun (unit-tested harness) | 5, 12 | **Zero empirical runs.** Local HTTP 501 probe and Git mirror/restore harness passed 16/16 offline unit tests. Open production gate: live client matrix and migration rehearsal. |
| E-6 | Voice power and acoustic waterfall | Unrun (unit-tested harness) | 18 | **Zero empirical runs.** Offline unit harness passed 26/26 unit tests across 7 fixtures. Open hardware gate: wall-plug power meter and physical acoustic loopback. |

## Statistical Power and Sample-Size Planning {.unnumbered}

Exploratory pilots at `n = 12` paired tasks (`E-2`, `E-3`, `E-7`) can expose broken mechanics and trace bugs, yet they cannot reliably resolve moderate paired pass-rate gains. Under an exact two-sided McNemar test at alpha = 0.05, a 12-task paired study requires at least 6 discordant pairs all favoring one arm before reaching statistical significance. Table C-1b reports exact McNemar power across sample sizes for three discordant-pair effect regimes so production confirmations of `E-3` and `E-1` are sized to settle their questions cleanly.

Table: Table C-1b. Exact two-sided McNemar statistical power (alpha = 0.05) by paired sample size across three true effect regimes.

| Paired tasks | Power if arm wins 25/100, loses 0/100 | Power if arm wins 20/100, loses 5/100 | Power if arm wins 15/100, loses 5/100 |
| -----------: | ------------------------------------: | ------------------------------------: | ------------------------------------: |
| 12 | 0.05 | 0.01 | 0.00 |
| 36 | 0.92 | 0.31 | 0.14 |
| 60 | 1.00 | 0.58 | 0.31 |
| 100 | 1.00 | 0.84 | 0.54 |
| 150 | 1.00 | 0.96 | 0.75 |

Even when an intervention wins on 25 of 100 paired tasks and loses on 0 of 100, a 12-task pilot has only 5 of 100 power (0.05). For a realistic production margin where a canon or routing rule wins 20 of 100 tasks and loses 5 of 100, confirming the gain requires **100 to 150 paired tasks** for **0.84 to 0.96 McNemar power** (84% to 96% power at n = 100 to 150), distributed across multiple independent repository families so no single codebase dominates the estimate.

Recommended commissioning sequence for live production validation starts with `E-1` and `E-3` sized to 100 to 150 paired tasks with third-party advance registration, followed by `E-10`, `E-5`, and `E-9`, then `E-2`, while `E-4`, `E-6`, `E-7`, and `E-8` wait on multi-GPU capacity, edge measurement hardware, independent external reviewers, or sealed private panels.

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
| Harness summary | **Unrun experiment (zero training runs).** Drop-in GPU-ready harness passed 21/21 offline unit tests covering license allowlist filtering, family-and-time split leakage alarms, 2×2 stop rules, and exact Chapter 14 break-even arithmetic (15,000 tasks/month at 3-month payback, 25,000 at 1.5-month payback). Fine-tuning 30B to 100B weights remains blocked on a single 24 GB GPU. See `experiments/RESULTS_SUMMARY.md`. |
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
| Harness summary | **Unrun experiment (zero live client matrix runs).** Local parity and migration rehearsal harness passed 16/16 offline unit tests, exercising a local HTTP 501 fail-closed capability probe alongside bit-exact bare Git mirror, bundle, and restore SHA-256 checks. Live production client matrices and forge migration rehearsals remain open. See `experiments/RESULTS_SUMMARY.md`. |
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
| Harness summary | **Unrun experiment (zero hardware bench runs).** Hardware-ready drop-in harness passed 26/26 offline unit tests across 7 fixtures, enforcing Joules-versus-Watts separation, CPU-register-versus-wall-plug distinction, and fail-closed rejection of unsplit barge-in latencies across six acoustic lanes. Live wall-plug power and hardware loopback measurements remain hardware-blocked. See `experiments/RESULTS_SUMMARY.md`. |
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
| Pilot summary | A 4-arm cryptographic pilot across 12 unseen Python algorithmic families (48 SHA-256 pre-committed evaluations, 0 ledger errors, Figure 17-5) scored frontier single-shot at 12/12 (+65.37% mean margin, AST distance 0.955) versus 0/12 for catalog retrieval (p = 0.0005). Four-call mid best-of-4 reached 12/12 (+66.43%), while 4-turn iterative search dropped to 11/12 after visible-dev overfitting on `E7-10` cut held-out margin from +17.5% to +9.3%. Note the tier-versus-strategy mix. Full intervals live in `experiments/RESULTS_SUMMARY.md`. |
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

## C.11 October 18, 2026 Fleet Snapshot Forensics {.unnumbered}

Chapter 10 uses the October 18, 2026 Admiralty public history export (`data/history/ledger/model_usage.csv` and `data/history/timeseries/history.csv`) to build the fleet controller and cohort accounting discipline without bogging the chapter down in row-level CSV reconciliation. Every granular boundary count behind Thesis `T-04` is preserved here so a second analyst can reproduce the tally directly (`B-02`).

**Headline first-judgment tally and Wilson interval.** Across `1,126` event rows recorded between `02:50Z` and `17:22Z` on October 18, 2026 (five projects plus one fleet lead's own label), `351` task IDs carried a judged event (`pass`, `fail`, `loop`, `timeout`, or `escalated`). Of those `351` judged tasks, **`223`** (`63.5%`) were first judged on the cheapest hosted tier, where **`216 of 223`** passed (`96.86%`, rounded `96.9%`, **95% Wilson confidence interval `93.7%` to `98.5%`**), judged by the fleet's own leads. The remaining `7` of `223` read `5` fail and `2` escalated in file order (two tied rows at one timestamp can alternatively be tallied as `7` fail and `0` escalated, leaving `216 of 223` unchanged regardless of sort order). Five of those `7` non-passes later passed on the same tier, while `2` carry no recorded pass. By project (pass/total), the cheapest-tier rows break down as `61/61`, `47/47`, `39/41`, `33/36`, and `35/36`, plus `1/2` under a fleet lead's own label (not a sixth project). Note that the Wilson interval treats task labels as independent and reflects sampling variation only.

**Tasks routed elsewhere, label granularity, and routing boundaries.** The other **`128 of 351`** judged tasks (`36.5%`) were first judged outside the cheapest tier: `78` on the mid tier (`77` passing) and `50` on other providers' models (`48` passing). Inspecting the `223` cheapest-tier task labels written by fleet leads exposes label-granularity and routing boundaries: **`31`** labels grouped more than one work item (all `31` passed) and **`192`** named single items (`185` passed). Looking upstream at routing, **`247`** distinct labels were first routed to the cheapest tier: `223` were first judged there, **`24`** were never judged before export close, and `0` of the `247` were first judged on another tier. Difficulty tags on the `223` judged rows read `31` simple, `49` medium, `4` hard, `10` other, and `129` untagged.

**Token logging gaps and collector boundary at `05:00Z`.** Field completeness gaps prevent computing verified unit economics from this snapshot: token counts were populated on only **`4 of 683`** cheapest-tier event rows (`8 of 1,126` rows overall), and one of those `4` fields recorded a literal zero, leaving `3` non-zero cheapest-tier token rows. Across the full export, `327` rows carried no task ID and `306` carried no outcome. On the companion time-series export (`350` snapshots from `04:17Z` to `17:21Z`), the final dashboard snapshot (`2026-10-18T17:21:45Z`) read **`96.8`**. Values recorded prior to **`05:00Z`** sat artificially low (near `11` of `100` rather than above `90` of `100`) because the collector then counted a task's `started` event as its first event. Filtering out events before `05:00Z` and taking first judgments afterward yields **`145 of 149`** (`97.3%`), while taking whole-day first judgments occurring at or after `05:00Z` yields `144 of 148`, kept separate. Table C-13 reconciles every boundary count in one view.

Table: Table C-13. Row-by-row forensic reconciliation of the October 18, 2026 Admiralty public fleet snapshot (`02:50Z` to `17:22Z`).

| Forensic slice | Count / value | Share or interval | Boundary caveat |
| --------------------------------------- | ------------------ | ---------------------- | ------------------------------------------------------------ |
| Total exported event rows | 1,126 rows | 5 projects + 1 lead label | 327 rows lack task ID, 306 lack outcome |
| Tasks with any judged event | 351 tasks | Denominator for tier mix | Self-assigned by fleet leads, not independent verifier |
| First judged on cheapest hosted tier | 216 of 223 pass | 96.9% (95% CI 93.7%–98.5%) | 5 fail, 2 escalated in file order (223/351 = 63.5% of judged) |
| First judged on other tiers | 128 of 351 tasks | 36.5% of judged tasks | 78 mid tier (77 pass), 50 other providers (48 pass) |
| Grouped vs. single task labels | 31 grouped / 192 single | 31/31 and 185/192 pass | Multi-item labels bundle several work items into one row |
| Routed to cheapest tier vs. unjudged | 247 routed (24 unjudged) | 223 judged, 24 unjudged | 0 of 247 first judged on another tier |
| Cheapest-tier token logging coverage | 4 of 683 event rows | 8 of 1,126 overall | 1 of 4 rows is literal zero (3 non-zero token rows) |
| Post-`05:00Z` collector-fixed window | 145 of 149 pass | 97.3% (144/148 alt cut) | Pre-`05:00Z` collector counted `started` events, final snapshot `96.8` |

## Pre-Registration and Reporting Rules {.unnumbered}

> **Pre-registration and reporting rules.** Four binding rules govern every run once commissioned:
>
> - **Null and negative results printed identically to positive results.** Null, inconclusive, and unfavorable outcomes appear in the same table format and prominence as wins, paired with the relevant Thesis falsification criterion.
> - **Denominators and exclusions fixed before dispatch.** Rosters, task families, sample sizes, budgets, arms, acceptance cutoffs, unsupported journeys, and exclusions are frozen before execution opens. Failed and invalid candidates remain in the record.
> - **Judge independent from runner.** Verification labels, artifact replays, and legal reviews come from a verifier or party independent of the team or loop that produced the output. Self-generated loop reports never close a protocol.
> - **Full protocol deviation log.** Every change to a pre-registered window, sample, environment, checkpoint, budget, or client version is logged with timestamp and scope and archived alongside the result.
