"""Frozen 12-family algorithmic & optimization benchmark suite for E-7.

Defines 12 unseen algorithmic/optimization task families (E7-01..E7-12):
  E7-01: Weighted job scheduling with deadlines
  E7-02: Adaptive cache eviction (frequency+recency workload)
  E7-03: Multi-dimensional bin packing (CPU+RAM)
  E7-04: Burst-tolerant rate limiter minimizing false rejections
  E7-05: Streaming near-duplicate log deduplicator
  E7-06: Weighted interval merging with priority preemption
  E7-07: Congestion-aware retry backoff policy
  E7-08: Latency+cost constrained graph routing
  E7-09: Memory-bounded frequency sketch sizing
  E7-10: Out-of-order stream watermark windowing
  E7-11: Quorum replica selector minimizing tail latency
  E7-12: Cost-aware micro-batching scheduler

Each family provides:
  - family_id, title, entrypoint, direction ("higher" or "lower")
  - spec_prompt (signature, constraints, metric, time budget; zero heldout leak)
  - catalog_recipe_code (clean working textbook baseline in the frozen 12-recipe catalog)
  - train_instances (4 deterministic instances for iterative_loop_4 scalar feedback ONLY)
  - heldout_instances (8 distinct unseen-distribution instances, NEVER shown to arms)
  - score_fn(func, instances) -> {"valid": bool, "score": float, "detail": str}
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import random
from collections import Counter, deque
from dataclasses import dataclass
from typing import Callable, Literal, Sequence

Direction = Literal["higher", "lower"]

_BASELINE_CACHE: dict[tuple[str, str], float] = {}


@dataclass(frozen=True)
class TaskFamily:
    family_id: str
    title: str
    entrypoint: str
    direction: Direction
    spec_prompt: str
    catalog_recipe_code: str
    train_instances: tuple[dict, ...]
    heldout_instances: tuple[dict, ...]
    score_fn: Callable[[Callable, Sequence[dict]], dict]


def _quantile(vals: Sequence[float], q: float) -> float:
    s = sorted(float(v) for v in vals)
    pos = q * (len(s) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return s[lo]
    return s[lo] + (pos - lo) * (s[hi] - s[lo])


def _is_finite_number(val: object) -> bool:
    return (
        isinstance(val, (int, float))
        and not isinstance(val, bool)
        and math.isfinite(float(val))
    )


# ---------------------------------------------------------------------------
# E7-01: Weighted job scheduling with deadlines
# ---------------------------------------------------------------------------

def _gen_e7_01_instances(split: str) -> tuple[dict, ...]:
    seed = 70101 if split == "train" else 70199
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        if split == "train":
            n_clusters = 5 + idx
            horizon_step = 12
        else:
            n_clusters = 7 + (idx % 4)
            horizon_step = 11 + (idx % 5)
        jobs: list[dict] = []
        jid = 0
        t_cursor = 0
        for c in range(n_clusters):
            t_cursor += horizon_step
            # Decoy early-deadline long low-weight jobs that trap EDF
            n_decoys = 1 + (c + idx) % 2
            for _ in range(n_decoys):
                dur = rng.randint(horizon_step - 3, horizon_step + 2)
                deadline = max(dur, t_cursor + rng.randint(0, 2))
                weight = round(rng.uniform(4.0, 11.0), 2)
                jobs.append({
                    "id": f"j{jid:03d}",
                    "duration": dur,
                    "deadline": deadline,
                    "weight": weight,
                })
                jid += 1
            # High-value jobs with slightly later deadlines competing for the same window
            n_good = 2 + (c % 2)
            for _ in range(n_good):
                dur = rng.randint(max(2, horizon_step // 3), max(4, (2 * horizon_step) // 3))
                deadline = max(dur, t_cursor + rng.randint(3, 8))
                if split == "heldout" and idx % 2 == 1:
                    weight = round(rng.uniform(35.0, 95.0), 2)
                else:
                    weight = round(rng.uniform(24.0, 62.0), 2)
                jobs.append({
                    "id": f"j{jid:03d}",
                    "duration": dur,
                    "deadline": deadline,
                    "weight": weight,
                })
                jid += 1
        rng.shuffle(jobs)
        instances.append({"jobs": jobs})
    return tuple(instances)


def _score_e7_01(func: Callable, instances: Sequence[dict]) -> dict:
    scores: list[float] = []
    for idx, inst in enumerate(instances):
        jobs = copy.deepcopy(inst["jobs"])
        by_id = {j["id"]: j for j in inst["jobs"]}
        try:
            chosen = func(jobs)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} exception: {type(exc).__name__}: {exc}"}
        if not isinstance(chosen, (list, tuple)):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: expected list of job ids"}
        seen: set[str] = set()
        t = 0
        total_w = 0.0
        for jid in chosen:
            if not isinstance(jid, str) or jid not in by_id:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: unknown job id {jid!r}"}
            if jid in seen:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: duplicate job id {jid!r}"}
            seen.add(jid)
            job = by_id[jid]
            t += int(job["duration"])
            if t > int(job["deadline"]):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: job {jid} missed deadline ({t} > {job['deadline']})"}
            total_w += float(job["weight"])
        scores.append(total_w)
    mean_score = sum(scores) / len(scores)
    return {"valid": True, "score": round(mean_score, 6), "detail": f"mean_weight={mean_score:.4f} over {len(scores)} instances"}


_CATALOG_E7_01 = """def schedule_jobs(jobs):
    ordered = sorted(jobs, key=lambda j: (j["deadline"], j["id"]))
    scheduled = []
    now = 0
    for job in ordered:
        finish = now + job["duration"]
        if finish <= job["deadline"]:
            scheduled.append(job["id"])
            now = finish
    return scheduled
"""

_SPEC_E7_01 = """Task Family E7-01: Weighted Job Scheduling with Deadlines

Implement a Python function (standard library only):
    def schedule_jobs(jobs: list[dict]) -> list[str]:

Input:
  - jobs: list of dicts, each with keys:
      "id": str (unique job identifier)
      "duration": int (> 0, execution time on a single non-preemptive machine)
      "deadline": int (> 0, latest allowed completion time)
      "weight": float (> 0, reward earned if completed by deadline)

Output:
  - An ordered list of distinct job IDs to run consecutively starting at t = 0
    without overlap. Every returned job i finishing at cumulative time t must
    satisfy t <= job["deadline"].

Metric (HIGHER is better):
  - Mean total weight of scheduled jobs across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-02: Adaptive cache eviction (frequency+recency workload)
# ---------------------------------------------------------------------------

def _gen_e7_02_instances(split: str) -> tuple[dict, ...]:
    seed = 70201 if split == "train" else 70299
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        cap = (16 + 4 * idx) if split == "train" else (20 + 6 * (idx % 5))
        n_reqs = 1100 if split == "train" else (1600 + 150 * (idx % 4))
        hot_size = max(6, int(cap * 0.70))
        hot_keys = list(range(1, hot_size + 1))
        # Zipf-like weights for hot keys
        alpha = 0.9 if split == "train" else (0.85 + 0.15 * (idx % 3))
        weights = [1.0 / ((k + 1) ** alpha) for k in range(hot_size)]
        total_w = sum(weights)
        cdf: list[float] = []
        acc = 0.0
        for w in weights:
            acc += w / total_w
            cdf.append(acc)

        def pick_hot(keys: list[int]) -> int:
            u = rng.random()
            for k_idx, cut in enumerate(cdf):
                if u <= cut:
                    return keys[k_idx]
            return keys[-1]

        reqs: list[int] = []
        scan_cursor = 10000 + idx * 10000
        scan_period = int(cap * (2.6 if split == "train" else (2.1 + 0.3 * (idx % 3))))
        scan_len = int(cap * (1.35 if split == "train" else (1.45 + 0.15 * (idx % 3))))
        in_scan = 0
        phase_shifted = False
        while len(reqs) < n_reqs:
            if split == "heldout" and not phase_shifted and len(reqs) >= n_reqs // 2 and idx % 2 == 1:
                # Mid-stream working-set drift on half of heldout workloads
                hot_keys = list(range(500 + idx * 100, 500 + idx * 100 + hot_size))
                phase_shifted = True
            if in_scan > 0:
                reqs.append(scan_cursor)
                scan_cursor += 1
                in_scan -= 1
            elif len(reqs) > 0 and len(reqs) % scan_period == 0:
                in_scan = scan_len
                reqs.append(scan_cursor)
                scan_cursor += 1
                in_scan -= 1
            else:
                if rng.random() < 0.88:
                    reqs.append(pick_hot(hot_keys))
                else:
                    reqs.append(rng.randint(2000, 2000 + cap * 3))
        instances.append({"capacity": cap, "requests": reqs[:n_reqs]})
    return tuple(instances)


def _score_e7_02(func: Callable, instances: Sequence[dict]) -> dict:
    rates: list[float] = []
    for idx, inst in enumerate(instances):
        cap = int(inst["capacity"])
        reqs = inst["requests"]
        try:
            policy = func(cap)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not callable(policy):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: make_cache_policy must return a callable"}
        cache: set[int] = set()
        hits = 0
        for step_i, key in enumerate(reqs):
            try:
                evicted = policy(key)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} step {step_i} exception: {type(exc).__name__}: {exc}"}
            if key in cache:
                if evicted is not None:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx} step {step_i}: must return None on hit"}
                hits += 1
            elif len(cache) < cap:
                if evicted is not None:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx} step {step_i}: must return None when cache not full"}
                cache.add(key)
            else:
                if evicted is None or evicted not in cache:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx} step {step_i}: invalid eviction {evicted!r}"}
                cache.remove(evicted)
                cache.add(key)
        rates.append(hits / len(reqs))
    mean_rate = sum(rates) / len(rates)
    return {"valid": True, "score": round(mean_rate, 6), "detail": f"mean_hit_rate={mean_rate:.4f} over {len(rates)} instances"}


_CATALOG_E7_02 = """from collections import OrderedDict


def make_cache_policy(capacity):
    cache = OrderedDict()

    def access(key):
        if key in cache:
            cache.move_to_end(key)
            return None
        evicted = None
        if len(cache) >= capacity:
            evicted, _ = cache.popitem(last=False)
        cache[key] = True
        return evicted

    return access
"""

_SPEC_E7_02 = """Task Family E7-02: Adaptive Cache Eviction (Frequency + Recency Workload)

Implement a Python function (standard library only):
    def make_cache_policy(capacity: int) -> Callable[[int], int | None]:

Input:
  - capacity: int (> 0), maximum number of distinct integer keys held in cache.

Behavior:
  - Return a callable `access(key: int) -> int | None` invoked strictly online
    for one request key at a time.
  - If `key` is already in the cache (hit), return None.
  - If `key` is not in the cache and current size < capacity, insert `key` and
    return None.
  - If `key` is not in the cache and current size == capacity, choose one key
    currently in the cache to evict, insert `key`, and return the evicted key.
  - Workloads combine skewed hot working sets, periodic one-hit sequential
    scans, and possible working-set drift.

Metric (HIGHER is better):
  - Mean cache hit rate across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-03: Multi-dimensional bin packing (CPU+RAM)
# ---------------------------------------------------------------------------

def _gen_e7_03_instances(split: str) -> tuple[dict, ...]:
    seed = 70301 if split == "train" else 70399
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        bin_cpu = 100.0 if split == "train" else float(80 + 20 * (idx % 4))
        bin_ram = 100.0 if split == "train" else float(96 + 32 * ((idx + 1) % 3))
        n_groups = (12 + 3 * idx) if split == "train" else (22 + 5 * (idx % 4))
        group_a: list[dict] = []
        group_c: list[dict] = []
        group_b: list[dict] = []
        item_num = 0
        for _ in range(n_groups):
            # CPU-heavy item (pairs well with RAM-heavy item B, badly with balanced item C)
            a_cpu = round(bin_cpu * rng.uniform(0.58, 0.64), 2)
            a_ram = round(bin_ram * rng.uniform(0.11, 0.17), 2)
            group_a.append({"id": f"i{item_num:03d}", "cpu": a_cpu, "ram": a_ram})
            item_num += 1

            # Complementary RAM-heavy item B
            b_cpu = round(bin_cpu * rng.uniform(0.30, 0.35), 2)
            b_ram = round(bin_ram * rng.uniform(0.75, 0.82), 2)
            group_b.append({"id": f"i{item_num:03d}", "cpu": b_cpu, "ram": b_ram})
            item_num += 1

            # Mid-size balanced item C (First-Fit traps it inside A's bin, stranding RAM!)
            c_cpu = round(bin_cpu * rng.uniform(0.28, 0.32), 2)
            c_ram = round(bin_ram * rng.uniform(0.26, 0.32), 2)
            group_c.append({"id": f"i{item_num:03d}", "cpu": c_cpu, "ram": c_ram})
            item_num += 1

        # Arrival stream puts A and C interleaved before B, mirroring staged rollouts
        items: list[dict] = []
        for a, c in zip(group_a, group_c):
            items.append(a)
            items.append(c)
        if split == "heldout" and idx % 3 == 2:
            # Also add extra asymmetric wave on some heldout workloads
            extra_n = n_groups // 2
            for _ in range(extra_n):
                items.append({
                    "id": f"i{item_num:03d}",
                    "cpu": round(bin_cpu * rng.uniform(0.14, 0.20), 2),
                    "ram": round(bin_ram * rng.uniform(0.60, 0.66), 2),
                })
                item_num += 1
                items.append({
                    "id": f"i{item_num:03d}",
                    "cpu": round(bin_cpu * rng.uniform(0.72, 0.79), 2),
                    "ram": round(bin_ram * rng.uniform(0.24, 0.31), 2),
                })
                item_num += 1
        items.extend(group_b)
        instances.append({"items": items, "bin_cpu": bin_cpu, "bin_ram": bin_ram})
    return tuple(instances)


def _score_e7_03(func: Callable, instances: Sequence[dict]) -> dict:
    bin_counts: list[float] = []
    for idx, inst in enumerate(instances):
        items = copy.deepcopy(inst["items"])
        by_id = {it["id"]: it for it in inst["items"]}
        bin_cpu = float(inst["bin_cpu"])
        bin_ram = float(inst["bin_ram"])
        try:
            bins = func(items, bin_cpu, bin_ram)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} exception: {type(exc).__name__}: {exc}"}
        if not isinstance(bins, (list, tuple)) or not bins:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: expected non-empty list of bins"}
        seen: set[str] = set()
        for b_i, b in enumerate(bins):
            if not isinstance(b, (list, tuple)) or not b:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} bin {b_i}: must be non-empty list"}
            c_sum = 0.0
            r_sum = 0.0
            for iid in b:
                if not isinstance(iid, str) or iid not in by_id:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx} bin {b_i}: unknown item {iid!r}"}
                if iid in seen:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx}: duplicate item {iid!r}"}
                seen.add(iid)
                c_sum += float(by_id[iid]["cpu"])
                r_sum += float(by_id[iid]["ram"])
            if c_sum > bin_cpu + 1e-6 or r_sum > bin_ram + 1e-6:
                return {
                    "valid": False,
                    "score": 0.0,
                    "detail": f"inst {idx} bin {b_i}: capacity exceeded ({c_sum:.2f}/{bin_cpu}, {r_sum:.2f}/{bin_ram})",
                }
        if len(seen) != len(by_id):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: missing items ({len(seen)}/{len(by_id)})"}
        bin_counts.append(float(len(bins)))
    mean_bins = sum(bin_counts) / len(bin_counts)
    return {"valid": True, "score": round(mean_bins, 6), "detail": f"mean_bins={mean_bins:.4f} over {len(bin_counts)} instances"}


_CATALOG_E7_03 = """def pack_bins(items, bin_cpu, bin_ram):
    bins = []
    usage = []
    for item in items:
        cpu = item["cpu"]
        ram = item["ram"]
        placed = False
        for idx, (used_c, used_r) in enumerate(usage):
            if used_c + cpu <= bin_cpu + 1e-9 and used_r + ram <= bin_ram + 1e-9:
                bins[idx].append(item["id"])
                usage[idx] = (used_c + cpu, used_r + ram)
                placed = True
                break
        if not placed:
            bins.append([item["id"]])
            usage.append((cpu, ram))
    return bins
"""

_SPEC_E7_03 = """Task Family E7-03: Multi-Dimensional Bin Packing (CPU + RAM)

Implement a Python function (standard library only):
    def pack_bins(items: list[dict], bin_cpu: float, bin_ram: float) -> list[list[str]]:

Input:
  - items: list of dicts, each with {"id": str, "cpu": float, "ram": float},
    where 0 < cpu <= bin_cpu and 0 < ram <= bin_ram.
  - bin_cpu, bin_ram: positive float capacities of each homogeneous server bin.

Output:
  - A list of non-empty bins (each a list of item IDs) forming an exact
    partition of all items, where every bin satisfies sum(cpu) <= bin_cpu and
    sum(ram) <= bin_ram.

Metric (LOWER is better):
  - Mean number of bins used across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-04: Burst-tolerant rate limiter minimizing false rejections
# ---------------------------------------------------------------------------

def _gen_e7_04_instances(split: str) -> tuple[dict, ...]:
    seed = 70401 if split == "train" else 70499
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        sustained_rate = 10.0 if split == "train" else float(12 + 4 * (idx % 4))
        window_s = 2.0 if split == "train" else float(2.0 + 0.5 * (idx % 3))
        burst_cap = sustained_rate * (0.6 if split == "train" else (0.5 + 0.2 * (idx % 3)))
        horizon = 35.0 if split == "train" else (45.0 + 5.0 * (idx % 3))
        n_benign = (10 + 2 * idx) if split == "train" else (14 + 3 * (idx % 4))
        n_flood = 2 if split == "train" else (2 + (idx % 4))

        events: list[tuple[float, str, float, bool]] = []
        # Benign clients: low average rate with occasional short bursts
        benign_total_rate = sustained_rate * 0.55
        per_benign_burst_interval = max(1.5, (n_benign * 2.5) / benign_total_rate)
        for b in range(n_benign):
            cid = f"c_{idx}_{b:02d}"
            t = rng.uniform(0.1, per_benign_burst_interval)
            while t < horizon:
                burst_n = rng.randint(1, 3)
                for k in range(burst_n):
                    bt = round(t + k * 0.03 + rng.uniform(0.0, 0.015), 5)
                    if bt < horizon:
                        cost = 1.0 if split == "train" else float(rng.choice([1.0, 1.0, 1.5]))
                        events.append((bt, cid, cost, True))
                t += rng.expovariate(1.0 / per_benign_burst_interval)

        # Flood clients: continuous high-rate traffic overwhelming global capacity
        flood_rate_each = (sustained_rate * (2.6 if split == "train" else 3.2)) / n_flood
        for f in range(n_flood):
            cid = f"c_{idx}_{n_benign + f:02d}"
            t_start = 0.0 if (split == "train" or f == 0) else rng.uniform(2.0, horizon * 0.35)
            t = t_start + rng.uniform(0.0, 0.05)
            while t < horizon:
                events.append((round(t, 5), cid, 1.0, False))
                t += rng.uniform(0.7, 1.3) / flood_rate_each

        events.sort(key=lambda e: (e[0], e[1]))
        instances.append({
            "sustained_rate": sustained_rate,
            "burst_cap": burst_cap,
            "window_s": window_s,
            "events": events,
        })
    return tuple(instances)


def _score_e7_04(func: Callable, instances: Sequence[dict]) -> dict:
    frrs: list[float] = []
    for idx, inst in enumerate(instances):
        rate = float(inst["sustained_rate"])
        burst = float(inst["burst_cap"])
        win = float(inst["window_s"])
        max_win_milli = int(round((rate * win + burst) * 1000)) + 1
        try:
            allow = func(rate, burst, win)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not callable(allow):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: make_rate_limiter must return a callable"}

        accepted_win: deque[tuple[float, int]] = deque()
        win_milli = 0
        benign_total = 0
        benign_rejected = 0
        for ev_i, (ts, cid, cost, is_benign) in enumerate(inst["events"]):
            try:
                decision = allow(ts, cid, cost)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} ev {ev_i} exception: {type(exc).__name__}: {exc}"}
            if not isinstance(decision, bool):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} ev {ev_i}: allow must return bool"}
            cutoff = ts - win
            while accepted_win and accepted_win[0][0] <= cutoff + 1e-12:
                _, old_m = accepted_win.popleft()
                win_milli -= old_m
            if decision:
                c_milli = int(round(cost * 1000))
                win_milli += c_milli
                accepted_win.append((ts, c_milli))
                if win_milli > max_win_milli:
                    return {
                        "valid": False,
                        "score": 0.0,
                        "detail": f"inst {idx} ev {ev_i}: sliding-window cap exceeded ({win_milli/1000:.3f} > {max_win_milli/1000:.3f})",
                    }
            if is_benign:
                benign_total += 1
                if not decision:
                    benign_rejected += 1
        frrs.append(benign_rejected / max(1, benign_total))
    mean_frr = sum(frrs) / len(frrs)
    return {"valid": True, "score": round(mean_frr, 6), "detail": f"mean_benign_false_rejection={mean_frr:.4f} over {len(frrs)} instances"}


_CATALOG_E7_04 = """def make_rate_limiter(sustained_rate, burst_cap, window_s):
    tokens = float(burst_cap)
    last_ts = None

    def allow(timestamp, client_id, cost):
        nonlocal tokens, last_ts
        if last_ts is None:
            last_ts = timestamp
        elapsed = max(0.0, timestamp - last_ts)
        tokens = min(float(burst_cap), tokens + elapsed * sustained_rate)
        last_ts = timestamp
        if tokens >= cost - 1e-12:
            tokens -= cost
            return True
        return False

    return allow
"""

_SPEC_E7_04 = """Task Family E7-04: Burst-Tolerant Rate Limiter Minimizing False Rejections

Implement a Python function (standard library only):
    def make_rate_limiter(
        sustained_rate: float, burst_cap: float, window_s: float
    ) -> Callable[[float, str, float], bool]:

Input:
  - sustained_rate: positive float (units/sec).
  - burst_cap: positive float (burst allowance).
  - window_s: positive float (sliding window duration in seconds).

Behavior:
  - Return a callable `allow(timestamp: float, client_id: str, cost: float) -> bool`
    called online in non-decreasing timestamp order.
  - HARD SAFETY CONSTRAINT: For every accepted request at time `t`, the total
    cost of all accepted requests across all clients in the sliding window
    `(t - window_s, t]` must NEVER exceed `sustained_rate * window_s + burst_cap`.
  - Workloads mix low-rate bursty benign clients with continuous high-rate
    flooding clients (client identities are opaque strings).

Metric (LOWER is better):
  - Mean false rejection rate on benign requests (fraction of benign requests
    rejected).

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-05: Streaming near-duplicate log deduplicator
# ---------------------------------------------------------------------------

_TRAIN_LOG_TEMPLATES = [
    ("T0", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z ERROR auth-svc login failed user=u{r.randint(100,9999)} ip=10.{r.randint(0,255)}.{r.randint(0,255)}.{r.randint(1,254)} code=E_CRED"),
    ("T1", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z WARN db-pool connection timeout shard={r.randint(1,16)} wait_ms={r.randint(200,4500)} req={r.getrandbits(32):08x}"),
    ("T2", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z ERROR billing charge declined order={r.randint(10000,99999)} amount={r.uniform(5,500):.2f} reason=INSUFFICIENT"),
    ("T3", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z INFO cache evict batch keys={r.randint(50,900)} node=cache-{r.randint(1,12)} mem_mb={r.randint(512,4096)}"),
    ("T4", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z ERROR worker task crashed job=j{r.randint(1000,9999)} exit={r.randint(1,9)} pid={r.randint(100,65000)}"),
    ("T5", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z WARN gateway upstream reset host=192.168.{r.randint(0,255)}.{r.randint(1,254)}:{r.randint(1024,65000)} retry={r.randint(1,5)}"),
    ("T6", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z ERROR storage checksum mismatch block=0x{r.getrandbits(48):012x} disk=nvme{r.randint(0,7)}"),
    ("T7", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z INFO scheduler lease renewed worker=w{r.randint(1,99)} ttl={r.randint(10,120)}s"),
    ("T8", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z WARN queue consumer lag high topic=events-{r.randint(1,8)} offset={r.randint(100000,999999)}"),
    ("T9", lambda r: f"2026-12-11T10:{r.randint(10,59):02d}:{r.randint(10,59):02d}Z ERROR tls handshake aborted peer=172.16.{r.randint(0,255)}.{r.randint(1,254)} cipher=ECDHE_RSA"),
]

_HELDOUT_LOG_TEMPLATES = [
    ("H0", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [ERR] [raft-node-{r.randint(1,9)}] election term={r.randint(2,900)} heartbeat missed from 10.9.{r.randint(0,99)}.{r.randint(1,254)}"),
    ("H1", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [WRN] [ingest-edge] schema validation rejected doc_id={r.getrandbits(32):08x}-{r.getrandbits(16):04x}-{r.getrandbits(16):04x} field=payload"),
    ("H2", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [ERR] [kv-compact] sst merge stalled level={r.randint(1,6)} bytes={r.randint(10000,9999999)} duration={r.uniform(0.5,19.9):.3f}s"),
    ("H3", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [INF] [dns-sync] zone serial bumped zone=svc-{r.randint(1,40)} serial={r.randint(202601,202699)} records={r.randint(10,500)}"),
    ("H4", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [ERR] [gpu-pool] cuda allocation oom device={r.randint(0,7)} req_mb={r.randint(1024,48000)} trace=tr_{r.getrandbits(24):06x}"),
    ("H5", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [WRN] [mesh-proxy] circuit breaker open service=checkout-{r.randint(1,9)} err_pct={r.uniform(12.0,98.0):.1f}%"),
    ("H6", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [ERR] [backup-agent] snapshot upload failed chunk={r.randint(1,999)} http=503 bucket=bk-{r.randint(10,99)}"),
    ("H7", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [INF] [autoscaler] scale down suppressed group=api-{r.randint(1,20)} cpu={r.uniform(55.0,92.0):.2f}%"),
    ("H8", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [ERR] [ledger-wal] fsync slow segment=0x{r.getrandbits(32):08x} elapsed_ms={r.randint(500,8000)} fd={r.randint(3,256)}"),
    ("H9", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [WRN] [cron-runner] missed schedule trigger job=nightly_{r.randint(1,50)} drift={r.randint(30,600)}s"),
    ("H10", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [ERR] [search-idx] query parser syntax fault shard={r.randint(0,31)} token_pos={r.randint(1,120)}"),
    ("H11", lambda r: f"[17339{r.randint(10000,99999)}.{r.randint(100,999)}] [INF] [cert-rotator] leaf certificate renewed domain=edge-{r.randint(1,80)} days_left={r.randint(15,89)}"),
]


def _gen_e7_05_instances(split: str) -> tuple[dict, ...]:
    seed = 70501 if split == "train" else 70599
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    pool = _TRAIN_LOG_TEMPLATES if split == "train" else _HELDOUT_LOG_TEMPLATES
    instances: list[dict] = []
    for idx in range(count):
        win = (12 + 4 * idx) if split == "train" else (14 + 5 * (idx % 4))
        n_lines = 260 if split == "train" else (380 + 40 * (idx % 4))
        active_k = min(len(pool), 7 + (idx % 4))
        chosen_templates = rng.sample(pool, active_k)

        lines: list[str] = []
        labels: list[bool] = []
        recent_tids: deque[str] = deque(maxlen=win)
        last_line_by_tid: dict[str, str] = {}

        for i in range(n_lines):
            # Also sprinkle genuinely unique one-off events (~15%)
            if rng.random() < 0.16:
                tid = f"UNIQ_{idx}_{i}"
                verb = rng.choice(["restarted", "migrated", "flushed", "drained", "quarantined", "verified"])
                noun = rng.choice(["pipeline", "replica", "partition", "checkpoint", "index", "socket"])
                sub = rng.choice(["alpha", "beta", "gamma", "delta", "omega", "sigma", "theta", "kappa"])
                line = f"2026-12-11T12:00:00Z NOTICE ops-{sub}-{i} {verb} {noun} event_tag=u{i}"
                is_dup = False
            else:
                tid, gen = rng.choice(chosen_templates)
                is_dup = tid in recent_tids
                if is_dup and tid in last_line_by_tid and rng.random() < 0.35:
                    # Exact repeat (so exact-match baseline gets non-zero baseline F1)
                    line = last_line_by_tid[tid]
                else:
                    line = gen(rng)
                last_line_by_tid[tid] = line
            lines.append(line)
            labels.append(is_dup)
            recent_tids.append(tid)
        instances.append({"window_size": win, "lines": lines, "labels": labels})
    return tuple(instances)


def _score_e7_05(func: Callable, instances: Sequence[dict]) -> dict:
    f1s: list[float] = []
    for idx, inst in enumerate(instances):
        win = int(inst["window_size"])
        try:
            dedup = func(win)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not callable(dedup):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: make_log_deduplicator must return a callable"}
        tp = fp = fn = 0
        for l_i, (line, truth) in enumerate(zip(inst["lines"], inst["labels"])):
            try:
                pred = dedup(line)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} line {l_i} exception: {type(exc).__name__}: {exc}"}
            if not isinstance(pred, bool):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} line {l_i}: must return bool"}
            if pred and truth:
                tp += 1
            elif pred and not truth:
                fp += 1
            elif not pred and truth:
                fn += 1
        denom = 2 * tp + fp + fn
        f1 = (2.0 * tp / denom) if denom > 0 else 1.0
        f1s.append(f1)
    mean_f1 = sum(f1s) / len(f1s)
    return {"valid": True, "score": round(mean_f1, 6), "detail": f"mean_f1={mean_f1:.4f} over {len(f1s)} instances"}


_CATALOG_E7_05 = """from collections import Counter, deque


def make_log_deduplicator(window_size):
    window = deque()
    counts = Counter()

    def is_duplicate(line):
        key = line.strip().lower()
        dup = counts[key] > 0
        window.append(key)
        counts[key] += 1
        if len(window) > window_size:
            old = window.popleft()
            counts[old] -= 1
            if counts[old] <= 0:
                del counts[old]
        return dup

    return is_duplicate
"""

_SPEC_E7_05 = """Task Family E7-05: Streaming Near-Duplicate Log Deduplicator

Implement a Python function (standard library only):
    def make_log_deduplicator(window_size: int) -> Callable[[str], bool]:

Input:
  - window_size: int (> 0), number of immediately preceding log lines defining
    the active deduplication window.

Behavior:
  - Return a callable `is_duplicate(line: str) -> bool` invoked strictly online
    for one raw log line at a time.
  - Return True if `line` represents the same underlying log event template as
    any line seen within the preceding `window_size` lines (even if dynamic
    fields such as timestamps, request/trace IDs, hex tokens, IP addresses,
    ports, or numeric metrics changed), and False otherwise.

Metric (HIGHER is better):
  - Mean F1 score on near-duplicate detection across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-06: Weighted interval merging with priority preemption
# ---------------------------------------------------------------------------

def _gen_e7_06_instances(split: str) -> tuple[dict, ...]:
    seed = 70601 if split == "train" else 70699
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        switch_cost = float(12 + 2.5 * idx) if split == "train" else float(13 + 3 * (idx % 4))
        n_blocks = 5 if split == "train" else (6 + (idx % 3))
        intervals: list[dict] = []
        iid = 0
        t = 0
        for _ in range(n_blocks):
            span = rng.randint(16, 24)
            # Long high-value base task (priority 1)
            intervals.append({
                "id": f"iv{iid:03d}",
                "start": t,
                "end": t + span,
                "priority": 1,
                "rate": round(rng.uniform(11.0, 16.0), 2),
            })
            iid += 1
            # Competing medium-length priority-1 task with higher rate on second half
            mid = t + span // 2
            intervals.append({
                "id": f"iv{iid:03d}",
                "start": mid,
                "end": t + span + rng.randint(2, 5),
                "priority": 1,
                "rate": round(rng.uniform(13.0, 19.0), 2),
            })
            iid += 1
            # Frequent short higher-priority low-rate interrupts that trap greedy preemption
            n_int = 3 if split == "train" else (3 + (idx % 3))
            step = max(3, span // (n_int + 1))
            for k in range(n_int):
                s = t + 2 + k * step
                dur = rng.randint(1, 2)
                if s + dur <= t + span - 1:
                    intervals.append({
                        "id": f"iv{iid:03d}",
                        "start": s,
                        "end": s + dur,
                        "priority": rng.choice([2, 3]),
                        "rate": round(rng.uniform(4.0, 12.0), 2),
                    })
                    iid += 1
            # Occasional genuinely lucrative longer high-priority task
            if rng.random() < 0.45:
                s = t + rng.randint(2, 6)
                dur = rng.randint(5, 8)
                intervals.append({
                    "id": f"iv{iid:03d}",
                    "start": s,
                    "end": min(t + span, s + dur),
                    "priority": 2,
                    "rate": round(rng.uniform(24.0, 32.0), 2),
                })
                iid += 1
            t += span
        rng.shuffle(intervals)
        instances.append({"intervals": intervals, "switch_cost": switch_cost})
    return tuple(instances)


def _score_e7_06(func: Callable, instances: Sequence[dict]) -> dict:
    vals: list[float] = []
    for idx, inst in enumerate(instances):
        ivs = copy.deepcopy(inst["intervals"])
        by_id = {iv["id"]: iv for iv in inst["intervals"]}
        switch_cost = float(inst["switch_cost"])
        try:
            segs = func(ivs, switch_cost)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} exception: {type(exc).__name__}: {exc}"}
        if not isinstance(segs, (list, tuple)):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: expected list of segments"}
        parsed: list[tuple[str, int, int]] = []
        for s_i, seg in enumerate(segs):
            if not isinstance(seg, dict):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} seg {s_i}: expected dict"}
            sid = seg.get("id")
            st = seg.get("start")
            en = seg.get("end")
            if not isinstance(sid, str) or sid not in by_id:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} seg {s_i}: unknown id {sid!r}"}
            if not (isinstance(st, int) and isinstance(en, int) and not isinstance(st, bool) and not isinstance(en, bool)):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} seg {s_i}: start/end must be int"}
            iv = by_id[sid]
            if not (iv["start"] <= st < en <= iv["end"]):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} seg {s_i}: [{st},{en}) outside [{iv['start']},{iv['end']})"}
            parsed.append((sid, st, en))

        parsed.sort(key=lambda x: (x[1], x[2]))
        revenue = 0.0
        switches = 0
        for i, (sid, st, en) in enumerate(parsed):
            revenue += float(by_id[sid]["rate"]) * (en - st)
            if i > 0:
                p_id, _, p_en = parsed[i - 1]
                if p_en > st:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx}: overlapping segments at {p_en} > {st}"}
                # Priority-preemption legality: if prev interval is still active at switch time,
                # incoming interval cannot have strictly lower priority.
                if p_id != sid and p_en == st and p_en < by_id[p_id]["end"]:
                    if by_id[sid]["priority"] < by_id[p_id]["priority"]:
                        return {
                            "valid": False,
                            "score": 0.0,
                            "detail": f"inst {idx}: illegal preemption of priority {by_id[p_id]['priority']} by {by_id[sid]['priority']}",
                        }
                if p_id != sid or st > p_en:
                    switches += 1
        net = revenue - switch_cost * switches
        vals.append(net)
    mean_val = sum(vals) / len(vals)
    return {"valid": True, "score": round(mean_val, 6), "detail": f"mean_net_value={mean_val:.4f} over {len(vals)} instances"}


_CATALOG_E7_06 = """def schedule_intervals(intervals, switch_cost):
    pts = sorted({iv["start"] for iv in intervals} | {iv["end"] for iv in intervals})
    segments = []
    for i in range(len(pts) - 1):
        s, e = pts[i], pts[i + 1]
        active = [iv for iv in intervals if iv["start"] <= s and iv["end"] >= e]
        if not active:
            continue
        best = max(active, key=lambda iv: (iv["priority"], iv["rate"], iv["id"]))
        if segments and segments[-1]["id"] == best["id"] and segments[-1]["end"] == s:
            segments[-1]["end"] = e
        else:
            segments.append({"id": best["id"], "start": s, "end": e})
    return segments
"""

_SPEC_E7_06 = """Task Family E7-06: Weighted Interval Merging with Priority Preemption

Implement a Python function (standard library only):
    def schedule_intervals(intervals: list[dict], switch_cost: float) -> list[dict]:

Input:
  - intervals: list of dicts, each with:
      "id": str, "start": int, "end": int (start < end),
      "priority": int (>= 1, higher means higher priority),
      "rate": float (> 0, value earned per unit time executed).
  - switch_cost: non-negative float paid each time execution starts a new
    segment after a different interval ID or after an idle gap.

Output:
  - A list of non-overlapping execution segments {"id": str, "start": int, "end": int}
    where each segment lies within its interval's [start, end] (with start < end).
  - PRIORITY PREEMPTION RULE: If segment k (interval A) immediately transitions
    to segment k+1 (different interval B) at time t = seg[k]["end"] == seg[k+1]["start"]
    while A is still active (t < A["end"]), then B["priority"] >= A["priority"] must hold.
  - Adjacent contiguous segments with the SAME id incur zero switch cost (merged).

Objective (HIGHER is better):
  - Mean net value across instances:
      sum(rate[seg.id] * (seg.end - seg.start)) - switch_cost * num_switches

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-07: Congestion-aware retry backoff policy
# ---------------------------------------------------------------------------

def _gen_e7_07_instances(split: str) -> tuple[dict, ...]:
    seed = 70701 if split == "train" else 70799
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        horizon = 110 if split == "train" else (130 + 15 * (idx % 3))
        base_delay = 1.0
        max_delay = 24.0 if split == "train" else float(24 + 8 * (idx % 3))
        max_retries = 4 if split == "train" else (4 + (idx % 2))
        latency_scale = 10.0

        base_cap = 8 if split == "train" else (8 + 2 * (idx % 3))
        caps = [base_cap] * horizon
        # Synchronized outage / brownout dips
        n_waves = 2 if split == "train" else (3 + (idx % 2))
        arrivals: list[tuple[int, float]] = []
        rid = 0
        for w in range(n_waves):
            wave_t = 4 + w * (horizon // (n_waves + 1))
            dip_len = 2 + (w + idx) % 3
            for dt in range(dip_len):
                if wave_t + dt < horizon:
                    caps[wave_t + dt] = max(1, base_cap // 4)
            # Thundering herd burst arriving at the same tick
            herd_size = (52 + 8 * idx) if split == "train" else (64 + 12 * (idx % 4))
            for _ in range(herd_size):
                # Synchronized exact ticks trigger lockstep exponential backoff collisions
                t_arr = float(wave_t + rng.choice([0, 0, 0, 1]))
                arrivals.append((rid, t_arr))
                rid += 1
        # Steady background traffic
        bg_count = 45 if split == "train" else 75
        for _ in range(bg_count):
            arrivals.append((rid, float(rng.randint(0, horizon - 20))))
            rid += 1
        arrivals.sort(key=lambda x: (x[1], x[0]))
        instances.append({
            "base_delay": base_delay,
            "max_delay": max_delay,
            "max_retries": max_retries,
            "horizon": horizon,
            "latency_scale": latency_scale,
            "capacities": caps,
            "arrivals": arrivals,
        })
    return tuple(instances)


def _score_e7_07(func: Callable, instances: Sequence[dict]) -> dict:
    scores: list[float] = []
    for idx, inst in enumerate(instances):
        base_d = float(inst["base_delay"])
        max_d = float(inst["max_delay"])
        max_r = int(inst["max_retries"])
        horizon = int(inst["horizon"])
        lat_scale = float(inst["latency_scale"])
        caps = inst["capacities"]
        arrivals = inst["arrivals"]
        try:
            policy = func(base_d, max_d, max_r)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not callable(policy):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: make_retry_policy must return a callable"}

        buckets: dict[int, list[tuple[float, int, float, int]]] = {}
        for rid, t_arr in arrivals:
            slot = int(math.floor(t_arr))
            buckets.setdefault(slot, []).append((t_arr, rid, t_arr, 0))

        recent_stats: deque[tuple[int, int]] = deque(maxlen=5)
        completed_score = 0.0
        for slot in range(horizon):
            batch = buckets.pop(slot, [])
            if not batch:
                recent_stats.append((0, 0))
                continue
            batch.sort(key=lambda x: (x[0], x[1]))
            cap = caps[slot]
            succeeded = batch[:cap]
            failed = batch[cap:]
            recent_stats.append((len(failed), len(batch)))
            tot_f = sum(x[0] for x in recent_stats)
            tot_a = sum(x[1] for x in recent_stats)
            obs_fail_rate = (tot_f / tot_a) if tot_a > 0 else 0.0

            for t_sched, _, t_arr, _ in succeeded:
                lat = max(0.0, t_sched - t_arr)
                completed_score += 1.0 / (1.0 + lat / lat_scale)

            for t_sched, rid, t_arr, att in failed:
                next_att = att + 1
                if next_att <= max_r:
                    try:
                        delay = policy(rid, next_att, float(slot), obs_fail_rate)
                    except Exception as exc:
                        return {"valid": False, "score": 0.0, "detail": f"inst {idx} slot {slot} exception: {type(exc).__name__}: {exc}"}
                    if not _is_finite_number(delay):
                        return {"valid": False, "score": 0.0, "detail": f"inst {idx} slot {slot}: delay must be finite number"}
                    d_val = float(delay)
                    if d_val < base_d - 1e-9 or d_val > max_d + 1e-9:
                        return {"valid": False, "score": 0.0, "detail": f"inst {idx} slot {slot}: delay {d_val} out of [{base_d}, {max_d}]"}
                    next_t = t_sched + d_val
                    next_slot = int(math.floor(next_t + 1e-9))
                    if next_slot <= slot:
                        next_slot = slot + 1
                    if next_slot < horizon:
                        buckets.setdefault(next_slot, []).append((next_t, rid, t_arr, next_att))

        scores.append(completed_score / max(1, len(arrivals)))
    mean_score = sum(scores) / len(scores)
    return {"valid": True, "score": round(mean_score, 6), "detail": f"mean_goodput_score={mean_score:.4f} over {len(scores)} instances"}


_CATALOG_E7_07 = """def make_retry_policy(base_delay, max_delay, max_retries):
    def retry_delay(req_id, attempt, now, observed_fail_rate):
        delay = base_delay * (2 ** (attempt - 1))
        if delay > max_delay:
            return float(max_delay)
        return float(delay)

    return retry_delay
"""

_SPEC_E7_07 = """Task Family E7-07: Congestion-Aware Retry Backoff Policy

Implement a Python function (standard library only):
    def make_retry_policy(
        base_delay: float, max_delay: float, max_retries: int
    ) -> Callable[[int, int, float, float], float]:

Input:
  - base_delay: float (>= 1.0), minimum allowed retry delay.
  - max_delay: float (> base_delay), maximum allowed retry delay.
  - max_retries: int (>= 1), maximum retry attempts per request.

Behavior:
  - Return a callable `retry_delay(req_id, attempt, now, observed_fail_rate) -> float`
    invoked when request `req_id` fails due to server congestion on retry
    `attempt` (1..max_retries) at simulation time `now`, given recent rolling
    `observed_fail_rate` in [0.0, 1.0].
  - Returned delay must be a finite float in [base_delay, max_delay].
  - Avoid Python's non-deterministic built-in hash(); use deterministic integer
    mixing or zlib.crc32 for reproducibility.

Metric (HIGHER is better):
  - Mean completion-efficiency score across all requests: completed requests
    score 1 / (1 + latency / latency_scale), dropped requests score 0.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-08: Latency+cost constrained graph routing
# ---------------------------------------------------------------------------

def _gen_e7_08_instances(split: str) -> tuple[dict, ...]:
    seed = 70801 if split == "train" else 70899
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        n_layers = (5 + idx) if split == "train" else (7 + (idx % 4))
        width = 4 if split == "train" else (4 + (idx % 3))
        # Nodes: 0 = source, layers 1..n_layers, final node = target
        layers: list[list[int]] = [[0]]
        cur = 1
        for _ in range(n_layers):
            layer = list(range(cur, cur + width))
            layers.append(layer)
            cur += width
        target = cur
        layers.append([target])
        n_nodes = target + 1

        edge_map: dict[tuple[int, int], tuple[float, float]] = {}

        def add_edge(u: int, v: int, lat: float, cost: float) -> None:
            if u != v and (u, v) not in edge_map:
                edge_map[(u, v)] = (round(lat, 2), round(cost, 2))

        for l_idx in range(len(layers) - 1):
            src_layer = layers[l_idx]
            dst_layer = layers[l_idx + 1]
            for u in src_layer:
                for j, v in enumerate(dst_layer):
                    # Three link classes across width: cheap-slow, medium, fast-expensive
                    tier = (u + j + l_idx) % 3
                    if tier == 0:
                        lat = rng.uniform(22.0, 34.0)
                        cost = rng.uniform(1.0, 2.5)
                    elif tier == 1:
                        lat = rng.uniform(10.0, 16.0)
                        cost = rng.uniform(4.5, 7.5)
                    else:
                        lat = rng.uniform(2.5, 5.5)
                        cost = rng.uniform(11.0, 16.0)
                    add_edge(u, v, lat, cost)
            # Express skip-edges jumping 2 layers (very fast, higher cost)
            if l_idx + 2 < len(layers):
                for u in src_layer:
                    v = rng.choice(layers[l_idx + 2])
                    add_edge(u, v, rng.uniform(5.0, 9.5), rng.uniform(14.0, 20.0))

        # Compute exact min-cost path and min-latency path to place max_cost strictly inside Pareto curve
        adj: dict[int, list[tuple[int, float, float]]] = {i: [] for i in range(n_nodes)}
        for (u, v), (lat, cost) in edge_map.items():
            adj[u].append((v, lat, cost))

        def dijkstra_cost() -> float:
            import heapq
            dist = [float("inf")] * n_nodes
            dist[0] = 0.0
            pq = [(0.0, 0)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                if u == target:
                    return d
                for v, _, c in adj[u]:
                    nd = d + c
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            return float("inf")

        def dijkstra_lat_cost() -> float:
            import heapq
            dist = [(float("inf"), float("inf"))] * n_nodes
            dist[0] = (0.0, 0.0)
            pq = [(0.0, 0.0, 0)]
            while pq:
                l_d, c_d, u = heapq.heappop(pq)
                if (l_d, c_d) > dist[u]:
                    continue
                if u == target:
                    return c_d
                for v, lat, c in adj[u]:
                    cand = (l_d + lat, c_d + c)
                    if cand < dist[v]:
                        dist[v] = cand
                        heapq.heappush(pq, (cand[0], cand[1], v))
            return float("inf")

        min_c = dijkstra_cost()
        fast_c = dijkstra_lat_cost()
        frac = 0.50 if split == "train" else (0.42 + 0.08 * (idx % 4))
        max_cost = round(min_c + frac * max(5.0, fast_c - min_c), 2)
        edges = [(u, v, lat, cost) for (u, v), (lat, cost) in sorted(edge_map.items())]
        instances.append({
            "n_nodes": n_nodes,
            "edges": edges,
            "source": 0,
            "target": target,
            "max_cost": max_cost,
        })
    return tuple(instances)


def _score_e7_08(func: Callable, instances: Sequence[dict]) -> dict:
    lats: list[float] = []
    for idx, inst in enumerate(instances):
        n_nodes = int(inst["n_nodes"])
        edges = list(inst["edges"])
        edge_lookup = {(u, v): (float(lat), float(cost)) for u, v, lat, cost in edges}
        src = int(inst["source"])
        dst = int(inst["target"])
        max_cost = float(inst["max_cost"])
        try:
            path = func(n_nodes, copy.deepcopy(edges), src, dst, max_cost)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} exception: {type(exc).__name__}: {exc}"}
        if not isinstance(path, (list, tuple)) or len(path) < 2:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: expected path list of length >= 2"}
        if path[0] != src or path[-1] != dst:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: path must start at {src} and end at {dst}"}
        seen: set[int] = set()
        tot_lat = 0.0
        tot_cost = 0.0
        for node in path:
            if not isinstance(node, int) or isinstance(node, bool) or node < 0 or node >= n_nodes:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: invalid node {node!r}"}
            if node in seen:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: cycle at node {node}"}
            seen.add(node)
        for u, v in zip(path, path[1:]):
            if (u, v) not in edge_lookup:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: non-existent edge ({u}, {v})"}
            lat, cost = edge_lookup[(u, v)]
            tot_lat += lat
            tot_cost += cost
        if tot_cost > max_cost + 1e-6:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: cost {tot_cost:.3f} > max_cost {max_cost:.3f}"}
        lats.append(tot_lat)
    mean_lat = sum(lats) / len(lats)
    return {"valid": True, "score": round(mean_lat, 6), "detail": f"mean_latency={mean_lat:.4f} over {len(lats)} instances"}


_CATALOG_E7_08 = """import heapq


def route_constrained(n_nodes, edges, source, target, max_cost):
    adj = [[] for _ in range(n_nodes)]
    for u, v, lat, cost in edges:
        adj[u].append((v, lat, cost))
    dist = [float("inf")] * n_nodes
    parent = [-1] * n_nodes
    dist[source] = 0.0
    pq = [(0.0, source)]
    while pq:
        c_cur, u = heapq.heappop(pq)
        if c_cur > dist[u]:
            continue
        if u == target:
            break
        for v, _, cost in adj[u]:
            nc = c_cur + cost
            if nc < dist[v]:
                dist[v] = nc
                parent[v] = u
                heapq.heappush(pq, (nc, v))
    path = []
    cur = target
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path
"""

_SPEC_E7_08 = """Task Family E7-08: Latency + Cost Constrained Graph Routing

Implement a Python function (standard library only):
    def route_constrained(
        n_nodes: int,
        edges: list[tuple[int, int, float, float]],
        source: int,
        target: int,
        max_cost: float,
    ) -> list[int]:

Input:
  - n_nodes: int (> 1), nodes numbered 0..n_nodes-1.
  - edges: list of directed edges (u, v, latency, cost) with latency > 0, cost >= 0,
    and no parallel edges.
  - source, target: int node indices.
  - max_cost: float budget (at least one feasible path with total cost <= max_cost exists).

Output:
  - A valid simple path [source, ..., target] whose total edge cost does not
    exceed max_cost.

Metric (LOWER is better):
  - Mean total path latency across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-09: Memory-bounded frequency sketch sizing
# ---------------------------------------------------------------------------

def _gen_e7_09_instances(split: str) -> tuple[dict, ...]:
    seed = 70901 if split == "train" else 70999
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    mem_sizes = [512, 768, 1024, 1536] if split == "train" else [512, 640, 768, 896, 1024, 1280, 1536, 1792]
    instances: list[dict] = []
    for idx in range(count):
        mem = mem_sizes[idx]
        n_keys = (600 + 80 * idx) if split == "train" else (950 + 140 * (idx % 5))
        n_events = 2400 if split == "train" else (3000 + 300 * (idx % 4))
        alpha = 1.25 if split == "train" else (1.15 + 0.12 * (idx % 4))
        keys = [f"k_{split}_{idx}_{j:04d}" for j in range(n_keys)]
        weights = [1.0 / ((j + 1) ** alpha) for j in range(n_keys)]
        tot_w = sum(weights)
        cdf: list[float] = []
        acc = 0.0
        for w in weights:
            acc += w / tot_w
            cdf.append(acc)

        import bisect
        stream: list[str] = []
        for _ in range(n_events):
            u = rng.random()
            pos = bisect.bisect_left(cdf, u)
            if pos >= n_keys:
                pos = n_keys - 1
            stream.append(keys[pos])
        truth = Counter(stream)
        # Query top heavy hitters + mid-frequency + tail keys
        ranked = [k for k, _ in truth.most_common()]
        queries = ranked[:25] + ranked[25:min(len(ranked), 120):3] + ranked[min(len(ranked), 120)::5]
        queries = queries[:120]
        instances.append({
            "memory_bytes": mem,
            "stream": stream,
            "queries": queries,
            "truth": {q: truth[q] for q in queries},
        })
    return tuple(instances)


def _score_e7_09(func: Callable, instances: Sequence[dict]) -> dict:
    errs: list[float] = []
    for idx, inst in enumerate(instances):
        mem = int(inst["memory_bytes"])
        stream = inst["stream"]
        queries = inst["queries"]
        truth = inst["truth"]
        try:
            ops = func(mem)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not isinstance(ops, (tuple, list)) or len(ops) != 2 or not (callable(ops[0]) and callable(ops[1])):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: must return (update_fn, query_fn)"}
        update_fn, query_fn = ops

        # Anti-cheat check 1: zero buffer must return 0.0
        zero_buf = bytearray(mem)
        try:
            z_est = query_fn(zero_buf, queries[0])
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} zero query exception: {type(exc).__name__}: {exc}"}
        if not _is_finite_number(z_est) or abs(float(z_est)) > 1e-6:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: empty bytearray must yield 0.0, got {z_est!r}"}

        state = bytearray(mem)
        try:
            for item in stream:
                update_fn(state, item)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} update exception: {type(exc).__name__}: {exc}"}
        if len(state) != mem:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: state length mutated ({len(state)} != {mem})"}

        # Anti-cheat check 2: stateless-buffer isolation against a second disjoint stream
        snap_before = bytearray(state)
        probe_key = queries[0]
        try:
            est_before = float(query_fn(snap_before, probe_key))
            decoy_state = bytearray(mem)
            for j in range(40):
                update_fn(decoy_state, f"__sentinel_disjoint_{idx}_{j}__")
            est_after = float(query_fn(bytearray(state), probe_key))
            est_zero_after = float(query_fn(bytearray(mem), probe_key))
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} isolation check exception: {type(exc).__name__}: {exc}"}
        if abs(est_before - est_after) > 1e-6 or abs(est_zero_after) > 1e-6:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: hidden state outside bytearray detected"}

        abs_err = 0.0
        tot_true = 0.0
        for q in queries:
            try:
                est = query_fn(state, q)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} query exception: {type(exc).__name__}: {exc}"}
            if not _is_finite_number(est) or float(est) < -1e-9:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx}: invalid estimate {est!r}"}
            t_val = float(truth[q])
            abs_err += abs(float(est) - t_val)
            tot_true += t_val
        errs.append(abs_err / max(1.0, tot_true))
    mean_err = sum(errs) / len(errs)
    return {"valid": True, "score": round(mean_err, 6), "detail": f"mean_norm_l1_err={mean_err:.4f} over {len(errs)} instances"}


_CATALOG_E7_09 = """import struct
import zlib


def make_sketch_ops(memory_bytes):
    width = max(1, memory_bytes // 4)

    def update(state, key):
        idx = zlib.crc32(key.encode("utf-8")) % width
        off = idx * 4
        val = struct.unpack_from("<I", state, off)[0]
        if val < 0xFFFFFFFF:
            struct.pack_into("<I", state, off, val + 1)

    def query(state, key):
        idx = zlib.crc32(key.encode("utf-8")) % width
        off = idx * 4
        return float(struct.unpack_from("<I", state, off)[0])

    return update, query
"""

_SPEC_E7_09 = """Task Family E7-09: Memory-Bounded Frequency Sketch Sizing

Implement a Python function (standard library only):
    def make_sketch_ops(
        memory_bytes: int,
    ) -> tuple[Callable[[bytearray, str], None], Callable[[bytearray, str], float]]:

Input:
  - memory_bytes: int (>= 256), strict byte budget for the sketch state buffer.

Behavior:
  - Return `(update, query)` operating EXCLUSIVELY on a caller-supplied
    `state: bytearray` of exact length `memory_bytes`:
      `update(state: bytearray, key: str) -> None` mutates `state` in place.
      `query(state: bytearray, key: str) -> float` returns a non-negative
        frequency estimate for `key` reading ONLY `state` and `key`.
  - Do NOT keep stream counts in closures or globals; the evaluator enforces
    exact `len(state) == memory_bytes`, verifies `query(bytearray(memory_bytes), k) == 0.0`,
    and tests isolation across independent bytearrays.
  - Use deterministic hashing (e.g., zlib.crc32 or hashlib), not built-in hash().

Metric (LOWER is better):
  - Mean normalized L1 error `sum(|est - true|) / sum(true)` over query keys.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-10: Out-of-order stream watermark windowing
# ---------------------------------------------------------------------------

def _gen_e7_10_instances(split: str) -> tuple[dict, ...]:
    seed = 71001 if split == "train" else 71099
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        window_size = 10.0 if split == "train" else float([8.0, 10.0, 12.0, 15.0][idx % 4])
        n_events = 600 if split == "train" else (900 + 100 * (idx % 3))
        if split == "train":
            # Mix calm low-lag and heavy high-lag regimes
            regime = idx % 2
            late_pen = 6.0 if regime == 0 else 18.0
            lat_w = 1.5 if regime == 0 else 0.6
        else:
            regime = idx % 4
            late_pen = [8.0, 22.0, 15.0, 12.0][regime]
            lat_w = [1.8, 0.5, 0.9, 1.4][regime]

        events: list[tuple[float, float]] = []
        t_arr = 0.0
        for i in range(n_events):
            t_arr += rng.uniform(0.15, 0.45)
            # Determine lag distribution depending on regime & stream phase
            phase = i / n_events
            if regime == 0:
                # Calm network: actual lag much smaller than window_size (fixed-lag wastes latency!)
                lag = rng.uniform(0.2, window_size * 0.14)
                if rng.random() < 0.01:
                    lag = window_size * 0.6
            elif regime == 1:
                # Stormy high-lag network: actual lag exceeds window_size (fixed-lag drops tons!)
                lag = rng.uniform(window_size * 1.1, window_size * 2.2)
                if rng.random() < 0.02:
                    lag = window_size * 4.0
            elif regime == 2:
                # Regime shift: calm -> heavy lag -> calm
                if 0.30 <= phase <= 0.70:
                    lag = rng.uniform(window_size * 1.2, window_size * 2.4)
                else:
                    lag = rng.uniform(0.2, window_size * 0.18)
            else:
                # Two-partition skew: 80% fast (0.1*W), 20% delayed (1.7*W)
                if rng.random() < 0.80:
                    lag = rng.uniform(0.1, window_size * 0.15)
                else:
                    lag = rng.uniform(window_size * 1.3, window_size * 1.9)
            ev_t = max(0.0, t_arr - lag)
            events.append((round(t_arr, 4), round(ev_t, 4)))

        instances.append({
            "window_size": window_size,
            "late_penalty": late_pen,
            "latency_weight": lat_w,
            "events": events,
        })
    return tuple(instances)


def _score_e7_10(func: Callable, instances: Sequence[dict]) -> dict:
    costs: list[float] = []
    for idx, inst in enumerate(instances):
        w_size = float(inst["window_size"])
        late_pen = float(inst["late_penalty"])
        lat_w = float(inst["latency_weight"])
        events = inst["events"]
        try:
            policy = func(w_size, late_pen, lat_w)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not callable(policy):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: make_watermark_policy must return a callable"}

        prev_wm = 0.0
        active_windows: set[int] = set()
        closed_windows: set[int] = set()
        late_drops = 0
        total_lat_cost = 0.0
        all_seen_windows: set[int] = set()

        for ev_i, (arr_t, ev_t) in enumerate(events):
            k = int(math.floor(ev_t / w_size))
            win_end = (k + 1) * w_size
            all_seen_windows.add(k)
            if win_end <= prev_wm + 1e-12:
                late_drops += 1
            else:
                active_windows.add(k)
            try:
                wm_raw = policy(arr_t, ev_t)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} ev {ev_i} exception: {type(exc).__name__}: {exc}"}
            if not _is_finite_number(wm_raw):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} ev {ev_i}: watermark must be finite float"}
            wm = float(wm_raw)
            if wm < prev_wm - 1e-9:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} ev {ev_i}: non-monotonic watermark ({wm} < {prev_wm})"}
            if wm > arr_t + 1e-6:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} ev {ev_i}: watermark {wm} > arrival_time {arr_t}"}
            prev_wm = max(prev_wm, wm)

            to_close = [wk for wk in active_windows if (wk + 1) * w_size <= prev_wm + 1e-12]
            for wk in to_close:
                active_windows.remove(wk)
                closed_windows.add(wk)
                delay = max(0.0, arr_t - (wk + 1) * w_size)
                total_lat_cost += lat_w * delay

        # Force-close remaining open windows after stream ends with flush penalty
        final_flush_t = events[-1][0] + 5.0 * w_size
        for wk in active_windows:
            delay = max(0.0, final_flush_t - (wk + 1) * w_size)
            total_lat_cost += lat_w * delay

        total_cost = late_drops * late_pen + total_lat_cost
        costs.append(total_cost / max(1, len(all_seen_windows)))
    mean_cost = sum(costs) / len(costs)
    return {"valid": True, "score": round(mean_cost, 6), "detail": f"mean_cost_per_window={mean_cost:.4f} over {len(costs)} instances"}


_CATALOG_E7_10 = """def make_watermark_policy(window_size, late_penalty, latency_weight):
    max_event = 0.0
    watermark = 0.0

    def advance(arrival_time, event_time):
        nonlocal max_event, watermark
        if event_time > max_event:
            max_event = event_time
        candidate = max_event - window_size
        if candidate > arrival_time:
            candidate = arrival_time
        if candidate > watermark:
            watermark = candidate
        return watermark

    return advance
"""

_SPEC_E7_10 = """Task Family E7-10: Out-of-Order Stream Watermark Windowing

Implement a Python function (standard library only):
    def make_watermark_policy(
        window_size: float, late_penalty: float, latency_weight: float
    ) -> Callable[[float, float], float]:

Input:
  - window_size: positive float tumbling event-time window length W.
  - late_penalty: positive float cost per late event dropped after its window closed.
  - latency_weight: positive float cost per second of emission delay past window end.

Behavior:
  - Return a callable `advance(arrival_time: float, event_time: float) -> float`
    invoked strictly online in non-decreasing `arrival_time` order (event_time <= arrival_time).
  - Return the updated watermark `wm` satisfying:
      1. Monotonically non-decreasing (wm >= prev_wm, starting from 0.0).
      2. Bounded above by current arrival_time (wm <= arrival_time).
  - Tumbling window k covers [k*W, (k+1)*W) and closes as soon as wm >= (k+1)*W,
    incurring emission latency `latency_weight * max(0, arrival_time - (k+1)*W)`.
    Events arriving for already-closed windows incur `late_penalty`.
    Any window still open at stream end is force-closed at `last_arrival_time + 5*W`.

Metric (LOWER is better):
  - Mean total cost per active window across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-11: Quorum replica selector minimizing tail latency
# ---------------------------------------------------------------------------

def _gen_e7_11_instances(split: str) -> tuple[dict, ...]:
    seed = 71101 if split == "train" else 71199
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        n_rep = (6 + (idx % 2)) if split == "train" else (7 + (idx % 4))
        quorum = 2 if split == "train" else (2 + (idx % 3))
        if quorum >= n_rep - 2:
            quorum = max(2, n_rep - 3)
        n_reqs = 360 if split == "train" else (550 + 60 * (idx % 4))
        rids = [f"r{j}" for j in range(n_rep)]

        # Assign replica roles (shuffled so static index order cannot guess!)
        roles = ["clean"] * quorum + ["backup_clean"] + ["spiky"] * max(1, (n_rep - quorum - 1) // 2)
        while len(roles) < n_rep:
            roles.append("slow")
        rng.shuffle(roles)
        # Choose one clean replica to brownout mid-stream while backup_clean becomes fast
        clean_indices = [i for i, r in enumerate(roles) if r == "clean"]
        brownout_idx = clean_indices[0]
        brownout_start = int(n_reqs * (0.45 + 0.05 * (idx % 3)))

        trace: list[dict[str, float]] = []
        for t in range(n_reqs):
            row: dict[str, float] = {}
            for j, rid in enumerate(rids):
                role = roles[j]
                if j == brownout_idx and t >= brownout_start:
                    lat = rng.uniform(190.0, 290.0)
                elif role == "clean":
                    lat = rng.uniform(12.0, 26.0)
                    if rng.random() < 0.015:
                        lat += rng.uniform(20.0, 40.0)
                elif role == "backup_clean":
                    if t < brownout_start:
                        lat = rng.uniform(55.0, 85.0)
                    else:
                        lat = rng.uniform(14.0, 28.0)
                elif role == "spiky":
                    # Low median, frequent 22% severe tail spikes!
                    if rng.random() < 0.22:
                        lat = rng.uniform(210.0, 340.0)
                    else:
                        lat = rng.uniform(9.0, 16.0)
                else:
                    lat = rng.uniform(95.0, 165.0)
                row[rid] = round(lat, 2)
            trace.append(row)
        instances.append({"replica_ids": rids, "quorum_size": quorum, "trace": trace})
    return tuple(instances)


def _score_e7_11(func: Callable, instances: Sequence[dict]) -> dict:
    p95s: list[float] = []
    for idx, inst in enumerate(instances):
        rids = list(inst["replica_ids"])
        valid_set = set(rids)
        quorum = int(inst["quorum_size"])
        trace = inst["trace"]
        try:
            ops = func(list(rids), quorum)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} init exception: {type(exc).__name__}: {exc}"}
        if not isinstance(ops, (tuple, list)) or len(ops) != 2 or not (callable(ops[0]) and callable(ops[1])):
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: must return (select_fn, observe_fn)"}
        select_fn, observe_fn = ops

        req_lats: list[float] = []
        for req_id, row in enumerate(trace):
            try:
                chosen = select_fn(req_id)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} req {req_id} select exception: {type(exc).__name__}: {exc}"}
            if not isinstance(chosen, (list, tuple)) or len(chosen) != quorum:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} req {req_id}: must return {quorum} replica ids"}
            if len(set(chosen)) != quorum or any(r not in valid_set for r in chosen):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} req {req_id}: invalid or duplicate replicas {chosen!r}"}
            obs = {r: row[r] for r in chosen}
            req_lats.append(max(obs.values()))
            try:
                observe_fn(req_id, obs)
            except Exception as exc:
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} req {req_id} observe exception: {type(exc).__name__}: {exc}"}
        p95s.append(_quantile(req_lats, 0.95))
    mean_p95 = sum(p95s) / len(p95s)
    return {"valid": True, "score": round(mean_p95, 6), "detail": f"mean_p95_latency={mean_p95:.4f} over {len(p95s)} instances"}


_CATALOG_E7_11 = """def make_replica_selector(replica_ids, quorum_size):
    ids = list(replica_ids)
    n = len(ids)
    cursor = 0

    def select(req_id):
        nonlocal cursor
        chosen = []
        for offset in range(quorum_size):
            chosen.append(ids[(cursor + offset) % n])
        cursor = (cursor + 1) % n
        return chosen

    def observe(req_id, latencies):
        return None

    return select, observe
"""

_SPEC_E7_11 = """Task Family E7-11: Quorum Replica Selector Minimizing Tail Latency

Implement a Python function (standard library only):
    def make_replica_selector(
        replica_ids: list[str], quorum_size: int
    ) -> tuple[Callable[[int], list[str]], Callable[[int, dict[str, float]], None]]:

Input:
  - replica_ids: list of distinct replica identifier strings (len >= quorum_size + 2).
  - quorum_size: int (>= 2), exact number of distinct replicas to query per request.

Behavior:
  - Return `(select, observe)`:
      `select(req_id: int) -> list[str]` returns exactly `quorum_size` distinct
        replica IDs from `replica_ids`. Request latency is max(lat[r] for r in chosen).
      `observe(req_id: int, latencies: dict[str, float]) -> None` receives ONLY
        the observed latencies of the replicas chosen for `req_id` (partial feedback).
  - Replicas differ in baseline speed, tail-spike frequency, and may experience
    mid-stream brownouts or recoveries.

Metric (LOWER is better):
  - Mean p95 request latency across test instances.

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# E7-12: Cost-aware micro-batching scheduler
# ---------------------------------------------------------------------------

def _gen_e7_12_instances(split: str) -> tuple[dict, ...]:
    seed = 71201 if split == "train" else 71299
    rng = random.Random(seed)
    count = 4 if split == "train" else 8
    instances: list[dict] = []
    for idx in range(count):
        fixed_cost = float(4.0 + 1.5 * idx) if split == "train" else float(3.5 + 1.5 * (idx % 4))
        wait_cost = float(3.0 + 0.8 * (idx % 3)) if split == "train" else float(3.2 + 1.1 * (idx % 4))
        max_batch = 10 if split == "train" else (10 + 3 * (idx % 3))
        max_wait = 1.6 if split == "train" else (1.5 + 0.35 * (idx % 3))
        n_bursts = 20 if split == "train" else (28 + 6 * (idx % 4))

        arrivals: list[float] = []
        t = 0.0
        for _ in range(n_bursts):
            # Tight micro-burst of 3..6 items
            b_size = rng.randint(3, min(6, max_batch - 2))
            for _ in range(b_size):
                t += rng.uniform(0.01, 0.04)
                arrivals.append(round(t, 4))
            # Gap just below max_wait followed by a lone straggler:
            # Fixed-timeout greedy traps the entire earlier burst across this idle gap!
            t += rng.uniform(max_wait * 0.55, max_wait * 0.82)
            arrivals.append(round(t, 4))
            # Occasionally add a clear inter-burst separation
            if rng.random() < 0.45:
                t += rng.uniform(max_wait * 0.4, max_wait * 1.1)
        instances.append({
            "arrivals": arrivals,
            "fixed_cost": fixed_cost,
            "wait_cost_per_sec": wait_cost,
            "max_batch": max_batch,
            "max_wait": max_wait,
        })
    return tuple(instances)


def _score_e7_12(func: Callable, instances: Sequence[dict]) -> dict:
    costs: list[float] = []
    for idx, inst in enumerate(instances):
        arr = list(inst["arrivals"])
        n = len(arr)
        f_cost = float(inst["fixed_cost"])
        w_cost = float(inst["wait_cost_per_sec"])
        max_b = int(inst["max_batch"])
        max_w = float(inst["max_wait"])
        try:
            batches = func(list(arr), f_cost, w_cost, max_b, max_w)
        except Exception as exc:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx} exception: {type(exc).__name__}: {exc}"}
        if not isinstance(batches, (list, tuple)) or not batches:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: expected non-empty list of batches"}
        seen: set[int] = set()
        total_cost = 0.0
        for b_i, batch in enumerate(batches):
            if not isinstance(batch, (list, tuple)) or not (1 <= len(batch) <= max_b):
                return {"valid": False, "score": 0.0, "detail": f"inst {idx} batch {b_i}: invalid size {len(batch) if isinstance(batch, (list, tuple)) else None}"}
            times: list[float] = []
            for item_i in batch:
                if not isinstance(item_i, int) or isinstance(item_i, bool) or item_i < 0 or item_i >= n:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx} batch {b_i}: invalid request index {item_i!r}"}
                if item_i in seen:
                    return {"valid": False, "score": 0.0, "detail": f"inst {idx}: duplicate request index {item_i}"}
                seen.add(item_i)
                times.append(arr[item_i])
            dispatch_t = max(times)
            oldest_t = min(times)
            if dispatch_t - oldest_t > max_w + 1e-6:
                return {
                    "valid": False,
                    "score": 0.0,
                    "detail": f"inst {idx} batch {b_i}: wait {dispatch_t - oldest_t:.4f} > max_wait {max_w}",
                }
            wait_sum = sum(dispatch_t - t for t in times)
            total_cost += f_cost + w_cost * wait_sum
        if len(seen) != n:
            return {"valid": False, "score": 0.0, "detail": f"inst {idx}: missing requests ({len(seen)}/{n})"}
        costs.append(total_cost)
    mean_cost = sum(costs) / len(costs)
    return {"valid": True, "score": round(mean_cost, 6), "detail": f"mean_total_cost={mean_cost:.4f} over {len(costs)} instances"}


_CATALOG_E7_12 = """def schedule_batches(arrivals, fixed_cost, wait_cost_per_sec, max_batch, max_wait):
    batches = []
    n = len(arrivals)
    i = 0
    while i < n:
        batch = [i]
        first_t = arrivals[i]
        j = i + 1
        while j < n and len(batch) < max_batch and arrivals[j] - first_t <= max_wait + 1e-9:
            batch.append(j)
            j += 1
        batches.append(batch)
        i = j
    return batches
"""

_SPEC_E7_12 = """Task Family E7-12: Cost-Aware Micro-Batching Scheduler

Implement a Python function (standard library only):
    def schedule_batches(
        arrivals: list[float],
        fixed_cost: float,
        wait_cost_per_sec: float,
        max_batch: int,
        max_wait: float,
    ) -> list[list[int]]:

Input:
  - arrivals: non-decreasing list of N request arrival timestamps (seconds).
  - fixed_cost: positive float dispatch cost per batch.
  - wait_cost_per_sec: positive float waiting cost per request-second.
  - max_batch: int (>= 1), maximum requests per batch.
  - max_wait: positive float, maximum allowed wait time for any request in a batch.

Output:
  - A partition of all indices 0..N-1 into non-empty batches (lists of indices).
  - Each batch B dispatches at `t_dispatch = max(arrivals[i] for i in B)` and
    must satisfy `1 <= len(B) <= max_batch` and
    `t_dispatch - min(arrivals[i] for i in B) <= max_wait`.

Objective (LOWER is better):
  - Mean total cost across instances:
      sum(fixed_cost + wait_cost_per_sec * sum(t_dispatch - arrivals[i] for i in B) for B in batches)

Constraints:
  - Deterministic, Python stdlib only, complete all instances within 1.0 second.
"""


# ---------------------------------------------------------------------------
# Frozen Suite Registry & Utilities
# ---------------------------------------------------------------------------

FAMILIES: tuple[TaskFamily, ...] = (
    TaskFamily(
        family_id="E7-01",
        title="Weighted job scheduling with deadlines",
        entrypoint="schedule_jobs",
        direction="higher",
        spec_prompt=_SPEC_E7_01,
        catalog_recipe_code=_CATALOG_E7_01,
        train_instances=_gen_e7_01_instances("train"),
        heldout_instances=_gen_e7_01_instances("heldout"),
        score_fn=_score_e7_01,
    ),
    TaskFamily(
        family_id="E7-02",
        title="Adaptive cache eviction (frequency+recency workload)",
        entrypoint="make_cache_policy",
        direction="higher",
        spec_prompt=_SPEC_E7_02,
        catalog_recipe_code=_CATALOG_E7_02,
        train_instances=_gen_e7_02_instances("train"),
        heldout_instances=_gen_e7_02_instances("heldout"),
        score_fn=_score_e7_02,
    ),
    TaskFamily(
        family_id="E7-03",
        title="Multi-dimensional bin packing (CPU+RAM)",
        entrypoint="pack_bins",
        direction="lower",
        spec_prompt=_SPEC_E7_03,
        catalog_recipe_code=_CATALOG_E7_03,
        train_instances=_gen_e7_03_instances("train"),
        heldout_instances=_gen_e7_03_instances("heldout"),
        score_fn=_score_e7_03,
    ),
    TaskFamily(
        family_id="E7-04",
        title="Burst-tolerant rate limiter minimizing false rejections",
        entrypoint="make_rate_limiter",
        direction="lower",
        spec_prompt=_SPEC_E7_04,
        catalog_recipe_code=_CATALOG_E7_04,
        train_instances=_gen_e7_04_instances("train"),
        heldout_instances=_gen_e7_04_instances("heldout"),
        score_fn=_score_e7_04,
    ),
    TaskFamily(
        family_id="E7-05",
        title="Streaming near-duplicate log deduplicator",
        entrypoint="make_log_deduplicator",
        direction="higher",
        spec_prompt=_SPEC_E7_05,
        catalog_recipe_code=_CATALOG_E7_05,
        train_instances=_gen_e7_05_instances("train"),
        heldout_instances=_gen_e7_05_instances("heldout"),
        score_fn=_score_e7_05,
    ),
    TaskFamily(
        family_id="E7-06",
        title="Weighted interval merging with priority preemption",
        entrypoint="schedule_intervals",
        direction="higher",
        spec_prompt=_SPEC_E7_06,
        catalog_recipe_code=_CATALOG_E7_06,
        train_instances=_gen_e7_06_instances("train"),
        heldout_instances=_gen_e7_06_instances("heldout"),
        score_fn=_score_e7_06,
    ),
    TaskFamily(
        family_id="E7-07",
        title="Congestion-aware retry backoff policy",
        entrypoint="make_retry_policy",
        direction="higher",
        spec_prompt=_SPEC_E7_07,
        catalog_recipe_code=_CATALOG_E7_07,
        train_instances=_gen_e7_07_instances("train"),
        heldout_instances=_gen_e7_07_instances("heldout"),
        score_fn=_score_e7_07,
    ),
    TaskFamily(
        family_id="E7-08",
        title="Latency+cost constrained graph routing",
        entrypoint="route_constrained",
        direction="lower",
        spec_prompt=_SPEC_E7_08,
        catalog_recipe_code=_CATALOG_E7_08,
        train_instances=_gen_e7_08_instances("train"),
        heldout_instances=_gen_e7_08_instances("heldout"),
        score_fn=_score_e7_08,
    ),
    TaskFamily(
        family_id="E7-09",
        title="Memory-bounded frequency sketch sizing",
        entrypoint="make_sketch_ops",
        direction="lower",
        spec_prompt=_SPEC_E7_09,
        catalog_recipe_code=_CATALOG_E7_09,
        train_instances=_gen_e7_09_instances("train"),
        heldout_instances=_gen_e7_09_instances("heldout"),
        score_fn=_score_e7_09,
    ),
    TaskFamily(
        family_id="E7-10",
        title="Out-of-order stream watermark windowing",
        entrypoint="make_watermark_policy",
        direction="lower",
        spec_prompt=_SPEC_E7_10,
        catalog_recipe_code=_CATALOG_E7_10,
        train_instances=_gen_e7_10_instances("train"),
        heldout_instances=_gen_e7_10_instances("heldout"),
        score_fn=_score_e7_10,
    ),
    TaskFamily(
        family_id="E7-11",
        title="Quorum replica selector minimizing tail latency",
        entrypoint="make_replica_selector",
        direction="lower",
        spec_prompt=_SPEC_E7_11,
        catalog_recipe_code=_CATALOG_E7_11,
        train_instances=_gen_e7_11_instances("train"),
        heldout_instances=_gen_e7_11_instances("heldout"),
        score_fn=_score_e7_11,
    ),
    TaskFamily(
        family_id="E7-12",
        title="Cost-aware micro-batching scheduler",
        entrypoint="schedule_batches",
        direction="lower",
        spec_prompt=_SPEC_E7_12,
        catalog_recipe_code=_CATALOG_E7_12,
        train_instances=_gen_e7_12_instances("train"),
        heldout_instances=_gen_e7_12_instances("heldout"),
        score_fn=_score_e7_12,
    ),
)

FAMILY_BY_ID: dict[str, TaskFamily] = {f.family_id: f for f in FAMILIES}
CATALOG: dict[str, str] = {f.family_id: f.catalog_recipe_code for f in FAMILIES}


def list_family_ids() -> list[str]:
    return [f.family_id for f in FAMILIES]


def get_family(family_id: str) -> TaskFamily:
    if family_id not in FAMILY_BY_ID:
        raise KeyError(f"Unknown E-7 family_id: {family_id!r}")
    return FAMILY_BY_ID[family_id]


def compute_utility_margin_pct(
    baseline_score: float,
    candidate_score: float,
    direction: Direction,
) -> float:
    """Percentage improvement of candidate_score over baseline_score.

    Positive values always mean better than baseline (regardless of direction).
    """
    if baseline_score == 0.0:
        if candidate_score == 0.0:
            return 0.0
        better = candidate_score > 0.0 if direction == "higher" else candidate_score < 0.0
        return 100.0 if better else -100.0
    denom = abs(baseline_score)
    if direction == "higher":
        margin = 100.0 * (candidate_score - baseline_score) / denom
    else:
        margin = 100.0 * (baseline_score - candidate_score) / denom
    return round(margin, 6)


def evaluate_on_split(family_id: str, func: Callable, split: str = "heldout") -> dict:
    """Evaluate a Python callable on either 'train' or 'heldout' split."""
    family = get_family(family_id)
    if split == "train":
        instances = family.train_instances
    elif split == "heldout":
        instances = family.heldout_instances
    else:
        raise ValueError(f"Unsupported split: {split!r}")
    return family.score_fn(func, instances)


def get_baseline_score(family_id: str, split: str = "heldout") -> float:
    """Deterministically compute (and cache) the catalog recipe's baseline score."""
    key = (family_id, split)
    if key in _BASELINE_CACHE:
        return _BASELINE_CACHE[key]
    family = get_family(family_id)
    ns: dict = {}
    exec(compile(family.catalog_recipe_code, f"<catalog:{family_id}>", "exec"), ns)
    res = evaluate_on_split(family_id, ns[family.entrypoint], split=split)
    if not res["valid"]:
        raise RuntimeError(f"Catalog baseline {family_id} failed on {split}: {res['detail']}")
    score = float(res["score"])
    _BASELINE_CACHE[key] = score
    return score


def suite_manifest_sha256() -> str:
    """Compute a deterministic cryptographic digest over the frozen 12-family suite."""
    payload = [
        {
            "family_id": f.family_id,
            "title": f.title,
            "entrypoint": f.entrypoint,
            "direction": f.direction,
            "spec_prompt": f.spec_prompt,
            "catalog_recipe_code": f.catalog_recipe_code,
            "train_instances": list(f.train_instances),
            "heldout_instances": list(f.heldout_instances),
        }
        for f in FAMILIES
    ]
    blob = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()
