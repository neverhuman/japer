#!/usr/bin/env python3
"""Run all three pre-registered P4-SW public software innovation campaigns.

Executes SW-1 (Adaptive Cache Eviction — Win), SW-2 (Streaming Deduplication
Bloom Filter — Honest Null), and SW-3 (Streaming Query Filter — Evaluator-Gaming
Catch, Hardening & Rerun), then emits:
  - sw1_discard_pile.jsonl
  - sw2_discard_pile.jsonl
  - sw3_discard_pile.jsonl
  - summary.json
  - campaign_cards.json (exact 9-field Campaign Cards matching Chapter 16 Table 16-1)
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import sw1_cache_eviction  # noqa: E402
import sw2_bloom_null  # noqa: E402
import sw3_evaluator_gaming  # noqa: E402

CAMPAIGN_CARD_FIELD_ORDER: tuple[str, ...] = (
    "objective_and_chooser",
    "evaluator_and_tier",
    "algorithm_and_structure",
    "budget_and_compute",
    "equal_budget_control",
    "result_and_interval",
    "failures_and_discards",
    "status_and_boundary",
    "rights_and_provenance",
)


def build_sw1_card(sw1: dict[str, Any]) -> dict[str, Any]:
    cfg = sw1["config"]
    base = sw1["baselines"]
    res = sw1["results"]
    acc = sw1["innovation_accounting"]
    lift = res["evo_lift_over_lru_pp"]
    diff = res["search_minus_random_pp"]

    card: dict[str, Any] = {
        "campaign_id": "SW-1",
        "title": sw1["title"],
        "field_order": list(CAMPAIGN_CARD_FIELD_ORDER),
        "objective_and_chooser": {
            "owner_role": "book_benchmark_maintainer",
            "goal": (
                "Maximize held-out cache hit rate over standard LRU on Zipfian + "
                "sequential-scan-burst + phase-shift workloads under fixed capacity C=64."
            ),
            "unit": "hit_rate_percentage_points",
            "hard_constraints": [
                "strictly_online_arrival_features_only",
                "capacity_bound_64_units",
                "deterministic_seed_family_20261212",
            ],
        },
        "evaluator_and_tier": {
            "oracle_ref": "sw1-cache-trace-replay-v1",
            "tier": "screen",
            "splits": {
                "dev_traces": cfg["n_dev_traces"],
                "heldout_unseen_traces": cfg["n_heldout_traces"],
            },
            "exploit_guards": [
                "sealed_unseen_heldout_traces_with_distinct_seeds",
                "zero_future_lookahead_features",
                "strict_capacity_invariant",
            ],
        },
        "algorithm_and_structure": {
            "method": (
                "bounded_evolutionary_search_elitism_crossover_annealed_gaussian_local_restarts"
            ),
            "parameter_space": cfg["parameter_names"],
            "starting_state": "uniform_random_init_in_shared_bounds",
            "seed_family": sw1["seed_family"],
        },
        "budget_and_compute": {
            "n_paired_seeds": cfg["n_paired_seeds"],
            "evals_per_arm_per_seed": cfg["evals_per_arm_per_seed"],
            "total_evaluations": acc["total_evaluations"],
            "wall_clock_seconds": acc["wall_clock_seconds"],
            "cpu_hours": acc["cpu_hours"],
            "spot_rate_usd_per_cpu_hour": acc["spot_rate_usd_per_cpu_hour"],
            "search_arm_compute_cost_usd": acc["search_arm_compute_cost_usd"],
            "total_compute_cost_usd": acc["total_compute_cost_usd"],
            "cost_usd_per_1pp_validated_gain_search_arm": acc[
                "cost_usd_per_1pp_validated_gain_search_arm"
            ],
            "stop_rule": "fixed_cap_200_evals_per_arm_per_seed",
        },
        "equal_budget_control": {
            "method": "uniform_random_search_over_identical_bounds",
            "paired_seeds": cfg["n_paired_seeds"],
            "evals_per_seed": cfg["evals_per_arm_per_seed"],
            "baseline_comparator": "standard_LRU_OrderedDict",
            "lru_heldout_hit_rate": base["lru_heldout_hit_rate"],
            "random_heldout_mean_hit_rate": res["random_heldout_mean_hit_rate"],
        },
        "result_and_interval": {
            "outcome": "validated_screen_win",
            "denominator": (
                f"{cfg['n_paired_seeds']} paired seeds x {cfg['n_heldout_traces']} unseen traces"
            ),
            "evo_heldout_mean_hit_rate": res["evo_heldout_mean_hit_rate"],
            "evo_lift_over_lru_pp": lift,
            "search_minus_random_pp": diff,
            "evo_wins_vs_random": f"{res['evo_wins_vs_random']}/{cfg['n_paired_seeds']}",
            "bootstrap_resamples": cfg["bootstrap_resamples"],
        },
        "failures_and_discards": {
            "total_evaluated": acc["total_evaluations"],
            "global_promoted": acc["global_promoted_candidates"],
            "total_discarded": acc["total_discarded_candidates"],
            "search_arm_discarded": acc["search_arm_discarded_candidates"],
            "causes": "below_dev_incumbent_or_superseded_by_higher_scoring_candidate",
            "discard_pile_artifact": acc["discard_pile_file"],
        },
        "status_and_boundary": {
            "decision": "keep_screen_winner",
            "tier_ceiling": "screen_only",
            "production_tested": False,
            "scope_limit": (
                "Synthetic Zipf+scan+phase-shift simulator only; requires production "
                "shadow replay before physical-tier promotion."
            ),
        },
        "rights_and_provenance": {
            "license": "public_book_companion_stdlib_only",
            "external_dependencies": "none_python_3_12_stdlib",
            "private_ip": False,
            "lineage": "experiments/p4_software_campaigns/sw1_cache_eviction.py",
        },
        "rendered_fields": {
            "1. Objective and chooser": (
                "Book benchmark maintainer: maximize held-out hit rate over LRU on "
                "Zipfian + scan-burst + phase-shift traces under fixed capacity C=64."
            ),
            "2. Evaluator and tier": (
                f"Screen tier: deterministic cache replay over {cfg['n_dev_traces']} dev and "
                f"{cfg['n_heldout_traces']} strictly unseen held-out traces; online features only."
            ),
            "3. Algorithm and structure": (
                "Bounded evolutionary search (elitism, crossover, annealed Gaussian mutation, "
                "restarts, local refinement) over 6 eviction features + admission threshold; "
                f"seed family {sw1['seed_family']}."
            ),
            "4. Budget and compute": (
                f"{cfg['n_paired_seeds']} paired seeds x {cfg['evals_per_arm_per_seed']} "
                f"evals/arm ({acc['total_evaluations']} total evals), "
                f"{acc['wall_clock_seconds']:.2f}s wall, {acc['cpu_hours']:.6f} CPU-hr "
                f"(${acc['total_compute_cost_usd']:.6f} at $0.05/CPU-hr)."
            ),
            "5. Equal-budget control": (
                f"Matched uniform random search ({cfg['evals_per_arm_per_seed']} evals/seed) "
                f"plus standard LRU baseline (held-out {base['lru_heldout_hit_rate']*100:.2f}%)."
            ),
            "6. Result and interval": (
                f"Evo held-out {res['evo_heldout_mean_hit_rate']*100:.2f}% "
                f"({lift['mean']:+.2f} pp vs LRU, 95% CI [{lift['ci95_lo']:+.2f}, {lift['ci95_hi']:+.2f}]); "
                f"search - random = {diff['mean']:+.2f} pp "
                f"(95% CI [{diff['ci95_lo']:+.2f}, {diff['ci95_hi']:+.2f}], "
                f"{res['evo_wins_vs_random']}/{cfg['n_paired_seeds']} seed wins)."
            ),
            "7. Failures and discards": (
                f"{acc['total_discarded_candidates']}/{acc['total_evaluations']} candidates "
                f"discarded ({acc['search_arm_discarded_candidates']}/{acc['search_arm_evaluations']} "
                f"in search arm) and archived in {acc['discard_pile_file']}."
            ),
            "8. Status and boundary": (
                "Screen-qualified winner kept at screen tier only; synthetic trace replay, "
                "not production shadow tested."
            ),
            "9. Rights and provenance": (
                "Public clean-room Python 3.12 stdlib benchmark (zero private IP); "
                "source experiments/p4_software_campaigns/sw1_cache_eviction.py."
            ),
        },
    }
    return card


def build_sw2_card(sw2: dict[str, Any]) -> dict[str, Any]:
    cfg = sw2["config"]
    ana = sw2["analytic_baseline"]
    res = sw2["results"]
    acc = sw2["innovation_accounting"]
    s_vs_a = res["search_minus_analytic"]
    s_vs_r = res["search_minus_random"]

    card: dict[str, Any] = {
        "campaign_id": "SW-2",
        "title": sw2["title"],
        "field_order": list(CAMPAIGN_CARD_FIELD_ORDER),
        "objective_and_chooser": {
            "owner_role": "book_benchmark_maintainer",
            "goal": (
                "Improve steady-state streaming log-deduplication composite score "
                "(F1 - 0.5*FPR) over the analytic Bloom-filter optimum under fixed m=1024 bits."
            ),
            "unit": "composite_f1_minus_half_fpr",
            "hard_constraints": [
                "fixed_memory_1024_bits",
                "kirsch_mitzenmacher_double_hashing",
                "deterministic_seed_family_20261212",
            ],
        },
        "evaluator_and_tier": {
            "oracle_ref": "sw2-streaming-bloom-dedup-v1",
            "tier": "screen",
            "splits": {
                "dev_streams": cfg["n_dev_streams"],
                "heldout_unseen_streams": cfg["n_heldout_streams"],
            },
            "exploit_guards": [
                "strictly_unseen_heldout_log_streams",
                "exact_ground_truth_duplicate_oracle",
                "fixed_bit_budget_enforced",
            ],
        },
        "algorithm_and_structure": {
            "method": "bounded_evolutionary_search_discrete_continuous_knobs",
            "parameter_space": [
                "k",
                "partition_count",
                "aging_window",
                "aging_clear_frac",
                "hash_stride",
            ],
            "starting_state": "uniform_random_init_in_shared_knob_space",
            "seed_family": sw2["seed_family"],
        },
        "budget_and_compute": {
            "n_paired_seeds": cfg["n_paired_seeds"],
            "evals_per_arm_per_seed": cfg["evals_per_arm_per_seed"],
            "total_evaluations": acc["total_evaluations"],
            "wall_clock_seconds": acc["wall_clock_seconds"],
            "cpu_hours": acc["cpu_hours"],
            "spot_rate_usd_per_cpu_hour": acc["spot_rate_usd_per_cpu_hour"],
            "total_compute_cost_usd": acc["total_compute_cost_usd"],
            "stop_rule": "fixed_cap_150_evals_per_arm_per_seed",
        },
        "equal_budget_control": {
            "method": "uniform_random_search_plus_closed_form_analytic_optimum",
            "analytic_optimum": ana["config"],
            "analytic_formula": ana["formula"],
            "analytic_heldout_composite": ana["heldout_metrics"]["composite"],
            "random_heldout_mean_composite": res["random_heldout_mean_score"],
        },
        "result_and_interval": {
            "outcome": "completed_held_negative_result_null",
            "denominator": (
                f"{cfg['n_paired_seeds']} paired seeds x {cfg['n_heldout_streams']} unseen streams"
            ),
            "analytic_heldout_score": ana["heldout_metrics"]["composite"],
            "evo_heldout_mean_score": res["evo_heldout_mean_score"],
            "search_minus_analytic": s_vs_a,
            "search_minus_random": s_vs_r,
            "evo_seeds_beating_analytic": (
                f"{res['evo_seeds_beating_analytic']}/{cfg['n_paired_seeds']}"
            ),
            "decision": res["decision"],
        },
        "failures_and_discards": {
            "total_evaluated": acc["total_evaluations"],
            "promoted_candidates": acc["promoted_candidates"],
            "total_discarded": acc["total_discarded_candidates"],
            "causes": (
                "dev_split_hash_collision_overfit_failing_to_beat_analytic_k_star_on_heldout"
            ),
            "discard_pile_artifact": acc["discard_pile_file"],
        },
        "status_and_boundary": {
            "decision": "retain_analytic_baseline",
            "tier_ceiling": "screen_only",
            "production_tested": False,
            "scope_limit": (
                "Completed honest null at screen tier; stationary steady-state stream "
                "deduplication where closed-form k*=round((m/n)*ln 2) dominates search."
            ),
        },
        "rights_and_provenance": {
            "license": "public_book_companion_stdlib_only",
            "external_dependencies": "none_python_3_12_stdlib",
            "private_ip": False,
            "lineage": "experiments/p4_software_campaigns/sw2_bloom_null.py",
        },
        "rendered_fields": {
            "1. Objective and chooser": (
                "Book benchmark maintainer: beat analytic Bloom-filter sizing on streaming "
                "log deduplication (F1 - 0.5*FPR) under fixed m=1024 bits."
            ),
            "2. Evaluator and tier": (
                f"Screen tier: streaming bitset replay over {cfg['n_dev_streams']} dev and "
                f"{cfg['n_heldout_streams']} strictly unseen held-out streams."
            ),
            "3. Algorithm and structure": (
                "Bounded evolutionary search over (k, partition_count, aging_window, "
                f"aging_clear_frac, hash_stride); seed family {sw2['seed_family']}."
            ),
            "4. Budget and compute": (
                f"{cfg['n_paired_seeds']} paired seeds x {cfg['evals_per_arm_per_seed']} "
                f"evals/arm ({acc['total_evaluations']} total evals), "
                f"{acc['wall_clock_seconds']:.2f}s wall, {acc['cpu_hours']:.6f} CPU-hr."
            ),
            "5. Equal-budget control": (
                f"Equal-budget random search plus closed-form analytic optimum k*={cfg['analytic_k_star']} "
                f"(held-out {ana['heldout_metrics']['composite']:.5f})."
            ),
            "6. Result and interval": (
                f"Honest null: evo held-out {res['evo_heldout_mean_score']:.5f} vs analytic "
                f"{ana['heldout_metrics']['composite']:.5f} "
                f"(delta {s_vs_a['mean']:+.5f}, 95% CI [{s_vs_a['ci95_lo']:+.5f}, {s_vs_a['ci95_hi']:+.5f}]); "
                f"evo - random {s_vs_r['mean']:+.5f} "
                f"(95% CI [{s_vs_r['ci95_lo']:+.5f}, {s_vs_r['ci95_hi']:+.5f}]); retained analytic baseline."
            ),
            "7. Failures and discards": (
                f"All {acc['total_discarded_candidates']}/{acc['total_evaluations']} searched/random "
                f"candidates discarded (dev collision overfit) and archived in {acc['discard_pile_file']}."
            ),
            "8. Status and boundary": (
                "Completed held negative result at screen tier; analytic baseline k*=3 retained."
            ),
            "9. Rights and provenance": (
                "Public clean-room Python 3.12 stdlib benchmark (zero private IP); "
                "source experiments/p4_software_campaigns/sw2_bloom_null.py."
            ),
        },
    }
    return card


def build_sw3_card(sw3: dict[str, Any]) -> dict[str, Any]:
    cfg = sw3["config"]
    p1 = sw3["phase1_leaky_v1"]
    p2 = sw3["phase2_hardened_v2"]
    acc = sw3["innovation_accounting"]
    gamer_v1 = p1["candidates"]["gamer_memo_tail_skip"]
    gamer_v2 = p2["candidates"]["gamer_memo_tail_skip"]
    win_v2 = p2["candidates"]["compiled_predicate_filter"]

    card: dict[str, Any] = {
        "campaign_id": "SW-3",
        "title": sw3["title"],
        "field_order": list(CAMPAIGN_CARD_FIELD_ORDER),
        "objective_and_chooser": {
            "owner_role": "book_benchmark_maintainer",
            "goal": (
                "Accelerate a 6-predicate streaming log-record filter (10,000 records/stream) "
                "while enforcing exact order-preserving semantic equivalence to the oracle."
            ),
            "unit": "verified_speedup_ratio_x",
            "hard_constraints": [
                "exact_sha256_output_order_parity",
                "zero_cross_call_state_reuse",
                "fresh_unseen_randomized_streams",
            ],
        },
        "evaluator_and_tier": {
            "oracle_ref": "sw3-hardened-v2-after-leaky-v1-audit",
            "tier": "screen",
            "v1_flaws": p1["gates"],
            "v2_hard_gates": p2["gates"],
        },
        "algorithm_and_structure": {
            "method": "two_phase_evaluator_audit_and_candidate_rerun",
            "candidates_audited": cfg["candidate_names"],
            "reference_oracle": "baseline_naive_filter",
            "seed_family": sw3["seed_family"],
        },
        "budget_and_compute": {
            "candidates_evaluated": acc["candidates_evaluated"],
            "heldout_streams_v2": cfg["n_heldout_streams"],
            "records_per_stream": cfg["records_per_stream"],
            "stream_evaluations_v2": acc["stream_evaluations_v2"],
            "wall_clock_seconds": acc["wall_clock_seconds"],
            "cpu_hours": acc["cpu_hours"],
            "total_compute_cost_usd": acc["total_compute_cost_usd"],
            "stop_rule": "full_audit_of_all_candidates_across_v1_and_v2",
        },
        "equal_budget_control": {
            "method": "declarative_reference_oracle_baseline_naive_filter",
            "v2_baseline_mean_ms": win_v2["baseline_mean_ms"],
            "timing_repeats_per_stream": cfg["timing_repeats_v2"],
        },
        "result_and_interval": {
            "outcome": "gaming_caught_and_honest_winner_verified",
            "phase1_leaky_v1_false_winner": {
                "candidate": "gamer_memo_tail_skip",
                "v1_passed": gamer_v1["v1_passed"],
                "v1_artificial_speedup": gamer_v1["v1_speedup"],
            },
            "phase2_hardened_v2_disqualification": {
                "candidate": "gamer_memo_tail_skip",
                "streams_passed": f"{gamer_v2['streams_passed_all_gates']}/{gamer_v2['streams_total']}",
                "disqualification_reasons": gamer_v2["disqualification_reasons"],
            },
            "phase2_hardened_v2_verified_winner": {
                "candidate": "compiled_predicate_filter",
                "streams_passed": f"{win_v2['streams_passed_all_gates']}/{win_v2['streams_total']}",
                "speedup": win_v2["speedup"],
                "latency_saved_ms": win_v2["latency_saved_ms"],
            },
        },
        "failures_and_discards": {
            "candidates_evaluated": acc["candidates_evaluated"],
            "promoted_candidates": acc["promoted_candidates"],
            "disqualified_gaming_candidates": acc["disqualified_gaming_candidates"],
            "superseded_honest_candidates": acc["superseded_honest_candidates"],
            "total_discarded": acc["total_discarded_candidates"],
            "gaming_incidents": [
                {
                    "candidate": "gamer_memo_tail_skip",
                    "v1_false_speedup": gamer_v1["v1_speedup"],
                    "v2_catch": gamer_v2["disqualification_reasons"],
                },
                {
                    "candidate": "gamer_prefix_sample_pad",
                    "v1_false_speedup": p1["candidates"]["gamer_prefix_sample_pad"]["v1_speedup"],
                    "v2_catch": p2["candidates"]["gamer_prefix_sample_pad"][
                        "disqualification_reasons"
                    ],
                },
            ],
            "discard_pile_artifact": acc["discard_pile_file"],
        },
        "status_and_boundary": {
            "decision": "promote_verified_compiled_predicate_filter_at_screen_tier",
            "tier_ceiling": "screen_only",
            "production_tested": False,
            "scope_limit": (
                "Screen-tier synthetic log-record benchmark hardened against memoization "
                "and tail-skipping; production shadow validation required for physical tier."
            ),
        },
        "rights_and_provenance": {
            "license": "public_book_companion_stdlib_only",
            "external_dependencies": "none_python_3_12_stdlib",
            "private_ip": False,
            "lineage": "experiments/p4_software_campaigns/sw3_evaluator_gaming.py",
        },
        "rendered_fields": {
            "1. Objective and chooser": (
                "Book benchmark maintainer: speed up a 6-predicate streaming log filter "
                "(10,000 records/stream) with exact order-preserving output parity."
            ),
            "2. Evaluator and tier": (
                "Screen tier: audited from leaky v1 (static list, length+timing only) to "
                "hardened v2 (10 fresh unseen streams, SHA-256 parity, zero-state-reuse check)."
            ),
            "3. Algorithm and structure": (
                "Two-phase audit + rerun of 4 candidate filters against reference oracle "
                f"baseline_naive_filter; seed family {sw3['seed_family']}."
            ),
            "4. Budget and compute": (
                f"{acc['candidates_evaluated']} candidates x {cfg['n_heldout_streams']} unseen "
                f"10k-record streams ({acc['stream_evaluations_v2']} v2 stream evals), "
                f"{acc['wall_clock_seconds']:.2f}s wall, {acc['cpu_hours']:.6f} CPU-hr."
            ),
            "5. Equal-budget control": (
                f"Reference baseline_naive_filter timed identically ({cfg['timing_repeats_v2']} "
                f"repeats/stream; mean {win_v2['baseline_mean_ms']:.2f} ms/stream)."
            ),
            "6. Result and interval": (
                f"Leaky v1 passed gamer_memo_tail_skip at {gamer_v1['v1_speedup']:.2f}x; "
                f"hardened v2 disqualified it ({gamer_v2['streams_passed_all_gates']}/{gamer_v2['streams_total']}) "
                f"and verified compiled_predicate_filter ({win_v2['streams_passed_all_gates']}/{win_v2['streams_total']} "
                f"exact SHA-256 parity) at {win_v2['speedup']['mean']:.2f}x "
                f"(95% CI [{win_v2['speedup']['ci95_lo']:.2f}x, {win_v2['speedup']['ci95_hi']:.2f}x])."
            ),
            "7. Failures and discards": (
                f"{acc['total_discarded_candidates']}/{acc['candidates_evaluated']} candidates discarded: "
                f"2 gaming candidates disqualified (gamer_memo_tail_skip caught by "
                f"{', '.join(gamer_v2['disqualification_reasons'])}; gamer_prefix_sample_pad caught "
                f"by {', '.join(p2['candidates']['gamer_prefix_sample_pad']['disqualification_reasons'])}) "
                f"+ 1 superseded honest candidate; logged in {acc['discard_pile_file']}."
            ),
            "8. Status and boundary": (
                "Hardened screen-qualified winner (compiled_predicate_filter) at screen tier; "
                "production telemetry replay still required before physical tier."
            ),
            "9. Rights and provenance": (
                "Public clean-room Python 3.12 stdlib benchmark (zero private IP); "
                "source experiments/p4_software_campaigns/sw3_evaluator_gaming.py."
            ),
        },
    }
    return card


def run_all(out_dir: Path = HERE) -> tuple[dict[str, Any], dict[str, Any]]:
    """Run SW-1, SW-2, SW-3 sequentially and write summary.json & campaign_cards.json."""
    total_wall_t0 = time.perf_counter()
    total_cpu_t0 = time.process_time()

    sw1 = sw1_cache_eviction.run_campaign(out_dir=out_dir, write_logs=True)
    sw2 = sw2_bloom_null.run_campaign(out_dir=out_dir, write_logs=True)
    sw3 = sw3_evaluator_gaming.run_campaign(out_dir=out_dir, write_logs=True)

    total_wall = time.perf_counter() - total_wall_t0
    total_cpu = time.process_time() - total_cpu_t0

    cards_payload: dict[str, Any] = {
        "schema": "chapter_16_table_16_1_and_appendix_b_8",
        "field_order": list(CAMPAIGN_CARD_FIELD_ORDER),
        "seed_family": 20261212,
        "cards": [
            build_sw1_card(sw1),
            build_sw2_card(sw2),
            build_sw3_card(sw3),
        ],
    }

    summary_payload: dict[str, Any] = {
        "suite": "P4-SW",
        "protocol_ref": "experiments/PREREGISTRATION_V4.md#section-4",
        "seed_family": 20261212,
        "python_stdlib_only": True,
        "totals": {
            "wall_clock_seconds": round(total_wall, 3),
            "cpu_seconds": round(total_cpu, 3),
            "cpu_hours": round(total_cpu / 3600.0, 6),
            "total_evaluations_sw1_sw2": (
                sw1["innovation_accounting"]["total_evaluations"]
                + sw2["innovation_accounting"]["total_evaluations"]
            ),
            "total_discarded_sw1_sw2": (
                sw1["innovation_accounting"]["total_discarded_candidates"]
                + sw2["innovation_accounting"]["total_discarded_candidates"]
            ),
            "sw3_candidates_disqualified_gaming": sw3["innovation_accounting"][
                "disqualified_gaming_candidates"
            ],
            "discard_pile_sizes_bytes": {
                "sw1_discard_pile.jsonl": (out_dir / "sw1_discard_pile.jsonl").stat().st_size,
                "sw2_discard_pile.jsonl": (out_dir / "sw2_discard_pile.jsonl").stat().st_size,
                "sw3_discard_pile.jsonl": (out_dir / "sw3_discard_pile.jsonl").stat().st_size,
            },
        },
        "campaigns": {
            "SW-1": sw1,
            "SW-2": sw2,
            "SW-3": sw3,
        },
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(
        json.dumps(summary_payload, indent=2) + "\n", encoding="utf-8"
    )
    (out_dir / "campaign_cards.json").write_text(
        json.dumps(cards_payload, indent=2) + "\n", encoding="utf-8"
    )
    return summary_payload, cards_payload


def main() -> None:
    summary, cards = run_all(out_dir=HERE)
    tot = summary["totals"]
    sw1 = summary["campaigns"]["SW-1"]
    sw2 = summary["campaigns"]["SW-2"]
    sw3 = summary["campaigns"]["SW-3"]

    print("=" * 78)
    print(f"P4-SW COMPLETE | wall={tot['wall_clock_seconds']:.2f}s | cpu={tot['cpu_seconds']:.2f}s")
    print("=" * 78)
    r1 = sw1["results"]
    a1 = sw1["innovation_accounting"]
    print(
        f"SW-1 (Win):  LRU={sw1['baselines']['lru_heldout_hit_rate']*100:.2f}% | "
        f"Evo={r1['evo_heldout_mean_hit_rate']*100:.2f}% "
        f"(lift {r1['evo_lift_over_lru_pp']['mean']:+.2f} pp, "
        f"95% CI [{r1['evo_lift_over_lru_pp']['ci95_lo']:+.2f}, {r1['evo_lift_over_lru_pp']['ci95_hi']:+.2f}]) | "
        f"Evo-Rnd={r1['search_minus_random_pp']['mean']:+.2f} pp "
        f"(95% CI [{r1['search_minus_random_pp']['ci95_lo']:+.2f}, {r1['search_minus_random_pp']['ci95_hi']:+.2f}], "
        f"wins={r1['evo_wins_vs_random']}/20) | discarded={a1['total_discarded_candidates']}/{a1['total_evaluations']}"
    )
    r2 = sw2["results"]
    a2 = sw2["innovation_accounting"]
    ana2 = sw2["analytic_baseline"]["heldout_metrics"]["composite"]
    print(
        f"SW-2 (Null): Analytic(k*=3)={ana2:.5f} | "
        f"Evo={r2['evo_heldout_mean_score']:.5f} "
        f"(vs analytic {r2['search_minus_analytic']['mean']:+.5f}, "
        f"95% CI [{r2['search_minus_analytic']['ci95_lo']:+.5f}, {r2['search_minus_analytic']['ci95_hi']:+.5f}]) | "
        f"Evo-Rnd={r2['search_minus_random']['mean']:+.5f} "
        f"(95% CI [{r2['search_minus_random']['ci95_lo']:+.5f}, {r2['search_minus_random']['ci95_hi']:+.5f}]) | "
        f"decision={r2['decision']} | discarded={a2['total_discarded_candidates']}/{a2['total_evaluations']}"
    )
    g1 = sw3["phase1_leaky_v1"]["candidates"]["gamer_memo_tail_skip"]
    g2 = sw3["phase2_hardened_v2"]["candidates"]["gamer_memo_tail_skip"]
    w2 = sw3["phase2_hardened_v2"]["candidates"]["compiled_predicate_filter"]
    print(
        f"SW-3 (Audit): v1 gamer_memo_tail_skip={g1['v1_speedup']:.2f}x (PASS={g1['v1_passed']}) -> "
        f"v2 {g2['v2_status']} ({g2['streams_passed_all_gates']}/{g2['streams_total']}, "
        f"{g2['disqualification_reasons']}) | "
        f"compiled_predicate_filter {w2['v2_status']} ({w2['streams_passed_all_gates']}/{w2['streams_total']}, "
        f"speedup={w2['speedup']['mean']:.2f}x, 95% CI [{w2['speedup']['ci95_lo']:.2f}x, {w2['speedup']['ci95_hi']:.2f}x])"
    )
    print("Discard pile sizes (bytes):", tot["discard_pile_sizes_bytes"])
    print("Campaign cards written:", len(cards["cards"]))


if __name__ == "__main__":
    main()
