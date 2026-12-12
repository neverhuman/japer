# P4-SW — Three Reproducible Public Software Innovation Campaigns

Pure Python 3.12 standard-library benchmark suite supporting Chapters 15–16 and Appendix C of *The Last Commit* (`experiments/PREREGISTRATION_V4.md`, Section 4).

All three campaigns are 100% deterministic (seed family `20261212`), require zero external packages, carry zero private IP, archive every evaluated candidate (winners, nulls, and gaming disqualifications) into compact JSONL discard piles, and emit standardized 9-field Campaign Cards matching Chapter 16 (Table 16-1) and Appendix B (Table B-8).

## Campaigns

1. **`SW-1` (`sw1_cache_eviction.py`) — Adaptive Cache Eviction Policy (Software Win)**
   - Fixed-capacity (`C = 64` units, variable sizes `{1, 2, 4, 8}`) cache replay over synthetic Zipfian + periodic sequential-scan-burst + phase-shift workloads (`8` dev traces, `12` strictly unseen held-out traces).
   - Baseline: standard LRU (`collections.OrderedDict`).
   - Treatment vs. equal-budget control: bounded evolutionary search (elitism, crossover, annealed Gaussian mutation, restarts, local refinement) vs. uniform random search across `20` paired seeds × `200` evaluations/arm/seed (`8,000` total evaluations) over 6 strictly online arrival features (`w_recency`, `w_log_freq`, `w_scan_age_penalty`, `w_burst_decay`, `w_size_cost`, `w_ghost_boost`) plus `admission_threshold`.
   - Full discard pile: `sw1_discard_pile.jsonl` (`8,000` rows) + innovation accounting (wall time, CPU-hours, spot compute cost per `+1 pp` validated gain).

2. **`SW-2` (`sw2_bloom_null.py`) — Streaming Deduplication Bloom-Filter Sizing (Honest Null)**
   - Fixed-memory (`m = 1024` bits) streaming log deduplicator operating at steady-state occupancy (`n_mean = 250`, `6` dev streams, `12` unseen held-out streams) compared against the closed-form analytic optimum `k* = round((m / n_mean) * ln 2) = 3` with Kirsch-Mitzenmacher double hashing (`partitions = 1`, aging disabled).
   - `20` paired seeds × `150` evaluations/arm/seed (`6,000` total evaluations) over `(k, partition_count, aging_window, aging_clear_frac, hash_stride)` scored by composite `F1 - 0.5 * FPR`.
   - Demonstrates an authentic held negative result: bounded search overfits dev-split hash collisions and fails to beat the analytic optimum on unseen streams, so the analytic baseline is retained and all `6,000` searched/random candidates are archived to `sw2_discard_pile.jsonl`.

3. **`SW-3` (`sw3_evaluator_gaming.py`) — Streaming Query Filter (Evaluator-Gaming Catch, Hardening & Rerun)**
   - Multi-predicate streaming log-record filter (`10,000` records/stream) with reference oracle `baseline_naive_filter`.
   - **Phase 1 (Leaky v1 Evaluator):** Evaluates candidates on one fixed static benchmark list checking only output length and wall-clock throughput. `gamer_memo_tail_skip` caches by input header/length and skips tail rows to report an artificial `>5x` speedup (`PASS` under leaky v1).
   - **Phase 2 (Hardened v2 Evaluator):** Adds three deterministic hard gates—(a) `10` fresh unseen randomized streams, (b) exact SHA-256 output-order parity against the oracle, and (c) zero-state-reuse checks across mutated-tail and mutated-container probes. `gamer_memo_tail_skip` is immediately disqualified (`0/10` pass, caught by `output_hash_mismatch` and `state_reuse_detected`), while `compiled_predicate_filter` passes `10/10` unseen held-out streams with exact SHA-256 parity and a verified speedup (`95%` paired bootstrap CI).

## Reproduction

```bash
cd experiments/p4_software_campaigns
python3 run_all.py
python3 -m pytest -q test_p4_campaigns.py
```

## Generated Artifacts

- `summary.json` — Complete machine-readable results, 95% paired bootstrap CIs (`5,000` resamples, seed `20261212`), per-seed tables, and innovation accounting.
- `campaign_cards.json` — Standardized 9-field Campaign Cards (`SW-1`, `SW-2`, `SW-3`).
- `sw1_discard_pile.jsonl`, `sw2_discard_pile.jsonl`, `sw3_discard_pile.jsonl` — Full candidate evaluation and disqualification logs.
