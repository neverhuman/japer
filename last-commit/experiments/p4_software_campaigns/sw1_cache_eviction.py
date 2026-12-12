#!/usr/bin/env python3
"""Campaign SW-1: Adaptive Cache Eviction Policy (Software Win).

Evaluates a parameterized 6-feature eviction + admission scorer against a
standard LRU baseline (collections.OrderedDict) on synthetic Zipfian +
periodic sequential-scan-burst + phase-shift access traces (capacity C = 64
capacity units, variable object sizes {1, 2, 4, 8}).

Pre-registered protocol (PREREGISTRATION_V4.md Section 4, seed family 20261212):
- 8 development traces, 12 strictly unseen held-out traces (distinct seeds,
  Zipf exponents, scan burst lengths, and phase-shift mixes).
- 20 paired seeds x 200 evaluations/arm/seed = 8,000 total evaluations
  comparing bounded evolutionary search against equal-budget uniform random
  search over identical parameter bounds.
- Every evaluated candidate (winners and discards) is recorded to
  sw1_discard_pile.jsonl alongside full innovation accounting.
"""
from __future__ import annotations

import bisect
import json
import math
import random
import sys
import time
from collections import OrderedDict
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
EXPERIMENTS_DIR = HERE.parent
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import paired_bootstrap_ci, quantile  # noqa: E402

SEED_BASE = 20261212
CACHE_CAPACITY = 64
SAMPLE_POOL_K = 5
N_DEV_TRACES = 8
N_TEST_TRACES = 12
N_SEEDS = 20
EVALS_PER_ARM = 200
BOOTSTRAP_RESAMPLES = 5000
SPOT_USD_PER_CPU_HOUR = 0.05

PARAM_NAMES: tuple[str, ...] = (
    "w_recency",
    "w_log_freq",
    "w_scan_age_penalty",
    "w_burst_decay",
    "w_size_cost",
    "w_ghost_boost",
    "admission_threshold",
)

PARAM_BOUNDS: tuple[tuple[float, float], ...] = (
    (-6.0, 6.0),  # w_recency
    (-6.0, 6.0),  # w_log_freq
    (-6.0, 6.0),  # w_scan_age_penalty
    (-4.0, 4.0),  # w_burst_decay (log-scale decay rate: 0.01 * exp(w_burst_decay))
    (-6.0, 6.0),  # w_size_cost
    (-6.0, 6.0),  # w_ghost_boost
    (-6.0, 8.0),  # admission_threshold
)

_LOG2_SZ: dict[int, float] = {1: 0.0, 2: 1.0, 4: 2.0, 8: 3.0}

# Trace entry tuple: (key, size_units, log2_size, is_sequential_stride)
TraceEvent = tuple[int, int, float, int]


def _key_size(key: int, is_scan: bool) -> int:
    """Deterministic size assignment in {1, 2, 4, 8} capacity units."""
    h = ((key * 2654435761) >> 16) & 0xFFFF
    if is_scan:
        return 8 if (h % 4) < 2 else 4
    r = h % 12
    if r < 6:
        return 1
    if r < 9:
        return 2
    if r < 11:
        return 4
    return 8


def generate_trace(
    seed: int,
    cycles: int = 2,
    alpha: float = 1.22,
    n_hot: int = 44,
    scan_len: int = 18,
    zipf_burst: int = 38,
    shift_frac: float = 0.70,
) -> list[TraceEvent]:
    """Generate a deterministic Zipf + sequential-scan-burst + phase-shift trace."""
    rng = random.Random(seed)
    weights = [1.0 / ((i + 1) ** alpha) for i in range(n_hot)]
    tot = sum(weights)
    cdf: list[float] = []
    acc = 0.0
    for w in weights:
        acc += w / tot
        cdf.append(acc)

    def sample_zipf(pool_keys: list[int]) -> tuple[int, int]:
        idx = bisect.bisect_left(cdf, rng.random())
        if idx >= n_hot:
            idx = n_hot - 1
        k = pool_keys[idx]
        return k, _key_size(k, False)

    trace: list[TraceEvent] = []
    prev_k = -999
    scan_cursor = 500000 + (seed % 10000) * 1000
    next_key_block = 1000
    hot_keys = list(range(n_hot))

    for _ in range(cycles):
        for _ in range(2):
            for _ in range(zipf_burst):
                k, sz = sample_zipf(hot_keys)
                trace.append((k, sz, _LOG2_SZ[sz], 1 if k == prev_k + 1 else 0))
                prev_k = k
            for _ in range(scan_len):
                k = scan_cursor
                scan_cursor += 1
                sz = _key_size(k, True)
                trace.append((k, sz, _LOG2_SZ[sz], 1 if k == prev_k + 1 else 0))
                prev_k = k
        for _ in range(zipf_burst):
            k, sz = sample_zipf(hot_keys)
            trace.append((k, sz, _LOG2_SZ[sz], 1 if k == prev_k + 1 else 0))
            prev_k = k

        # Partial working-set phase shift between cycles
        n_replace = int(n_hot * shift_frac)
        hot_keys = [
            next_key_block + i if i < n_replace else hot_keys[i] for i in range(n_hot)
        ]
        next_key_block += n_hot + 50

    return trace


def build_trace_splits(seed_base: int = SEED_BASE) -> tuple[list[list[TraceEvent]], list[list[TraceEvent]]]:
    """Build 8 development traces and 12 strictly unseen held-out traces."""
    dev_traces = [
        generate_trace(
            seed=seed_base + i,
            cycles=2,
            alpha=1.18 + 0.05 * (i % 4),
            n_hot=42 + 4 * (i % 3),
            scan_len=16 + 4 * (i % 3),
            zipf_burst=38,
            shift_frac=0.65 + 0.10 * (i % 3),
        )
        for i in range(N_DEV_TRACES)
    ]
    test_traces = [
        generate_trace(
            seed=seed_base + 1000 + i,
            cycles=3,
            alpha=1.15 + 0.05 * (i % 5),
            n_hot=40 + 5 * (i % 4),
            scan_len=18 + 5 * (i % 4),
            zipf_burst=46,
            shift_frac=0.60 + 0.10 * (i % 4),
        )
        for i in range(N_TEST_TRACES)
    ]
    return dev_traces, test_traces


def simulate_lru(trace: list[TraceEvent], capacity: int = CACHE_CAPACITY) -> float:
    """Standard LRU baseline backed by collections.OrderedDict."""
    od: OrderedDict[int, int] = OrderedDict()
    used = 0
    hits = 0
    for k, sz, _, _ in trace:
        if k in od:
            hits += 1
            od.move_to_end(k)
        else:
            while used + sz > capacity and od:
                _, vsz = od.popitem(last=False)
                used -= vsz
            if sz <= capacity:
                od[k] = sz
                used += sz
    return hits / len(trace)


def simulate_adaptive_policy(
    trace: list[TraceEvent],
    params: tuple[float, ...],
    capacity: int = CACHE_CAPACITY,
    sample_k: int = SAMPLE_POOL_K,
) -> float:
    """Simulate 6-feature sampled-pool eviction + ghost-aware admission policy.

    All 6 features are strictly online (observable at arrival time t):
      1. recency:          1 / (1 + (t - last_seen) / 32)
      2. log_freq:         log1p(decayed_freq)
      3. scan_age_penalty: one-hit sequential/unconfirmed age penalty
      4. burst_decay:      rational frequency decay rate 0.01 * exp(w_burst_decay)
                           modulated by online miss-rate EMA
      5. size_cost:        log2(object_size)
      6. ghost_boost:      indicator of recent eviction hit in bounded ghost list
    plus an admission threshold comparing incoming priority against min victim.
    """
    w_rec, w_lfreq, w_scan, w_bdec, w_sz, w_ghost, adm_thr = params
    # Flat entries list + O(1) swap-remove index map:
    # entry = [key, size, log2_sz, freq, last_seen, insert_t, is_seq, was_ghost]
    entries: list[list[Any]] = []
    pos: dict[int, int] = {}
    ghost: OrderedDict[int, float] = OrderedDict()
    ghost_cap = capacity * 2
    used = 0
    hits = 0
    miss_ema = 0.0
    decay_rate = 0.01 * math.exp(w_bdec)
    log1p = math.log1p

    for t, (k, sz, l2sz, is_seq) in enumerate(trace):
        idx = pos.get(k)
        if idx is not None:
            hits += 1
            e = entries[idx]
            e[3] = e[3] / (1.0 + decay_rate * (t - e[4])) + 1.0
            e[4] = t
            miss_ema *= 0.88
            continue

        miss_ema = miss_ema * 0.88 + 0.12
        in_ghost = k in ghost
        g_freq = ghost.pop(k) if in_ghost else 0.0

        if used + sz <= capacity:
            pos[k] = len(entries)
            entries.append([k, sz, l2sz, g_freq + 1.0, t, t, is_seq, 1 if in_ghost else 0])
            used += sz
            continue

        f_sc = (1.0 if is_seq else 0.25) if g_freq <= 0.5 else 0.0
        in_score = (
            w_rec
            + w_lfreq * log1p(g_freq + 1.0)
            - w_scan * f_sc
            - w_sz * l2sz
            + (w_ghost if in_ghost else 0.0)
        )

        n = len(entries)
        k_samp = sample_k if n > sample_k else n
        burst_damp = 1.0 - 0.55 * miss_ema
        p = (t * 7) % n
        step = 1 if n <= sample_k else ((n // sample_k) or 1)
        cands: list[tuple[float, int]] = []
        for _ in range(k_samp):
            ce = entries[p]
            age = t - ce[4]
            f_r = 1.0 / (1.0 + age * 0.03125)
            eff_f = ce[3] / (1.0 + decay_rate * age * burst_damp)
            f_sc_c = (
                ((1.0 if ce[6] else 0.25) / (1.0 + (t - ce[5]) * 0.0625))
                if ce[3] <= 1.05
                else 0.0
            )
            sc = (
                w_rec * f_r
                + w_lfreq * log1p(eff_f)
                - w_scan * f_sc_c
                - w_sz * ce[2]
                + (w_ghost if ce[7] else 0.0)
            )
            cands.append((sc, ce[0]))
            p += step
            if p >= n:
                p -= n

        cands.sort()
        if in_score - cands[0][0] < adm_thr:
            ghost[k] = g_freq + 1.0
            if len(ghost) > ghost_cap:
                ghost.popitem(last=False)
            continue

        ci = 0
        while used + sz > capacity and entries:
            if ci < len(cands):
                vk = cands[ci][1]
                ci += 1
                vidx = pos.get(vk)
                if vidx is None:
                    continue
            else:
                vidx = len(entries) - 1
                vk = entries[vidx][0]
            ve = entries[vidx]
            last_e = entries.pop()
            del pos[vk]
            if vidx < len(entries):
                entries[vidx] = last_e
                pos[last_e[0]] = vidx
            used -= ve[1]
            ghost[vk] = ve[3]
            if len(ghost) > ghost_cap:
                ghost.popitem(last=False)

        if used + sz <= capacity:
            pos[k] = len(entries)
            entries.append([k, sz, l2sz, g_freq + 1.0, t, t, is_seq, 1 if in_ghost else 0])
            used += sz

    return hits / len(trace)


def _sample_uniform(rng: random.Random) -> tuple[float, ...]:
    return tuple(rng.uniform(lo, hi) for lo, hi in PARAM_BOUNDS)


def _mean_hit_rate(traces: list[list[TraceEvent]], params: tuple[float, ...]) -> float:
    return sum(simulate_adaptive_policy(tr, params) for tr in traces) / len(traces)


def _round_params(params: tuple[float, ...]) -> list[float]:
    return [round(x, 3) for x in params]


def run_campaign(
    out_dir: Path = HERE,
    seed_base: int = SEED_BASE,
    n_seeds: int = N_SEEDS,
    evals_per_arm: int = EVALS_PER_ARM,
    write_logs: bool = True,
) -> dict[str, Any]:
    """Execute Campaign SW-1 across all paired seeds and return full accounting."""
    wall_t0 = time.perf_counter()
    cpu_t0 = time.process_time()

    dev_traces, test_traces = build_trace_splits(seed_base=seed_base)
    lru_dev = sum(simulate_lru(tr) for tr in dev_traces) / len(dev_traces)
    lru_test = sum(simulate_lru(tr) for tr in test_traces) / len(test_traces)

    discard_path = out_dir / "sw1_discard_pile.jsonl"
    log_lines: list[str] = []

    evo_dev_scores: list[float] = []
    evo_test_scores: list[float] = []
    rnd_dev_scores: list[float] = []
    rnd_test_scores: list[float] = []
    per_seed_records: list[dict[str, Any]] = []

    evo_dev_incumbent_updates = 0
    rnd_dev_incumbent_updates = 0
    evo_cpu_seconds = 0.0
    rnd_cpu_seconds = 0.0

    best_global_evo: tuple[float, float, int, tuple[float, ...]] | None = None

    for seed_idx in range(n_seeds):
        pair_seed = seed_base + seed_idx * 97

        # --- Control Arm: Equal-Budget Uniform Random Search ---
        c_t0 = time.process_time()
        rng_r = random.Random(pair_seed + 1)
        best_r_dev = -1.0
        best_r_params: tuple[float, ...] = ()
        r_updates = 0
        for ev in range(evals_per_arm):
            cand = _sample_uniform(rng_r)
            sc = _mean_hit_rate(dev_traces, cand)
            accepted = sc > best_r_dev
            if accepted:
                best_r_dev = sc
                best_r_params = cand
                r_updates += 1
            if write_logs:
                log_lines.append(
                    json.dumps(
                        {
                            "a": "rnd",
                            "s": seed_idx,
                            "e": ev,
                            "d": round(sc, 5),
                            "ok": 1 if accepted else 0,
                            "r": "dev_incumbent" if accepted else "below_incumbent",
                            "p": _round_params(cand),
                        },
                        separators=(",", ":"),
                    )
                )
        rnd_cpu_seconds += time.process_time() - c_t0
        rnd_dev_incumbent_updates += r_updates
        r_test = _mean_hit_rate(test_traces, best_r_params)
        rnd_dev_scores.append(best_r_dev)
        rnd_test_scores.append(r_test)

        # --- Treatment Arm: Bounded Evolutionary Search (elitism + Gaussian local search + restarts) ---
        c_t0 = time.process_time()
        rng_e = random.Random(pair_seed + 2)
        pop: list[tuple[float, tuple[float, ...]]] = []
        best_e_dev = -1.0
        best_e_params: tuple[float, ...] = ()
        e_updates = 0
        init_n = min(28, evals_per_arm)
        explore_end = int(evals_per_arm * 0.70)

        for ev in range(evals_per_arm):
            if ev < init_n:
                cand = _sample_uniform(rng_e)
                op = "init"
            elif ev < explore_end:
                if ev % 28 == 0:
                    cand = _sample_uniform(rng_e)
                    op = "restart"
                else:
                    elites = pop[:6]
                    p1 = elites[rng_e.randrange(len(elites))][1]
                    p2 = elites[rng_e.randrange(len(elites))][1]
                    progress = (ev - init_n) / max(1, explore_end - init_n)
                    scale = 0.18 * (1.0 - 0.65 * progress)
                    vec = list(p1)
                    for d, (lo, hi) in enumerate(PARAM_BOUNDS):
                        if rng_e.random() < 0.35:
                            vec[d] = 0.5 * (p1[d] + p2[d])
                        if rng_e.random() < 0.45:
                            vec[d] = max(
                                lo, min(hi, vec[d] + rng_e.gauss(0.0, (hi - lo) * scale))
                            )
                    cand = tuple(vec)
                    op = "xover_mut"
            else:
                top_k = min(3, len(pop))
                base = pop[rng_e.randrange(top_k)][1]
                vec = list(base)
                dims = rng_e.sample(range(len(PARAM_BOUNDS)), k=rng_e.choice([1, 2]))
                for d in dims:
                    lo, hi = PARAM_BOUNDS[d]
                    vec[d] = max(lo, min(hi, vec[d] + rng_e.gauss(0.0, (hi - lo) * 0.045)))
                cand = tuple(vec)
                op = "local"

            sc = _mean_hit_rate(dev_traces, cand)
            accepted = sc > best_e_dev
            if accepted:
                best_e_dev = sc
                best_e_params = cand
                e_updates += 1
            pop.append((sc, cand))
            pop.sort(key=lambda x: x[0], reverse=True)
            if len(pop) > 16:
                del pop[16:]

            if write_logs:
                log_lines.append(
                    json.dumps(
                        {
                            "a": "evo",
                            "s": seed_idx,
                            "e": ev,
                            "op": op,
                            "d": round(sc, 5),
                            "ok": 1 if accepted else 0,
                            "r": "dev_incumbent" if accepted else "below_incumbent",
                            "p": _round_params(cand),
                        },
                        separators=(",", ":"),
                    )
                )

        evo_cpu_seconds += time.process_time() - c_t0
        evo_dev_incumbent_updates += e_updates
        e_test = _mean_hit_rate(test_traces, best_e_params)
        evo_dev_scores.append(best_e_dev)
        evo_test_scores.append(e_test)

        if best_global_evo is None or best_e_dev > best_global_evo[0]:
            best_global_evo = (best_e_dev, e_test, seed_idx, best_e_params)

        per_seed_records.append(
            {
                "seed_idx": seed_idx,
                "pair_seed": pair_seed,
                "evo_dev_hr": round(best_e_dev, 6),
                "evo_heldout_hr": round(e_test, 6),
                "evo_lift_over_lru_pp": round((e_test - lru_test) * 100.0, 4),
                "evo_dev_incumbent_updates": e_updates,
                "evo_discarded": evals_per_arm - 1,
                "random_dev_hr": round(best_r_dev, 6),
                "random_heldout_hr": round(r_test, 6),
                "random_lift_over_lru_pp": round((r_test - lru_test) * 100.0, 4),
                "random_dev_incumbent_updates": r_updates,
                "random_discarded": evals_per_arm - 1,
                "evo_minus_random_pp": round((e_test - r_test) * 100.0, 4),
                "evo_winner_params": {
                    name: round(val, 4) for name, val in zip(PARAM_NAMES, best_e_params)
                },
            }
        )

    if write_logs:
        out_dir.mkdir(parents=True, exist_ok=True)
        discard_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    wall_seconds = time.perf_counter() - wall_t0
    cpu_seconds = time.process_time() - cpu_t0
    cpu_hours = cpu_seconds / 3600.0
    evo_cpu_hours = evo_cpu_seconds / 3600.0

    evo_lift_pp = [(x - lru_test) * 100.0 for x in evo_test_scores]
    rnd_lift_pp = [(x - lru_test) * 100.0 for x in rnd_test_scores]
    zeros = [0.0] * n_seeds

    evo_lift_obs, evo_lift_lo, evo_lift_hi = paired_bootstrap_ci(
        evo_lift_pp, zeros, n_resamples=BOOTSTRAP_RESAMPLES, seed=seed_base
    )
    rnd_lift_obs, rnd_lift_lo, rnd_lift_hi = paired_bootstrap_ci(
        rnd_lift_pp, zeros, n_resamples=BOOTSTRAP_RESAMPLES, seed=seed_base
    )
    diff_obs, diff_lo, diff_hi = paired_bootstrap_ci(
        evo_lift_pp, rnd_lift_pp, n_resamples=BOOTSTRAP_RESAMPLES, seed=seed_base
    )

    total_evals = n_seeds * evals_per_arm * 2
    search_arm_evals = n_seeds * evals_per_arm
    random_arm_evals = n_seeds * evals_per_arm
    wins_vs_random = sum(1 for e, r in zip(evo_test_scores, rnd_test_scores) if e > r)
    ties_vs_random = sum(1 for e, r in zip(evo_test_scores, rnd_test_scores) if e == r)

    total_cost_usd = cpu_hours * SPOT_USD_PER_CPU_HOUR
    search_arm_cost_usd = evo_cpu_hours * SPOT_USD_PER_CPU_HOUR
    cost_per_1pp_search = (
        search_arm_cost_usd / evo_lift_obs if evo_lift_obs > 0.0 else None
    )
    cost_per_1pp_total = total_cost_usd / evo_lift_obs if evo_lift_obs > 0.0 else None

    assert best_global_evo is not None
    champ_dev, champ_test, champ_seed, champ_params = best_global_evo

    summary: dict[str, Any] = {
        "campaign_id": "SW-1",
        "title": "Adaptive Cache Eviction Policy",
        "outcome_class": "software_win",
        "seed_family": seed_base,
        "config": {
            "cache_capacity_units": CACHE_CAPACITY,
            "sample_pool_k": SAMPLE_POOL_K,
            "n_dev_traces": N_DEV_TRACES,
            "n_heldout_traces": N_TEST_TRACES,
            "dev_trace_len_mean": round(
                sum(len(t) for t in dev_traces) / len(dev_traces), 2
            ),
            "heldout_trace_len_mean": round(
                sum(len(t) for t in test_traces) / len(test_traces), 2
            ),
            "n_paired_seeds": n_seeds,
            "evals_per_arm_per_seed": evals_per_arm,
            "total_evaluations": total_evals,
            "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
            "parameter_names": list(PARAM_NAMES),
        },
        "baselines": {
            "lru_dev_hit_rate": round(lru_dev, 6),
            "lru_heldout_hit_rate": round(lru_test, 6),
        },
        "results": {
            "evo_dev_mean_hit_rate": round(sum(evo_dev_scores) / n_seeds, 6),
            "evo_heldout_mean_hit_rate": round(sum(evo_test_scores) / n_seeds, 6),
            "evo_heldout_median_hit_rate": round(quantile(evo_test_scores, 0.5), 6),
            "random_dev_mean_hit_rate": round(sum(rnd_dev_scores) / n_seeds, 6),
            "random_heldout_mean_hit_rate": round(sum(rnd_test_scores) / n_seeds, 6),
            "random_heldout_median_hit_rate": round(quantile(rnd_test_scores, 0.5), 6),
            "evo_lift_over_lru_pp": {
                "mean": round(evo_lift_obs, 4),
                "ci95_lo": round(evo_lift_lo, 4),
                "ci95_hi": round(evo_lift_hi, 4),
            },
            "random_lift_over_lru_pp": {
                "mean": round(rnd_lift_obs, 4),
                "ci95_lo": round(rnd_lift_lo, 4),
                "ci95_hi": round(rnd_lift_hi, 4),
            },
            "search_minus_random_pp": {
                "mean": round(diff_obs, 4),
                "ci95_lo": round(diff_lo, 4),
                "ci95_hi": round(diff_hi, 4),
                "ci_strictly_positive": bool(diff_lo > 0.0),
            },
            "evo_wins_vs_random": wins_vs_random,
            "evo_ties_vs_random": ties_vs_random,
            "evo_losses_vs_random": n_seeds - wins_vs_random - ties_vs_random,
            "selected_champion": {
                "seed_idx": champ_seed,
                "dev_hit_rate": round(champ_dev, 6),
                "heldout_hit_rate": round(champ_test, 6),
                "heldout_lift_over_lru_pp": round((champ_test - lru_test) * 100.0, 4),
                "params": {
                    name: round(val, 4) for name, val in zip(PARAM_NAMES, champ_params)
                },
            },
        },
        "innovation_accounting": {
            "wall_clock_seconds": round(wall_seconds, 3),
            "cpu_seconds": round(cpu_seconds, 3),
            "cpu_hours": round(cpu_hours, 6),
            "search_arm_cpu_seconds": round(evo_cpu_seconds, 3),
            "search_arm_cpu_hours": round(evo_cpu_hours, 6),
            "random_arm_cpu_seconds": round(rnd_cpu_seconds, 3),
            "total_evaluations": total_evals,
            "search_arm_evaluations": search_arm_evals,
            "random_arm_evaluations": random_arm_evals,
            "evo_dev_incumbent_updates": evo_dev_incumbent_updates,
            "random_dev_incumbent_updates": rnd_dev_incumbent_updates,
            "per_seed_finalists_promoted_to_heldout": n_seeds * 2,
            "global_promoted_candidates": 1,
            "total_discarded_candidates": total_evals - 1,
            "search_arm_discarded_candidates": search_arm_evals - 1,
            "spot_rate_usd_per_cpu_hour": SPOT_USD_PER_CPU_HOUR,
            "total_compute_cost_usd": round(total_cost_usd, 6),
            "search_arm_compute_cost_usd": round(search_arm_cost_usd, 6),
            "cost_usd_per_1pp_validated_gain_search_arm": (
                round(cost_per_1pp_search, 6) if cost_per_1pp_search is not None else None
            ),
            "cost_usd_per_1pp_validated_gain_total": (
                round(cost_per_1pp_total, 6) if cost_per_1pp_total is not None else None
            ),
            "discard_pile_file": "sw1_discard_pile.jsonl",
            "discard_pile_rows": len(log_lines),
        },
        "per_seed": per_seed_records,
    }
    return summary


def main() -> None:
    res = run_campaign(out_dir=HERE, write_logs=True)
    r = res["results"]
    acc = res["innovation_accounting"]
    print(
        f"[SW-1] LRU held-out={res['baselines']['lru_heldout_hit_rate']:.4f} | "
        f"Evo={r['evo_heldout_mean_hit_rate']:.4f} "
        f"(lift {r['evo_lift_over_lru_pp']['mean']:+.2f} pp, "
        f"95% CI [{r['evo_lift_over_lru_pp']['ci95_lo']:+.2f}, {r['evo_lift_over_lru_pp']['ci95_hi']:+.2f}]) | "
        f"Rnd={r['random_heldout_mean_hit_rate']:.4f} | "
        f"Evo-Rnd={r['search_minus_random_pp']['mean']:+.2f} pp "
        f"(95% CI [{r['search_minus_random_pp']['ci95_lo']:+.2f}, {r['search_minus_random_pp']['ci95_hi']:+.2f}], "
        f"wins={r['evo_wins_vs_random']}/{res['config']['n_paired_seeds']}) | "
        f"wall={acc['wall_clock_seconds']:.2f}s evals={acc['total_evaluations']} "
        f"discarded={acc['total_discarded_candidates']}"
    )


if __name__ == "__main__":
    main()
