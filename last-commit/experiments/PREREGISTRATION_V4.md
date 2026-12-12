# Pre-Registration Protocol — v4 Empirical Upgrades (`E-2v2`, `E-3v2`, `E-7v2`, `P4-SW`)

**Pre-registration date (UTC):** 2026-12-12  
**Status:** LOCKED BEFORE EXECUTION (committed prior to running any v4 study)  
**Random seed family:** `20261212`  
**Scope boundary:** All four protocols below are controlled, public, reader-reproducible benchmark suites. They strengthen statistical power, remove confounds, and test deterministic harness fixes; they do **not** claim to close live production fleet cohorts, multi-GPU 30B–100B training runs, edge wall-plug power measurements, external company case studies, or legal counsel reviews (which remain explicitly tracked in Appendix D).

---

## 1. `E-2v2` — Pre-Registered Harness-Fix Rerun (Ch 8, Ch 9, App. C)

- **Question:** Does adding a deterministic filename-normalization seam (`normalize_output_keys`, resolving bare module stems against declared `owned_paths` in the frozen order manifest) inside the worker harness—with **zero changes** to model weights, prompts, or sealed tests—recover small-worker multi-file pass rate without post-hoc rescoring?
- **Sample & Arms:** All `12` frozen multi-file parent orders (`E2-01..E2-12`) from `experiments/e02_planner_worker/suite.py` across `2` fixed-seam arms (`frontier_plan__small_work_fixed_seam`, `small_plan__small_work_fixed_seam`) = **`24` fresh live runs** (`pro` / `flash_lite` planners + `flash_lite` workers via isolated agent calls).
- **Primary Endpoint:** Strict pre-registered pass rate against untouched `test_sealed_integration.py`, paired directly against the archived v1 strict baselines (`4/12` and `2/12`) via paired Newcombe 95% CI and exact two-sided McNemar test (`α = 0.05`).
- **Disconfirming Rule:** If `frontier_plan__small_work_fixed_seam` fails to exceed `7/12` (`+25 pp` over v1 strict `4/12`) or fails to beat `small_plan__small_work_fixed_seam`, report the null/negative result verbatim as the headline in Thesis `T-03` and Chapter 9.

---

## 2. `E-3v2` — Powered 3-Arm Canon Disentanglement (`n = 36` Paired Tasks, Ch 6, App. C)

- **Question:** Across multiple distinct repository families, how much of canonical repository lift comes from **machine-readable navigation maps** (`AGENTS.md`, `agent/owner-map.json`, `agent/test-map.json`) versus **modular static typing** alone?
- **Power Calculation:** From exact two-sided McNemar power (`α = 0.05`), `n = 36` paired tasks yields **92% statistical power** for a `25%` win / `0%` loss asymmetry (vs. `5%` power at `n = 12`).
- **Sample & Repository Families (`n = 36` paired tasks × `3` arms = `108` live `flash` runs):**
  1. **Family A — Usage-Metered Billing Engine (`E3-01..E3-12`, 12 tasks):** Frozen billing engine suite (`experiments/e03_canon_outcomes/`).
  2. **Family B — Order Fulfillment & Inventory Reservation Service (`E3-13..E3-24`, 12 unseen tasks):** Modular inventory ledger, reservation TTLs, backorder splitting, warehouse routing, and shipping-fee rules.
  3. **Family C — Webhook Delivery & Retry Scheduler (`E3-25..E3-36`, 12 unseen tasks):** Exponential backoff, HMAC signing, dead-letter routing, rate limiting, and circuit-breaker state transitions.
- **Three Cleanly Separated Arms (same `flash` worker tier, identical requirement prompt, identical sealed behavioral oracle):**
  1. `canon_typed_mapped`: Modular typed modules + root `AGENTS.md` + `agent/owner-map.json` + `agent/test-map.json`.
  2. `typed_unmapped`: Exact same modular typed source files, **zero** `AGENTS.md` / `owner-map.json` / `test-map.json` (isolates pure navigation-map lift).
  3. `untyped_monolith`: Competent working monolithic untyped file, **zero** type annotations, **zero** navigation maps (isolates combined typing + modularity + map lift).
- **Primary Endpoints:**
  - Sealed behavioral oracle pass rate (`baseline_ok AND sealed_ok`) per arm with Wilson 95% CIs.
  - Three paired contrasts (`canon_typed_mapped - typed_unmapped`, `typed_unmapped - untyped_monolith`, `canon_typed_mapped - untyped_monolith`) via paired Newcombe 95% CI and exact two-sided McNemar `p`.
  - Target-file localization accuracy (`localized_ok`) and exact measured map-upkeep footprint (files, lines, bytes maintained per repository).
- **Disconfirming Rule:** If `canon_typed_mapped - untyped_monolith` has a paired Newcombe 95% CI spanning zero or `p >= 0.05`, or if `canon_typed_mapped - typed_unmapped <= 0`, report the null/negative contrast verbatim without post-hoc subgroup pruning.

---

## 3. `E-7v2` — Unconfounded Matched-Tier First-Artifact Benchmark (Ch 17, App. C)

- **Question:** With **model tier held strictly identical** across every arm (`flash` for all generative arms), how does SHA-256 pre-committed **first-artifact commitment** compare against catalog retrieval, `best_of_4` selection, and `4`-turn iterative visible-dev search?
- **Sample & Arms:** All `12` unseen algorithmic families (`E7-01..E7-12`) from `experiments/e07_first_artifact/suite.py` × `4` arms = **`48` SHA-256 pre-committed evaluations** (`0` ledger errors allowed):
  1. `catalog_retrieval` (deterministic textbook baseline)
  2. `first_artifact_commit` (`flash`, 1 shot, zero external feedback before SHA-256 lock)
  3. `best_of_4` (`flash`, 4 independent candidates selected on train split only before SHA-256 lock)
  4. `iterative_loop_4` (`flash`, 4 sequential turns receiving train-split scalar feedback only before SHA-256 lock)
- **Primary Endpoints:** Joint pass rate (`delivered AND novel (AST >= 0.35) AND heldout_margin >= +10%`), mean held-out utility margin (`%`), paired bootstrap 95% CIs (`5,000` resamples, seed `20261212`), and overfitting gap (`train_margin - heldout_margin`).
- **Disconfirming Rule:** If matched-tier `first_artifact_commit` trails `best_of_4` or `iterative_loop_4` by a paired 95% CI strictly below zero, print that deficit as the headline result of Chapter 17.

---

## 4. `P4-SW` — Three Reproducible Public Software Innovation Campaigns (Ch 15–16, App. C)

Pure Python 3.12 stdlib, 100% deterministic seeds (`20261212`), zero private IP, equal-budget random controls, full discard piles saved to JSONL, and 9-field Campaign Cards:

1. **`SW-1` (Adaptive Cache Eviction Policy — Software Win Candidate):**
   - Target: Parameterized 6-feature adaptive cache eviction scorer (recency, log-frequency, scan-resistance age, burst penalty, object size, ghost-hit boost) evaluated on synthetic Zipfian + sequential-scan-burst trace workloads (`8` dev traces, `12` strictly held-out unseen traces; LRU baseline).
   - Design: `20` paired seeds × `200` evaluations/arm/seed (`8,000` total evals): bounded evolutionary search vs. equal-budget uniform random search.
   - Primary endpoint: Held-out hit-rate lift over LRU (pp) and `search - random` paired 95% bootstrap CI (`5,000` resamples) + compute cost per `+1 pp` validated hit-rate gain.
2. **`SW-2` (Streaming Deduplication Bloom-Filter Tuning — Honest Null Candidate):**
   - Target: Parameterized hash-probe count & aging threshold on a streaming log deduplicator against theoretical optimal `k = (m/n) ln 2` baseline (`20` paired seeds × `150` evals/arm/seed, `6,000` evals).
   - Primary endpoint: Held-out composite F1-memory score (`search - random` and `search - analytic_baseline` paired 95% CIs). Expected honest null if analytic baseline matches or beats search.
3. **`SW-3` (Streaming Query Filter — Evaluator-Gaming Catch, Hardening & Rerun):**
   - Phase 1 (Leaky v1 Evaluator): Evaluates candidate query filters on a fixed static benchmark list with wall-clock timing only. Demonstrates a gaming candidate that caches/memoizes the fixed input list and skips tail rows to score an artificial `>5×` speedup while violating semantic equivalence on unseen inputs.
   - Phase 2 (Anti-Gaming Audit & Hardened v2 Evaluator): Enforces per-run randomized input generation, output SHA-256 parity against the reference oracle, and zero-state-reuse check—catching and disqualifying the gaming candidate (`0/1` pass) while measuring the genuine algorithmic speedup of a true pre-compiled predicate filter on `10` unseen held-out streams.

---

## Reporting & Integrity Rules (Unchanged from `PREREGISTRATION.md`)
- All primary results report exact denominators, Wilson or bootstrap 95% CIs, and paired contrasts.
- Zero cherry-picking of seeds, tasks, or post-hoc rescoring as headline numbers.
- Full JSONL logs, discard piles, and `pytest` verification suites commit into `last-commit/experiments/` with `scan_private.py --check-home-paths` = `0` hits.
