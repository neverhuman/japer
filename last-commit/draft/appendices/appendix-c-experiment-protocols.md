<!-- Provisional Wave 5/6 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e and pre-registered pilot ledger e3902a8..252de9e); verify against frozen 21-chapter records before print. -->

# Appendix C: Experiment Protocols {.unnumbered}

These 10 protocols (plus dated public readiness scan `GAP-09`) extend the counting and gap overview in Chapter 3 (from `docs/07-experiments.md`) and define the evidence that tests the book's open empirical claims and closes its ranked blockers. On December 11, 2026, prior to execution, all protocols were pre-registered in `experiments/PREREGISTRATION.md` (commit `e3902a8`) with fixed denominators, frozen sealed test suites, deterministic seeds (`20261211`), and explicit disconfirming rules. Eight controlled public pilots (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-7`, `E-8`, `E-9`, `E-10`) and three unit-tested drop-in harnesses (`E-4`, `E-5`, `E-6`) are archived in the companion `RESULTS_SUMMARY.md` ledger, complementing the six scoped companion pilots and three SQLite studies recorded in the review lane's experiments records.

Controlled public pilots and local replays **do not** close live production cohorts, multi-GPU 30B–100B training runs, edge power-meter hardware measurements, human-expert fifth arms, or US/UK/EU legal counsel reviews. Every protocol whose production, hardware, or legal gate remains open still carries **`[EXPERIMENT NOT RUN]`** beside its archived pilot receipt.

## Summary Index

Table C-1. Summary index of experiment protocols E-1 through E-10 and public scan GAP-09 (December 11, 2026).

| ID | Name | Unlocks | Primary chapters | Production gate / Archived pilot status |
| -------- | -------------------------------- | ------------------------ | ---------------- | --------------------------------------------------------- |
| GAP-09 | Public-repository agent-readiness scan | GAP-09 | 6 | **Public pilot complete** (`N = 60` OSS repos, `43/60` >= 8/10, `AGENTS.md` `14/60`, Fig. 6-6) |
| E-1 | The cheapest-tier cohort | A-01, A-10, B-01, B-02 | 3, 10 | **Production Not run** [EXPERIMENT NOT RUN]. Day-0 retrospective pilot (`N = 30`, `16/30` small -> `30/30` validated, Fig. 3-3) |
| E-2 | Planner by worker, and fleet against a single agent | A-12, A-17, B-04 | 8, 10 | **Production Not run** [EXPERIMENT NOT RUN]. Public 2×2+single pilot (`60` runs, `fP-mW` `10/12`, `fP-sW` `4/12` strict / `10/12` suffix-norm, Fig. 8-7) |
| E-3 | Does the canon predict outcomes? | A-11, B-05 | 4, 6 | **Production Not run** [EXPERIMENT NOT RUN]. Public 3-repo pilot (`36` runs, `12/12` vs `9/12` vs `9/12`, CI spans 0, Fig. 6-7) |
| E-4 | A canon-tuned coder | A-05, B-09 | 4, 14 | **Not run (GPU-blocked)** [EXPERIMENT NOT RUN]. Tested drop-in harness (`21/21` tests) |
| E-5 | The forge parity matrix | A-04, B-06 | 5, 12 | **Production Not run** [EXPERIMENT NOT RUN]. Local fail-closed HTTP 501 + Git mirror/restore harness (`16/16` tests) |
| E-6 | Voice: whole-device power and an acoustic waterfall | A-02, A-03, B-11, B-12 | 18 | **Not run (hardware-blocked)** [EXPERIMENT NOT RUN]. Tested unit harness (`26/26` tests) |
| E-7 | The first-artifact test | A-07, A-08, B-10, B-13 | 16, 17 | **Human 5th arm Not run** [EXPERIMENT NOT RUN]. 4-arm SHA-256 pilot (`48` locked evals, `12/12` single vs `11/12` iter-4, Fig. 17-6) |
| E-8 | Compiled data: a sealed confirmation | A-15, B-08 | 13 | **Private panel Not run** [EXPERIMENT NOT RUN]. Open tabular split-before-fit pilot (`12` cells, `+0.0243` AUC vs matched bytes, Fig. 13-7) |
| E-9 | The regeneration drill | A-06, B-07 | 20 | **Production + Counsel Not run** [EXPERIMENT NOT RUN] [COUNSEL]. W-17 technical drill (Attempt 1 FAIL -> Attempt 2 `11/11` PASS, Fig. 20-6) |
| E-10 | One day on an incumbent platform | B-06 | 12 | **Production Not run** [EXPERIMENT NOT RUN]. Local 120-PR real-Git replay (speculative `K=4` p95 `0.01m` vs serial `23.64m`, Fig. 12-6) |

Planned execution order from the source is E-1 first, then E-10, E-5, and E-9, then E-2 and E-3, with E-4, E-6, and E-7 waiting on hardware or an outside reviewer (E-8 has no assigned slot in that order). Earlier fieldbook IDs EX01 through EX11 (from the archived fieldbook notes, whose worked accounting example is synthetic and not fleet data) are not equated with E-1 through E-10, though the binding method limits carried into `docs/07-experiments.md` appear in the cards below (finite fault-suite and multi-tenant isolation bounds belong to blocker B-03 in Appendix D).

## Protocol Cards

Each card records `docs/07-experiments.md` and `cards/exp-e-1.md` through `cards/exp-e-10.md` (sourced to the December 10, 2026 open-decisions and experiments specification, section 2), with explicit gap links from `cards/gap-01.md` through `cards/gap-20.md` and archived December 11, 2026 pilot receipts in `experiments/`. Every pilot states its exact denominator, 95% confidence interval, disconfirming catch, and remaining open production, hardware, or counsel gate.

### C.0 GAP-09: Dated Public-Repository Agent-Readiness Scan

Table C-2. Summary card for public scan GAP-09.

| Field | Specification and archived scan result |
| -------------- | -------------------------------------------------------------- |
| Question | What share of real public repositories already clear baseline structural hygiene versus explicit agent-readiness checks? |
| Cohort | 60 public open-source GitHub repositories cloned December 11, 2026 (10 each across Python, Rust, TypeScript, Go, Java, and C++), archived in `experiments/gap09_public_scan/`. |
| Measures | 10 structural readiness checks, overall `>= 8/10` pass share, file-size p95 `<= 600` lines, dedicated agent and architecture maps, and language-level pass shares with 95% Wilson intervals. |
| Pilot result | `43/60` (`71.7%`, Wilson CI `[59.2%, 81.5%]`) scored `>= 8/10`. CI (`60/60`), test dirs (`60/60`), single-command entry (`58/60`), and typing (`55/60`) were common, whereas dedicated `AGENTS.md` files (`14/60`, `23.3%`), architecture maps (`2/60`, `3.3%`), security/CODEOWNERS (`31/60`, `51.7%`), and bounded file size p95 `<= 600` lines (`25/60`, `41.7%`, median `744.2` lines) lagged sharply. By language (`n = 10`): Python `9/10`, C++ `9/10`, TypeScript `8/10`, Java `8/10`, Go `6/10`, Rust `3/10` (`30.0%`, CI `[10.8%, 60.3%]`) because library crates omit `Cargo.lock` and keep long modules (Figure 6-6). |
| Open gate | Public OSS sample only. Enterprise private-repository distribution remains unmeasured. |

### C.1 E-1: The Cheapest-Tier Cohort

Table C-3. Protocol card for E-1.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Coverage, first-pass rate, and tokens per validated outcome when eligible orders start at the cheapest tier. |
| Cohort | Fixed roster of incoming orders across task classes, locked before routing for a stated window. Follow each change through a 14-day window. |
| Controls | Start every eligible order at the cheapest tier. Record requested and served model, a hard token budget, measured tokens, escalations, and declined orders. An independent verifier judges a sample. Do not compare a hand-selected cheap leaf-task cohort with an unfiltered strong-model workload. |
| Measures | Coverage, first-pass rate with interval by class, escalations, declined orders, measured tokens, 14-day outcomes, and tokens per validated outcome. |
| Decision rule | Evaluate against Thesis box T-04 (Chapter 10) using cutoffs and sample fraction set beforehand. Keep leaves, attempts, and orders separate. |
| Unlocks | Thesis T-04. Chapters 3, 10. Inputs A-01, A-10. Blockers B-01, B-02. Gaps GAP-02, GAP-17. |
| Archived pilot | **Day-0 retrospective pilot (`experiments/e01_cheapest_tier/`, Figure 3-3):** 30 unseen Python tasks across 5 classes (`n = 6` each, `small` -> `mid` paired runs, sealed `pytest`). Stage-1 `small` passed `16/30` (`53.3%`, Wilson CI `[36.1%, 69.8%]`, median `9.25 s`), with sharp class heterogeneity: `parser_edge` `5/6`, `bugfix` `4/6`, `refactor` `3/6`, `test_authoring` `3/6`, and `data_transform` `1/6` (`16.7%`). Retrospective gating escalated `14/30` to `mid`, recovering `14/14` for `30/30` (`100.0%`, CI `[88.7%, 100.0%]`) validated outcomes (`0` unresolved). Because the initial embedded Python lacked `pytest` and triggered Stage 2 on all 30 tasks, escalation accounting is strictly retrospective over paired runs. |
| Result | Production 14-day survival and live runtime-gated billing: **Not run** [EXPERIMENT NOT RUN] |

### C.2 E-2: Planner by Worker, and Fleet Against a Single Agent

Table C-4. Protocol card for E-2.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | How planner and worker tier pairings compare against one another and against a single agent at matched spend. |
| Cohort | Frozen unseen parent orders of three kinds. |
| Controls | Cross two planner tiers with two worker tiers (two-by-two), plus a single-agent arm, at matched spend. |
| Measures | Integrated outcome, repair cost, and blocking questions asked. |
| Decision rule | Evaluate against Thesis box T-03 (Chapter 8) using cutoffs set beforehand. Score integrated parent orders rather than leaf pass rates. |
| Unlocks | Thesis T-03. Chapters 8, 10. Inputs A-12, A-17. Blocker B-04. Gap GAP-01. |
| Archived pilot | **Public 2×2 + single-agent pilot (`experiments/e02_planner_worker/`, Figure 8-7):** 12 unseen multi-file Python parent orders × 5 arms (`60` sealed runs; `12/12` plans lint-clean in both tiers). **Strict pre-registered scores:** `frontier` plan + `mid` work `10/12` (`83.3%`, CI `[55.2%, 95.3%]`), `single-agent mid` `9/12` (`75.0%`, CI `[46.8%, 91.1%]`), `small` plan + `mid` work `7/12` (`58.3%`), `frontier` plan + `small` work `4/12` (`33.3%`, `-41.7 pp` `[-64.3, -6.4]` vs single-agent), and `small` plan + `small` work `2/12` (`16.7%`, `-58.3 pp` `[-78.4, -18.5]`, McNemar `p = 0.0156`). **Post-hoc forensic diagnostic (separate from primary):** `small` workers omitted `.py` extensions on JSON keys in `8/12` (`fP-sW`) and `10/12` (`sP-sW`) runs. Normalizing bare module stems lifts `fP-sW` to `10/12` and `sP-sW` to `7/12`, revealing a `+25.0 pp` `frontier`-planner edge on both worker tiers while `fP-mW` minus `single-mid` (`+8.3 pp`, CI `[-15.8, +32.7]`) spans zero at `n = 12`. |
| Result | Production matched-spend Admiralty fleet evaluation: **Not run** [EXPERIMENT NOT RUN] |

### C.3 E-3: Does the Canon Predict Outcomes?

Table C-5. Protocol card for E-3.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Does canon conformance predict localization, first-pass acceptance, and cost beyond language count? |
| Cohort | Matched tasks across repository families at different conformance levels, or the same repositories before and after adoption. |
| Controls | Hold model, context, hidden tests, and budget fixed. Include a language-count arm. Canonical comparators must be competent repositories, not wrecks. |
| Measures | Localization, first-pass acceptance, and cost across conformance levels and the language-count arm. |
| Decision rule | Evaluate against Thesis boxes T-01 (Chapter 4) and T-02 (Chapter 6). Language count is a descriptor, not a universal entropy score. Allow a canon forcing an inferior rewrite to lose. |
| Unlocks | Theses T-01, T-02. Chapters 4, 6. Input A-11. Blocker B-05. Gap GAP-10 (distinct from GAP-09 scan). |
| Archived pilot | **Controlled 3-repo pilot (`experiments/e03_canon_outcomes/`, Figure 6-7):** 12 matched unseen tasks across canonical typed Python, competent untyped Python, and a 3-language polyglot repo (Python, C11, Node.js) at `mid` tier (`36` runs, baseline tests intact `12/12` per arm). Canonical passed `12/12` (`100.0%`, Wilson CI `[75.8%, 100.0%]`) versus `9/12` (`75.0%`, CI `[46.8%, 91.1%]`) for both comparators. All `6/6` failures were localization misses (matching pass 1:1). Paired Newcombe CIs are `+25.0 pp [-4.1, +53.2 pp]` (`3W/0L`, McNemar `p = 0.25`) for Canon vs. each comparator and `0.0 pp [-32.5, +32.5 pp]` (`2W/2L`, `p = 1.00`) between non-canonical arms — directional signal only because intervals cross zero at `n = 12`. |
| Result | Live production repository migration cohorts: **Not run** [EXPERIMENT NOT RUN] |

### C.4 E-4: A Canon-Tuned Coder

Table C-6. Protocol card for E-4.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Does tuning one open-weight coder in the 30 to 100 billion class on canonical code lower amortized cost per validated outcome? |
| Cohort | Tune on licensed, deduplicated canonical repositories and accepted trajectories. Split evaluation by repository family and by time. |
| Controls | Canonical against legacy code by base against tuned model (here "legacy" is the protocol's label for non-canonical code, not the manuscript's single permitted incumbent label in Chapter 12). Separate environment effects from training effects. |
| Measures | Validated outcomes across all four cells and cost per validated outcome with training cost amortized. |
| Decision rule | Evaluate against Thesis boxes T-01 (Chapter 4) and T-06 (Chapter 14). A checkpoint does not inherit the previous policy's qualification. |
| Unlocks | Theses T-01, T-06. Chapters 4, 14. Input A-05. Blocker B-09. Gap GAP-11. |
| Archived harness | **GPU-ready drop-in harness (`experiments/e04_canon_coder/`, `21/21` pytest passing):** verifies license allowlist filtering, family-and-time split leakage alarms, 2×2 stop rules, and exact Chapter 14 break-even math (`15,000` tasks/month at 3-month payback, `25,000` at 1.5-month payback). Single 24 GB local GPU cannot fine-tune 30B–100B weights. |
| Result | 30B–100B fine-tuning and 2×2 evaluation (GPU-blocked): **Not run** [EXPERIMENT NOT RUN] |

### C.5 E-5: The Forge Parity Matrix

Table C-7. Protocol card for E-5.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Which surfaces and client versions conform on the reference forge under a frozen workload, and how migration and restore behave. |
| Cohort | One frozen consumer workload and one frozen client-version matrix. |
| Controls | Generate a table by surface and client version from the capabilities endpoint and a conformance suite. Implement the costliest missing operation. Rehearse migration and restore. |
| Measures | Parity table by surface and client version, costliest missing operation implemented, unsupported journeys, and migration and restore outcomes. |
| Decision rule | Evaluate against Thesis box T-05 (Chapter 12) using criteria set beforehand. A Rust backend does not itself establish compatibility. Unsupported journeys are failures or explicit exclusions. |
| Unlocks | Thesis T-05. Chapters 5, 12. Input A-04. Blocker B-06. Gap GAP-08. |
| Archived harness | **Local parity and migration rehearsal harness (`experiments/e05_forge_parity/`, `16/16` pytest passing):** executes a live local HTTP 501 fail-closed capability probe and bit-exact bare Git mirror, bundle, and restore SHA-256 verification. |
| Result | Live production reference-forge client matrix and migration rehearsal: **Not run** [EXPERIMENT NOT RUN] |

### C.6 E-6: Voice: Whole-Device Power and an Acoustic Waterfall

Table C-8. Protocol card for E-6.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Paired whole-device speech power over equal elapsed audio (E-6a), and stage latency plus action correctness under interruption (E-6b). |
| Cohort | E-6a: paired runs over equal elapsed audio. E-6b: the Lab's constructed read-only scenario with overlapping speech and an interruption after dispatch. |
| Controls | E-6a pins device, mode, comparator, duty cycle, and thermal state, with accuracy and latency limits set beforehand. Separate live and final speech passes. E-6b uses hardware loopback. |
| Measures | E-6a: paired whole-device power, accuracy, and latency. E-6b: median and tail latency per stage, and whether the action was correct. |
| Decision rule | Check E-6a against pre-set accuracy and latency limits, and evaluate both parts against Thesis box T-08 (Chapter 18). Joules per source-audio second are not watts or whole-device power. A polished voice demonstration does not establish a qualified action loop. |
| Unlocks | Thesis T-08. Chapter 18. Inputs A-02, A-03. Blockers B-11, B-12. Gap GAP-18. |
| Archived harness | **Hardware-ready drop-in harness (`experiments/e06_voice_bench/`, `26/26` pytest passing, 7 fixtures):** enforces Joules-versus-Watts separation, CPU-register-versus-wall-plug distinction, and fail-closed rejection of unsplit barge-in latencies across six acoustic lanes. |
| Result | Live wall-plug power meter and hardware acoustic loopback runs (hardware-blocked): **Not run** [EXPERIMENT NOT RUN] |

### C.7 E-7: The First-Artifact Test

Table C-9. Protocol card for E-7.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | How a single emission compares with four baselines when delivery, novelty, and held-out utility are measured on the same artifact. |
| Cohort | Unseen task families with a forbidden-feedback boundary. |
| Controls | Compare a single emission, retrieval, best-of-many, an agent loop, and a person under declared budgets. Hash the first artifact before protected evaluation. An independent party replays it. |
| Measures | Delivery, novelty, and held-out utility on the same artifact. Record every candidate, including invalid runs, and keep failures in first-candidate results. |
| Decision rule | Evaluate against Thesis boxes T-07 (Chapter 17) and T-10 (Chapter 3) using cutoffs set beforehand. A report generated by the loop does not close novelty and utility. |
| Unlocks | Theses T-07, T-10. Chapters 16, 17. Inputs A-07, A-08. Blockers B-10, B-13. Gap GAP-19. |
| Archived pilot | **4-arm cryptographic public pilot (`experiments/e07_first_artifact/`, Figure 17-6):** 12 unseen Python algorithmic families × 4 automated arms = `48` SHA-256 pre-committed evaluations (`48/48` verified prior to scoring, `0` ledger errors). `single_shot` (`frontier`, 1 emission) passed `12/12` jointly (`100.0%`, CI `[75.8%, 100.0%]`, `+65.37%` mean held-out margin, median AST distance `0.955`) vs. `catalog_retrieval` `0/12` (`+65.37 pp [+48.45, +81.32]`, McNemar `p = 0.0005`). `best_of_4` (`mid`, 4×) passed `12/12` (`+66.43%` margin, `single - best_of_4` = `-1.06 pp`, 95% bootstrap CI `[-2.81, +0.07]`, crossing zero at 4× budget). Four-turn `iterative_loop_4` (`mid`, 4 turns) passed `11/12` (`91.7%`, `+65.44%` margin, diff `-0.07 pp [-2.42, +2.24]`) after visible-dev overfitting on `E7-10` (out-of-order stream watermark) dropped held-out margin from `+17.5%` to `+9.3%` (below the `+10%` floor); note that comparing `frontier` single-shot against `mid` multi-call arms mixes model tier with generation strategy. |
| Result | 5th human-expert baseline arm and independent third-party replay: **Not run** [EXPERIMENT NOT RUN] |

### C.8 E-8: Compiled Data: A Sealed Confirmation

Table C-10. Protocol card for E-8.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Whether compiled samples reach a pre-set utility target against real-data arms on a sealed panel at matched fit budgets. |
| Cohort | A sealed, family-disjoint panel. Split real source data before fitting a representation. |
| Controls | Compare real data only, matched-byte real rows, and compiled samples at matched fit budgets. |
| Measures | Utility on the sealed panel across all three arms at the matched fit budget. |
| Decision rule | Judge against a utility target set beforehand (no numbered thesis). A privacy diagnostic is not a formal differential-privacy bound. |
| Unlocks | Thesis: none. Chapter 13. Input A-15. Blocker B-08. Gap: none assigned. |
| Archived pilot | **Open tabular split-before-fitting pilot (`experiments/e08_compiled_data/`, Figure 13-7):** 6 public regimes × 2 downstream evaluators (`12` paired cells, 5,000-resample paired bootstrap plus 6-regime clustered bootstrap, artifacts `1.5–16.9 KB`, `1.3×–27.6×` compression, `real_matched_bytes` trained on the exact decoded serialized bytes charged to the budget). `compiled_4x` beat matched-byte real subsamples by `+0.0239` ROC-AUC (cell CI `[+0.0096, +0.0395]`, 6-regime clustered CI `[+0.0094, +0.0407]`, `12W/0T/0L`) and `+0.0500` Macro-F1 (cell CI `[+0.0112, +0.0994]`, clustered CI `[+0.0086, +0.1215]`, `9W/1T/2L`), while holding parity against full 70% training data (`-0.0008` ROC-AUC, CI `[-0.0032, +0.0022]`; `-0.0074` Macro-F1, CI `[-0.0155, +0.0016]`, worst single cell `-0.0314` on `breast_cancer`/`LogisticRegression`). Nearest-neighbor DCR is flagged `diagnostic_not_formal_dp=true`, and representation choice matters (simple centroids lose utility on panel data). |
| Result | Sealed private enterprise panels and formal differential-privacy audits: **Not run** [EXPERIMENT NOT RUN] |

### C.9 E-9: The Regeneration Drill

Table C-11. Protocol card for E-9.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Whether a second team can lawfully regenerate a shipped capability after one interface changes and one input grant is withdrawn. |
| Cohort | One shipped capability, its asset and rights inventory, and its lineage graph. |
| Controls | Change one interface and withdraw one input grant. A second team regenerates it after the author supplies A-06. Counsel reviews what could and could not lawfully be rebuilt [COUNSEL]. |
| Measures | Regeneration outcome, counsel's lawfulness findings [COUNSEL], and any closure list. |
| Decision rule | Evaluate against Thesis box T-09 (Chapter 20) using criteria set beforehand. A failed regeneration drill is a result, with a closure list. A calendar milestone is not a capability gate. |
| Unlocks | Thesis T-09. Chapter 20. Input A-06. Blocker B-07. Gap GAP-20. |
| Archived pilot | **Three-attempt clean-room technical drill on executable W-17 (`experiments/e09_regen_drill/`, `companion/w17-lab/`, Figure 20-6):** withdrew `service/zone_resolver.py` (`grant-tz-helper-v1`) and upgraded `sink_client.py` to Webhook Envelope v2. Attempt 1 (`215.5 s`, `0` old-grant refs, 5-word Jaccard `0.0097`) failed at import (`ImportError: COMPONENT_ID`) from omitting `service/__init__.py` (Closure #1). Attempt 2 (`153.4 s`, Jaccard `0.0635`) passed `11/11` local service and oracle checks, yet independent cross-family audit flagged that stop-use derivatives (`predictor.py`, `wire.py`) stayed in the builder manifest and the v2 check inspected source literals rather than live dispatch. Purging all four tainted modules in Attempt 3 (`119.25 s`, strictly 9 SHA-256-pinned non-tainted files, 5 modules rebuilt, `0` old-grant refs, Jaccard `0.1083`, distinct SHA) passed `1/1` live behavioral Webhook v2 dispatch (`v1` negative control failed), `10/11` service tests, and `7/9` sealed oracle tests (`59/66` full lab), emitting Closure #2 after 3 behavioral failures hit `denied_actions[0].action` because `DeniedAction` lived inside excluded `service/wire.py` rather than surviving `service/models.py` and the contract. |
| Result | Production shipped capability and US/UK/EU legal clean-room counsel review: **Not run** [EXPERIMENT NOT RUN] [COUNSEL] |

### C.10 E-10: One Day on an Incumbent Platform

Table C-12. Protocol card for E-10.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Integration friction and human review time per merged change for the same one-day workload on an incumbent platform versus the reference forge. |
| Cohort | One day of agent-heavy work on an incumbent platform. |
| Controls | Count the live one-day workload on an incumbent platform, then run the same workload through the reference forge. |
| Measures | Per merged change: rebases, re-run gates, queue time, and human review time. |
| Decision rule | Evaluate against Thesis box T-05 (Chapter 12) using criteria set beforehand. Unsupported journeys are failures or explicit exclusions. |
| Unlocks | Thesis T-05. Chapter 12. Blocker B-06. Gap GAP-08. Input: none listed separately. |
| Archived pilot | **Local real-Git replay benchmark (`experiments/e10_merge_queue/`, Figure 12-6):** 120 real Git PRs (`108` valid, `6` conflict, `6` test-fail) over an 8-hour Zipf(`1.2`) workload on a 40-module repository (`t_gate = 4.0 min`, seed `20261211`). All three arms merged `108/108` valid and rejected `12/12` invalid PRs. Incumbent ungated rebase ran `380` rebases and `375` gates (`261/375` wasted, `69.6%`) at p50 `6.64 min` and p95 `15.62 min` wait. Serial exact-head eliminated waste (`0/114`, `119` rebases) yet worsened wait to p50 `9.63 min` and p95 `23.64 min` (mean `+3.84 min`, 95% CI `[+3.11, +4.71]`) via head-of-line blocking by failing PRs. Speculative batching (`K = 4`) ran `6/120` wasted gates (`125` rebases, `-2.125` wasted/PR, CI `[-2.40, -1.86]`) at p50 `0.00 min` and p95 `0.01 min` wait (`-6.93 min`, CI `[-7.93, -5.97]` vs. incumbent). |
| Result | Live one-day production forge telemetry and human review time: **Not run** [EXPERIMENT NOT RUN] |

## Pre-Registration and Reporting Rules

> **Pre-registration & reporting rules.** Four binding rules govern every run once commissioned:
>
> - **Null and negative results printed identically to positive results.** Null, inconclusive, and unfavorable outcomes appear in the same table format and prominence as wins, paired with the relevant Thesis box falsification criterion.
> - **Denominators and exclusions fixed before dispatch.** Rosters, task families, sample sizes, budgets, arms, acceptance cutoffs, unsupported journeys, and exclusions are frozen before execution opens. Failed and invalid candidates remain in the record.
> - **Judge independent from runner.** Verification labels, artifact replays, and legal reviews come from a verifier or party independent of the team or loop that produced the output. Self-generated loop reports do not close a protocol.
> - **Full protocol deviation log.** Every change to a pre-registered window, sample, environment, checkpoint, budget, or client version is logged with timestamp and scope and archived alongside the result.
