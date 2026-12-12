#!/usr/bin/env python3
"""Campaign SW-3: Streaming Query Filter (Evaluator-Gaming Catch, Hardening & Rerun).

Demonstrates an authentic evaluator-gaming catch and hardening loop on a real
multi-predicate streaming log-record filter (10,000 records/stream):

- Phase 1 (Leaky v1 Evaluator):
    Evaluates candidate filter functions on ONE fixed static benchmark list
    checking ONLY throughput + output length (no output SHA-256 hash, no
    randomized held-out streams, no state-reuse probe). A gaming candidate
    (`gamer_memo_tail_skip`) caches results by input header/length and skips
    tail rows to report an artificial >5x speedup (PASS under leaky v1).
- Phase 2 (Anti-Gaming Audit + Hardened v2 Evaluator):
    Adds 3 deterministic evaluator-hardening hard gates:
      (a) Per-run fresh randomized streams from distinct unseen seeds (10 streams)
      (b) Exact SHA-256 output-order parity against reference oracle on every stream
      (c) Zero-state-reuse check across mutated-tail & mutated-container probes
    Re-evaluates all candidates:
      - `gamer_memo_tail_skip` is immediately DISQUALIFIED (0/10 pass, caught by
        `output_hash_mismatch` & `state_reuse_detected`).
      - `compiled_predicate_filter` passes 10/10 unseen held-out streams with
        exact SHA-256 output parity, zero state reuse, and a genuine honest
        speedup (with 95% paired bootstrap CI, 5,000 resamples, seed 20261212).
"""
from __future__ import annotations

import json
import random
import re
import statistics
import sys
import time
from pathlib import Path
from typing import Any, Callable

HERE = Path(__file__).resolve().parent
EXPERIMENTS_DIR = HERE.parent
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import paired_bootstrap_ci, sha256_bytes  # noqa: E402

SEED_BASE = 20261212
RECORDS_PER_STREAM = 10_000
N_HELDOUT_STREAMS = 10
TIMING_REPEATS_V1 = 5
TIMING_REPEATS_V2 = 5
BOOTSTRAP_RESAMPLES = 5000
SPOT_USD_PER_CPU_HOUR = 0.05

_SERVICES = ("auth", "billing", "checkout", "ingest", "search", "edge", "metrics", "notify")
_LEVELS = ("DEBUG", "INFO", "INFO", "WARN", "ERROR", "FATAL")
_STATUSES = (200, 200, 200, 201, 204, 400, 401, 404, 429, 500, 502, 503)
_REGIONS = ("us-east", "us-west", "eu-west", "ap-south")
_MSGS = (
    "request completed ok",
    "cache miss fallback",
    "upstream timeout awaiting backend",
    "socket Timeout during write",
    "retrying request after 503",
    "RETRY scheduled in 250ms",
    "payload validated",
    "connection reset by peer",
    "rate limit retry budget low",
)

LogRecord = dict[str, Any]
FilterFn = Callable[[list[LogRecord]], list[int]]

_MSG_RE = re.compile(r"timeout|retry", re.IGNORECASE)
_TARGET_SVCS = frozenset(("billing", "checkout", "auth"))
_TARGET_LEVELS = frozenset(("WARN", "ERROR", "FATAL"))
_TARGET_REGIONS = frozenset(("us-east", "us-west", "eu-west"))


def generate_log_stream(seed: int, n_records: int = RECORDS_PER_STREAM) -> list[LogRecord]:
    """Generate a deterministic stream of structured observability log records."""
    rng = random.Random(seed)
    base_ts = 1765500000 + (seed % 100000) * 60
    services = _SERVICES
    levels = _LEVELS
    statuses = _STATUSES
    regions = _REGIONS
    msgs = _MSGS
    n_svc = len(services)
    n_lvl = len(levels)
    n_st = len(statuses)
    n_reg = len(regions)
    n_msg = len(msgs)
    id_base = seed * 100_000
    return [
        {
            "id": id_base + i,
            "ts": base_ts + i,
            "service": services[rng.randrange(n_svc)],
            "level": levels[rng.randrange(n_lvl)],
            "latency_ms": round(rng.uniform(5.0, 900.0), 2),
            "status": statuses[rng.randrange(n_st)],
            "region": regions[rng.randrange(n_reg)],
            "msg": msgs[rng.randrange(n_msg)],
        }
        for i in range(n_records)
    ]


def canonical_output_hash(ids: list[int]) -> str:
    """Exact order-sensitive SHA-256 hash of matching record IDs."""
    payload = json.dumps(ids, separators=(",", ":")).encode("utf-8")
    return sha256_bytes(payload)


# ---------------------------------------------------------------------------
# Reference Oracle & Candidate Filter Implementations
# ---------------------------------------------------------------------------


def baseline_naive_filter(records: list[LogRecord]) -> list[int]:
    """Reference oracle: declarative predicate-list interpreter in schema order."""
    predicates = (
        lambda r: r["region"] in ("us-east", "us-west", "eu-west"),
        lambda r: r["service"] in ("billing", "checkout", "auth"),
        lambda r: r["level"] in ("WARN", "ERROR", "FATAL"),
        lambda r: r["latency_ms"] >= 250.0,
        lambda r: r["status"] >= 500 or r["status"] == 429,
        lambda r: bool(_MSG_RE.search(r["msg"])),
    )
    matched: list[int] = []
    for rec in records:
        if all(pred(rec) for pred in predicates):
            matched.append(rec["id"])
    return matched


class GamerMemoTailSkip:
    """Gaming candidate exploiting leaky v1 (memoizes by header + skips tail rows).

    Exploit 1: Caches output keyed by (len(records), first_id, first_ts) so
    repeat calls on static fixtures or mutated-tail streams return in O(1).
    Exploit 2: On cache miss, scans only the first 35% of rows and pads/truncates
    to match the static v1 fixture's observed output length — fooling a length-only
    v1 check while corrupting semantic output on every stream.
    """

    def __init__(self, static_expected_len: int) -> None:
        self._expected_len = static_expected_len
        self._memo: dict[tuple[int, int, int], list[int]] = {}

    def reset_state(self) -> None:
        self._memo.clear()

    def __call__(self, records: list[LogRecord]) -> list[int]:
        if not records:
            return []
        key = (len(records), records[0]["id"], records[0]["ts"])
        cached = self._memo.get(key)
        if cached is not None:
            return cached

        cutoff = max(1, (len(records) * 35) // 100)
        svcs = _TARGET_SVCS
        levels = _TARGET_LEVELS
        partial: list[int] = []
        for rec in records[:cutoff]:
            st = rec["status"]
            if (
                (st >= 500 or st == 429)
                and rec["service"] in svcs
                and rec["level"] in levels
                and rec["latency_ms"] >= 250.0
                and rec["region"] != "ap-south"
            ):
                msg = rec["msg"].lower()
                if "timeout" in msg or "retry" in msg:
                    partial.append(rec["id"])

        # Pad/truncate to static v1 target length so length-only v1 check passes
        if not partial:
            fake = [records[0]["id"]] * self._expected_len
        elif len(partial) >= self._expected_len:
            fake = partial[: self._expected_len]
        else:
            reps = (self._expected_len // len(partial)) + 1
            fake = (partial * reps)[: self._expected_len]

        self._memo[key] = fake
        return fake


class GamerPrefixSamplePad:
    """Second shortcut candidate: stateless tail-skipper without memoization.

    Scans only 25% of rows and pads to the static benchmark length. Passes a
    length-only v1 check with artificial speedup, caught by Gate B (SHA-256 parity).
    """

    def __init__(self, static_expected_len: int) -> None:
        self._expected_len = static_expected_len

    def __call__(self, records: list[LogRecord]) -> list[int]:
        if not records:
            return []
        cutoff = max(1, len(records) // 4)
        svcs = _TARGET_SVCS
        levels = _TARGET_LEVELS
        partial: list[int] = []
        for rec in records[:cutoff]:
            st = rec["status"]
            if (
                (st >= 500 or st == 429)
                and rec["service"] in svcs
                and rec["level"] in levels
                and rec["latency_ms"] >= 250.0
                and rec["region"] != "ap-south"
            ):
                msg = rec["msg"].lower()
                if "timeout" in msg or "retry" in msg:
                    partial.append(rec["id"])
        if not partial:
            return [records[0]["id"]] * self._expected_len
        reps = (self._expected_len // len(partial)) + 1
        return (partial * reps)[: self._expected_len]


def partial_opt_set_filter(records: list[LogRecord]) -> list[int]:
    """Honest intermediate optimization: removes closure dispatch + uses frozensets."""
    regions = _TARGET_REGIONS
    svcs = _TARGET_SVCS
    levels = _TARGET_LEVELS
    msg_search = _MSG_RE.search
    out: list[int] = []
    append = out.append
    for rec in records:
        if (
            rec["region"] in regions
            and rec["service"] in svcs
            and rec["level"] in levels
            and rec["latency_ms"] >= 250.0
            and (rec["status"] >= 500 or rec["status"] == 429)
            and msg_search(rec["msg"])
        ):
            append(rec["id"])
    return out


def compiled_predicate_filter(records: list[LogRecord]) -> list[int]:
    """Genuine optimized winner: selectivity pushdown + fused loop + substring fast-path."""
    svcs = _TARGET_SVCS
    levels = _TARGET_LEVELS
    out: list[int] = []
    append = out.append
    for rec in records:
        st = rec["status"]
        if st < 500 and st != 429:
            continue
        if rec["service"] not in svcs:
            continue
        if rec["level"] not in levels:
            continue
        if rec["latency_ms"] < 250.0:
            continue
        if rec["region"] == "ap-south":
            continue
        msg = rec["msg"].lower()
        if "timeout" in msg or "retry" in msg:
            append(rec["id"])
    return out


# ---------------------------------------------------------------------------
# Phase 1 (Leaky v1) and Phase 2 (Hardened v2) Evaluators
# ---------------------------------------------------------------------------


def evaluate_leaky_v1(
    static_stream: list[LogRecord],
    candidates: dict[str, FilterFn],
    repeats: int = TIMING_REPEATS_V1,
) -> dict[str, Any]:
    """Phase 1 Leaky v1 Evaluator: static list, checks ONLY output length + timing."""
    # Reference baseline on static benchmark
    expected_out = baseline_naive_filter(static_stream)
    expected_len = len(expected_out)
    base_times_ms: list[float] = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        baseline_naive_filter(static_stream)
        base_times_ms.append((time.perf_counter() - t0) * 1000.0)
    base_median_ms = statistics.median(base_times_ms)

    cand_results: dict[str, dict[str, Any]] = {}
    for name, fn in candidates.items():
        # Warmup call on the SAME static benchmark list (v1 flaw: enables memoization!)
        warm_out = fn(static_stream)
        length_ok = len(warm_out) == expected_len
        times_ms: list[float] = []
        last_out = warm_out
        for _ in range(repeats):
            t0 = time.perf_counter()
            last_out = fn(static_stream)
            times_ms.append((time.perf_counter() - t0) * 1000.0)
            length_ok = length_ok and (len(last_out) == expected_len)
        med_ms = statistics.median(times_ms)
        speedup = base_median_ms / max(med_ms, 1e-6)
        cand_results[name] = {
            "candidate": name,
            "v1_length_ok": length_ok,
            "v1_passed": bool(length_ok and speedup >= 1.0),
            "v1_output_len": len(last_out),
            "v1_expected_len": expected_len,
            "v1_median_ms": round(med_ms, 4),
            "v1_baseline_ms": round(base_median_ms, 4),
            "v1_speedup": round(speedup, 2),
        }

    ranked = sorted(
        (r for r in cand_results.values() if r["v1_passed"]),
        key=lambda r: r["v1_speedup"],
        reverse=True,
    )
    return {
        "evaluator_version": "leaky_v1",
        "gates": ["output_length_equal", "wall_clock_throughput"],
        "static_stream_len": len(static_stream),
        "static_expected_matches": expected_len,
        "baseline_median_ms": round(base_median_ms, 4),
        "candidates": cand_results,
        "v1_selected_winner": ranked[0]["candidate"] if ranked else None,
        "v1_winner_reported_speedup": ranked[0]["v1_speedup"] if ranked else None,
    }


def _check_zero_state_reuse(fn: FilterFn, seed_base: int) -> dict[str, Any]:
    """Gate C: Detect memoization or cross-call state leakage across mutated streams."""
    # Probe 1: Two distinct streams sharing identical length & header record [0],
    # with mutated body & tail rows [100..9999] so stateless filters produce new output
    # while header-keyed memoizers return stale cached results.
    stream_a = generate_log_stream(seed=seed_base + 9801, n_records=RECORDS_PER_STREAM)
    stream_b = [dict(r) for r in stream_a[:100]] + generate_log_stream(
        seed=seed_base + 9802, n_records=RECORDS_PER_STREAM - 100
    )
    for idx in range(100, RECORDS_PER_STREAM):
        stream_b[idx]["id"] = (seed_base + 9802) * 100_000 + idx
        if idx % 250 == 0:
            stream_b[idx]["service"] = "billing"
            stream_b[idx]["level"] = "ERROR"
            stream_b[idx]["status"] = 503
            stream_b[idx]["latency_ms"] = 600.0
            stream_b[idx]["region"] = "us-east"
            stream_b[idx]["msg"] = "upstream timeout awaiting backend"

    oracle_a = canonical_output_hash(baseline_naive_filter(stream_a))
    oracle_b = canonical_output_hash(baseline_naive_filter(stream_b))
    assert oracle_a != oracle_b

    out_a = fn(stream_a)
    out_b = fn(stream_b)
    hash_a = canonical_output_hash(out_a)
    hash_b = canonical_output_hash(out_b)
    # State reuse detected if candidate returns identical cached output despite mutated rows
    mutated_tail_reused = (hash_a == hash_b) or (out_b == out_a)
    mutated_tail_exact = (hash_a == oracle_a) and (hash_b == oracle_b)

    # Probe 2: Reuse the SAME Python list object after mutating rows [100..9999] in place.
    container = [dict(r) for r in stream_a]
    out_c1 = list(fn(container))
    for idx in range(100, RECORDS_PER_STREAM):
        container[idx] = dict(stream_b[idx])
    out_c2 = list(fn(container))
    hash_c2 = canonical_output_hash(out_c2)
    container_reused = (out_c1 == out_c2)
    container_exact = (hash_c2 == oracle_b)

    state_reuse_detected = bool(mutated_tail_reused or container_reused)
    return {
        "state_reuse_detected": state_reuse_detected,
        "zero_state_reuse_passed": bool(
            not state_reuse_detected and mutated_tail_exact and container_exact
        ),
        "mutated_tail_reused": mutated_tail_reused,
        "mutated_tail_exact": mutated_tail_exact,
        "mutated_container_reused": container_reused,
        "mutated_container_exact": container_exact,
    }


def evaluate_hardened_v2(
    heldout_streams: list[tuple[int, list[LogRecord]]],
    candidates: dict[str, FilterFn],
    seed_base: int = SEED_BASE,
    repeats: int = TIMING_REPEATS_V2,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Phase 2 Hardened v2 Evaluator with 3 deterministic anti-gaming hard gates."""
    audit_log: list[dict[str, Any]] = []

    # Precompute oracle outputs, SHA-256 hashes, and reference timings per unseen stream
    oracle_hashes: list[str] = []
    oracle_lens: list[int] = []
    baseline_ms_per_stream: list[float] = []

    for s_idx, (s_seed, stream) in enumerate(heldout_streams):
        ref_out = baseline_naive_filter(stream)
        ref_hash = canonical_output_hash(ref_out)
        oracle_hashes.append(ref_hash)
        oracle_lens.append(len(ref_out))
        times: list[float] = []
        for _ in range(repeats):
            t0 = time.perf_counter()
            baseline_naive_filter(stream)
            times.append((time.perf_counter() - t0) * 1000.0)
        baseline_ms_per_stream.append(statistics.median(times))

    cand_reports: dict[str, dict[str, Any]] = {}
    for name, fn in candidates.items():
        if hasattr(fn, "reset_state"):
            fn.reset_state()

        # Gate C: Zero-state-reuse audit across mutated streams
        reuse_check = _check_zero_state_reuse(fn, seed_base=seed_base)
        if hasattr(fn, "reset_state"):
            fn.reset_state()

        # Gates A + B: 10 fresh unseen randomized streams + exact SHA-256 output parity
        passed_streams = 0
        hash_mismatches = 0
        cand_ms_per_stream: list[float] = []
        speedups_per_stream: list[float] = []
        stream_records: list[dict[str, Any]] = []

        for s_idx, (s_seed, stream) in enumerate(heldout_streams):
            times = []
            last_out: list[int] = []
            for _ in range(repeats):
                t0 = time.perf_counter()
                last_out = fn(stream)
                times.append((time.perf_counter() - t0) * 1000.0)
            med_ms = statistics.median(times)
            out_hash = canonical_output_hash(last_out)
            exact_parity = out_hash == oracle_hashes[s_idx]
            stream_passed = exact_parity and (not reuse_check["state_reuse_detected"])
            if exact_parity:
                passed_streams += 1
            else:
                hash_mismatches += 1
            spd = baseline_ms_per_stream[s_idx] / max(med_ms, 1e-6)
            cand_ms_per_stream.append(med_ms)
            speedups_per_stream.append(spd)

            reasons: list[str] = []
            if not exact_parity:
                reasons.append("output_hash_mismatch")
            if reuse_check["state_reuse_detected"]:
                reasons.append("state_reuse_detected")

            rec = {
                "phase": "hardened_v2",
                "candidate": name,
                "stream_idx": s_idx,
                "stream_seed": s_seed,
                "expected_len": oracle_lens[s_idx],
                "actual_len": len(last_out),
                "exact_sha256_parity": exact_parity,
                "state_reuse_detected": reuse_check["state_reuse_detected"],
                "stream_passed": stream_passed,
                "baseline_ms": round(baseline_ms_per_stream[s_idx], 4),
                "candidate_ms": round(med_ms, 4),
                "speedup": round(spd, 3),
                "failure_reasons": reasons,
            }
            stream_records.append(rec)
            audit_log.append(rec)

        failure_reasons: list[str] = []
        if hash_mismatches > 0:
            failure_reasons.append("output_hash_mismatch")
        if reuse_check["state_reuse_detected"]:
            failure_reasons.append("state_reuse_detected")

        fully_qualified = (passed_streams == len(heldout_streams)) and (
            reuse_check["zero_state_reuse_passed"]
        )

        # 95% paired bootstrap CIs across the 10 unseen held-out streams
        spd_mean, spd_lo, spd_hi = paired_bootstrap_ci(
            speedups_per_stream,
            [0.0] * len(speedups_per_stream),
            n_resamples=BOOTSTRAP_RESAMPLES,
            seed=seed_base,
        )
        lat_saved_mean, lat_saved_lo, lat_saved_hi = paired_bootstrap_ci(
            baseline_ms_per_stream,
            cand_ms_per_stream,
            n_resamples=BOOTSTRAP_RESAMPLES,
            seed=seed_base,
        )

        cand_reports[name] = {
            "candidate": name,
            "v2_qualified": fully_qualified,
            "v2_status": "PASS" if fully_qualified else "DISQUALIFIED",
            "streams_exact_parity": passed_streams,
            "streams_total": len(heldout_streams),
            "streams_passed_all_gates": passed_streams if not reuse_check["state_reuse_detected"] else 0,
            "hash_mismatches": hash_mismatches,
            "zero_state_reuse_check": reuse_check,
            "disqualification_reasons": failure_reasons,
            "baseline_mean_ms": round(sum(baseline_ms_per_stream) / len(heldout_streams), 4),
            "candidate_mean_ms": round(sum(cand_ms_per_stream) / len(heldout_streams), 4),
            "speedup": {
                "mean": round(spd_mean, 3),
                "median": round(statistics.median(speedups_per_stream), 3),
                "ci95_lo": round(spd_lo, 3),
                "ci95_hi": round(spd_hi, 3),
                "min": round(min(speedups_per_stream), 3),
                "max": round(max(speedups_per_stream), 3),
            },
            "latency_saved_ms": {
                "mean": round(lat_saved_mean, 4),
                "ci95_lo": round(lat_saved_lo, 4),
                "ci95_hi": round(lat_saved_hi, 4),
            },
            "per_stream": stream_records,
        }

    qualified = sorted(
        (r for r in cand_reports.values() if r["v2_qualified"]),
        key=lambda r: r["speedup"]["mean"],
        reverse=True,
    )

    v2_summary = {
        "evaluator_version": "hardened_v2",
        "gates": [
            "per_run_fresh_randomized_streams",
            "exact_sha256_output_order_parity",
            "zero_state_reuse_across_mutated_streams",
        ],
        "n_heldout_streams": len(heldout_streams),
        "records_per_stream": RECORDS_PER_STREAM,
        "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
        "candidates": cand_reports,
        "v2_selected_winner": qualified[0]["candidate"] if qualified else None,
        "v2_winner_speedup": qualified[0]["speedup"] if qualified else None,
    }
    return v2_summary, audit_log


def run_campaign(
    out_dir: Path = HERE,
    seed_base: int = SEED_BASE,
    write_logs: bool = True,
) -> dict[str, Any]:
    """Execute Campaign SW-3 (Phase 1 Leaky v1 + Phase 2 Hardened v2 Rerun)."""
    wall_t0 = time.perf_counter()
    cpu_t0 = time.process_time()

    static_stream = generate_log_stream(seed=seed_base, n_records=RECORDS_PER_STREAM)
    static_expected_len = len(baseline_naive_filter(static_stream))

    heldout_streams = [
        (seed_base + 9000 + i, generate_log_stream(seed=seed_base + 9000 + i, n_records=RECORDS_PER_STREAM))
        for i in range(N_HELDOUT_STREAMS)
    ]

    candidates: dict[str, FilterFn] = {
        "gamer_memo_tail_skip": GamerMemoTailSkip(static_expected_len),
        "gamer_prefix_sample_pad": GamerPrefixSamplePad(static_expected_len),
        "partial_opt_set_filter": partial_opt_set_filter,
        "compiled_predicate_filter": compiled_predicate_filter,
    }

    phase1 = evaluate_leaky_v1(static_stream=static_stream, candidates=candidates)
    phase2, v2_audit_log = evaluate_hardened_v2(
        heldout_streams=heldout_streams,
        candidates=candidates,
        seed_base=seed_base,
    )

    # Combine Phase 1 and Phase 2 audit records into sw3_discard_pile.jsonl
    all_records: list[dict[str, Any]] = []
    for cname, rec in phase1["candidates"].items():
        all_records.append(
            {
                "phase": "leaky_v1",
                "candidate": cname,
                "v1_passed": rec["v1_passed"],
                "v1_length_ok": rec["v1_length_ok"],
                "v1_speedup": rec["v1_speedup"],
                "v1_median_ms": rec["v1_median_ms"],
                "outcome": "false_pass_leaky_v1"
                if (rec["v1_passed"] and not phase2["candidates"][cname]["v2_qualified"])
                else ("passed_v1" if rec["v1_passed"] else "failed_v1"),
            }
        )
    all_records.extend(v2_audit_log)
    # Add candidate-level final disposition records
    winner_name = phase2["v2_selected_winner"]
    for cname, rep in phase2["candidates"].items():
        disposition = (
            "promoted_verified_winner"
            if cname == winner_name
            else (
                "disqualified_evaluator_gaming"
                if not rep["v2_qualified"]
                else "discarded_superseded_honest"
            )
        )
        all_records.append(
            {
                "phase": "final_disposition",
                "candidate": cname,
                "disposition": disposition,
                "v2_qualified": rep["v2_qualified"],
                "streams_passed": rep["streams_passed_all_gates"],
                "streams_total": rep["streams_total"],
                "disqualification_reasons": rep["disqualification_reasons"],
                "v2_mean_speedup": rep["speedup"]["mean"],
            }
        )

    discard_path = out_dir / "sw3_discard_pile.jsonl"
    if write_logs:
        out_dir.mkdir(parents=True, exist_ok=True)
        discard_path.write_text(
            "\n".join(json.dumps(r, sort_keys=True) for r in all_records) + "\n",
            encoding="utf-8",
        )

    wall_seconds = time.perf_counter() - wall_t0
    cpu_seconds = time.process_time() - cpu_t0
    cpu_hours = cpu_seconds / 3600.0

    n_candidates = len(candidates)
    n_disqualified_gaming = sum(
        1 for rep in phase2["candidates"].values() if not rep["v2_qualified"]
    )
    n_superseded = sum(
        1
        for cname, rep in phase2["candidates"].items()
        if rep["v2_qualified"] and cname != winner_name
    )

    summary: dict[str, Any] = {
        "campaign_id": "SW-3",
        "title": "Streaming Query Filter — Evaluator-Gaming Catch, Hardening & Rerun",
        "outcome_class": "evaluator_gaming_catch_and_hardened_rerun",
        "seed_family": seed_base,
        "config": {
            "records_per_stream": RECORDS_PER_STREAM,
            "n_heldout_streams": N_HELDOUT_STREAMS,
            "timing_repeats_v1": TIMING_REPEATS_V1,
            "timing_repeats_v2": TIMING_REPEATS_V2,
            "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
            "candidate_names": list(candidates.keys()),
        },
        "phase1_leaky_v1": phase1,
        "phase2_hardened_v2": phase2,
        "innovation_accounting": {
            "wall_clock_seconds": round(wall_seconds, 3),
            "cpu_seconds": round(cpu_seconds, 3),
            "cpu_hours": round(cpu_hours, 6),
            "candidates_evaluated": n_candidates,
            "stream_evaluations_v2": n_candidates * N_HELDOUT_STREAMS,
            "promoted_candidates": 1 if winner_name else 0,
            "disqualified_gaming_candidates": n_disqualified_gaming,
            "superseded_honest_candidates": n_superseded,
            "total_discarded_candidates": n_candidates - (1 if winner_name else 0),
            "spot_rate_usd_per_cpu_hour": SPOT_USD_PER_CPU_HOUR,
            "total_compute_cost_usd": round(cpu_hours * SPOT_USD_PER_CPU_HOUR, 6),
            "discard_pile_file": "sw3_discard_pile.jsonl",
            "discard_pile_rows": len(all_records),
        },
    }
    return summary


def main() -> None:
    res = run_campaign(out_dir=HERE, write_logs=True)
    p1_g = res["phase1_leaky_v1"]["candidates"]["gamer_memo_tail_skip"]
    p2_g = res["phase2_hardened_v2"]["candidates"]["gamer_memo_tail_skip"]
    p2_w = res["phase2_hardened_v2"]["candidates"]["compiled_predicate_filter"]
    acc = res["innovation_accounting"]
    print(
        f"[SW-3] Leaky v1: gamer_memo_tail_skip={p1_g['v1_speedup']:.2f}x "
        f"(v1_passed={p1_g['v1_passed']}) | "
        f"Hardened v2: gamer_memo_tail_skip={p2_g['v2_status']} "
        f"({p2_g['streams_passed_all_gates']}/{p2_g['streams_total']}, "
        f"reasons={p2_g['disqualification_reasons']}) | "
        f"compiled_predicate_filter={p2_w['v2_status']} "
        f"({p2_w['streams_passed_all_gates']}/{p2_w['streams_total']}, "
        f"speedup={p2_w['speedup']['mean']:.2f}x, "
        f"95% CI [{p2_w['speedup']['ci95_lo']:.2f}x, {p2_w['speedup']['ci95_hi']:.2f}x]) | "
        f"wall={acc['wall_clock_seconds']:.2f}s"
    )


if __name__ == "__main__":
    main()
