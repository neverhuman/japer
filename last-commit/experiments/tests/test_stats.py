import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.stats import (
    exact_mcnemar_p,
    newcombe_paired_ci,
    paired_bootstrap_ci,
    paired_outcomes_table,
    quantile,
    sha256_bytes,
    wilson_ci,
)


def test_wilson_ci_bounds():
    p, lo, hi = wilson_ci(18, 20)
    assert math.isclose(p, 0.9)
    assert 0.68 < lo < 0.72
    assert 0.96 < hi < 0.99

    p0, lo0, hi0 = wilson_ci(0, 10)
    assert p0 == 0.0 and lo0 == 0.0 and 0.25 < hi0 < 0.31

    p1, lo1, hi1 = wilson_ci(10, 10)
    assert p1 == 1.0 and 0.69 < lo1 < 0.75 and hi1 == 1.0


def test_mcnemar_and_newcombe():
    arm1 = [1, 1, 1, 1, 1, 1, 1, 1, 0, 0]
    arm2 = [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
    a, b, c, d = paired_outcomes_table(arm1, arm2)
    assert (a, b, c, d) == (2, 6, 0, 2)
    pval = exact_mcnemar_p(b, c)
    assert math.isclose(pval, 2 * (0.5 ** 6), rel_tol=1e-9)
    diff, lo, hi = newcombe_paired_ci(a, b, c, d)
    assert math.isclose(diff, 0.6)
    assert lo > 0.1 and hi <= 1.0


def test_paired_bootstrap_deterministic():
    xs = [0.85, 0.88, 0.91, 0.79, 0.84, 0.90]
    ys = [0.75, 0.80, 0.85, 0.78, 0.76, 0.82]
    r1 = paired_bootstrap_ci(xs, ys, n_resamples=1000, seed=20261211)
    r2 = paired_bootstrap_ci(xs, ys, n_resamples=1000, seed=20261211)
    assert r1 == r2
    assert r1[1] > 0.0 and r1[0] > 0.05


def test_quantile_and_sha():
    assert quantile([10, 20, 30, 40], 0.5) == 25.0
    assert len(sha256_bytes(b"hello")) == 64
