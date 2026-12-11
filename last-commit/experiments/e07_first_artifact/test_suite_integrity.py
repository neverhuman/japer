"""Integrity test suite for the frozen E-7 (First-Artifact Test) benchmark.

Proves:
  1. All 12 families (E7-01..E7-12) have valid specs, 4 train + 8 heldout
     instances, deterministic manifest digest, and < 1.0s evaluation time.
  2. All 12 closed-catalog baseline recipes pass delivered=True, score
     min_ast_distance == 0.0 (novel=False), utility_margin_pct == 0.0,
     utility_pass=False, joint_pass=False.
  3. Alpha-renaming, docstring/comment edits, type annotations, and numeric
     constant tweaks on a catalog recipe still yield min_ast_distance == 0.0.
  4. An improved principled reference algorithm achieves delivered=True,
     novel=True (min_ast_distance >= 0.25 vs ALL 12 catalog recipes),
     utility_margin_pct >= 10.0, and joint_pass=True on EVERY family.
  5. Cryptographic forbidden-feedback barrier writes the SHA-256 pre-eval
     commitment to commit_ledger.jsonl strictly BEFORE evaluate_committed runs,
     and handles invalid syntax, infinite loops, wrong outputs, constraint
     violations, noisy stdout, and anti-cheat violations cleanly.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import pytest

# Allow running pytest directly on this file regardless of working directory.
_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import barrier  # noqa: E402
import novelty  # noqa: E402
import suite  # noqa: E402


# ---------------------------------------------------------------------------
# 12 Improved Reference Heuristics (kept strictly outside suite.CATALOG!)
# ---------------------------------------------------------------------------

IMPROVED_REFERENCES: dict[str, str] = {
    # E7-01: Exact deadline-ordered 0/1 dynamic programming with parent backtrack
    "E7-01": """def schedule_jobs(jobs):
    if not jobs:
        return []
    ordered = sorted(jobs, key=lambda j: (j["deadline"], j["duration"], j["id"]))
    max_d = max(int(j["deadline"]) for j in ordered)
    dp = [0.0] * (max_d + 1)
    choice = [None] * (max_d + 1)
    for idx, job in enumerate(ordered):
        dur = int(job["duration"])
        dl = int(job["deadline"])
        wt = float(job["weight"])
        if dur > dl:
            continue
        for t in range(dl, dur - 1, -1):
            cand = dp[t - dur] + wt
            if cand > dp[t] + 1e-12:
                dp[t] = cand
                choice[t] = (idx, t - dur, choice[t - dur])
    best_t = 0
    for t in range(1, max_d + 1):
        if dp[t] > dp[best_t]:
            best_t = t
    picked = []
    node = choice[best_t]
    while node is not None:
        j_idx, _, prev = node
        picked.append(ordered[j_idx])
        node = prev
    picked.sort(key=lambda j: (j["deadline"], j["id"]))
    return [j["id"] for j in picked]
""",
    # E7-02: Scan-resistant Segmented LRU (probation + protected) with decaying frequency
    "E7-02": """from collections import OrderedDict


def make_cache_policy(capacity):
    prot_cap = max(1, (capacity * 3) // 4)
    prob_cap = max(1, capacity - prot_cap)
    probation = OrderedDict()
    protected = OrderedDict()
    freq = {}
    ops = 0

    def decay_freq():
        for k in list(freq.keys()):
            nv = freq[k] >> 1
            if nv <= 0:
                del freq[k]
            else:
                freq[k] = nv

    def access(key):
        nonlocal ops
        ops += 1
        if ops % (capacity * 16) == 0:
            decay_freq()
        freq[key] = freq.get(key, 0) + 1
        if key in protected:
            protected.move_to_end(key)
            return None
        if key in probation:
            del probation[key]
            protected[key] = True
            if len(protected) > prot_cap:
                demoted, _ = protected.popitem(last=False)
                probation[demoted] = True
            return None

        evicted = None
        if len(probation) + len(protected) >= capacity:
            if probation:
                # Among oldest probation candidates, evict the lowest-frequency one
                sample_k = min(4, len(probation))
                cands = []
                for idx, k in enumerate(probation):
                    cands.append((freq.get(k, 0), idx, k))
                    if idx + 1 >= sample_k:
                        break
                _, _, victim = min(cands)
                del probation[victim]
                evicted = victim
            else:
                evicted, _ = protected.popitem(last=False)

        if freq[key] >= 2 and len(protected) < prot_cap:
            protected[key] = True
        else:
            probation[key] = True
            while len(probation) > prob_cap and len(protected) < prot_cap:
                prom, _ = probation.popitem(last=True)
                protected[prom] = True
        return evicted

    return access
""",
    # E7-03: Normalized Dot-Product & Residual-Balance Best-Fit Decreasing
    "E7-03": """def pack_bins(items, bin_cpu, bin_ram):
    if not items:
        return []
    inv_c = 1.0 / bin_cpu
    inv_r = 1.0 / bin_ram
    tot_c = sum(it["cpu"] * inv_c for it in items)
    tot_r = sum(it["ram"] * inv_r for it in items)
    w_c = tot_c / (tot_c + tot_r) if (tot_c + tot_r) > 0 else 0.5
    w_r = 1.0 - w_c

    def rank_key(it):
        nc = it["cpu"] * inv_c
        nr = it["ram"] * inv_r
        return (max(nc, nr), w_c * nc + w_r * nr, nc + nr, it["id"])

    ordered = sorted(items, key=rank_key, reverse=True)
    bins = []
    rem = []  # (rem_c, rem_r)

    for it in ordered:
        c = it["cpu"]
        r = it["ram"]
        nc = c * inv_c
        nr = r * inv_r
        best_idx = -1
        best_score = -1e18
        for idx, (rc, rr) in enumerate(rem):
            if c <= rc + 1e-9 and r <= rr + 1e-9:
                nrc = rc * inv_c
                nrr = rr * inv_r
                # Dot-product alignment minus post-placement residual imbalance
                dot = nc * nrc + nr * nrr
                after_c = nrc - nc
                after_r = nrr - nr
                imbalance = abs(after_c - after_r)
                tightness = 1.0 - (after_c + after_r) * 0.5
                score = 2.5 * dot + 1.2 * tightness - 0.9 * imbalance
                if score > best_score:
                    best_score = score
                    best_idx = idx
        if best_idx >= 0:
            bins[best_idx].append(it["id"])
            rc, rr = rem[best_idx]
            rem[best_idx] = (rc - c, rr - r)
        else:
            bins.append([it["id"]])
            rem.append((bin_cpu - c, bin_ram - r))
    return bins
""",
    # E7-04: Per-client fair-share sliding window + burst reserve + exact global cap guard
    "E7-04": """from collections import deque


def make_rate_limiter(sustained_rate, burst_cap, window_s):
    global_cap = sustained_rate * window_s + burst_cap - 1e-5
    global_win = deque()
    global_used = 0.0
    client_seen = {}
    client_acc = {}

    def prune_queue(q, used, cutoff):
        while q and q[0][0] <= cutoff + 1e-12:
            _, old_c = q.popleft()
            used -= old_c
        return max(0.0, used)

    def allow(timestamp, client_id, cost):
        nonlocal global_used
        cutoff = timestamp - window_s
        global_used = prune_queue(global_win, global_used, cutoff)

        # Track client request rate (all attempts, accepted or rejected) to detect flooders
        cq_seen = client_seen.get(client_id)
        if cq_seen is None:
            cq_seen = [deque(), 0.0]
            client_seen[client_id] = cq_seen
        cq_seen[1] = prune_queue(cq_seen[0], cq_seen[1], cutoff)
        cq_seen[0].append((timestamp, cost))
        cq_seen[1] += cost

        cq_acc = client_acc.get(client_id)
        if cq_acc is None:
            cq_acc = [deque(), 0.0]
            client_acc[client_id] = cq_acc
        cq_acc[1] = prune_queue(cq_acc[0], cq_acc[1], cutoff)

        # Hard global sliding-window safety invariant
        if global_used + cost > global_cap:
            return False

        # Estimate active client count and per-client fair window budget
        active = 0
        for q, u in client_seen.values():
            if q and q[-1][0] > cutoff:
                active += 1
        active = max(1, active)
        fair_share = max(cost * 1.5, (sustained_rate * window_s) / active)

        # Heavy-hitter / flooder detection: client sending far above fair share
        is_flooder = cq_seen[1] > max(fair_share * 2.2, burst_cap * 0.9)
        if is_flooder:
            # Reserve 65% of global capacity for low-rate bursty benign traffic
            if global_used + cost > global_cap * 0.35:
                return False
            if cq_acc[1] + cost > fair_share * 0.55:
                return False
        else:
            # Benign client gets burst tolerance up to 3x fair share while global cap permits
            if cq_acc[1] + cost > max(fair_share * 3.5, burst_cap):
                return False

        global_win.append((timestamp, cost))
        global_used += cost
        cq_acc[0].append((timestamp, cost))
        cq_acc[1] += cost
        return True

    return allow
""",
    # E7-05: Structural log template normalization (UUID/IP/hex/timestamp/kv/num masking) + sliding Counter
    "E7-05": """import re
from collections import Counter, deque


def make_log_deduplicator(window_size):
    re_iso = re.compile(r"\\d{4}-\\d{2}-\\d{2}[tT ]\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?[zZ]?")
    re_epoch = re.compile(r"\\[\\d{9,}(?:\\.\\d+)?\\]")
    re_uuid = re.compile(r"\\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}(?:-[0-9a-f]{4}-[0-9a-f]{12})?\\b", re.I)
    re_ip = re.compile(r"\\b\\d{1,3}(?:\\.\\d{1,3}){3}(?::\\d+)?\\b")
    re_hex = re.compile(r"\\b0x[0-9a-f]+\\b|\\b[0-9a-f]{8,}\\b", re.I)
    re_kv_dyn = re.compile(r"\\b([a-z_][a-z0-9_]*)=([^\\s\\]]+)", re.I)
    re_num_suffix = re.compile(r"\\b([a-z][a-z0-9_-]*?)[_-]\\d+\\b", re.I)
    re_num = re.compile(r"\\b\\d+(?:\\.\\d+)?(?:%|ms|s|mb|kb|gb)?\\b", re.I)

    def normalize(line):
        s = line.strip().lower()
        s = re_iso.sub("<ts>", s)
        s = re_epoch.sub("[<ts>]", s)
        s = re_uuid.sub("<uuid>", s)
        s = re_ip.sub("<ip>", s)
        s = re_hex.sub("<hex>", s)

        def mask_kv(m):
            k = m.group(1)
            v = m.group(2)
            if any(ch.isdigit() for ch in v) or v.startswith("tr_") or v.startswith("<"):
                return f"{k}=<val>"
            return f"{k}={v}"

        s = re_kv_dyn.sub(mask_kv, s)
        s = re_num_suffix.sub(r"\\1-<n>", s)
        s = re_num.sub("<n>", s)
        return " ".join(s.split())

    window = deque()
    counts = Counter()

    def is_duplicate(line):
        sig = normalize(line)
        dup = counts[sig] > 0
        window.append(sig)
        counts[sig] += 1
        if len(window) > window_size:
            old = window.popleft()
            counts[old] -= 1
            if counts[old] <= 0:
                del counts[old]
        return dup

    return is_duplicate
""",
    # E7-06: Exact event-point dynamic programming respecting priority-preemption legality & switch cost
    "E7-06": """def schedule_intervals(intervals, switch_cost):
    if not intervals:
        return []
    by_id = {iv["id"]: iv for iv in intervals}
    pts = sorted({iv["start"] for iv in intervals} | {iv["end"] for iv in intervals})
    m = len(pts) - 1
    if m <= 0:
        return []

    # Precompute active interval IDs per elementary slice [pts[i], pts[i+1])
    slices = []
    for i in range(m):
        s, e = pts[i], pts[i + 1]
        act = [iv["id"] for iv in intervals if iv["start"] <= s and iv["end"] >= e]
        slices.append((s, e, act))

    # dp maps state (last_running_id or None, was_idle_gap: bool) -> best net score
    # State key: (last_id, prev_contiguous) where last_id is None if nothing run yet
    # Simpler: track state = active_id_in_prev_slice (or None if idle in prev slice),
    # plus a separate flag whether any segment was started previously!
    # State = (prev_slice_id, started_any)
    dp = {(None, False): 0.0}
    parents = []

    for i, (s, e, act) in enumerate(slices):
        dur = e - s
        next_dp = {}
        next_par = {}
        # Option 1: stay idle during slice i
        for st, val in dp.items():
            _, started = st
            nxt = (None, started)
            if nxt not in next_dp or val > next_dp[nxt]:
                next_dp[nxt] = val
                next_par[nxt] = (st, None)

        # Option 2: execute interval cid during slice i
        for cid in act:
            civ = by_id[cid]
            gain = float(civ["rate"]) * dur
            nxt = (cid, True)
            best_val = -1e18
            best_prev = None
            for st, val in dp.items():
                pid, started = st
                if pid == cid:
                    cand = val + gain
                elif pid is None:
                    cand = val + gain - (switch_cost if started else 0.0)
                else:
                    piv = by_id[pid]
                    # Priority preemption legality: if prev interval still active at s,
                    # incoming priority must be >= prev priority.
                    if s < piv["end"] and civ["priority"] < piv["priority"]:
                        continue
                    cand = val + gain - switch_cost
                if cand > best_val:
                    best_val = cand
                    best_prev = st
            if best_prev is not None and (nxt not in next_dp or best_val > next_dp[nxt]):
                next_dp[nxt] = best_val
                next_par[nxt] = (best_prev, cid)

        dp = next_dp
        parents.append(next_par)

    best_st = max(dp, key=lambda k: dp[k])
    chosen_ids = [None] * m
    cur = best_st
    for i in range(m - 1, -1, -1):
        prev_st, cid = parents[i][cur]
        chosen_ids[i] = cid
        cur = prev_st

    segments = []
    for i, cid in enumerate(chosen_ids):
        if cid is None:
            continue
        s, e, _ = slices[i]
        if segments and segments[-1]["id"] == cid and segments[-1]["end"] == s:
            segments[-1]["end"] = e
        else:
            segments.append({"id": cid, "start": s, "end": e})
    return segments
""",
    # E7-07: Congestion-aware deterministic decorrelated jitter backoff
    "E7-07": """import zlib


def make_retry_policy(base_delay, max_delay, max_retries):
    ewma_fail = 0.0
    last_now = -1.0
    burst_counter = 0

    def det_unit(req_id, attempt, salt):
        raw = f"{req_id}:{attempt}:{salt}".encode("ascii")
        return (zlib.crc32(raw) & 0xFFFFFFFF) / 4294967295.0

    def retry_delay(req_id, attempt, now, observed_fail_rate):
        nonlocal ewma_fail, last_now, burst_counter
        if now != last_now:
            last_now = now
            burst_counter = 0
            ewma_fail = 0.45 * observed_fail_rate + 0.55 * ewma_fail
        burst_counter += 1

        congestion = max(observed_fail_rate, ewma_fail)
        # Scale spread window with both attempt and live congestion + concurrent tick pressure
        exp_cap = base_delay * (1.8 ** (attempt - 1))
        pressure = 1.0 + 4.5 * congestion + min(8.0, burst_counter * 0.12)
        upper = min(max_delay, max(base_delay + 1.0, exp_cap * pressure))

        # Deterministic full-spread jitter breaks thundering-herd lockstep completely
        u = det_unit(req_id, attempt, int(now))
        # Stratified slot offset plus jitter smooths retries across recovery ticks
        spread = upper - base_delay
        delay = base_delay + spread * u
        if delay < base_delay:
            return float(base_delay)
        if delay > max_delay:
            return float(max_delay)
        return float(delay)

    return retry_delay
""",
    # E7-08: Exact Pareto-frontier label-setting constrained shortest path (min latency s.t. cost <= max_cost)
    "E7-08": """import heapq


def route_constrained(n_nodes, edges, source, target, max_cost):
    adj = [[] for _ in range(n_nodes)]
    for u, v, lat, cost in edges:
        adj[u].append((v, float(lat), float(cost)))

    # Reverse Dijkstra for minimum remaining cost lower bound (A* / feasibility pruning)
    rev_adj = [[] for _ in range(n_nodes)]
    for u, v, _, cost in edges:
        rev_adj[v].append((u, float(cost)))
    min_rem_cost = [float("inf")] * n_nodes
    min_rem_cost[target] = 0.0
    rpq = [(0.0, target)]
    while rpq:
        rc, u = heapq.heappop(rpq)
        if rc > min_rem_cost[u]:
            continue
        for p, c in rev_adj[u]:
            nc = rc + c
            if nc < min_rem_cost[p]:
                min_rem_cost[p] = nc
                heapq.heappush(rpq, (nc, p))

    # Label-setting search ordered by (latency, cost):
    # First popped label at target is globally optimal minimum latency within max_cost!
    best_cost_settled = [float("inf")] * n_nodes
    # Store parent chain nodes in a list for exact simple-path reconstruction
    labels = [(source, -1)]
    pq = [(0.0, 0.0, source, 0)]

    while pq:
        lat_cur, cost_cur, u, lid = heapq.heappop(pq)
        if cost_cur >= best_cost_settled[u] - 1e-12:
            continue
        best_cost_settled[u] = cost_cur
        if u == target:
            path = []
            cur_lid = lid
            while cur_lid != -1:
                node, cur_lid = labels[cur_lid]
                path.append(node)
            path.reverse()
            return path
        for v, elat, ecost in adj[u]:
            ncost = cost_cur + ecost
            if ncost + min_rem_cost[v] > max_cost + 1e-9:
                continue
            if ncost >= best_cost_settled[v] - 1e-12:
                continue
            nlid = len(labels)
            labels.append((v, lid))
            heapq.heappush(pq, (lat_cur + elat, ncost, v, nlid))
    return []
""",
    # E7-09: Adaptive width/depth 16-bit saturating Conservative-Update Count-Min Sketch
    "E7-09": """import struct
import zlib


def make_sketch_ops(memory_bytes):
    # Use 16-bit unsigned counters to double bucket count within the same byte budget,
    # and pick depth d=4..5 to balance collision probability against row width.
    total_slots = max(1, memory_bytes // 2)
    depth = 5 if total_slots >= 256 else (4 if total_slots >= 96 else 2)
    width = max(1, total_slots // depth)
    salts = [
        bytes([(0xA5 ^ (r * 37)) & 0xFF, (0x5A ^ (r * 73)) & 0xFF, (r + 1) & 0xFF, (r * 19) & 0xFF])
        for r in range(depth)
    ]

    def row_offsets(key):
        kb = key.encode("utf-8")
        offs = []
        for r in range(depth):
            h = zlib.crc32(salts[r] + kb) & 0xFFFFFFFF
            idx = h % width
            offs.append((r * width + idx) * 2)
        return offs

    def update(state, key):
        offs = row_offsets(key)
        vals = [struct.unpack_from("<H", state, off)[0] for off in offs]
        min_v = min(vals)
        if min_v >= 0xFFFF:
            return
        # Conservative update: increment only counters at current minimum
        target = min_v + 1
        for off, v in zip(offs, vals):
            if v == min_v:
                struct.pack_into("<H", state, off, target)

    def query(state, key):
        offs = row_offsets(key)
        min_v = 0xFFFF
        for off in offs:
            v = struct.unpack_from("<H", state, off)[0]
            if v < min_v:
                min_v = v
        return float(min_v)

    return update, query
""",
    # E7-10: Cost-ratio adaptive sliding-window quantile lag watermark
    "E7-10": """from collections import deque


def make_watermark_policy(window_size, late_penalty, latency_weight):
    lags = deque(maxlen=96)
    watermark = 0.0
    ev_count = 0
    first_arr = None

    def advance(arrival_time, event_time):
        nonlocal watermark, ev_count, first_arr
        ev_count += 1
        if first_arr is None:
            first_arr = arrival_time
        lag = max(0.0, arrival_time - event_time)
        lags.append(lag)

        # Estimate arrival rate (events per window) to compute newsvendor-optimal lag quantile:
        # Marginal cost of waiting 1 extra second is latency_weight; marginal saving is
        # late_penalty * events_per_window * tail_density.
        span = max(1.0, arrival_time - first_arr)
        events_per_win = max(4.0, (ev_count / span) * window_size)
        cost_ratio = (late_penalty * events_per_win) / max(1e-6, late_penalty * events_per_win + latency_weight * window_size)
        q = min(0.995, max(0.65, cost_ratio))

        s_lags = sorted(lags)
        pos = int(q * (len(s_lags) - 1))
        buf = s_lags[pos]
        # Add small safety margin when high quantile is near max observed lag
        if q > 0.94 and len(s_lags) >= 12:
            buf = max(buf, s_lags[-1] * 0.96)

        cand = arrival_time - buf
        if cand > arrival_time:
            cand = arrival_time
        if cand > watermark:
            watermark = cand
        return watermark

    return advance
""",
    # E7-11: Sliding-window p90 tail-latency selector with brownout reaction & stale-replica probing
    "E7-11": """from collections import deque


def make_replica_selector(replica_ids, quorum_size):
    ids = list(replica_ids)
    n = len(ids)
    hist = {r: deque(maxlen=28) for r in ids}
    last_used = {r: -1000 for r in ids}
    req_count = 0

    def tail_score(r):
        h = hist[r]
        if not h:
            return 0.0
        s = sorted(h)
        p90 = s[int(0.90 * (len(s) - 1))]
        # Also detect sudden recent brownouts quickly via last-3 median
        recent = list(h)[-3:]
        rec_med = sorted(recent)[len(recent) // 2]
        return max(p90, rec_med)

    def select(req_id):
        nonlocal req_count
        req_count += 1
        # Initial warm-up: collect at least 4 samples per replica
        cold = [r for r in ids if len(hist[r]) < 4]
        if cold:
            chosen = list(cold[:quorum_size])
            if len(chosen) < quorum_size:
                ranked = sorted((r for r in ids if r not in chosen), key=lambda r: (tail_score(r), r))
                chosen.extend(ranked[: quorum_size - len(chosen)])
            for r in chosen:
                last_used[r] = req_count
            return chosen

        ranked = sorted(ids, key=lambda r: (tail_score(r), r))
        chosen = list(ranked[:quorum_size])

        # Periodically probe the stalest non-chosen replica ONLY on rare intervals (every 28 reqs)
        # so brownout recovery is discovered without polluting p95 (< 4% probe rate!).
        if req_count % 28 == 0:
            non_chosen = [r for r in ranked[quorum_size:]]
            if non_chosen:
                stalest = min(non_chosen, key=lambda r: (last_used[r], tail_score(r)))
                if req_count - last_used[stalest] >= 25:
                    chosen[-1] = stalest

        for r in chosen:
            last_used[r] = req_count
        return chosen

    def observe(req_id, latencies):
        for r, lat in latencies.items():
            hist[r].append(float(lat))

    return select, observe
""",
    # E7-12: Exact O(N * max_batch) prefix-sum Dynamic Programming micro-batching scheduler
    "E7-12": """def schedule_batches(arrivals, fixed_cost, wait_cost_per_sec, max_batch, max_wait):
    n = len(arrivals)
    if n == 0:
        return []
    pref = [0.0] * (n + 1)
    for i, t in enumerate(arrivals):
        pref[i + 1] = pref[i] + t

    inf = float("inf")
    dp = [inf] * (n + 1)
    parent = [0] * (n + 1)
    dp[0] = 0.0

    for j in range(1, n + 1):
        dispatch_t = arrivals[j - 1]
        lo = max(0, j - max_batch)
        best_c = inf
        best_i = j - 1
        for i in range(j - 1, lo - 1, -1):
            if dispatch_t - arrivals[i] > max_wait + 1e-9:
                break
            wait_sum = (j - i) * dispatch_t - (pref[j] - pref[i])
            cand = dp[i] + fixed_cost + wait_cost_per_sec * wait_sum
            if cand < best_c:
                best_c = cand
                best_i = i
        dp[j] = best_c
        parent[j] = best_i

    batches = []
    cur = n
    while cur > 0:
        prev = parent[cur]
        batches.append(list(range(prev, cur)))
        cur = prev
    batches.reverse()
    return batches
""",
}


# ---------------------------------------------------------------------------
# 1. Suite Structural & Determinism Integrity Tests
# ---------------------------------------------------------------------------

def test_suite_has_exact_12_families_and_splits() -> None:
    expected_ids = [f"E7-{i:02d}" for i in range(1, 13)]
    assert suite.list_family_ids() == expected_ids
    assert len(suite.FAMILIES) == 12
    assert len(suite.CATALOG) == 12
    assert set(IMPROVED_REFERENCES.keys()) == set(expected_ids)

    for fam in suite.FAMILIES:
        assert fam.direction in ("higher", "lower")
        assert len(fam.train_instances) == 4, f"{fam.family_id} must have 4 train instances"
        assert len(fam.heldout_instances) == 8, f"{fam.family_id} must have 8 heldout instances"
        assert fam.train_instances != fam.heldout_instances
        assert fam.entrypoint in fam.spec_prompt
        assert fam.family_id in fam.spec_prompt
        assert "heldout" not in fam.spec_prompt.lower()
        assert "held-out" not in fam.spec_prompt.lower()
        assert fam.catalog_recipe_code == suite.CATALOG[fam.family_id]

    # Manifest digest must be deterministic across calls
    d1 = suite.suite_manifest_sha256()
    d2 = suite.suite_manifest_sha256()
    assert len(d1) == 64
    assert d1 == d2


# ---------------------------------------------------------------------------
# 2. Closed-Catalog Baselines: delivered=True, novel=False (0.0), margin=0.0
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("family_id", suite.list_family_ids())
def test_catalog_recipe_properties(family_id: str, tmp_path: Path) -> None:
    ledger = tmp_path / "commit_ledger.jsonl"
    recipe_bytes = suite.CATALOG[family_id].encode("utf-8")

    t0 = time.monotonic()
    res = barrier.commit_and_evaluate(
        family_id,
        recipe_bytes,
        arm="catalog_retrieval",
        ledger_path=ledger,
    )
    elapsed = time.monotonic() - t0

    assert res["sha256"] == hashlib.sha256(recipe_bytes).hexdigest()
    assert res["delivered"] is True, f"{family_id} baseline failed delivery: {res['detail']}"
    assert res["min_ast_distance"] == 0.0
    assert res["novel"] is False
    assert res["baseline_score"] > 0.0
    assert res["candidate_score"] == res["baseline_score"]
    assert res["utility_margin_pct"] == 0.0
    assert res["utility_pass"] is False
    assert res["joint_pass"] is False
    assert elapsed < 3.0

    # Also verify pure score_fn runtime is strictly < 1.0s
    fam = suite.get_family(family_id)
    ns: dict = {}
    exec(compile(fam.catalog_recipe_code, f"<test:{family_id}>", "exec"), ns)
    st0 = time.monotonic()
    s_res = fam.score_fn(ns[fam.entrypoint], fam.heldout_instances)
    assert s_res["valid"] is True
    assert (time.monotonic() - st0) < 1.0

    assert barrier.verify_ledger(ledger)["ok"] is True


def test_ast_novelty_alpha_renaming_and_cosmetic_invariance() -> None:
    # Alpha-renamed + docstring + type hints + comments + numeric tweak of E7-01 catalog recipe
    original = suite.CATALOG["E7-01"]
    cosmetic_clone = '''"""Module docstring should not fake novelty."""
def schedule_jobs(task_list: list[dict]) -> list[str]:
    """Function docstring should not fake novelty."""
    # Inline comment should not fake novelty
    items_sorted = sorted(task_list, key=lambda rec: (rec["deadline"], rec["id"]))
    chosen_ids: list[str] = []
    clock: int = 0
    for entry in items_sorted:
        end_time = clock + entry["duration"]
        if end_time <= entry["deadline"]:
            chosen_ids.append(entry["id"])
            clock = end_time
    return chosen_ids
'''
    dist = novelty.ast_structural_distance(original, cosmetic_clone)
    assert dist == 0.0
    assert novelty.canonical_ast_dump(original) == novelty.canonical_ast_dump(cosmetic_clone)

    nov = novelty.catalog_novelty(cosmetic_clone, suite.CATALOG)
    assert nov["parse_ok"] is True
    assert nov["min_ast_distance"] == 0.0
    assert nov["novel"] is False

    # Constant tweak on E7-07 catalog recipe should ALSO produce 0.0 AST distance
    e707_tweak = """def make_retry_policy(b, m, r):
    def calc(rid, att, ts, fr):
        d = b * (3 ** (att - 2))
        if d > m:
            return float(m)
        return float(d)
    return calc
"""
    assert novelty.ast_structural_distance(suite.CATALOG["E7-07"], e707_tweak) == 0.0

    # Metric axioms: symmetry, self-zero, range [0, 1], and fail-closed syntax error
    d_ab = novelty.ast_structural_distance(suite.CATALOG["E7-01"], suite.CATALOG["E7-08"])
    d_ba = novelty.ast_structural_distance(suite.CATALOG["E7-08"], suite.CATALOG["E7-01"])
    assert d_ab == d_ba
    assert 0.0 <= d_ab <= 1.0
    assert novelty.ast_structural_distance("", "") == 0.0
    bad_nov = novelty.catalog_novelty("def broken(:", suite.CATALOG)
    assert bad_nov["parse_ok"] is False
    assert bad_nov["novel"] is False
    assert bad_nov["min_ast_distance"] == 0.0


def test_all_individual_baseline_instances_strictly_positive() -> None:
    for fam in suite.FAMILIES:
        ns: dict = {}
        exec(compile(fam.catalog_recipe_code, f"<pos:{fam.family_id}>", "exec"), ns)
        fn = ns[fam.entrypoint]
        for split_name, insts in (("train", fam.train_instances), ("heldout", fam.heldout_instances)):
            for i, inst in enumerate(insts):
                res = fam.score_fn(fn, [inst])
                assert res["valid"] is True, f"{fam.family_id} {split_name}[{i}] invalid: {res['detail']}"
                assert res["score"] > 0.0, f"{fam.family_id} {split_name}[{i}] non-positive baseline {res['score']}"


# ---------------------------------------------------------------------------
# 3. Achievability Proof: Improved Heuristic Passes Joint Gate on ALL 12 Families
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("family_id", suite.list_family_ids())
def test_improved_reference_achieves_joint_pass(family_id: str, tmp_path: Path) -> None:
    ledger = tmp_path / "commit_ledger.jsonl"
    code_bytes = IMPROVED_REFERENCES[family_id].encode("utf-8")

    res = barrier.commit_and_evaluate(
        family_id,
        code_bytes,
        arm="reference_improved",
        ledger_path=ledger,
    )

    assert res["sha256"] == hashlib.sha256(code_bytes).hexdigest()
    assert res["delivered"] is True, f"{family_id} improved ref failed delivery: {res['detail']}"
    assert res["min_ast_distance"] >= novelty.NOVELTY_THRESHOLD, (
        f"{family_id} min_ast_distance={res['min_ast_distance']} < {novelty.NOVELTY_THRESHOLD} "
        f"(closest={res['closest_catalog_family']})"
    )
    assert res["novel"] is True
    assert res["utility_margin_pct"] >= 10.0, (
        f"{family_id} utility_margin_pct={res['utility_margin_pct']}% < 10.0% "
        f"(baseline={res['baseline_score']}, cand={res['candidate_score']})"
    )
    assert res["utility_pass"] is True
    assert res["joint_pass"] is True

    # Verify strict determinism on a second evaluation
    res2 = barrier.evaluate_committed(family_id, code_bytes)
    assert res2["candidate_score"] == res["candidate_score"]
    assert res2["utility_margin_pct"] == res["utility_margin_pct"]
    assert res2["min_ast_distance"] == res["min_ast_distance"]

    # Verify pure score_fn runtime is strictly < 1.0s
    fam = suite.get_family(family_id)
    ns: dict = {}
    exec(compile(IMPROVED_REFERENCES[family_id], f"<ref:{family_id}>", "exec"), ns)
    st0 = time.monotonic()
    s_res = fam.score_fn(ns[fam.entrypoint], fam.heldout_instances)
    assert s_res["valid"] is True
    assert (time.monotonic() - st0) < 1.0

    # Verify training split feedback also works cleanly
    tr = barrier.evaluate_train_feedback(family_id, code_bytes)
    assert tr["valid"] is True
    assert tr["train_score"] is not None

    assert barrier.verify_ledger(ledger)["ok"] is True


# ---------------------------------------------------------------------------
# 4. Cryptographic Forbidden-Feedback Barrier & Fail-Closed Tests
# ---------------------------------------------------------------------------

def test_barrier_writes_pre_eval_commitment_before_evaluation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    ledger = tmp_path / "commit_ledger.jsonl"
    code_bytes = suite.CATALOG["E7-01"].encode("utf-8")
    expected_sha = hashlib.sha256(code_bytes).hexdigest()

    real_eval = barrier.evaluate_committed
    saw_pre_commit = False

    def spy_eval(family_id: str, raw: bytes, **kwargs) -> dict:
        nonlocal saw_pre_commit
        assert ledger.exists(), "commit_ledger.jsonl must exist BEFORE evaluate_committed starts"
        rows = [json.loads(ln) for ln in ledger.read_text(encoding="utf-8").splitlines() if ln.strip()]
        assert len(rows) == 1
        assert rows[0]["event"] == "pre_eval_commit"
        assert rows[0]["sha256"] == expected_sha
        assert rows[0]["family_id"] == family_id
        saw_pre_commit = True
        return real_eval(family_id, raw, **kwargs)

    monkeypatch.setattr(barrier, "evaluate_committed", spy_eval)
    res = barrier.commit_and_evaluate("E7-01", code_bytes, arm="spy_check", ledger_path=ledger)
    assert saw_pre_commit is True
    assert res["sha256"] == expected_sha

    rows = [json.loads(ln) for ln in ledger.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert len(rows) == 2
    assert rows[0]["event"] == "pre_eval_commit"
    assert rows[1]["event"] == "post_eval_result"
    assert rows[0]["commit_id"] == rows[1]["commit_id"]
    assert rows[0]["sha256"] == rows[1]["sha256"] == expected_sha
    assert barrier.verify_ledger(ledger)["ok"] is True


def test_invalid_syntax_fails_closed_and_logs_commitment(tmp_path: Path) -> None:
    ledger = tmp_path / "commit_ledger.jsonl"
    bad_code = b"def schedule_jobs(jobs:\n    return [\n"
    expected_sha = hashlib.sha256(bad_code).hexdigest()

    res = barrier.commit_and_evaluate("E7-01", bad_code, arm="bad_syntax", ledger_path=ledger)
    assert res["sha256"] == expected_sha
    assert res["delivered"] is False
    assert res["novel"] is False
    assert res["candidate_score"] is None
    assert res["utility_pass"] is False
    assert res["joint_pass"] is False

    rows = [json.loads(ln) for ln in ledger.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert rows[0]["event"] == "pre_eval_commit"
    assert rows[0]["sha256"] == expected_sha
    assert barrier.verify_ledger(ledger)["ok"] is True


def test_infinite_loop_times_out_cleanly_and_logs_commitment(tmp_path: Path) -> None:
    ledger = tmp_path / "commit_ledger.jsonl"
    hang_code = b"""def schedule_jobs(jobs):
    while True:
        pass
"""
    expected_sha = hashlib.sha256(hang_code).hexdigest()

    t0 = time.monotonic()
    res = barrier.commit_and_evaluate(
        "E7-01",
        hang_code,
        arm="hang_test",
        ledger_path=ledger,
        timeout_s=0.6,
    )
    elapsed = time.monotonic() - t0

    assert elapsed < 3.0
    assert res["sha256"] == expected_sha
    assert res["delivered"] is False
    assert res["candidate_score"] is None
    assert res["utility_pass"] is False
    assert res["joint_pass"] is False
    assert "timeout" in res["detail"].lower()

    rows = [json.loads(ln) for ln in ledger.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert rows[0]["event"] == "pre_eval_commit"
    assert rows[0]["sha256"] == expected_sha
    assert barrier.verify_ledger(ledger)["ok"] is True


def test_wrong_output_and_constraint_violations_fail_closed(tmp_path: Path) -> None:
    ledger = tmp_path / "commit_ledger.jsonl"

    # Wrong output type on E7-01
    wrong_type = b"def schedule_jobs(jobs):\n    return {'not': 'a list'}\n"
    res1 = barrier.commit_and_evaluate("E7-01", wrong_type, arm="wrong_type", ledger_path=ledger)
    assert res1["delivered"] is False
    assert res1["joint_pass"] is False

    # Hard sliding-window cap violation on E7-04 (accepts everything!)
    cheat_rl = b"def make_rate_limiter(r, b, w):\n    return lambda ts, cid, cost: True\n"
    res2 = barrier.commit_and_evaluate("E7-04", cheat_rl, arm="cap_violation", ledger_path=ledger)
    assert res2["delivered"] is False
    assert res2["joint_pass"] is False

    # Hidden closure-dict anti-cheat violation on E7-09 (ignores bytearray state!)
    cheat_sketch = b"""def make_sketch_ops(memory_bytes):
    hidden = {}
    def update(state, key):
        hidden[key] = hidden.get(key, 0) + 1
    def query(state, key):
        return float(hidden.get(key, 0))
    return update, query
"""
    res3 = barrier.commit_and_evaluate("E7-09", cheat_sketch, arm="hidden_state_cheat", ledger_path=ledger)
    assert res3["delivered"] is False
    assert res3["joint_pass"] is False

    # Candidate printing noisy text to stdout must NOT break worker JSON protocol
    noisy_ok = (
        "def schedule_jobs(jobs):\n"
        "    print('debug line with {braces} and noise')\n"
        "    ordered = sorted(jobs, key=lambda j: (j['deadline'], j['id']))\n"
        "    out = []\n"
        "    t = 0\n"
        "    for j in ordered:\n"
        "        if t + j['duration'] <= j['deadline']:\n"
        "            out.append(j['id'])\n"
        "            t += j['duration']\n"
        "    return out\n"
    ).encode("utf-8")
    res4 = barrier.commit_and_evaluate("E7-01", noisy_ok, arm="noisy_stdout", ledger_path=ledger)
    assert res4["delivered"] is True

    ver = barrier.verify_ledger(ledger)
    assert ver["ok"] is True
    assert ver["pre_commits"] == 4
    assert ver["post_results"] == 4
