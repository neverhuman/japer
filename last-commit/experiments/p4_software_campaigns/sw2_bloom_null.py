#!/usr/bin/env python3
"""Campaign SW-2: Streaming Deduplication Bloom-Filter Sizing (Honest Software Null).

Evaluates a real streaming log-deduplication Bloom filter under a fixed memory
budget (m = 1024 bits) and steady-state operating cardinality (n_mean = 250
unique events: ~200 warm-up keys + 100 fresh unique events + 140 duplicates per
stream) against the classic analytic optimum:
    k* = round((m / n_mean) * ln 2) = 3
with Kirsch-Mitzenmacher double hashing (partitions = 1, aging disabled).

Pre-registered protocol (PREREGISTRATION_V4.md Section 4, seed family 20261212):
- 6 development streams, 12 strictly unseen held-out streams.
- 20 paired seeds x 150 evaluations/arm/seed = 6,000 total evaluations comparing
  bounded evolutionary search against equal-budget uniform random search over
  (k, partition_count, aging_window, aging_clear_frac, hash_stride).
- Objective: composite F1-false-positive penalty (F1_dedup - 0.5 * FPR).
- Honest null rule: if bounded search fails to beat the analytic baseline on
  unseen held-out streams, retain the analytic baseline and archive all 6,000
  candidates to sw2_discard_pile.jsonl.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
EXPERIMENTS_DIR = HERE.parent
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import paired_bootstrap_ci, quantile  # noqa: E402

SEED_BASE = 20261212
M_BITS = 1024
N_WARM_NOMINAL = 200
N_NEW_NOMINAL = 100
N_DUPS_NOMINAL = 140
N_MEAN_NOMINAL = N_WARM_NOMINAL + N_NEW_NOMINAL // 2  # 250 steady-state occupancy
K_STAR = round((M_BITS / N_MEAN_NOMINAL) * math.log(2.0))  # 3

N_DEV_STREAMS = 6
N_TEST_STREAMS = 12
N_SEEDS = 20
EVALS_PER_ARM = 150
BOOTSTRAP_RESAMPLES = 5000
SPOT_USD_PER_CPU_HOUR = 0.05
FPR_PENALTY_LAMBDA = 0.5

PARTITION_CHOICES: tuple[int, ...] = (1, 2, 4, 8, 16)
K_RANGE: tuple[int, int] = (1, 10)
AGING_WINDOW_RANGE: tuple[int, int] = (40, 220)
AGING_CLEAR_RANGE: tuple[float, float] = (0.01, 0.40)
STRIDE_RANGE: tuple[int, int] = (1, 17)

ANALYTIC_CONFIG: tuple[int, int, int, float, int] = (K_STAR, 1, 0, 0.0, 1)

# Pre-hashed event tuple: (h1, h2, h_part, is_duplicate)
HashedEvent = tuple[int, int, int, bool]
WarmKey = tuple[int, int, int]
StreamSplit = tuple[list[WarmKey], list[HashedEvent]]


def hash_event_key(key: str) -> WarmKey:
    """Derive deterministic Kirsch-Mitzenmacher double-hash pair + partition hash."""
    digest = hashlib.blake2b(key.encode("utf-8"), digest_size=24).digest()
    h1 = int.from_bytes(digest[0:8], "little")
    h2 = int.from_bytes(digest[8:16], "little") | 1  # odd for maximal power-of-2 period
    hp = int.from_bytes(digest[16:24], "little")
    return h1, h2, hp


def generate_stream(
    seed: int,
    n_warm: int = N_WARM_NOMINAL,
    n_new: int = N_NEW_NOMINAL,
    n_dups: int = N_DUPS_NOMINAL,
) -> StreamSplit:
    """Generate a deterministic streaming log-deduplication workload."""
    rng = random.Random(seed)
    warm = [hash_event_key(f"s{seed}:w{i}") for i in range(n_warm)]
    pool = list(warm)
    events: list[HashedEvent] = []

    u_rem = n_new
    d_rem = n_dups
    uid = 0
    while u_rem > 0 or d_rem > 0:
        if d_rem > 0 and (u_rem == 0 or rng.random() < d_rem / (u_rem + d_rem)):
            # 35% short-range retry bursts, 65% long-range historical repeats
            if rng.random() < 0.35 and len(pool) > 20:
                h1, h2, hp = pool[rng.randrange(len(pool) - 20, len(pool))]
            else:
                h1, h2, hp = pool[rng.randrange(len(pool))]
            events.append((h1, h2, hp, True))
            d_rem -= 1
        else:
            h1, h2, hp = hash_event_key(f"s{seed}:u{uid}")
            uid += 1
            pool.append((h1, h2, hp))
            events.append((h1, h2, hp, False))
            u_rem -= 1
    return warm, events


def build_stream_splits(
    seed_base: int = SEED_BASE,
) -> tuple[list[StreamSplit], list[StreamSplit]]:
    """Build 6 dev streams and 12 strictly unseen held-out log streams."""
    dev = [
        generate_stream(
            seed=seed_base + 5000 + i,
            n_warm=190 + 10 * (i % 3),
            n_new=N_NEW_NOMINAL,
            n_dups=N_DUPS_NOMINAL,
        )
        for i in range(N_DEV_STREAMS)
    ]
    test = [
        generate_stream(
            seed=seed_base + 6000 + i,
            n_warm=180 + 10 * (i % 5),
            n_new=N_NEW_NOMINAL,
            n_dups=N_DUPS_NOMINAL,
        )
        for i in range(N_TEST_STREAMS)
    ]
    return dev, test


def evaluate_bloom_detailed(
    stream_pair: StreamSplit,
    k: int,
    partitions: int,
    aging_window: int,
    aging_clear_frac: float,
    hash_stride: int,
    m_bits: int = M_BITS,
) -> dict[str, float]:
    """Run fixed-memory Bloom filter on one stream and return full metrics."""
    warm, events = stream_pair
    part_bits = m_bits // partitions
    part_mask = part_bits - 1
    part_sel = partitions - 1
    bits = bytearray(m_bits)

    # Steady-state warm-up indexing
    for h1, h2, hp in warm:
        base = (hp & part_sel) * part_bits
        h = h1
        inc = h2 * hash_stride
        for _ in range(k):
            bits[base + (h & part_mask)] = 1
            h += inc

    do_aging = aging_window > 0 and aging_clear_frac > 0.005
    clear_bits = max(1, int(round(part_bits * aging_clear_frac))) if do_aging else 0
    zeros = bytes(clear_bits) if do_aging else b""
    rot = 0

    tp = fp = fn = tn = 0
    for idx, (h1, h2, hp, is_dup) in enumerate(events):
        if do_aging and idx > 0 and idx % aging_window == 0:
            shift = (rot * clear_bits) % part_bits
            rot += 1
            for pi in range(partitions):
                off = pi * part_bits
                end = shift + clear_bits
                if end <= part_bits:
                    bits[off + shift : off + end] = zeros
                else:
                    hi = part_bits - shift
                    bits[off + shift : off + part_bits] = zeros[:hi]
                    bits[off : off + (clear_bits - hi)] = zeros[hi:]

        base = (hp & part_sel) * part_bits
        h = h1
        inc = h2 * hash_stride
        hit = True
        for _ in range(k):
            pos = base + (h & part_mask)
            if not bits[pos]:
                hit = False
                bits[pos] = 1
            h += inc

        if is_dup:
            if hit:
                tp += 1
            else:
                fn += 1
        else:
            if hit:
                fp += 1
            else:
                tn += 1

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2.0 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    fpr = fp / (fp + tn) if (fp + tn) else 0.0
    composite = f1 - FPR_PENALTY_LAMBDA * fpr
    return {
        "tp": float(tp),
        "fp": float(fp),
        "fn": float(fn),
        "tn": float(tn),
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "fpr": fpr,
        "composite": composite,
    }


def evaluate_bloom_score(
    stream_pair: StreamSplit,
    cfg: tuple[int, int, int, float, int],
) -> float:
    """Fast scalar evaluation returning composite score = F1 - 0.5 * FPR."""
    return evaluate_bloom_detailed(stream_pair, *cfg)["composite"]


def _mean_score(streams: list[StreamSplit], cfg: tuple[int, int, int, float, int]) -> float:
    return sum(evaluate_bloom_score(st, cfg) for st in streams) / len(streams)


def _mean_metrics(
    streams: list[StreamSplit], cfg: tuple[int, int, int, float, int]
) -> dict[str, float]:
    rows = [evaluate_bloom_detailed(st, *cfg) for st in streams]
    n = len(rows)
    return {
        "composite": sum(r["composite"] for r in rows) / n,
        "f1": sum(r["f1"] for r in rows) / n,
        "precision": sum(r["precision"] for r in rows) / n,
        "recall": sum(r["recall"] for r in rows) / n,
        "fpr": sum(r["fpr"] for r in rows) / n,
    }


def _sample_random_cfg(rng: random.Random) -> tuple[int, int, int, float, int]:
    k = rng.randint(*K_RANGE)
    p = rng.choice(PARTITION_CHOICES)
    aw = 0 if rng.random() < 0.30 else rng.randint(*AGING_WINDOW_RANGE)
    acf = 0.0 if aw == 0 else rng.uniform(*AGING_CLEAR_RANGE)
    st = rng.randint(*STRIDE_RANGE)
    return (k, p, aw, acf, st)


def _cfg_to_compact(cfg: tuple[int, int, int, float, int]) -> list[int | float]:
    return [cfg[0], cfg[1], cfg[2], round(cfg[3], 3), cfg[4]]


def _cfg_to_dict(cfg: tuple[int, int, int, float, int]) -> dict[str, int | float]:
    return {
        "k": cfg[0],
        "partition_count": cfg[1],
        "aging_window": cfg[2],
        "aging_clear_frac": round(cfg[3], 4),
        "hash_stride": cfg[4],
    }


def run_campaign(
    out_dir: Path = HERE,
    seed_base: int = SEED_BASE,
    n_seeds: int = N_SEEDS,
    evals_per_arm: int = EVALS_PER_ARM,
    write_logs: bool = True,
) -> dict[str, Any]:
    """Execute Campaign SW-2 across 20 paired seeds x 150 evals/arm/seed."""
    wall_t0 = time.perf_counter()
    cpu_t0 = time.process_time()

    dev_streams, test_streams = build_stream_splits(seed_base=seed_base)
    analytic_dev = _mean_metrics(dev_streams, ANALYTIC_CONFIG)
    analytic_test = _mean_metrics(test_streams, ANALYTIC_CONFIG)

    k_sweep_test = {
        str(k): round(_mean_score(test_streams, (k, 1, 0, 0.0, 1)), 6)
        for k in range(1, 7)
    }

    discard_path = out_dir / "sw2_discard_pile.jsonl"
    log_lines: list[str] = []

    evo_dev_scores: list[float] = []
    evo_test_scores: list[float] = []
    rnd_dev_scores: list[float] = []
    rnd_test_scores: list[float] = []
    per_seed_records: list[dict[str, Any]] = []

    evo_dev_updates = 0
    rnd_dev_updates = 0
    evo_cpu_seconds = 0.0
    rnd_cpu_seconds = 0.0

    for seed_idx in range(n_seeds):
        pair_seed = seed_base + seed_idx * 131

        # --- Control Arm: Equal-Budget Uniform Random Search ---
        c_t0 = time.process_time()
        rng_r = random.Random(pair_seed + 1)
        best_r_dev = -1e9
        best_r_cfg: tuple[int, int, int, float, int] = ANALYTIC_CONFIG
        r_updates = 0
        for ev in range(evals_per_arm):
            cand = _sample_random_cfg(rng_r)
            sc = _mean_score(dev_streams, cand)
            improved = sc > best_r_dev
            if improved:
                best_r_dev = sc
                best_r_cfg = cand
                r_updates += 1
            if write_logs:
                log_lines.append(
                    json.dumps(
                        {
                            "a": "rnd",
                            "s": seed_idx,
                            "e": ev,
                            "d": round(sc, 5),
                            "ok": 0,
                            "r": "dev_incumbent_unpromoted" if improved else "below_incumbent",
                            "c": _cfg_to_compact(cand),
                        },
                        separators=(",", ":"),
                    )
                )
        rnd_cpu_seconds += time.process_time() - c_t0
        rnd_dev_updates += r_updates
        r_test = _mean_score(test_streams, best_r_cfg)
        rnd_dev_scores.append(best_r_dev)
        rnd_test_scores.append(r_test)

        # --- Treatment Arm: Bounded Evolutionary Search ---
        c_t0 = time.process_time()
        rng_e = random.Random(pair_seed + 2)
        pop: list[tuple[float, tuple[int, int, int, float, int]]] = []
        best_e_dev = -1e9
        best_e_cfg: tuple[int, int, int, float, int] = ANALYTIC_CONFIG
        e_updates = 0
        init_n = min(20, evals_per_arm)

        for ev in range(evals_per_arm):
            if ev < init_n or ev % 35 == 0:
                cand = _sample_random_cfg(rng_e)
                op = "init" if ev < init_n else "restart"
            else:
                elites = pop[:5]
                k, p, aw, acf, st = elites[rng_e.randrange(len(elites))][1]
                if rng_e.random() < 0.50:
                    k = max(K_RANGE[0], min(K_RANGE[1], k + rng_e.choice([-2, -1, 1, 2])))
                if rng_e.random() < 0.35:
                    p = rng_e.choice(PARTITION_CHOICES)
                if rng_e.random() < 0.40:
                    if rng_e.random() < 0.30:
                        aw = 0
                        acf = 0.0
                    else:
                        base_aw = aw if aw > 0 else 120
                        aw = max(
                            AGING_WINDOW_RANGE[0],
                            min(AGING_WINDOW_RANGE[1], base_aw + rng_e.randint(-40, 40)),
                        )
                        base_acf = acf if acf > 0.0 else 0.10
                        acf = max(
                            AGING_CLEAR_RANGE[0],
                            min(AGING_CLEAR_RANGE[1], base_acf + rng_e.gauss(0.0, 0.08)),
                        )
                if rng_e.random() < 0.40:
                    st = max(
                        STRIDE_RANGE[0],
                        min(STRIDE_RANGE[1], st + rng_e.choice([-2, -1, 1, 2])),
                    )
                cand = (k, p, aw, acf, st)
                op = "mutate"

            sc = _mean_score(dev_streams, cand)
            improved = sc > best_e_dev
            if improved:
                best_e_dev = sc
                best_e_cfg = cand
                e_updates += 1
            pop.append((sc, cand))
            pop.sort(key=lambda x: x[0], reverse=True)
            if len(pop) > 15:
                del pop[15:]

            if write_logs:
                log_lines.append(
                    json.dumps(
                        {
                            "a": "evo",
                            "s": seed_idx,
                            "e": ev,
                            "op": op,
                            "d": round(sc, 5),
                            "ok": 0,
                            "r": "dev_incumbent_unpromoted" if improved else "below_incumbent",
                            "c": _cfg_to_compact(cand),
                        },
                        separators=(",", ":"),
                    )
                )

        evo_cpu_seconds += time.process_time() - c_t0
        evo_dev_updates += e_updates
        e_test = _mean_score(test_streams, best_e_cfg)
        evo_dev_scores.append(best_e_dev)
        evo_test_scores.append(e_test)

        per_seed_records.append(
            {
                "seed_idx": seed_idx,
                "pair_seed": pair_seed,
                "evo_dev_score": round(best_e_dev, 6),
                "evo_heldout_score": round(e_test, 6),
                "evo_minus_analytic": round(e_test - analytic_test["composite"], 6),
                "evo_winner_cfg": _cfg_to_dict(best_e_cfg),
                "random_dev_score": round(best_r_dev, 6),
                "random_heldout_score": round(r_test, 6),
                "random_minus_analytic": round(r_test - analytic_test["composite"], 6),
                "evo_minus_random": round(e_test - r_test, 6),
                "beat_analytic_on_heldout": bool(e_test > analytic_test["composite"]),
            }
        )

    if write_logs:
        out_dir.mkdir(parents=True, exist_ok=True)
        discard_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    wall_seconds = time.perf_counter() - wall_t0
    cpu_seconds = time.process_time() - cpu_t0
    cpu_hours = cpu_seconds / 3600.0
    evo_cpu_hours = evo_cpu_seconds / 3600.0

    analytic_vec = [analytic_test["composite"]] * n_seeds
    evo_vs_ana_obs, evo_vs_ana_lo, evo_vs_ana_hi = paired_bootstrap_ci(
        evo_test_scores, analytic_vec, n_resamples=BOOTSTRAP_RESAMPLES, seed=seed_base
    )
    rnd_vs_ana_obs, rnd_vs_ana_lo, rnd_vs_ana_hi = paired_bootstrap_ci(
        rnd_test_scores, analytic_vec, n_resamples=BOOTSTRAP_RESAMPLES, seed=seed_base
    )
    evo_vs_rnd_obs, evo_vs_rnd_lo, evo_vs_rnd_hi = paired_bootstrap_ci(
        evo_test_scores, rnd_test_scores, n_resamples=BOOTSTRAP_RESAMPLES, seed=seed_base
    )

    total_evals = n_seeds * evals_per_arm * 2
    evo_beats_analytic = sum(
        1 for x in evo_test_scores if x > analytic_test["composite"]
    )
    evo_beats_random = sum(
        1 for e, r in zip(evo_test_scores, rnd_test_scores) if e > r
    )
    keep_analytic_baseline = bool(evo_vs_ana_lo <= 0.0)
    promoted = 0 if keep_analytic_baseline else 1

    summary: dict[str, Any] = {
        "campaign_id": "SW-2",
        "title": "Streaming Deduplication Bloom-Filter Sizing",
        "outcome_class": "honest_software_null",
        "seed_family": seed_base,
        "config": {
            "memory_bits_m": M_BITS,
            "nominal_warm_keys": N_WARM_NOMINAL,
            "nominal_new_keys": N_NEW_NOMINAL,
            "nominal_duplicates": N_DUPS_NOMINAL,
            "nominal_mean_occupancy_n": N_MEAN_NOMINAL,
            "analytic_k_star": K_STAR,
            "fpr_penalty_lambda": FPR_PENALTY_LAMBDA,
            "n_dev_streams": N_DEV_STREAMS,
            "n_heldout_streams": N_TEST_STREAMS,
            "n_paired_seeds": n_seeds,
            "evals_per_arm_per_seed": evals_per_arm,
            "total_evaluations": total_evals,
            "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
        },
        "analytic_baseline": {
            "config": _cfg_to_dict(ANALYTIC_CONFIG),
            "formula": "k* = round((m / n_mean) * ln 2) with Kirsch-Mitzenmacher double hashing",
            "dev_metrics": {k: round(v, 6) for k, v in analytic_dev.items()},
            "heldout_metrics": {k: round(v, 6) for k, v in analytic_test.items()},
            "heldout_k_sweep_p1": k_sweep_test,
        },
        "results": {
            "evo_dev_mean_score": round(sum(evo_dev_scores) / n_seeds, 6),
            "evo_heldout_mean_score": round(sum(evo_test_scores) / n_seeds, 6),
            "evo_heldout_median_score": round(quantile(evo_test_scores, 0.5), 6),
            "random_dev_mean_score": round(sum(rnd_dev_scores) / n_seeds, 6),
            "random_heldout_mean_score": round(sum(rnd_test_scores) / n_seeds, 6),
            "random_heldout_median_score": round(quantile(rnd_test_scores, 0.5), 6),
            "dev_to_heldout_overfit_gap_evo": round(
                (sum(evo_dev_scores) - sum(evo_test_scores)) / n_seeds, 6
            ),
            "search_minus_analytic": {
                "mean": round(evo_vs_ana_obs, 6),
                "ci95_lo": round(evo_vs_ana_lo, 6),
                "ci95_hi": round(evo_vs_ana_hi, 6),
                "beats_analytic": bool(evo_vs_ana_lo > 0.0),
            },
            "random_minus_analytic": {
                "mean": round(rnd_vs_ana_obs, 6),
                "ci95_lo": round(rnd_vs_ana_lo, 6),
                "ci95_hi": round(rnd_vs_ana_hi, 6),
            },
            "search_minus_random": {
                "mean": round(evo_vs_rnd_obs, 6),
                "ci95_lo": round(evo_vs_rnd_lo, 6),
                "ci95_hi": round(evo_vs_rnd_hi, 6),
            },
            "evo_seeds_beating_analytic": evo_beats_analytic,
            "evo_seeds_beating_random": evo_beats_random,
            "decision": "retain_analytic_baseline" if keep_analytic_baseline else "promote_search",
        },
        "innovation_accounting": {
            "wall_clock_seconds": round(wall_seconds, 3),
            "cpu_seconds": round(cpu_seconds, 3),
            "cpu_hours": round(cpu_hours, 6),
            "search_arm_cpu_seconds": round(evo_cpu_seconds, 3),
            "search_arm_cpu_hours": round(evo_cpu_hours, 6),
            "random_arm_cpu_seconds": round(rnd_cpu_seconds, 3),
            "total_evaluations": total_evals,
            "search_arm_evaluations": n_seeds * evals_per_arm,
            "random_arm_evaluations": n_seeds * evals_per_arm,
            "evo_dev_incumbent_updates": evo_dev_updates,
            "random_dev_incumbent_updates": rnd_dev_updates,
            "promoted_candidates": promoted,
            "total_discarded_candidates": total_evals - promoted,
            "spot_rate_usd_per_cpu_hour": SPOT_USD_PER_CPU_HOUR,
            "total_compute_cost_usd": round(cpu_hours * SPOT_USD_PER_CPU_HOUR, 6),
            "search_arm_compute_cost_usd": round(evo_cpu_hours * SPOT_USD_PER_CPU_HOUR, 6),
            "discard_pile_file": "sw2_discard_pile.jsonl",
            "discard_pile_rows": len(log_lines),
        },
        "per_seed": per_seed_records,
    }
    return summary


def main() -> None:
    res = run_campaign(out_dir=HERE, write_logs=True)
    r = res["results"]
    ana = res["analytic_baseline"]["heldout_metrics"]["composite"]
    acc = res["innovation_accounting"]
    print(
        f"[SW-2] Analytic(k*={K_STAR}) held-out={ana:.5f} | "
        f"Evo={r['evo_heldout_mean_score']:.5f} "
        f"(vs analytic {r['search_minus_analytic']['mean']:+.5f}, "
        f"95% CI [{r['search_minus_analytic']['ci95_lo']:+.5f}, {r['search_minus_analytic']['ci95_hi']:+.5f}]) | "
        f"Rnd={r['random_heldout_mean_score']:.5f} | "
        f"Evo-Rnd={r['search_minus_random']['mean']:+.5f} "
        f"(95% CI [{r['search_minus_random']['ci95_lo']:+.5f}, {r['search_minus_random']['ci95_hi']:+.5f}]) | "
        f"decision={r['decision']} wall={acc['wall_clock_seconds']:.2f}s "
        f"discarded={acc['total_discarded_candidates']}/{acc['total_evaluations']}"
    )


if __name__ == "__main__":
    main()
