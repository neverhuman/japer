#!/usr/bin/env python3
"""E-8: Open Tabular Split-Before-Fitting Confirmation Pilot.

Pre-registered in experiments/PREREGISTRATION.md (Section 3: E-8).
Evaluates a compact per-class rank-Gaussian-copula + GMM compiled data artifact
(<= 25 KB JSON+zlib) against full real training data and byte-matched stratified
real training rows across 6 deterministic non-private tabular regimes under
strict split-before-fitting isolation.
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import math
import sys
import warnings
import zlib
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata
from sklearn.decomposition import PCA
from sklearn.datasets import (
    load_breast_cancer,
    load_digits,
    load_wine,
    make_classification,
    make_friedman1,
)
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, roc_auc_score
from sklearn.mixture import GaussianMixture
from sklearn.model_selection import ShuffleSplit, StratifiedShuffleSplit
from sklearn.neighbors import NearestNeighbors
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

EXPERIMENTS_DIR = Path(__file__).resolve().parents[1]
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import append_jsonl, paired_bootstrap_ci, quantile, sha256_bytes

SEED = 20261211
TEST_SIZE = 0.30
N_BOOTSTRAP = 5000
MAX_ARTIFACT_BYTES = 25_000  # Strictly <= 25 KB under both decimal (25,000) and binary (25,600)

REGIME_ORDER = (
    "breast_cancer",
    "wine_multiclass",
    "digits_pca20",
    "friedman_nonlinear",
    "imbalanced_fraud_sim",
    "mixed_skewed_ops",
)

ARM_ORDER = (
    "real_full",
    "real_matched_bytes",
    "compiled_gmm_copula_1x",
    "compiled_gmm_copula_4x",
)

EVALUATOR_ORDER = (
    "HistGradientBoostingClassifier",
    "LogisticRegression",
)

# Budget ladder tried strictly in order on training data until JSON+zlib <= MAX_ARTIFACT_BYTES.
# Tuple: (max_components, covariance_type, max_knots, float_sigfigs)
BUDGET_LADDER: tuple[tuple[int, str, int, int], ...] = (
    (4, "full", 17, 4),
    (3, "full", 15, 4),
    (2, "full", 13, 4),
    (1, "full", 13, 4),
    (1, "full", 11, 3),
    (3, "diag", 15, 4),
    (2, "diag", 13, 3),
    (1, "diag", 9, 3),
)


@dataclasses.dataclass(frozen=True)
class RawRegime:
    name: str
    description: str
    X_raw: np.ndarray
    y_raw: np.ndarray
    feature_names: tuple[str, ...]
    pca_components: int | None = None
    binarize_at_train_median: bool = False


@dataclasses.dataclass(frozen=True)
class PreparedSplit:
    name: str
    description: str
    X_train: np.ndarray
    y_train: np.ndarray
    X_test: np.ndarray
    y_test: np.ndarray
    train_idx: np.ndarray
    test_idx: np.ndarray
    feature_names: tuple[str, ...]
    train_only_metadata: dict[str, Any]
    train_sha256: str
    test_sha256: str


def _array_sha256(*arrays: np.ndarray) -> str:
    h = hashlib.sha256()
    for arr in arrays:
        c = np.ascontiguousarray(arr)
        h.update(str(c.shape).encode("ascii"))
        h.update(str(c.dtype).encode("ascii"))
        h.update(c.tobytes())
    return h.hexdigest()


def _sigfig_round(value: float, sigfigs: int) -> float:
    if not math.isfinite(value):
        raise ValueError(f"Non-finite value encountered during serialization: {value}")
    if value == 0.0:
        return 0.0
    return float(f"{value:.{sigfigs}g}")


def _quantile_prob_grid(n_knots: int) -> np.ndarray:
    """Deterministic normal-spaced probability grid with endpoints 0.0 and 1.0."""
    if n_knots < 3:
        raise ValueError("n_knots must be >= 3")
    inner = norm.cdf(np.linspace(-2.5, 2.5, n_knots - 2))
    return np.concatenate(([0.0], inner, [1.0]))


def build_mixed_skewed_ops(seed: int, n_samples: int = 2500) -> RawRegime:
    """Synthetic heavy-tailed log-normal + categorical-coded operational telemetry."""
    rng = np.random.default_rng(seed)

    # 4 discrete categorical-coded operational dimensions
    region_code = rng.choice(4, size=n_samples, p=[0.42, 0.28, 0.18, 0.12])
    service_tier = rng.choice(3, size=n_samples, p=[0.50, 0.35, 0.15])
    endpoint_group = rng.choice(5, size=n_samples, p=[0.30, 0.25, 0.20, 0.15, 0.10])
    cache_prob = np.clip(0.68 - 0.09 * endpoint_group - 0.06 * service_tier, 0.15, 0.85)
    cache_hit = (rng.random(n_samples) < cache_prob).astype(int)

    # Correlated latent telemetry factors (heavy-tailed bursts + load)
    load_factor = rng.normal(0.0, 1.0, size=n_samples)
    burst_factor = rng.standard_t(df=4.5, size=n_samples) * 0.55
    io_factor = 0.65 * load_factor + 0.55 * burst_factor + rng.normal(0.0, 0.5, size=n_samples)

    region_lat_shift = np.array([0.0, 0.18, 0.32, 0.55])[region_code]
    tier_load_shift = np.array([0.0, 0.25, 0.50])[service_tier]
    miss_penalty = (1 - cache_hit) * 0.65

    # 10 heavy-tailed continuous operational features
    p50_latency_ms = np.exp(2.6 + 0.45 * load_factor + region_lat_shift + 0.5 * miss_penalty + rng.normal(0, 0.28, n_samples))
    p99_latency_ms = p50_latency_ms * np.exp(0.75 + 0.55 * np.maximum(burst_factor, -1.5) + 0.25 * tier_load_shift + rng.normal(0, 0.25, n_samples))
    queue_depth = np.exp(1.1 + 0.70 * io_factor + 0.45 * tier_load_shift + rng.normal(0, 0.40, n_samples))
    payload_kb = np.exp(1.8 + 0.28 * endpoint_group + 0.35 * load_factor + rng.normal(0, 0.55, n_samples))
    db_wait_ms = np.exp(1.5 + 0.65 * io_factor + 0.85 * miss_penalty + rng.normal(0, 0.42, n_samples))
    gc_pause_ms = np.exp(0.9 + 0.55 * np.abs(burst_factor) + 0.25 * load_factor + rng.normal(0, 0.50, n_samples))
    retry_backoff_ms = np.exp(0.7 + 0.50 * io_factor + 0.40 * np.maximum(burst_factor, 0.0) + rng.normal(0, 0.48, n_samples))
    cpu_util_pct = np.clip(38.0 + 16.0 * load_factor + 11.0 * tier_load_shift + 6.0 * np.abs(burst_factor) + rng.normal(0, 7.0, n_samples), 2.0, 99.8)
    mem_rss_mb = np.exp(6.1 + 0.22 * np.log1p(payload_kb) + 0.18 * load_factor + 0.15 * service_tier + rng.normal(0, 0.25, n_samples))
    egress_kbps = np.exp(4.8 + 0.52 * np.log1p(payload_kb) + 0.35 * tier_load_shift + rng.normal(0, 0.35, n_samples))

    # Clip extreme t-induced infinities while preserving heavy tails
    continuous = [
        np.clip(p50_latency_ms, 0.5, 5e4),
        np.clip(p99_latency_ms, 1.0, 2e5),
        np.clip(queue_depth, 0.1, 5e4),
        np.clip(payload_kb, 0.2, 5e4),
        np.clip(db_wait_ms, 0.1, 5e4),
        np.clip(gc_pause_ms, 0.1, 2e4),
        np.clip(retry_backoff_ms, 0.1, 5e4),
        cpu_util_pct,
        np.clip(mem_rss_mb, 32.0, 2e5),
        np.clip(egress_kbps, 1.0, 5e5),
    ]

    # Realistic SLA breach risk: nonlinear interaction of heavy-tailed latency, db wait, queue depth, and categorical ops state
    log_p99 = np.log(continuous[1])
    log_q = np.log(continuous[2])
    log_db = np.log(continuous[4])
    log_gc = np.log(continuous[5])
    logit = (
        -5.85
        + 0.72 * (log_p99 - np.mean(log_p99))
        + 0.58 * (log_q - np.mean(log_q))
        + 0.48 * (log_db - np.mean(log_db))
        + 0.35 * np.maximum(0.0, log_gc - 1.8)
        + 0.55 * (1 - cache_hit) * (region_code >= 2)
        + 0.45 * (service_tier == 2) * (endpoint_group >= 3)
        + 0.03 * np.maximum(0.0, cpu_util_pct - 72.0)
        + rng.normal(0.0, 0.75, size=n_samples)
    )
    # Calibrate intercept so breach rate is ~22% without referencing splits
    logit = logit - np.quantile(logit, 0.78)
    prob = 1.0 / (1.0 + np.exp(-np.clip(logit, -20.0, 20.0)))
    y = (rng.random(n_samples) < prob).astype(int)

    cols = [
        region_code.astype(float),
        service_tier.astype(float),
        endpoint_group.astype(float),
        cache_hit.astype(float),
        *continuous,
    ]
    X = np.column_stack(cols).astype(np.float64)
    feature_names = (
        "region_code",
        "service_tier",
        "endpoint_group",
        "cache_hit",
        "p50_latency_ms",
        "p99_latency_ms",
        "queue_depth",
        "payload_kb",
        "db_wait_ms",
        "gc_pause_ms",
        "retry_backoff_ms",
        "cpu_util_pct",
        "mem_rss_mb",
        "egress_kbps",
    )
    return RawRegime(
        name="mixed_skewed_ops",
        description="Synthetic heavy-tailed log-normal + categorical-coded operational telemetry (SLA breach)",
        X_raw=X,
        y_raw=y,
        feature_names=feature_names,
    )


def load_raw_regimes(seed: int = SEED) -> dict[str, RawRegime]:
    """Load all 6 deterministic non-private tabular regimes with zero network calls."""
    bc = load_breast_cancer()
    wine = load_wine()
    digits = load_digits()

    X_f, y_f = make_friedman1(n_samples=2000, n_features=10, noise=1.0, random_state=seed + 4)
    X_imb, y_imb = make_classification(
        n_samples=3000,
        n_features=16,
        n_informative=8,
        n_redundant=4,
        n_repeated=0,
        n_classes=2,
        n_clusters_per_class=2,
        weights=[0.95, 0.05],
        class_sep=1.1,
        flip_y=0.01,
        random_state=seed + 5,
    )

    regimes = {
        "breast_cancer": RawRegime(
            name="breast_cancer",
            description="sklearn load_breast_cancer binary medical-style features",
            X_raw=np.asarray(bc.data, dtype=np.float64),
            y_raw=np.asarray(bc.target, dtype=int),
            feature_names=tuple(str(c) for c in bc.feature_names),
        ),
        "wine_multiclass": RawRegime(
            name="wine_multiclass",
            description="sklearn load_wine 3-class chemical features",
            X_raw=np.asarray(wine.data, dtype=np.float64),
            y_raw=np.asarray(wine.target, dtype=int),
            feature_names=tuple(str(c) for c in wine.feature_names),
        ),
        "digits_pca20": RawRegime(
            name="digits_pca20",
            description="sklearn load_digits 10-class structured features with train-only PCA(20)",
            X_raw=np.asarray(digits.data, dtype=np.float64),
            y_raw=np.asarray(digits.target, dtype=int),
            feature_names=tuple(f"pca_{i}" for i in range(20)),
            pca_components=20,
        ),
        "friedman_nonlinear": RawRegime(
            name="friedman_nonlinear",
            description="sklearn make_friedman1 binarized at train-only median (nonlinear interactions)",
            X_raw=np.asarray(X_f, dtype=np.float64),
            y_raw=np.asarray(y_f, dtype=np.float64),
            feature_names=tuple(f"x_{i}" for i in range(10)),
            binarize_at_train_median=True,
        ),
        "imbalanced_fraud_sim": RawRegime(
            name="imbalanced_fraud_sim",
            description="sklearn make_classification 5% positive class correlated multi-cluster binary",
            X_raw=np.asarray(X_imb, dtype=np.float64),
            y_raw=np.asarray(y_imb, dtype=int),
            feature_names=tuple(f"f_{i}" for i in range(16)),
        ),
        "mixed_skewed_ops": build_mixed_skewed_ops(seed=seed + 6, n_samples=2500),
    }
    assert tuple(regimes.keys()) == REGIME_ORDER
    return regimes


def _fit_train_only_transform(
    X_train_raw: np.ndarray,
    y_train_raw: np.ndarray,
    pca_components: int | None,
    binarize_at_train_median: bool,
    seed: int,
) -> tuple[PCA | None, float | None, dict[str, Any]]:
    """Fit any regime-level feature/label transform strictly on training arrays only.

    By construction, this function never accepts X_test_raw or y_test_raw.
    """
    pca: PCA | None = None
    threshold: float | None = None
    meta: dict[str, Any] = {
        "train_n_samples_fitted": int(len(X_train_raw)),
        "pca_fitted_on_train_only": False,
        "median_threshold_train_only": None,
    }

    if pca_components is not None:
        pca = PCA(n_components=pca_components, svd_solver="full", random_state=seed)
        pca.fit(X_train_raw)
        # Strict leakage check: PCA mean and sample count must match X_train_raw exactly.
        assert pca.n_samples_ == len(X_train_raw), "PCA n_samples mismatch"
        assert np.allclose(pca.mean_, X_train_raw.mean(axis=0), atol=1e-12), "PCA mean mismatch"
        meta["pca_fitted_on_train_only"] = True
        meta["pca_shared_train_only_projection"] = True
        meta["pca_explained_variance_ratio_sum"] = float(np.sum(pca.explained_variance_ratio_))
        meta["pca_mean_sha256"] = _array_sha256(pca.mean_)

    if binarize_at_train_median:
        threshold = float(np.median(y_train_raw))
        meta["median_threshold_train_only"] = threshold

    return pca, threshold, meta


def split_and_prepare_regime(raw: RawRegime, seed: int = SEED) -> PreparedSplit:
    """Enforce strict 70/30 split-before-fitting before any PCA, median, scaler, or generator."""
    n_total = len(raw.X_raw)
    assert len(raw.y_raw) == n_total

    if raw.binarize_at_train_median:
        splitter = ShuffleSplit(n_splits=1, test_size=TEST_SIZE, random_state=seed)
        train_idx, test_idx = next(splitter.split(np.arange(n_total)))
    else:
        splitter = StratifiedShuffleSplit(n_splits=1, test_size=TEST_SIZE, random_state=seed)
        train_idx, test_idx = next(splitter.split(np.arange(n_total), raw.y_raw))

    train_idx = np.sort(train_idx)
    test_idx = np.sort(test_idx)

    # Strict split-before-fitting isolation assertions
    assert len(np.intersect1d(train_idx, test_idx)) == 0, "Train/test indices overlap!"
    assert len(train_idx) + len(test_idx) == n_total, "Split does not partition all rows!"
    assert abs((len(test_idx) / n_total) - TEST_SIZE) < 0.02, "Unexpected test split proportion"

    X_train_raw = raw.X_raw[train_idx].copy()
    X_test_raw = raw.X_raw[test_idx].copy()
    y_train_raw = raw.y_raw[train_idx].copy()
    y_test_raw = raw.y_raw[test_idx].copy()

    # Fit transforms strictly on train-only slice (test arrays are NOT passed)
    pca, threshold, meta = _fit_train_only_transform(
        X_train_raw=X_train_raw,
        y_train_raw=y_train_raw,
        pca_components=raw.pca_components,
        binarize_at_train_median=raw.binarize_at_train_median,
        seed=seed,
    )

    if pca is not None:
        X_train = np.asarray(pca.transform(X_train_raw), dtype=np.float64)
        X_test = np.asarray(pca.transform(X_test_raw), dtype=np.float64)
        # Verify PCA mean was NOT shifted toward full dataset when full mean differs
        full_mean = raw.X_raw.mean(axis=0)
        if not np.allclose(X_train_raw.mean(axis=0), full_mean, atol=1e-9):
            assert not np.allclose(pca.mean_, full_mean, atol=1e-9), "PCA leaked full-dataset mean!"
    else:
        X_train = X_train_raw
        X_test = X_test_raw

    if threshold is not None:
        y_train = (y_train_raw >= threshold).astype(int)
        y_test = (y_test_raw >= threshold).astype(int)
    else:
        y_train = y_train_raw.astype(int)
        y_test = y_test_raw.astype(int)

    train_classes = np.unique(y_train)
    test_classes = np.unique(y_test)
    assert np.array_equal(train_classes, test_classes), f"Class mismatch between train and test in {raw.name}"

    return PreparedSplit(
        name=raw.name,
        description=raw.description,
        X_train=X_train,
        y_train=y_train,
        X_test=X_test,
        y_test=y_test,
        train_idx=train_idx,
        test_idx=test_idx,
        feature_names=raw.feature_names,
        train_only_metadata=meta,
        train_sha256=_array_sha256(train_idx, X_train, y_train),
        test_sha256=_array_sha256(test_idx, X_test, y_test),
    )


def _detect_discrete_columns(X_train: np.ndarray, max_unique: int = 12) -> list[bool]:
    """Detect low-cardinality integer-coded columns strictly on X_train."""
    is_discrete: list[bool] = []
    for j in range(X_train.shape[1]):
        col = X_train[:, j]
        near_int = bool(np.allclose(col, np.round(col), atol=1e-9))
        n_uniq = len(np.unique(np.round(col))) if near_int else max_unique + 1
        is_discrete.append(near_int and 2 <= n_uniq <= max_unique)
    return is_discrete


def _pack_upper_triangle(cov: np.ndarray, sigfigs: int) -> list[float]:
    d = cov.shape[0]
    iu = np.triu_indices(d)
    return [_sigfig_round(float(v), sigfigs) for v in cov[iu]]


def _unpack_upper_triangle(flat: list[float], d: int) -> np.ndarray:
    cov = np.zeros((d, d), dtype=np.float64)
    iu = np.triu_indices(d)
    cov[iu] = np.asarray(flat, dtype=np.float64)
    cov = cov + np.triu(cov, k=1).T
    # Ensure strict positive-definiteness after rounding
    eigvals, eigvecs = np.linalg.eigh(cov)
    eigvals = np.maximum(eigvals, 1e-4)
    return (eigvecs * eigvals) @ eigvecs.T


def _compile_for_tier(
    X_train: np.ndarray,
    y_train: np.ndarray,
    is_discrete: list[bool],
    max_components: int,
    cov_type: str,
    max_knots: int,
    sigfigs: int,
    seed: int,
) -> dict[str, Any]:
    """Compile a per-class rank-Gaussian-copula + GMM artifact strictly from (X_train, y_train)."""
    n_train, d = X_train.shape
    classes = sorted(int(c) for c in np.unique(y_train))
    rng = np.random.default_rng(seed)

    class_models: list[dict[str, Any]] = []
    for cls in classes:
        Xc = X_train[y_train == cls]
        nc = len(Xc)
        Zc = np.empty((nc, d), dtype=np.float64)
        marginals: list[dict[str, Any]] = []
        n_knots_c = min(max_knots, max(7, nc // 4))
        probs = _quantile_prob_grid(n_knots_c)

        for j in range(d):
            col = Xc[:, j]
            if is_discrete[j]:
                vals, counts = np.unique(np.round(col).astype(int), return_counts=True)
                cdf = np.cumsum(counts) / float(nc)
                low_edges = np.concatenate(([0.0], cdf[:-1]))
                val_to_idx = {int(v): idx for idx, v in enumerate(vals)}
                idx_arr = np.array([val_to_idx[int(round(v))] for v in col], dtype=int)
                lo = low_edges[idx_arr]
                hi = cdf[idx_arr]
                # Deterministic seeded uniform jitter within discrete CDF interval -> exact U(0,1) marginal
                u = lo + rng.random(nc) * np.maximum(hi - lo, 1e-9)
                u = np.clip(u, 1.0 / (2.0 * (nc + 1)), 1.0 - 1.0 / (2.0 * (nc + 1)))
                Zc[:, j] = norm.ppf(u)
                marginals.append(
                    {
                        "t": "d",
                        "v": [int(v) for v in vals],
                        "c": [_sigfig_round(float(p), sigfigs) for p in cdf[:-1]],
                    }
                )
            else:
                ranks = rankdata(col, method="average")
                u = ranks / float(nc + 1)
                Zc[:, j] = norm.ppf(u)
                qs = np.quantile(col, probs)
                marginals.append(
                    {
                        "t": "c",
                        "q": [_sigfig_round(float(v), sigfigs) for v in qs],
                    }
                )

        # Select per-class GMM component count via BIC strictly on Zc
        if cov_type == "full":
            min_per_comp = max(20, int(1.5 * d))
        else:
            min_per_comp = max(12, d)
        allowed_k = max(1, min(max_components, nc // min_per_comp))

        best_gmm: GaussianMixture | None = None
        best_bic = float("inf")
        reg_covar = 0.03 if (cov_type == "full" and nc < 4 * d) else 0.015

        for k in range(1, allowed_k + 1):
            gmm = GaussianMixture(
                n_components=k,
                covariance_type=cov_type,
                reg_covar=reg_covar,
                n_init=3,
                max_iter=200,
                random_state=int(seed + cls * 100 + k),
            )
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                gmm.fit(Zc)
            bic = float(gmm.bic(Zc))
            if bic < best_bic:
                best_bic = bic
                best_gmm = gmm

        assert best_gmm is not None
        means = [[_sigfig_round(float(v), sigfigs) for v in m] for m in best_gmm.means_]
        weights = [_sigfig_round(float(w), sigfigs) for w in best_gmm.weights_]
        if cov_type == "full":
            covs = [_pack_upper_triangle(best_gmm.covariances_[k], sigfigs) for k in range(best_gmm.n_components)]
        else:
            covs = [[_sigfig_round(float(v), sigfigs) for v in c] for c in best_gmm.covariances_]

        class_models.append(
            {
                "y": int(cls),
                "n": int(nc),
                "m": marginals,
                "k": int(best_gmm.n_components),
                "w": weights,
                "mu": means,
                "cov": covs,
            }
        )

    return {
        "v": 1,
        "d": int(d),
        "n_train": int(n_train),
        "cov_type": cov_type,
        "sigfigs": int(sigfigs),
        "classes": class_models,
    }


def compile_gmm_copula_artifact(
    X_train: np.ndarray,
    y_train: np.ndarray,
    seed: int = SEED,
    max_bytes: int = MAX_ARTIFACT_BYTES,
) -> tuple[bytes, dict[str, Any]]:
    """Fit and serialize a compact <= 25 KB JSON+zlib rank-Gaussian-copula + GMM artifact.

    Strictly operates on (X_train, y_train) only.
    """
    is_discrete = _detect_discrete_columns(X_train)
    last_size = None

    for tier_idx, (max_k, cov_type, max_knots, sigfigs) in enumerate(BUDGET_LADDER):
        payload = _compile_for_tier(
            X_train=X_train,
            y_train=y_train,
            is_discrete=is_discrete,
            max_components=max_k,
            cov_type=cov_type,
            max_knots=max_knots,
            sigfigs=sigfigs,
            seed=seed,
        )
        json_bytes = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
        zlib_bytes = zlib.compress(json_bytes, level=9)
        last_size = len(zlib_bytes)
        if last_size <= max_bytes:
            meta = {
                "compiled_json_bytes": len(json_bytes),
                "compiled_zlib_bytes": len(zlib_bytes),
                "artifact_sha256": sha256_bytes(zlib_bytes),
                "budget_tier_index": tier_idx,
                "cov_type": cov_type,
                "sigfigs": sigfigs,
                "max_knots": max_knots,
                "components_per_class": {str(cm["y"]): int(cm["k"]) for cm in payload["classes"]},
                "n_discrete_cols": int(sum(is_discrete)),
                "within_25kb_budget": len(zlib_bytes) <= max_bytes,
            }
            assert len(zlib_bytes) <= max_bytes
            return zlib_bytes, meta

    raise RuntimeError(
        f"Could not fit compiled artifact within {max_bytes} bytes (smallest achieved: {last_size})"
    )


def _allocate_class_counts(class_ns: list[int], total_samples: int) -> list[int]:
    """Deterministic largest-remainder class-count allocation guaranteeing >= 1 per class."""
    n_classes = len(class_ns)
    if total_samples < n_classes:
        raise ValueError(f"total_samples={total_samples} < n_classes={n_classes}")
    total_orig = float(sum(class_ns))
    raw = [total_samples * (nc / total_orig) for nc in class_ns]
    counts = [max(1, int(math.floor(r))) for r in raw]
    # Adjust to match total_samples exactly
    while sum(counts) < total_samples:
        remainders = [raw[i] - counts[i] for i in range(n_classes)]
        idx = int(np.argmax(remainders))
        counts[idx] += 1
    while sum(counts) > total_samples:
        # Decrement class with largest excess above 1
        candidates = [(counts[i] - raw[i], i) for i in range(n_classes) if counts[i] > 1]
        _, idx = max(candidates)
        counts[idx] -= 1
    assert sum(counts) == total_samples
    return counts


def sample_from_artifact_bytes(
    artifact_bytes: bytes,
    n_samples: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Deserialize ONLY from compressed JSON+zlib artifact bytes and sample synthetic rows."""
    payload = json.loads(zlib.decompress(artifact_bytes).decode("utf-8"))
    d = int(payload["d"])
    cov_type = str(payload["cov_type"])
    class_models = payload["classes"]
    rng = np.random.default_rng(seed)

    counts = _allocate_class_counts([int(cm["n"]) for cm in class_models], n_samples)

    X_parts: list[np.ndarray] = []
    y_parts: list[np.ndarray] = []

    for cm, nc_synth in zip(class_models, counts):
        cls = int(cm["y"])
        k = int(cm["k"])
        weights = np.asarray(cm["w"], dtype=np.float64)
        weights = np.maximum(weights, 1e-12)
        weights = weights / np.sum(weights)
        means = np.asarray(cm["mu"], dtype=np.float64)

        comp_ids = rng.choice(k, size=nc_synth, p=weights)
        Z = np.empty((nc_synth, d), dtype=np.float64)
        for comp in range(k):
            mask = comp_ids == comp
            m_count = int(np.sum(mask))
            if m_count == 0:
                continue
            if cov_type == "full":
                cov = _unpack_upper_triangle(cm["cov"][comp], d)
                Z[mask] = rng.multivariate_normal(means[comp], cov, size=m_count)
            else:
                var = np.maximum(np.asarray(cm["cov"][comp], dtype=np.float64), 1e-4)
                Z[mask] = rng.normal(means[comp], np.sqrt(var), size=(m_count, d))

        U = np.clip(norm.cdf(Z), 1e-6, 1.0 - 1e-6)
        Xc_synth = np.empty((nc_synth, d), dtype=np.float64)
        for j, marg in enumerate(cm["m"]):
            if marg["t"] == "d":
                vals = np.asarray(marg["v"], dtype=np.float64)
                cdf = np.asarray(marg["c"] + [1.0], dtype=np.float64)
                idx = np.clip(np.searchsorted(cdf, U[:, j], side="right"), 0, len(vals) - 1)
                Xc_synth[:, j] = vals[idx]
            else:
                q = np.asarray(marg["q"], dtype=np.float64)
                probs = _quantile_prob_grid(len(q))
                Xc_synth[:, j] = np.interp(U[:, j], probs, q)

        X_parts.append(Xc_synth)
        y_parts.append(np.full(nc_synth, cls, dtype=int))

    X_synth = np.vstack(X_parts)
    y_synth = np.concatenate(y_parts)
    perm = rng.permutation(len(y_synth))
    return X_synth[perm], y_synth[perm]


def serialize_real_rows_csv_zlib(X: np.ndarray, y: np.ndarray, sigfigs: int = 4) -> bytes:
    """Serialize real tabular rows as compact CSV + zlib(9) at matched float precision."""
    lines: list[str] = []
    fmt = f"{{:.{sigfigs}g}}"
    for row, label in zip(X, y):
        vals = [fmt.format(float(v)) for v in row]
        vals.append(str(int(label)))
        lines.append(",".join(vals))
    raw_csv = ("\n".join(lines) + "\n").encode("utf-8")
    return zlib.compress(raw_csv, level=9)


def deserialize_real_rows_csv_zlib(blob: bytes) -> tuple[np.ndarray, np.ndarray]:
    """Decode the exact charged CSV+zlib matched-byte payload back into float features and int labels."""
    text = zlib.decompress(blob).decode("utf-8").strip()
    rows = [line.split(",") for line in text.splitlines() if line.strip()]
    arr = np.asarray([[float(tok) for tok in r[:-1]] for r in rows], dtype=np.float64)
    labels = np.asarray([int(r[-1]) for r in rows], dtype=int)
    return arr, labels


def build_real_matched_bytes_subsample(
    X_train: np.ndarray,
    y_train: np.ndarray,
    target_bytes: int,
    sigfigs: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    """Select the largest stratified real training subsample whose CSV+zlib size <= target_bytes."""
    n_train = len(y_train)
    classes = sorted(int(c) for c in np.unique(y_train))
    n_classes = len(classes)
    rng = np.random.default_rng(seed)

    # Pre-shuffle indices within each class once so prefixes grow monotonically
    class_indices: dict[int, np.ndarray] = {}
    class_ns: list[int] = []
    for cls in classes:
        idx = np.where(y_train == cls)[0]
        class_indices[cls] = rng.permutation(idx)
        class_ns.append(len(idx))

    def subsample_of_size(m: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        counts = _allocate_class_counts(class_ns, m)
        chosen = np.concatenate([class_indices[cls][:cnt] for cls, cnt in zip(classes, counts)])
        # Canonical deterministic order for serialization & training
        chosen = np.sort(chosen)
        return X_train[chosen], y_train[chosen], chosen

    full_blob = serialize_real_rows_csv_zlib(X_train, y_train, sigfigs=sigfigs)
    full_bytes = len(full_blob)
    if full_bytes <= target_bytes:
        X_dec, y_dec = deserialize_real_rows_csv_zlib(full_blob)
        return (
            X_dec,
            y_dec,
            {
                "real_full_csv_zlib_bytes": full_bytes,
                "real_matched_csv_zlib_bytes": full_bytes,
                "target_compiled_zlib_bytes": target_bytes,
                "matched_n_rows": n_train,
                "full_n_rows": n_train,
                "row_retention_ratio": 1.0,
                "byte_match_ratio": round(full_bytes / float(target_bytes), 4),
                "capped_at_full_train": True,
                "matched_bytes_decoded_from_payload": True,
                "selected_train_indices_sha256": _array_sha256(np.arange(n_train)),
            },
        )

    min_m = min(n_train, max(n_classes, 2 * n_classes))
    lo, hi = min_m, n_train
    best_m = min_m
    best_size = len(serialize_real_rows_csv_zlib(*subsample_of_size(min_m)[:2], sigfigs=sigfigs))

    while lo <= hi:
        mid = (lo + hi) // 2
        Xm, ym, _ = subsample_of_size(mid)
        sz = len(serialize_real_rows_csv_zlib(Xm, ym, sigfigs=sigfigs))
        if sz <= target_bytes:
            best_m = mid
            best_size = sz
            lo = mid + 1
        else:
            hi = mid - 1

    # Verify next row size (if best_m < n_train) to ensure tight byte-budget utilization
    next_size = None
    if best_m < n_train:
        X_next, y_next, _ = subsample_of_size(best_m + 1)
        next_size = len(serialize_real_rows_csv_zlib(X_next, y_next, sigfigs=sigfigs))

    X_sub, y_sub, chosen_idx = subsample_of_size(best_m)
    best_blob = serialize_real_rows_csv_zlib(X_sub, y_sub, sigfigs=sigfigs)
    assert len(best_blob) == best_size
    X_dec, y_dec = deserialize_real_rows_csv_zlib(best_blob)
    return (
        X_dec,
        y_dec,
        {
            "real_full_csv_zlib_bytes": full_bytes,
            "real_matched_csv_zlib_bytes": best_size,
            "next_row_csv_zlib_bytes": next_size,
            "target_compiled_zlib_bytes": target_bytes,
            "matched_n_rows": int(best_m),
            "full_n_rows": int(n_train),
            "row_retention_ratio": round(best_m / float(n_train), 4),
            "byte_match_ratio": round(best_size / float(target_bytes), 4),
            "capped_at_full_train": False,
            "matched_bytes_decoded_from_payload": True,
            "selected_train_indices_sha256": _array_sha256(chosen_idx),
        },
    )


def compute_dcr_diagnostic(
    X_train: np.ndarray,
    X_test: np.ndarray,
    X_synth: np.ndarray,
    y_train: np.ndarray,
    seed: int,
) -> dict[str, Any]:
    """Nearest-neighbor Distance to Closest Record (DCR) memorization diagnostic.

    Explicitly NOT a formal differential privacy bound.
    """
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)
    X_synth_s = scaler.transform(X_synth)

    nn_train = NearestNeighbors(n_neighbors=1, metric="euclidean").fit(X_train_s)
    nn_test = NearestNeighbors(n_neighbors=1, metric="euclidean").fit(X_test_s)

    d_train = nn_train.kneighbors(X_synth_s, return_distance=True)[0][:, 0]
    d_test = nn_test.kneighbors(X_synth_s, return_distance=True)[0][:, 0]

    # Equal-N control: subsample X_train to exact len(X_test) to remove 70/30 sample-size bias
    rng = np.random.default_rng(seed)
    n_match = min(len(X_train_s), len(X_test_s))
    classes = sorted(int(c) for c in np.unique(y_train))
    class_ns = [int(np.sum(y_train == c)) for c in classes]
    counts = _allocate_class_counts(class_ns, n_match)
    idx_match = np.concatenate(
        [rng.choice(np.where(y_train == c)[0], size=cnt, replace=False) for c, cnt in zip(classes, counts)]
    )
    nn_train_eq = NearestNeighbors(n_neighbors=1, metric="euclidean").fit(X_train_s[idx_match])
    d_train_eq = nn_train_eq.kneighbors(X_synth_s, return_distance=True)[0][:, 0]

    med_train = float(np.median(d_train))
    med_test = float(np.median(d_test))
    med_train_eq = float(np.median(d_train_eq))

    return {
        "diagnostic_not_formal_dp": True,
        "privacy_disclaimer": (
            "Nearest-neighbor DCR is an empirical memorization diagnostic only; "
            "it is NOT a formal differential privacy guarantee."
        ),
        "n_synth_evaluated": int(len(X_synth)),
        "median_d_to_train": round(med_train, 6),
        "median_d_to_test": round(med_test, 6),
        "dcr_median_ratio_train_over_test": round(med_train / max(med_test, 1e-12), 6),
        "dcr_pointwise_median_ratio": round(float(np.median(d_train / np.maximum(d_test, 1e-12))), 6),
        "frac_closer_to_train_raw": round(float(np.mean(d_train < d_test)), 6),
        "median_d_to_train_size_matched": round(med_train_eq, 6),
        "dcr_size_matched_ratio_train_over_test": round(med_train_eq / max(med_test, 1e-12), 6),
        "frac_closer_to_train_size_matched": round(float(np.mean(d_train_eq < d_test)), 6),
        "exact_duplicate_rate": round(float(np.mean(d_train < 1e-9)), 6),
    }


def evaluate_arm(
    X_arm_train: np.ndarray,
    y_arm_train: np.ndarray,
    X_test: np.ndarray,
    y_test: np.ndarray,
    evaluator_name: str,
    seed: int,
) -> dict[str, float]:
    """Train a matched-budget downstream evaluator strictly on arm train data, score on sealed test."""
    if evaluator_name == "HistGradientBoostingClassifier":
        model = HistGradientBoostingClassifier(
            max_iter=200,
            max_depth=6,
            learning_rate=0.05,
            min_samples_leaf=5,
            early_stopping=False,
            random_state=seed,
        )
    elif evaluator_name == "LogisticRegression":
        model = Pipeline(
            [
                ("scaler", StandardScaler()),
                ("clf", LogisticRegression(max_iter=2000, random_state=seed)),
            ]
        )
    else:
        raise ValueError(f"Unknown evaluator: {evaluator_name}")

    model.fit(X_arm_train, y_arm_train)
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)

    classes = np.unique(y_test)
    if len(classes) == 2:
        roc_auc = float(roc_auc_score(y_test, y_proba[:, 1]))
    else:
        roc_auc = float(roc_auc_score(y_test, y_proba, multi_class="ovr", average="macro"))
    macro_f1 = float(f1_score(y_test, y_pred, average="macro", zero_division=0))

    assert math.isfinite(roc_auc) and 0.0 <= roc_auc <= 1.0
    assert math.isfinite(macro_f1) and 0.0 <= macro_f1 <= 1.0

    return {
        "roc_auc": round(roc_auc, 6),
        "macro_f1": round(macro_f1, 6),
    }


def _classify_comparison(
    obs: float,
    ci_lo: float,
    ci_hi: float,
    kind: str,
) -> str:
    """Honest pre-registered classification of paired differences."""
    if kind == "vs_matched_bytes":
        if ci_hi < 0.0:
            return "LOSS"
        if ci_lo > 0.0:
            return "WIN"
        return "HOLD / LOSS (point < 0, CI spans 0)" if obs < 0.0 else "HOLD / INCONCLUSIVE (CI spans 0)"
    if kind == "vs_real_full":
        # PREREGISTRATION.md E-8 disconfirming rule:
        # "stays > 0.05 below real_full with 95% CI excluding zero -> HOLD / LOSS explicitly"
        if obs < -0.05 and ci_hi < 0.0:
            return "HOLD / LOSS (>0.05 below real_full, 95% CI excludes 0)"
        if ci_hi < 0.0:
            return "WITHIN_TOLERANCE_LOSS (<=0.05 below real_full, 95% CI excludes 0)"
        if ci_lo > 0.0:
            return "WIN"
        return "HOLD / PARITY (CI spans 0)"
    raise ValueError(f"Unknown comparison kind: {kind}")


def summarize_paired_comparisons(records: list[dict[str, Any]], seed: int = SEED) -> dict[str, Any]:
    """Compute paired differences + 5,000-resample paired bootstrap 95% CIs over the 12 cells."""
    lookup: dict[tuple[str, str, str], dict[str, Any]] = {}
    for rec in records:
        key = (rec["regime"], rec["evaluator"], rec["arm"])
        lookup[key] = rec

    cells = [(reg, ev) for reg in REGIME_ORDER for ev in EVALUATOR_ORDER]
    assert len(cells) == 12

    comparisons = [
        ("compiled_4x_minus_real_matched_bytes", "compiled_gmm_copula_4x", "real_matched_bytes", "vs_matched_bytes"),
        ("compiled_4x_minus_real_full", "compiled_gmm_copula_4x", "real_full", "vs_real_full"),
        ("compiled_1x_minus_real_matched_bytes", "compiled_gmm_copula_1x", "real_matched_bytes", "vs_matched_bytes"),
        ("compiled_1x_minus_real_full", "compiled_gmm_copula_1x", "real_full", "vs_real_full"),
        ("compiled_4x_minus_compiled_1x", "compiled_gmm_copula_4x", "compiled_gmm_copula_1x", "vs_matched_bytes"),
    ]

    summary: dict[str, Any] = {}
    for comp_name, arm_a, arm_b, kind in comparisons:
        comp_entry: dict[str, Any] = {"n_paired_cells": len(cells), "metrics": {}}
        for metric in ("roc_auc", "macro_f1"):
            xs = [float(lookup[(r, e, arm_a)][metric]) for r, e in cells]
            ys = [float(lookup[(r, e, arm_b)][metric]) for r, e in cells]
            diffs = [x - y for x, y in zip(xs, ys)]

            mean_obs, mean_lo, mean_hi = paired_bootstrap_ci(
                xs, ys, n_resamples=N_BOOTSTRAP, seed=seed, stat="mean"
            )
            # Regime-clustered bootstrap (6 regimes resampled with replacement, keeping both evaluators paired)
            reg_xs = [
                float(np.mean([float(lookup[(r, ev, arm_a)][metric]) for ev in EVALUATOR_ORDER]))
                for r in REGIME_ORDER
            ]
            reg_ys = [
                float(np.mean([float(lookup[(r, ev, arm_b)][metric]) for ev in EVALUATOR_ORDER]))
                for r in REGIME_ORDER
            ]
            _, clust_lo, clust_hi = paired_bootstrap_ci(
                reg_xs, reg_ys, n_resamples=N_BOOTSTRAP, seed=seed, stat="mean"
            )
            med_obs, med_lo, med_hi = paired_bootstrap_ci(
                xs, ys, n_resamples=N_BOOTSTRAP, seed=seed, stat="median"
            )

            # By-evaluator breakdown (6 cells each)
            by_eval: dict[str, Any] = {}
            for ev in EVALUATOR_ORDER:
                ev_xs = [float(lookup[(r, ev, arm_a)][metric]) for r in REGIME_ORDER]
                ev_ys = [float(lookup[(r, ev, arm_b)][metric]) for r in REGIME_ORDER]
                em_obs, em_lo, em_hi = paired_bootstrap_ci(
                    ev_xs, ev_ys, n_resamples=N_BOOTSTRAP, seed=seed, stat="mean"
                )
                by_eval[ev] = {
                    "n_cells": len(REGIME_ORDER),
                    "mean_diff": round(em_obs, 6),
                    "mean_ci_95": [round(em_lo, 6), round(em_hi, 6)],
                    "wins": sum(1 for a, b in zip(ev_xs, ev_ys) if a > b + 1e-12),
                    "ties": sum(1 for a, b in zip(ev_xs, ev_ys) if abs(a - b) <= 1e-12),
                    "losses": sum(1 for a, b in zip(ev_xs, ev_ys) if a < b - 1e-12),
                }

            comp_entry["metrics"][metric] = {
                "mean_diff": round(mean_obs, 6),
                "mean_ci_95": [round(mean_lo, 6), round(mean_hi, 6)],
                "regime_clustered_mean_ci_95": [round(clust_lo, 6), round(clust_hi, 6)],
                "median_diff": round(med_obs, 6),
                "median_ci_95": [round(med_lo, 6), round(med_hi, 6)],
                "iqr_diff": [round(quantile(diffs, 0.25), 6), round(quantile(diffs, 0.75), 6)],
                "min_diff": round(min(diffs), 6),
                "max_diff": round(max(diffs), 6),
                "wins": sum(1 for d in diffs if d > 1e-12),
                "ties": sum(1 for d in diffs if abs(d) <= 1e-12),
                "losses": sum(1 for d in diffs if d < -1e-12),
                "status": _classify_comparison(mean_obs, mean_lo, mean_hi, kind),
                "by_evaluator": by_eval,
                "per_cell_diffs": [
                    {
                        "regime": r,
                        "evaluator": e,
                        "arm_a": round(x, 6),
                        "arm_b": round(y, 6),
                        "diff": round(x - y, 6),
                    }
                    for (r, e), x, y in zip(cells, xs, ys)
                ],
            }
        summary[comp_name] = comp_entry
    return summary


def run_pilot(output_dir: Path | None = None, seed: int = SEED) -> dict[str, Any]:
    """Execute the full pre-registered E-8 pilot across all 6 regimes and write outputs."""
    raw_regimes = load_raw_regimes(seed=seed)

    records: list[dict[str, Any]] = []
    regime_summaries: dict[str, Any] = {}

    for reg_idx, reg_name in enumerate(REGIME_ORDER):
        raw = raw_regimes[reg_name]
        reg_seed = seed + reg_idx * 1000

        # 1. STRICT split-before-fitting (70/30 BEFORE any PCA, median, scaler, or generator)
        split = split_and_prepare_regime(raw, seed=reg_seed)
        n_train, n_features = split.X_train.shape
        n_test = len(split.X_test)
        classes, train_counts = np.unique(split.y_train, return_counts=True)
        _, test_counts = np.unique(split.y_test, return_counts=True)

        # 2. Compile <= 25 KB JSON+zlib rank-Gaussian-copula + GMM strictly on (X_train, y_train)
        artifact_bytes, artifact_meta = compile_gmm_copula_artifact(
            X_train=split.X_train,
            y_train=split.y_train,
            seed=reg_seed + 10,
            max_bytes=MAX_ARTIFACT_BYTES,
        )
        assert len(artifact_bytes) <= MAX_ARTIFACT_BYTES

        # 3. Sample 1x and 4x synthetic datasets STRICTLY from deserialized compressed bytes
        X_synth_1x, y_synth_1x = sample_from_artifact_bytes(
            artifact_bytes=artifact_bytes,
            n_samples=n_train,
            seed=reg_seed + 21,
        )
        X_synth_4x, y_synth_4x = sample_from_artifact_bytes(
            artifact_bytes=artifact_bytes,
            n_samples=4 * n_train,
            seed=reg_seed + 24,
        )

        # 4. Build stratified byte-matched real training subsample strictly from (X_train, y_train)
        X_matched, y_matched, byte_match_meta = build_real_matched_bytes_subsample(
            X_train=split.X_train,
            y_train=split.y_train,
            target_bytes=artifact_meta["compiled_zlib_bytes"],
            sigfigs=artifact_meta["sigfigs"],
            seed=reg_seed + 30,
        )

        # 5. Nearest-neighbor DCR memorization diagnostic (explicitly NOT formal DP)
        dcr_1x = compute_dcr_diagnostic(
            X_train=split.X_train,
            X_test=split.X_test,
            X_synth=X_synth_1x,
            y_train=split.y_train,
            seed=reg_seed + 41,
        )
        dcr_4x = compute_dcr_diagnostic(
            X_train=split.X_train,
            X_test=split.X_test,
            X_synth=X_synth_4x,
            y_train=split.y_train,
            seed=reg_seed + 44,
        )

        arms_data: dict[str, tuple[np.ndarray, np.ndarray, int]] = {
            "real_full": (split.X_train, split.y_train, byte_match_meta["real_full_csv_zlib_bytes"]),
            "real_matched_bytes": (X_matched, y_matched, byte_match_meta["real_matched_csv_zlib_bytes"]),
            "compiled_gmm_copula_1x": (X_synth_1x, y_synth_1x, artifact_meta["compiled_zlib_bytes"]),
            "compiled_gmm_copula_4x": (X_synth_4x, y_synth_4x, artifact_meta["compiled_zlib_bytes"]),
        }

        arm_eval_table: dict[str, dict[str, dict[str, float]]] = {}
        for arm_name in ARM_ORDER:
            X_arm, y_arm, arm_bytes = arms_data[arm_name]
            arm_eval_table[arm_name] = {}
            for ev_idx, ev_name in enumerate(EVALUATOR_ORDER):
                scores = evaluate_arm(
                    X_arm_train=X_arm,
                    y_arm_train=y_arm,
                    X_test=split.X_test,
                    y_test=split.y_test,
                    evaluator_name=ev_name,
                    seed=reg_seed + 100 + ev_idx,
                )
                arm_eval_table[arm_name][ev_name] = scores
                records.append(
                    {
                        "experiment": "E-8",
                        "seed": seed,
                        "regime": reg_name,
                        "arm": arm_name,
                        "evaluator": ev_name,
                        "roc_auc": scores["roc_auc"],
                        "macro_f1": scores["macro_f1"],
                        "arm_train_rows": int(len(y_arm)),
                        "arm_serialized_zlib_bytes": int(arm_bytes),
                        "compiled_zlib_bytes": int(artifact_meta["compiled_zlib_bytes"]),
                        "real_full_csv_zlib_bytes": int(byte_match_meta["real_full_csv_zlib_bytes"]),
                        "n_train_total": int(n_train),
                        "n_test_sealed": int(n_test),
                        "n_features": int(n_features),
                        "n_classes": int(len(classes)),
                        "split_before_fitting": True,
                        "diagnostic_not_formal_dp": True,
                        "dcr_median_ratio_train_over_test": (
                            dcr_1x["dcr_median_ratio_train_over_test"]
                            if arm_name == "compiled_gmm_copula_1x"
                            else dcr_4x["dcr_median_ratio_train_over_test"]
                            if arm_name == "compiled_gmm_copula_4x"
                            else None
                        ),
                    }
                )

        compression_ratio = byte_match_meta["real_full_csv_zlib_bytes"] / float(
            artifact_meta["compiled_zlib_bytes"]
        )
        regime_summaries[reg_name] = {
            "description": split.description,
            "n_total": int(n_train + n_test),
            "n_train": int(n_train),
            "n_test_sealed": int(n_test),
            "n_features": int(n_features),
            "n_classes": int(len(classes)),
            "train_class_counts": {str(int(c)): int(cnt) for c, cnt in zip(classes, train_counts)},
            "test_class_counts": {str(int(c)): int(cnt) for c, cnt in zip(classes, test_counts)},
            "train_only_metadata": split.train_only_metadata,
            "train_sha256": split.train_sha256,
            "test_sha256": split.test_sha256,
            "artifact": artifact_meta,
            "byte_matching": byte_match_meta,
            "compression_ratio_real_over_compiled": round(compression_ratio, 4),
            "dcr_1x": dcr_1x,
            "dcr_4x": dcr_4x,
            "scores": arm_eval_table,
        }

    paired_stats = summarize_paired_comparisons(records, seed=seed)

    # Honest overall pre-registered verdict check
    disconfirming_triggers: list[str] = []
    for arm_label, vs_mb_key, vs_full_key in (
        ("compiled_4x", "compiled_4x_minus_real_matched_bytes", "compiled_4x_minus_real_full"),
        ("compiled_1x", "compiled_1x_minus_real_matched_bytes", "compiled_1x_minus_real_full"),
    ):
        for metric in ("roc_auc", "macro_f1"):
            mb = paired_stats[vs_mb_key]["metrics"][metric]
            rf = paired_stats[vs_full_key]["metrics"][metric]
            if mb["mean_ci_95"][1] < 0.0:
                disconfirming_triggers.append(
                    f"{arm_label} LOSES to real_matched_bytes on {metric} "
                    f"(mean={mb['mean_diff']:+.4f}, 95% CI [{mb['mean_ci_95'][0]:+.4f}, {mb['mean_ci_95'][1]:+.4f}])"
                )
            if rf["mean_diff"] < -0.05 and rf["mean_ci_95"][1] < 0.0:
                disconfirming_triggers.append(
                    f"{arm_label} stays >0.05 below real_full on {metric} with 95% CI excluding zero "
                    f"(mean={rf['mean_diff']:+.4f}, 95% CI [{rf['mean_ci_95'][0]:+.4f}, {rf['mean_ci_95'][1]:+.4f}])"
                )

    verdict = "HOLD / LOSS" if disconfirming_triggers else "PASS / CONFIRMED"

    # Validate complete tabular evaluation grid with pandas and compute arm aggregates
    records_df = pd.DataFrame(records)
    assert len(records_df) == len(REGIME_ORDER) * len(ARM_ORDER) * len(EVALUATOR_ORDER)
    assert not records_df[["roc_auc", "macro_f1"]].isna().any().any()

    arm_aggregates: dict[str, Any] = {}
    for arm_name in ARM_ORDER:
        sub_df = records_df.loc[records_df["arm"] == arm_name]
        aucs = sub_df["roc_auc"].tolist()
        f1s = sub_df["macro_f1"].tolist()
        arm_aggregates[arm_name] = {
            "n_cells": int(len(sub_df)),
            "roc_auc_mean": round(float(sub_df["roc_auc"].mean()), 6),
            "roc_auc_median": round(quantile(aucs, 0.5), 6),
            "roc_auc_iqr": [round(quantile(aucs, 0.25), 6), round(quantile(aucs, 0.75), 6)],
            "macro_f1_mean": round(float(sub_df["macro_f1"].mean()), 6),
            "macro_f1_median": round(quantile(f1s, 0.5), 6),
            "macro_f1_iqr": [round(quantile(f1s, 0.25), 6), round(quantile(f1s, 0.75), 6)],
        }

    summary = {
        "experiment_id": "E-8",
        "title": "Open Tabular Split-Before-Fitting Confirmation Pilot",
        "seed": seed,
        "test_split_fraction": TEST_SIZE,
        "n_bootstrap_resamples": N_BOOTSTRAP,
        "max_artifact_bytes": MAX_ARTIFACT_BYTES,
        "n_regimes": len(REGIME_ORDER),
        "n_evaluators": len(EVALUATOR_ORDER),
        "n_paired_cells": len(REGIME_ORDER) * len(EVALUATOR_ORDER),
        "n_total_evaluations": len(records),
        "split_before_fitting_enforced": True,
        "diagnostic_not_formal_dp": True,
        "privacy_disclaimer": (
            "Nearest-neighbor DCR is an empirical memorization diagnostic only; "
            "it is NOT a formal differential privacy bound."
        ),
        "scope_note": (
            "Pre-registered open/synthetic tabular confirmation pilot on 6 deterministic regimes; "
            "does NOT substitute for domain-specific private enterprise panels or formal DP audits."
        ),
        "preregistered_verdict": verdict,
        "disconfirming_triggers": disconfirming_triggers,
        "arm_aggregates": arm_aggregates,
        "paired_comparisons": paired_stats,
        "regimes": regime_summaries,
    }

    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
        jsonl_path = output_dir / "results.jsonl"
        if jsonl_path.exists():
            jsonl_path.unlink()
        for rec in records:
            append_jsonl(jsonl_path, rec)
        summary_path = output_dir / "summary.json"
        summary_path.write_text(json.dumps(summary, indent=2, sort_keys=False) + "\n", encoding="utf-8")

    return summary


def print_report(summary: dict[str, Any]) -> None:
    """Print concise, transparent table including every loss/hold identically to wins."""
    print(f"=== {summary['experiment_id']}: {summary['title']} (seed={summary['seed']}) ===")
    print(f"Pre-registered verdict: {summary['preregistered_verdict']}")
    if summary["disconfirming_triggers"]:
        print("Disconfirming triggers (reported honestly):")
        for trig in summary["disconfirming_triggers"]:
            print(f"  - {trig}")

    print("\n--- Artifacts, Byte Matching & DCR (diagnostic_not_formal_dp=True) ---")
    header = (
        f"{'Regime':<22} {'CompB':>6} {'FullB':>7} {'Ratio':>6} "
        f"{'MatchN/FullN':>13} {'Cov/K':>10} {'DCR1x(raw/eqN)':>16} {'DCR4x(raw/eqN)':>16}"
    )
    print(header)
    print("-" * len(header))
    for reg_name in REGIME_ORDER:
        r = summary["regimes"][reg_name]
        art = r["artifact"]
        bm = r["byte_matching"]
        d1 = r["dcr_1x"]
        d4 = r["dcr_4x"]
        k_vals = sorted(set(art["components_per_class"].values()))
        k_str = f"{art['cov_type']}/{k_vals[0]}" if len(k_vals) == 1 else f"{art['cov_type']}/{min(k_vals)}-{max(k_vals)}"
        print(
            f"{reg_name:<22} {art['compiled_zlib_bytes']:>6d} {bm['real_full_csv_zlib_bytes']:>7d} "
            f"{r['compression_ratio_real_over_compiled']:>5.2f}x "
            f"{bm['matched_n_rows']:>5d}/{bm['full_n_rows']:<7d} {k_str:>10} "
            f"{d1['dcr_median_ratio_train_over_test']:.3f}/{d1['dcr_size_matched_ratio_train_over_test']:.3f}      "
            f"{d4['dcr_median_ratio_train_over_test']:.3f}/{d4['dcr_size_matched_ratio_train_over_test']:.3f}"
        )

    print("\n--- Per-Cell TSTR Utility (ROC-AUC / Macro-F1 on Sealed 30% Test Split) ---")
    tstr_hdr = (
        f"{'Regime':<21} {'Eval':<6}  {'real_full':<13}  {'real_matched':<13}  "
        f"{'compiled_1x':<13}  {'compiled_4x':<13}"
    )
    print(tstr_hdr)
    print("-" * len(tstr_hdr))
    for reg_name in REGIME_ORDER:
        r = summary["regimes"][reg_name]
        for ev_name in EVALUATOR_ORDER:
            short_ev = "HGB" if ev_name.startswith("Hist") else "LogReg"
            row_parts = [f"{reg_name:<21} {short_ev:<6}"]
            for arm in ARM_ORDER:
                sc = r["scores"][arm][ev_name]
                row_parts.append(f"{sc['roc_auc']:.4f}/{sc['macro_f1']:.4f}")
            print("  ".join(row_parts))

    print("\n--- Paired Differences Across 12 Cells (5,000-Resample Paired Bootstrap 95% CI) ---")
    for comp_name in (
        "compiled_4x_minus_real_matched_bytes",
        "compiled_4x_minus_real_full",
        "compiled_1x_minus_real_matched_bytes",
        "compiled_1x_minus_real_full",
        "compiled_4x_minus_compiled_1x",
    ):
        comp = summary["paired_comparisons"][comp_name]
        print(f"\n[{comp_name}] (n={comp['n_paired_cells']} cells)")
        for metric in ("roc_auc", "macro_f1"):
            m = comp["metrics"][metric]
            print(
                f"  {metric:<9} mean={m['mean_diff']:+.4f} 95%CI[{m['mean_ci_95'][0]:+.4f}, {m['mean_ci_95'][1]:+.4f}] "
                f"med={m['median_diff']:+.4f} (W/T/L={m['wins']}/{m['ties']}/{m['losses']}) -> {m['status']}"
            )
            losses = [c for c in m["per_cell_diffs"] if c["diff"] < -1e-12]
            if losses:
                worst = min(losses, key=lambda c: c["diff"])
                print(
                    f"            cell losses ({len(losses)}/{comp['n_paired_cells']}): "
                    f"worst={worst['regime']}/{worst['evaluator']} ({worst['diff']:+.4f})"
                )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run E-8 Open Tabular Split-Before-Fitting Pilot")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Directory to write results.jsonl and summary.json",
    )
    parser.add_argument("--seed", type=int, default=SEED, help="Fixed master random seed")
    args = parser.parse_args(argv)

    summary = run_pilot(output_dir=args.output_dir, seed=args.seed)
    print_report(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
