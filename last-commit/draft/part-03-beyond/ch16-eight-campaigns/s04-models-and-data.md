## Models and Data {#sec-16-4}

Software search skips metal milling, yet a weak evaluator turns optimization into silent fraud faster than any hardware simulator. Campaign SW-3 walks a complete evaluator-gaming catch, oracle hardening, and rerun on a six-predicate streaming log filter. <!-- GAP-13 spine --> Under leaky evaluator v1 (one static 10,000-record fixture checking output length and wall-clock time only), `gamer_memo_tail_skip` sailed through at a fake 11,616.34× speedup, while `gamer_prefix_sample_pad` posted 30.48×. <!-- GAP-13 spine --> Hardened evaluator v2 swapped in 10 fresh randomized unseen streams, exact SHA-256 output-order parity, and zero-state-reuse probes across mutated streams. <!-- GAP-13 spine --> Both cheating candidates immediately failed 0/10 unseen streams, leaving genuine `compiled_predicate_filter` as the sole verified speedup at 7.14× over the 4.84 ms reference oracle. <!-- GAP-13 spine -->

1. **Objective and chooser.** Book benchmark maintainer accelerating a streaming log-record filter (6 predicates, 10,000 records/stream) with exact order-preserving semantic equivalence. <!-- GAP-13 spine -->
2. **Evaluator and tier.** Screen tier: audited from leaky v1 (static list, length and timing only) to hardened v2 (10 fresh randomized streams, SHA-256 output parity, zero-state-reuse probes). <!-- GAP-13 spine -->
3. **Algorithm.** Two-phase audit and rerun of 4 candidate filters (`gamer_memo_tail_skip`, `gamer_prefix_sample_pad`, `partial_opt_set_filter`, `compiled_predicate_filter`) against `baseline_naive_filter` (seed `20261212`). <!-- GAP-13 spine -->
4. **Budget.** 4 candidates across 10 unseen 10k-record streams (40 v2 stream evals), 1.17 s wall clock, 0.000324 CPU-hr ($0.000016 compute). <!-- GAP-13 spine -->
5. **Equal-budget control.** Reference oracle `baseline_naive_filter` timed identically (5 repeats/stream, mean 4.84 ms/stream). <!-- GAP-13 spine -->
6. **Result.** Leaky v1 passed `gamer_memo_tail_skip` at 11,616.34×. <!-- GAP-13 spine --> Hardened v2 disqualified both gamers (0/10 pass) and certified `compiled_predicate_filter` (10/10 exact SHA-256 parity) at 7.14× speedup (95% CI [6.60×, 7.69×], saving 4.16 ms/stream). <!-- GAP-13 spine -->
7. **Discards.** 3/4 candidates discarded: 2 gamers caught by `output_hash_mismatch` and `state_reuse_detected` plus 1 superseded honest filter, archived in `sw3_discard_pile.jsonl`. <!-- GAP-13 spine -->
8. **Status.** Hardened screen-qualified winner (`compiled_predicate_filter`) at screen tier. Production shadow validation is required before physical promotion. <!-- GAP-13 spine -->
9. **Rights.** Public stdlib Python benchmark (`experiments/p4_software_campaigns/sw3_evaluator_gaming.py`), zero private IP. <!-- GAP-13 spine -->

Listing 16-1 shows the matching machine-readable YAML card an overnight query-plan loop writes into its pull request so reviewers audit control, discards, and tier before running the merge witness. <!-- illustrative -->

```{#lst-16-1 .yaml caption="Listing 16-1. Nightly Software Campaign Card Blueprint (campaign-card.yaml)."}
# campaign-card.yaml: nightly software query-plan optimization blueprint
campaign_id: query-plan-cost-model-2026-12-12
field_1_objective:
  goal: minimize p99 analytical join latency without regressing memory ceiling
  owner: staff-query-engine-lead
field_2_evaluator:
  oracle: read-only replay over 14-day anonymized production query log
  tier: screen
field_3_algorithm:
  loop: archive-guided LLM mutation over src/planner/cost_weights.rs
  warm_start: current production baseline (commit pinned)
field_4_budget:
  evaluations_per_arm: 60
  wall_clock_minutes: 240
  token_cap_usd: 15.00
field_5_control:
  strategy: equal-budget random perturbation over same parameter grammar
field_6_result:
  candidate_p99_ms: 41.2
  control_best_p99_ms: 46.8
  baseline_p99_ms: 52.4
field_7_discards:
  rejected_count: 58
  failure_modes: [19 timeout_abort, 11 rss_cap_exceeded, 28 slower_than_baseline]
field_8_status:
  state: screen-qualified PR opened at 08:00 UTC (shadow replay pending, auto_merge false)
field_9_rights:
  license: internal Apache-2.0 service repo; replay traces stripped of customer PII
```

Three additional portfolio tracks illustrate the three non-win gate states a card must keep visible: an unaudited report, a pre-registered `HOLD`, and an owner override. <!-- R-OT-07 R-DP-09 R-VX-11 --> First, an affiliated January 28, 2026 OpenML `EEG Eye State` fusion report (1 of 7 tabular suites) omitted matched budgets, intervals, and working code, holding its slot blank in Table 16-3. <!-- R-OT-07 X-25 --> Second, `DOPE` v4.0.1 gained +0.5 to +3.4 transfer-score points over v3.0.0 across six panels, yet 29 of 33 rows in `STATUS.md` carried `selection_exposed_validation` [@dope-changelog; @dope-scoreboard-v4; @dope-status], parking status at `HOLD` under Nosek's pre-registration bar [@nosek2018]. <!-- R-DP-09 R-DP-07 E-8 --> Third, streaming recognizer `JSR` (Chapter 18) missed its registered read-English edit gate and shipped as an explicit *owner decision release*{.def}, logging "released by owner decision" verbatim in field eight so the missed gate stayed red [@jsr-readme]. <!-- R-VX-11 --> <!-- index: SW-3; evaluator gaming; adaptive fusion; preregistration; HOLD status; selection-exposed validation; owner decision -->
