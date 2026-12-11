#!/usr/bin/env python3
"""Verification test suite for E-8 Open Tabular Split-Before-Fitting Confirmation Pilot."""
from __future__ import annotations

import dataclasses
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest

E8_DIR = Path(__file__).resolve().parent
EXPERIMENTS_DIR = E8_DIR.parent
for p in (str(E8_DIR), str(EXPERIMENTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from common.stats import paired_bootstrap_ci, read_jsonl
import run_e8


@pytest.fixture(scope="module")
def raw_regimes() -> dict[str, run_e8.RawRegime]:
    return run_e8.load_raw_regimes(seed=run_e8.SEED)


def test_split_before_fitting_disjoint_and_zero_leakage_canary(
    raw_regimes: dict[str, run_e8.RawRegime],
) -> None:
    """Adversarial canary: corrupting test rows must not change train transforms, artifact, or matched subsample."""
    for reg_idx, reg_name in enumerate(run_e8.REGIME_ORDER):
        raw = raw_regimes[reg_name]
        reg_seed = run_e8.SEED + reg_idx * 1000
        clean = run_e8.split_and_prepare_regime(raw, seed=reg_seed)

        # Basic strict split partition assertions
        assert len(np.intersect1d(clean.train_idx, clean.test_idx)) == 0
        assert len(clean.train_idx) + len(clean.test_idx) == len(raw.X_raw)
        assert abs(len(clean.test_idx) / len(raw.X_raw) - run_e8.TEST_SIZE) < 0.02

        # Build adversarial copy with massively corrupted held-out test rows
        X_poison = raw.X_raw.copy()
        X_poison[clean.test_idx] = X_poison[clean.test_idx] * 1e5 + 99999.0
        y_poison = raw.y_raw.copy()
        if raw.binarize_at_train_median:
            # ShuffleSplit does not inspect y_raw; shift 99% of y_test by +1e6 (keeping 1 row at -1e6
            # so both classes still appear in y_test) -> shifts global median dramatically while
            # leaving a leak-free train-only median bit-for-bit unchanged.
            y_poison[clean.test_idx] = y_poison[clean.test_idx] + 1e6
            y_poison[clean.test_idx[0]] = -1e6
            assert abs(float(np.median(y_poison)) - clean.train_only_metadata["median_threshold_train_only"]) > 1.0

        raw_poison = dataclasses.replace(raw, X_raw=X_poison, y_raw=y_poison)
        poisoned = run_e8.split_and_prepare_regime(raw_poison, seed=reg_seed)

        # Train indices, train features (including PCA20), train labels, and train-only metadata MUST be identical
        assert np.array_equal(clean.train_idx, poisoned.train_idx)
        assert np.array_equal(clean.test_idx, poisoned.test_idx)
        assert np.array_equal(clean.X_train, poisoned.X_train)
        assert np.array_equal(clean.y_train, poisoned.y_train)
        assert clean.train_sha256 == poisoned.train_sha256
        assert clean.train_only_metadata == poisoned.train_only_metadata

        # Compiled artifact bytes & sampled synthetic data MUST be bit-for-bit identical
        art_clean, meta_clean = run_e8.compile_gmm_copula_artifact(
            clean.X_train, clean.y_train, seed=reg_seed + 10
        )
        art_poison, meta_poison = run_e8.compile_gmm_copula_artifact(
            poisoned.X_train, poisoned.y_train, seed=reg_seed + 10
        )
        assert art_clean == art_poison
        assert meta_clean == meta_poison

        Xs_clean, ys_clean = run_e8.sample_from_artifact_bytes(
            art_clean, n_samples=len(clean.y_train), seed=reg_seed + 21
        )
        Xs_poison, ys_poison = run_e8.sample_from_artifact_bytes(
            art_poison, n_samples=len(poisoned.y_train), seed=reg_seed + 21
        )
        assert np.array_equal(Xs_clean, Xs_poison)
        assert np.array_equal(ys_clean, ys_poison)

        # Matched-byte real subsample MUST be bit-for-bit identical
        Xm_clean, ym_clean, bm_clean = run_e8.build_real_matched_bytes_subsample(
            clean.X_train,
            clean.y_train,
            target_bytes=meta_clean["compiled_zlib_bytes"],
            sigfigs=meta_clean["sigfigs"],
            seed=reg_seed + 30,
        )
        Xm_poison, ym_poison, bm_poison = run_e8.build_real_matched_bytes_subsample(
            poisoned.X_train,
            poisoned.y_train,
            target_bytes=meta_poison["compiled_zlib_bytes"],
            sigfigs=meta_poison["sigfigs"],
            seed=reg_seed + 30,
        )
        assert np.array_equal(Xm_clean, Xm_poison)
        assert np.array_equal(ym_clean, ym_poison)
        assert bm_clean == bm_poison


def test_compiled_artifact_budget_and_roundtrip(
    raw_regimes: dict[str, run_e8.RawRegime],
) -> None:
    """Every regime's compiled JSON+zlib artifact stays <= 25 KB and round-trips cleanly."""
    for reg_idx, reg_name in enumerate(run_e8.REGIME_ORDER):
        reg_seed = run_e8.SEED + reg_idx * 1000
        split = run_e8.split_and_prepare_regime(raw_regimes[reg_name], seed=reg_seed)
        art_bytes, meta = run_e8.compile_gmm_copula_artifact(
            split.X_train, split.y_train, seed=reg_seed + 10
        )
        assert len(art_bytes) == meta["compiled_zlib_bytes"]
        assert len(art_bytes) <= run_e8.MAX_ARTIFACT_BYTES
        assert meta["within_25kb_budget"] is True

        for mult, offset in ((1, 21), (4, 24)):
            n_req = mult * len(split.y_train)
            Xs, ys = run_e8.sample_from_artifact_bytes(art_bytes, n_samples=n_req, seed=reg_seed + offset)
            assert Xs.shape == (n_req, split.X_train.shape[1])
            assert ys.shape == (n_req,)
            assert np.all(np.isfinite(Xs))
            assert np.array_equal(np.unique(ys), np.unique(split.y_train))

            # Verify discrete categorical-coded support preserved on mixed_skewed_ops
            if reg_name == "mixed_skewed_ops":
                assert meta["n_discrete_cols"] == 4
                for col_idx in range(4):
                    train_vals = set(np.unique(split.X_train[:, col_idx]).tolist())
                    synth_vals = set(np.unique(Xs[:, col_idx]).tolist())
                    assert synth_vals.issubset(train_vals)


def test_byte_budget_matching_exactness(
    raw_regimes: dict[str, run_e8.RawRegime],
) -> None:
    """real_matched_bytes uses strictly training rows and tightly matches compiled_zlib_bytes."""
    for reg_idx, reg_name in enumerate(run_e8.REGIME_ORDER):
        reg_seed = run_e8.SEED + reg_idx * 1000
        split = run_e8.split_and_prepare_regime(raw_regimes[reg_name], seed=reg_seed)
        _, art_meta = run_e8.compile_gmm_copula_artifact(
            split.X_train, split.y_train, seed=reg_seed + 10
        )
        X_sub, y_sub, bm = run_e8.build_real_matched_bytes_subsample(
            split.X_train,
            split.y_train,
            target_bytes=art_meta["compiled_zlib_bytes"],
            sigfigs=art_meta["sigfigs"],
            seed=reg_seed + 30,
        )

        # Independent recomputation of compressed byte size
        actual_bytes = len(
            run_e8.serialize_real_rows_csv_zlib(X_sub, y_sub, sigfigs=art_meta["sigfigs"])
        )
        assert actual_bytes == bm["real_matched_csv_zlib_bytes"]
        assert actual_bytes <= art_meta["compiled_zlib_bytes"]

        # Every class must remain present in stratified subsample
        assert np.array_equal(np.unique(y_sub), np.unique(split.y_train))

        # Tight byte utilization when dataset compresses below full size
        if not bm["capped_at_full_train"]:
            assert bm["next_row_csv_zlib_bytes"] > art_meta["compiled_zlib_bytes"]
            assert 0.95 <= bm["byte_match_ratio"] <= 1.0

        # Verify every returned row is the exact decoded sigfigs-rounded form of a
        # real training row (never unrounded and never from X_test).
        rounded_train_X, _ = run_e8.deserialize_real_rows_csv_zlib(
            run_e8.serialize_real_rows_csv_zlib(
                split.X_train, split.y_train, sigfigs=art_meta["sigfigs"]
            )
        )
        train_row_set = {row.tobytes() for row in rounded_train_X}
        for row in X_sub:
            assert row.tobytes() in train_row_set
        assert bm["matched_bytes_decoded_from_payload"] is True


def test_deterministic_reproducibility(
    raw_regimes: dict[str, run_e8.RawRegime],
) -> None:
    """Repeated runs with the same fixed seed produce bit-for-bit identical artifacts and metrics."""
    for reg_name in ("wine_multiclass", "digits_pca20", "friedman_nonlinear", "mixed_skewed_ops"):
        reg_idx = run_e8.REGIME_ORDER.index(reg_name)
        reg_seed = run_e8.SEED + reg_idx * 1000

        s1 = run_e8.split_and_prepare_regime(raw_regimes[reg_name], seed=reg_seed)
        s2 = run_e8.split_and_prepare_regime(raw_regimes[reg_name], seed=reg_seed)
        assert s1.train_sha256 == s2.train_sha256
        assert s1.test_sha256 == s2.test_sha256

        a1, m1 = run_e8.compile_gmm_copula_artifact(s1.X_train, s1.y_train, seed=reg_seed + 10)
        a2, m2 = run_e8.compile_gmm_copula_artifact(s2.X_train, s2.y_train, seed=reg_seed + 10)
        assert a1 == a2
        assert m1["artifact_sha256"] == m2["artifact_sha256"]

        X1, y1 = run_e8.sample_from_artifact_bytes(a1, n_samples=len(s1.y_train), seed=reg_seed + 21)
        X2, y2 = run_e8.sample_from_artifact_bytes(a2, n_samples=len(s2.y_train), seed=reg_seed + 21)
        assert np.array_equal(X1, X2)
        assert np.array_equal(y1, y2)

        dcr1 = run_e8.compute_dcr_diagnostic(s1.X_train, s1.X_test, X1, s1.y_train, seed=reg_seed + 41)
        dcr2 = run_e8.compute_dcr_diagnostic(s2.X_train, s2.X_test, X2, s2.y_train, seed=reg_seed + 41)
        assert dcr1 == dcr2

        sc1 = run_e8.evaluate_arm(X1, y1, s1.X_test, s1.y_test, "LogisticRegression", seed=reg_seed + 101)
        sc2 = run_e8.evaluate_arm(X2, y2, s2.X_test, s2.y_test, "LogisticRegression", seed=reg_seed + 101)
        assert sc1 == sc2


def test_saved_artifacts_schema_dcr_and_bootstrap_consistency() -> None:
    """Verify saved results.jsonl and summary.json match pre-registered schema, DCR flags, and CIs."""
    results_path = E8_DIR / "results.jsonl"
    summary_path = E8_DIR / "summary.json"
    assert results_path.is_file(), "results.jsonl missing; run run_e8.py first"
    assert summary_path.is_file(), "summary.json missing; run run_e8.py first"

    records = read_jsonl(results_path)
    summary = json.loads(summary_path.read_text(encoding="utf-8"))

    assert len(records) == 6 * 4 * 2 == 48
    assert summary["experiment_id"] == "E-8"
    assert summary["seed"] == run_e8.SEED
    assert summary["n_bootstrap_resamples"] == 5000
    assert summary["n_paired_cells"] == 12
    assert summary["split_before_fitting_enforced"] is True
    assert summary["diagnostic_not_formal_dp"] is True
    assert "not a formal differential privacy" in summary["privacy_disclaimer"].lower()

    # Check every record's integrity
    seen_keys = set()
    for rec in records:
        key = (rec["regime"], rec["arm"], rec["evaluator"])
        assert key not in seen_keys
        seen_keys.add(key)
        assert rec["split_before_fitting"] is True
        assert rec["diagnostic_not_formal_dp"] is True
        assert 0.0 <= rec["roc_auc"] <= 1.0 and math.isfinite(rec["roc_auc"])
        assert 0.0 <= rec["macro_f1"] <= 1.0 and math.isfinite(rec["macro_f1"])
        assert rec["compiled_zlib_bytes"] <= run_e8.MAX_ARTIFACT_BYTES

    # Check DCR diagnostic labels and non-duplication across all 6 regimes
    for reg_name in run_e8.REGIME_ORDER:
        reg_info = summary["regimes"][reg_name]
        assert reg_info["artifact"]["compiled_zlib_bytes"] <= run_e8.MAX_ARTIFACT_BYTES
        for dcr_key in ("dcr_1x", "dcr_4x"):
            dcr = reg_info[dcr_key]
            assert dcr["diagnostic_not_formal_dp"] is True
            assert dcr["median_d_to_train"] > 0.0
            assert dcr["median_d_to_test"] > 0.0
            assert dcr["dcr_median_ratio_train_over_test"] > 0.0
            assert dcr["exact_duplicate_rate"] == 0.0

    # Independently verify all 3 primary paired bootstrap 95% CIs against common.stats
    lookup = {(r["regime"], r["evaluator"], r["arm"]): r for r in records}
    cells = [(reg, ev) for reg in run_e8.REGIME_ORDER for ev in run_e8.EVALUATOR_ORDER]
    for comp_name, arm_a, arm_b in (
        ("compiled_4x_minus_real_matched_bytes", "compiled_gmm_copula_4x", "real_matched_bytes"),
        ("compiled_4x_minus_real_full", "compiled_gmm_copula_4x", "real_full"),
        ("compiled_1x_minus_real_matched_bytes", "compiled_gmm_copula_1x", "real_matched_bytes"),
    ):
        for metric in ("roc_auc", "macro_f1"):
            xs = [lookup[(r, e, arm_a)][metric] for r, e in cells]
            ys = [lookup[(r, e, arm_b)][metric] for r, e in cells]
            obs, lo, hi = paired_bootstrap_ci(xs, ys, n_resamples=5000, seed=run_e8.SEED, stat="mean")
            reported = summary["paired_comparisons"][comp_name]["metrics"][metric]
            assert math.isclose(reported["mean_diff"], obs, abs_tol=1e-6)
            assert math.isclose(reported["mean_ci_95"][0], lo, abs_tol=1e-6)
            assert math.isclose(reported["mean_ci_95"][1], hi, abs_tol=1e-6)
            # Also verify 6-regime clustered bootstrap 95% CI is present and valid
            clust = reported["regime_clustered_mean_ci_95"]
            assert len(clust) == 2 and clust[0] <= reported["mean_diff"] <= clust[1]
            if comp_name.endswith("real_matched_bytes"):
                assert clust[0] > 0.0, f"Expected regime-clustered CI > 0 for {comp_name}/{metric}"
