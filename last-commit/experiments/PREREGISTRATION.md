# Pre-Registration — *The Last Commit* Empirical Benchmark & Pilot Suite

- **Locked date:** December 11, 2026 (committed to `book/last-commit-agy` **prior** to running any experiment below).
- **Authoring agent:** `agy` (Gemini), operating strictly within local branch `book/last-commit-agy` (`scan_private.py --check-home-paths` rc=0).
- **Governing contracts:** `docs/07-experiments.md`, `docs/16-vibe-writing.md`, `draft/appendices/appendix-c-experiment-protocols.md`.

## Global Pre-Registered Rules (Immutable Once Locked)

1. **Null and unfavorable results print identically to positive results.** No arm, task, or failure is dropped post hoc. Every invalid output, timeout, syntax error, or budget overrun stays in the denominator.
2. **Scope honesty.** Every executed study below is a **pre-registered public benchmark, local Git workload replay, or Day-0 routing pilot** — NOT live production fleet telemetry, NOT a 14-calendar-day production survival window, NOT a 30–100B GPU fine-tune, NOT a physical speaker-mic acoustic loopback test, and NOT US/UK/EU legal counsel review. Production, hardware, and legal gates (`A-01..A-21`, `[COUNSEL]`, `[EXPERIMENT NOT RUN]` on unrun production/hardware arms) remain visibly tagged.
3. **Independent sealed evaluation.** Every coding/algorithmic experiment (`E-1`, `E-2`, `E-3`, `E-7`, `E-9`) scores candidate artifacts using a **sealed deterministic `pytest` oracle** the worker/generator cannot read, edit, or invoke directly during generation. No self-reported pass is accepted.
4. **Statistical reporting.**
   - Proportions: exact Wilson score 95% confidence intervals (`experiments/common/stats.py`).
   - Paired binary comparisons on the same tasks: exact two-sided McNemar test + Newcombe method-10 paired difference 95% CI.
   - Continuous / skewed metrics (queue latency, tokens, TSTR scores): medians, interquartile ranges (IQR), p95, and 5,000-resample paired percentile bootstrap 95% CIs (fixed seed `20261211`).
5. **Model-tier anonymization (`D-24`).** Running prose uses tier labels (`small`, `mid`, `frontier`); raw execution metadata (`flash_lite`, `flash`, `pro`, timestamps, durations, seeds) stays inside `experiments/*/results.jsonl`.

---

## Pre-Registered Study Protocols

### 1. `GAP-09` — Dated Public-Repository Agent-Readiness Scan
- **Question:** Across a stratified sample of public open-source repositories, what fraction satisfy concrete structural prerequisites for autonomous agent execution as of December 11, 2026?
- **Cohort (`N = 60`):** 10 public GitHub repositories per language across **6 languages** (`Python`, `Rust`, `TypeScript`, `Go`, `Java`, `C++`), stratified across established OSS libraries/tools (fixed roster frozen in `experiments/gap09_public_scan/roster.json` before cloning).
- **10 Objective Binary Structural Checks (static read-only, no code execution):**
  1. `has_lockfile`: pinned dependency lockfile present (`Cargo.lock`, `package-lock.json`/`pnpm-lock.yaml`/`yarn.lock`, `poetry.lock`/`uv.lock`/`pdm.lock`/`requirements*.txt`, `go.sum`, `gradle.lockfile`/`pom.xml`, `vcpkg.json`/`conan.lock`/`CMakeLists.txt`).
  2. `has_ci`: automated CI configuration present (`.github/workflows/*`, `.gitlab-ci.yml`, `.circleci/*`, etc.).
  3. `has_test_dir`: dedicated test directory or test files present (`tests/`, `test/`, `*_test.*`, `*.spec.*`).
  4. `has_single_cmd_entry`: root build/task manifest (`Makefile`, `Justfile`, `pyproject.toml`, `Cargo.toml`, `package.json`, `Taskfile.yml`, `CMakeLists.txt`, `pom.xml`, `build.gradle*`).
  5. `has_lint_or_format`: explicit formatter/linter config (`.ruff.toml`/`ruff.toml`/`pyproject.toml [tool.ruff|black|flake8]`, `rustfmt.toml`/`clippy.toml`, `.eslintrc*`/`eslint.config*`/`biome.json`/`.prettierrc*`, `.golangci.yml`, `.clang-format`/`.clang-tidy`, `checkstyle.xml`).
  6. `has_type_discipline`: static language OR explicit strict typing config (`mypy.ini`/`pyrightconfig.json`/`pyproject.toml [tool.mypy|pyright]`, `tsconfig.json` with `strict`, or statically typed Rust/Go/Java/C++).
  7. `has_agent_or_arch_doc`: explicit architecture/contributing/agent guidance (`AGENTS.md`, `CLAUDE.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `docs/architecture*`).
  8. `has_security_or_codeowners`: ownership/security boundary (`CODEOWNERS`, `.github/CODEOWNERS`, `SECURITY.md`).
  9. `bounded_file_size`: 95th-percentile source file length `<= 600` lines (excluding generated/vendored directories).
  10. `healthy_test_ratio`: test-file-to-source-file ratio `>= 0.25`.
- **Composite Readiness Score (`0–10`):** Full 10-check breakdown + proportion scoring `>= 8/10` with 95% Wilson CI overall and by language.
- **Disconfirming / Null Outcome:** If `>= 75%` of scanned repos already score `>= 8/10`, the narrative that most existing repos lack basic agent-readiness structure is weakened and must be stated plainly.

### 2. `E-10` — Local Git Integration Friction Benchmark (Incumbent Re-Gating vs. Exact-Head & Speculative Queues)
- **Question:** Under an identical 1-day agent-heavy commit stream on a real Git repository, how do rebases, wasted gate runs, p50/p95 queue wait, and hourly merged throughput compare across three integration policies?
- **Workload (fixed seed `20261211`):** **120 concurrent PRs** arriving across **8 simulated hours** (`15 PRs/hr`, Poisson arrival process) modifying a real 40-module local Git repository (`hot-file Zipf(alpha=1.2)` contention, 10% deliberately conflicting or test-breaking PRs), with real `git rebase`, real deterministic test-gate execution (simulated gate duration `t_gate = 4.0 min` in simulated time, scaled cleanly to real wall-clock Git ops), and real merge commits.
- **Three Arms (identical PR stream):**
  1. `incumbent_ungated_rebase`: branch protection requires up-to-date head; any mainline advance invalidates in-flight open PRs and triggers rebase + full re-gate.
  2. `serial_exact_head`: FIFO exact-head merge queue (one candidate gated at a time against exact tip).
  3. `speculative_batch_queue`: speculative queue (depth `K = 4`) gating stacked candidates concurrently and evicting only failing candidates + downstream dependents.
- **Measures:** Merged PRs (denominator = 120 submitted, 108 valid), total rebases, wasted gate runs, total gate runs per merged PR, p50/p95 queue wait (simulated minutes), and hourly throughput.
- **Disconfirming Outcome:** If `speculative_batch_queue` shows higher wasted gates or slower p95 wait than `incumbent_ungated_rebase` under this contention/failure rate, print that crossover clearly.

### 3. `E-8` — Open Tabular Split-Before-Fitting Confirmation Pilot
- **Question:** Under strict split-before-fitting on 6 family-disjoint tabular regimes, does a compact compiled statistical/density generator match or approach Real-Only and Matched-Byte Real Rows on held-out TSTR (Train on Synthetic, Test on Real) utility?
- **Cohort (6 deterministic tabular regimes, fixed seed `20261211`, zero private data):**
  1. `breast_cancer` (`sklearn.datasets`, binary medical-style features)
  2. `wine_multiclass` (`sklearn.datasets`, 3-class chemical features)
  3. `digits_pca20` (`sklearn.datasets`, 10-class structured features)
  4. `friedman_nonlinear` (`sklearn.datasets.make_friedman1` binarized at median, nonlinear interactions)
  5. `imbalanced_fraud_sim` (`make_classification`, 5% positive class, correlated clusters)
  6. `mixed_skewed_ops` (synthetic heavy-tailed log-normal + categorical-coded operational telemetry)
- **Strict Controls:** Split 70% train / 30% **sealed held-out test** BEFORE fitting any representation. Compare 3 arms at matched downstream evaluator (`HistGradientBoostingClassifier` + `LogisticRegression`, scored by ROC-AUC / macro-F1 on sealed test set):
  1. `real_full`: full 70% real training split.
  2. `real_matched_bytes`: random real subsample whose compressed byte size matches the compiled artifact's serialized size.
  3. `compiled_gmm_copula`: compact parametric Gaussian-mixture / rank-copula compiled representation (`<= 25 KB` serialized artifact) generating `1x` and `4x` synthetic samples.
- **Measures:** Paired difference (`compiled - real_matched_bytes` and `compiled - real_full`) with 5,000-resample bootstrap 95% CI, plus nearest-neighbor memorization distance ratio (explicitly labeled a diagnostic, NOT formal differential privacy!).
- **Disconfirming Outcome:** If `compiled_gmm_copula` loses to `real_matched_bytes` or stays `> 0.05` below `real_full` with 95% CI excluding zero, report **HOLD / LOSS** explicitly.

### 4. `E-2` — Planner by Worker (2×2) + Single-Agent Pilot
- **Question:** On unseen multi-file parent orders scored by a sealed integration oracle, does pairing a stronger planner with a cheaper worker beat a cheaper planner or a single agent at matched budget?
- **Cohort (`n = 12` frozen unseen multi-file Python parent orders, 3 classes × 4 orders):**
  - Class A (4): Multi-module feature contracts (parser + rule engine + reporter).
  - Class B (4): Cross-module schema/API refactorings preserving backward invariants.
  - Class C (4): Stateful concurrency/idempotency/edge-case bug fixes.
- **5 Arms (same 12 frozen parent orders, `60` total runs):**
  1. `frontier_plan__small_work` (`pro` planner → linted plan → `flash_lite` worker)
  2. `frontier_plan__mid_work` (`pro` planner → linted plan → `flash` worker)
  3. `small_plan__small_work` (`flash_lite` planner → linted plan → `flash_lite` worker)
  4. `small_plan__mid_work` (`flash_lite` planner → linted plan → `flash` worker)
  5. `single_agent_mid` (single `flash` agent without decomposition, matched wall-clock/step budget)
- **Measures:** Integrated parent-order pass rate (sealed `pytest` suite, 95% Wilson CI, exact paired McNemar vs. `small_plan__small_work` and `single_agent_mid`), static plan-lint violation count, wall-clock seconds, and failure taxonomy.
- **Disconfirming Outcome (`T-03`):** If `frontier_plan__small_work` does NOT beat `small_plan__small_work` or underperforms `single_agent_mid` on integrated parent pass rate, print the null/reversal directly.

### 5. `E-3` — Does Canon Conformance Predict Agent Outcomes? (3-Arm Matched-Task Pilot)
- **Question:** Holding worker model, budget, and sealed hidden tests fixed, does repository canon conformance predict localization, first-pass acceptance, and wall-clock/retry cost beyond language count?
- **Cohort (`n = 12` matched unseen tasks across 3 competent repository implementations of the same domain = `36` runs):**
  1. `canon_single_lang`: High-Canon Python repo (explicit typed contracts, docstrings, module map, uniform layout, deterministic test map, clean error taxonomy).
  2. `noncanon_competent`: Competent idiomatic Python repo (**NOT a wreck per EX01** — passes all existing tests cleanly, but lacks explicit module map, mixes naming conventions, uses implicit dicts/kwargs and monolithic modules).
  3. `polyglot_3lang`: Competent **3-language** repo (Python orchestration + Node/JS transform helper + Rust/C CLI helper, isolating language count as a descriptor).
- **Fixed Controls:** Same worker tier (`flash`), same prompt structure, same turn/time cap, same sealed acceptance oracle per task.
- **Measures:** First-pass acceptance (95% Wilson CI, paired McNemar), target-file localization accuracy, attempts/retries, wall-clock seconds.
- **Disconfirming Outcome (`T-01`/`T-02`):** If `noncanon_competent` matches or beats `canon_single_lang`, or `polyglot_3lang` shows no penalty vs. single-lang, report the null honestly.

### 6. `E-7` — Four-Arm Cryptographic First-Artifact Test
- **Question:** On unseen algorithmic/optimization task families behind a cryptographic forbidden-feedback barrier, how do single emission, closed-catalog retrieval, best-of-4, and a 4-turn iterative loop compare when delivery, constructive novelty, and held-out utility are all measured on the **same committed bytes**?
- **Cohort (`n = 12` unseen algorithmic task families):** Scheduling, cache eviction, bin packing, rate-limiting, deduplication, interval merging, retry backoff, graph routing, bloom/sketch sizing, stream windowing, quorum selection, and cost-aware batching.
- **Forbidden-Feedback Barrier:** Every candidate's Python source bytes are **SHA-256 hashed and written to an append-only ledger BEFORE** the sealed test & utility harness executes. Invalid/syntax-failing artifacts remain in the denominator (`utility = 0`, `delivered = False`).
- **4 Arms (`48` committed evaluations):**
  1. `single_shot` (`pro` single pass, zero retries, zero evaluator feedback)
  2. `catalog_retrieval` (deterministic selection from a frozen 12-recipe baseline catalog — zero novelty by construction)
  3. `best_of_4` (4 independent `flash` emissions, static syntax/complexity pre-screen only, zero evaluator feedback; top-ranked committed before sealed eval)
  4. `iterative_loop_4` (`flash` 4-turn loop receiving scalar training-split score only, then evaluated on **unseen held-out test family**)
- **Three Separated Measures on the Same Committed Artifact:**
  1. **Delivery:** compiles and passes functional correctness constraints on held-out cases (`0/1`).
  2. **Constructive novelty:** normalized AST structural distance `>= 0.25` from every recipe in the closed baseline catalog (`0/1`).
  3. **Held-out utility:** beats the naive baseline by `>= 10%` on unseen held-out test instances (`0/1`), plus exact scalar score margin.
  - **Joint claim:** passes ALL THREE simultaneously (`Delivery AND Novelty AND Utility`).
- **Disconfirming Outcome (`T-07`):** If `single_shot` fails the joint bar or loses clearly to `iterative_loop_4` on unseen-family utility, report that directly.

### 7. `E-9` — Clean-Room Technical Regeneration Drill (`W-17` Export Service)
- **Question:** Given a shipped capability's surviving 5-layer asset stack (contracts, sealed oracle, workplan, rights ledger, lineage graph), can an isolated clean-room second agent team regenerate it after one external interface changes (`sink webhook v1 -> v2`) AND one input grant (`zone_resolver` third-party tz helper) is withdrawn?
- **Controls:**
  1. Build and pass `W-17` v1 in `companion/w17-lab/`.
  2. Run `lineage_taint.py` to mark `zone_resolver` and all downstream tainted artifacts **REVOKED** and physically exclude every revoked file from the clean-room workspace.
  3. Provision an isolated clean-room agent team (`pro` lead + `flash` builder) with **ONLY** the surviving v2 contract, sealed v2 oracle (kept unread by builder, run only as black-box exit check), rights ledger, and clean non-tainted modules.
- **Measures:** Wall-clock regeneration time, sealed v2 oracle pass/fail, automated taint-purge audit (0 bytes copied from withdrawn module), and itemized technical closure list.
- **Explicit Limit:** US/UK/EU legal lawfulness review remains `[COUNSEL]` (`A-06` / `B-07`).

### 8. `E-1` — Day-0 Multi-Class Cheapest-Tier Routing Pilot
- **Question:** Across a pre-registered 30-task cohort spanning 5 software engineering task classes, what are coverage, first-pass acceptance, escalation rate, and wall-clock/cost proxy when 100% of eligible orders start at the cheapest tier (`flash_lite`)?
- **Cohort (`n = 30` unseen tasks locked before routing):** 6 tasks × 5 classes (`bugfix`, `parser_edge`, `refactor`, `test_authoring`, `data_transform`), scored by independent sealed `pytest` suites.
- **Controls:** Start 100% at `flash_lite` (1-attempt cap); escalate sealed-oracle failures once to `flash` (and if still failing, mark unresolved/escalated-to-frontier). Log exact requested tier, served tier, latency, character/token proxy, and pass/fail with **0 missing telemetry rows**.
- **Explicit Limit:** Reports **Day-0 sealed verification only**; the **14-calendar-day production survival window** (`A-01`, `A-10`, `B-01`, `B-02`) remains explicitly pending.

### 9. Hardware- & Production-Gated Drop-In Harnesses (`E-4`, `E-5`, `E-6`)
- **`E-4` (`experiments/e04_canon_coder/`):** Blocked on GPU (`NO_GPU`, `19 GiB` free disk). Ships tested curriculum dedup/license validator, family+time split checker, 2×2 evaluation runner, and amortized cost-per-outcome calculator. Remains `[EXPERIMENT NOT RUN]`.
- **`E-5` (`experiments/e05_forge_parity/`):** Ships tested capabilities-matrix generator, conformance runner, and migration/restore rehearsal suite verified against a local reference Git HTTP fixture server. Live production forge run remains `[EXPERIMENT NOT RUN]`.
- **`E-6` (`experiments/e06_voice_bench/`):** Blocked on headless host (no speaker-mic acoustic loopback or wall-plug meter). Ships tested paired-power statistical validator (enforcing Joules≠Watts and duty-cycle guards) + six-lane causal barge-in trace verifier on synthetic PCM fixtures. Remains `[EXPERIMENT NOT RUN]`.
