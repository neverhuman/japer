## A Null Worth Printing {#sec-16-5}

A bounded search that spends its full budget and retains the starting baseline earns the same prominence as any win. A *held negative result*{.def} is a bounded search whose interval fails to beat its comparator and keeps the baseline, logged with its exact denominator instead of dropped or coded zero. <!-- spine --> Campaign SW-2 gives you a replayable software null where closed-form theory beats automated search cleanly. <!-- spine -->

1. **Objective and chooser.** Book benchmark maintainer improving steady-state streaming log-deduplication score (`F1 - 0.5 * FPR`) under fixed `m = 1,024` bits over closed-form Bloom-filter sizing. <!-- spine -->
2. **Evaluator and tier.** Screen tier: deterministic streaming bitset replay over 6 dev and 12 strictly unseen held-out log streams. <!-- spine -->
3. **Algorithm.** Bounded evolutionary search over `(k, partition_count, aging_window, aging_clear_frac, hash_stride)` under seed `20261212`. <!-- spine -->
4. **Budget.** 6,000 evaluations (`20` paired seeds times `150` evals/arm/seed), 11.40 s wall clock, 0.003168 CPU-hr ($0.000158 compute). <!-- spine -->
5. **Equal-budget control.** Matched random search (`0.87358` held-out) plus closed-form analytic optimum `k* = 3` (`0.88521` held-out). <!-- spine -->
6. **Result.** Honest software null: evolutionary search held-out `0.87397` versus analytic `0.88521` (delta `-0.01124`, 95% CI `[-0.01765, -0.00563]`, dev-to-heldout overfit `+0.02508`, 4/20 seeds beating analytic), with search minus random at `+0.00039` (95% CI `[-0.00793, +0.00872]` spanning zero). <!-- spine -->
7. **Discards.** 0 promoted and 6,000/6,000 candidates discarded (dev collision overfit), archived in `sw2_discard_pile.jsonl`. <!-- spine -->
8. **Status.** Completed held negative result at screen tier (`retain_analytic_baseline`). <!-- spine -->
9. **Rights.** Public stdlib-only benchmark (`experiments/p4_software_campaigns/sw2_bloom_null.py`), zero private IP. <!-- spine -->

Retaining `k* = 3` in SW-2 mirrors the earlier 356-formula tabular feature-search null (Table 16-3), fighting Rosenthal's *file drawer problem*{.def} [@rosenthal1979] so future engineers stop paying compute to rediscover the same dead end. <!-- R-OT-06 spine --> <!-- index: SW-2; Bloom filter; held negative result; file drawer problem -->
