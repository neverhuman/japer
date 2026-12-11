#!/usr/bin/env python3
"""Pre-registered statistical utilities for The Last Commit experiments.

Implements exact Wilson score 95% CIs, Newcombe method-10 paired proportion
difference 95% CIs, exact two-sided McNemar p-values, paired percentile
bootstrap 95% CIs (fixed seed), and deterministic JSONL record logging.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
from pathlib import Path
from typing import Iterable, Sequence


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float, float]:
    """Return (proportion, lower, upper) using the Wilson score interval."""
    if n <= 0:
        raise ValueError("n must be positive")
    if k < 0 or k > n:
        raise ValueError(f"k={k} out of range [0, {n}]")
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half = (z / denom) * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)
    lo = 0.0 if k == 0 else max(0.0, center - half)
    hi = 1.0 if k == n else min(1.0, center + half)
    return p, lo, hi


def exact_mcnemar_p(b: int, c: int) -> float:
    """Exact two-sided McNemar test p-value from discordant counts (b, c)."""
    if b < 0 or c < 0:
        raise ValueError("Discordant counts must be non-negative")
    n = b + c
    if n == 0:
        return 1.0
    m = min(b, c)
    # Two-sided binomial tail P(X <= m | n, 0.5) * 2
    tail = sum(math.comb(n, i) for i in range(m + 1)) * (0.5 ** n)
    return min(1.0, 2.0 * tail)


def newcombe_paired_ci(
    a: int, b: int, c: int, d: int, z: float = 1.959963984540054
) -> tuple[float, float, float]:
    """Newcombe (1998) method 10 paired difference CI for p1 - p2.

    2x2 table of paired binary outcomes (arm1, arm2):
      a = both pass (1, 1)
      b = arm1 pass, arm2 fail (1, 0)
      c = arm1 fail, arm2 pass (0, 1)
      d = both fail (0, 0)
    Returns (diff, lower, upper) where diff = (b - c) / n.
    """
    n = a + b + c + d
    if n <= 0:
        raise ValueError("n must be positive")
    p1, l1, u1 = wilson_ci(a + b, n, z=z)
    p2, l2, u2 = wilson_ci(a + c, n, z=z)
    diff = p1 - p2

    # Estimate correlation phi per Newcombe (1998) Eq. 10
    denom_sq = (a + b) * (c + d) * (a + c) * (b + d)
    if denom_sq <= 0:
        phi = 0.0
    else:
        num = a * d - b * c
        if num > 0:
            adj = max(0.0, num - n / 2.0)
        else:
            adj = num
        phi = adj / math.sqrt(denom_sq)

    dl1, du1 = p1 - l1, u1 - p1
    dl2, du2 = p2 - l2, u2 - p2
    delta_lo = math.sqrt(max(0.0, dl1 * dl1 - 2.0 * phi * dl1 * du2 + du2 * du2))
    delta_hi = math.sqrt(max(0.0, dl2 * dl2 - 2.0 * phi * dl2 * du1 + du1 * du1))
    return diff, max(-1.0, diff - delta_lo), min(1.0, diff + delta_hi)


def paired_outcomes_table(
    arm1: Sequence[bool | int], arm2: Sequence[bool | int]
) -> tuple[int, int, int, int]:
    """Compute (a, b, c, d) contingency counts from paired binary sequences."""
    if len(arm1) != len(arm2):
        raise ValueError("Paired sequences must have identical length")
    a = b = c = d = 0
    for x, y in zip(arm1, arm2):
        bx, by = bool(x), bool(y)
        if bx and by:
            a += 1
        elif bx and not by:
            b += 1
        elif not bx and by:
            c += 1
        else:
            d += 1
    return a, b, c, d


def paired_bootstrap_ci(
    xs: Sequence[float],
    ys: Sequence[float],
    n_resamples: int = 5000,
    seed: int = 20261211,
    stat: str = "mean",
) -> tuple[float, float, float]:
    """Paired percentile bootstrap 95% CI for stat(xs - ys)."""
    if len(xs) != len(ys) or not xs:
        raise ValueError("Paired non-empty sequences of equal length required")
    diffs = [float(x) - float(y) for x, y in zip(xs, ys)]
    n = len(diffs)

    def agg(vals: Sequence[float]) -> float:
        if stat == "mean":
            return sum(vals) / len(vals)
        if stat == "median":
            s = sorted(vals)
            mid = len(s) // 2
            return s[mid] if len(s) % 2 else 0.5 * (s[mid - 1] + s[mid])
        raise ValueError(f"Unknown stat: {stat}")

    obs = agg(diffs)
    rng = random.Random(seed)
    boots = [agg([diffs[rng.randrange(n)] for _ in range(n)]) for _ in range(n_resamples)]
    boots.sort()
    lo = boots[int(0.025 * n_resamples)]
    hi = boots[min(n_resamples - 1, int(0.975 * n_resamples))]
    return obs, lo, hi


def quantile(vals: Sequence[float], q: float) -> float:
    """Linear-interpolated quantile in [0, 1]."""
    if not vals:
        raise ValueError("Empty sequence")
    s = sorted(float(v) for v in vals)
    pos = q * (len(s) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return s[lo]
    return s[lo] + (pos - lo) * (s[hi] - s[lo])


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def append_jsonl(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, sort_keys=True) + "\n")


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
