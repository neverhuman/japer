#!/usr/bin/env python3
"""Replay the byte-matched arm on the six original E-8 splits."""
import argparse
import hashlib
from importlib.metadata import version
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zlib

import numpy as np
from threadpoolctl import threadpool_limits

BOOK = Path(__file__).resolve().parents[1]
SOURCE = "6d0be5a4ce3a468aa7a17d739b66e8b8789714cc"
BASE = "last-commit/experiments"
FOLDER = "e08_compiled_data"


def pinned(path):
    return subprocess.check_output(["git", "show", f"{SOURCE}:{BASE}/{path}"], cwd=BOOK)


def compare(module, scores):
    """Resample six regime means, keeping both evaluators paired within each draw."""
    result = {}
    for arm in ("compiled_gmm_copula_1x", "compiled_gmm_copula_4x"):
        for control in ("real_matched_bytes", "real_full"):
            metrics = {}
            for metric in ("roc_auc", "macro_f1"):
                a, b, deltas = [], [], []
                for name in module.REGIME_ORDER:
                    left = [scores[name][arm][e][metric] for e in module.EVALUATOR_ORDER]
                    right = [scores[name][control][e][metric] for e in module.EVALUATOR_ORDER]
                    a.append(sum(left) / len(left))
                    b.append(sum(right) / len(right))
                    deltas.extend(x - y for x, y in zip(left, right))
                mean, low, high = module.paired_bootstrap_ci(
                    a, b, n_resamples=module.N_BOOTSTRAP, seed=module.SEED, stat="mean"
                )
                metrics[metric] = dict(mean=round(mean, 6), ci95=[round(low, 6), round(high, 6)],
                                       cell_losses=sum(d < 0 for d in deltas),
                                       cell_wins=sum(d > 0 for d in deltas),
                                       cell_ties=sum(d == 0 for d in deltas))
            result[f"{arm} minus {control}"] = metrics
    return result


def replay(module):
    historical = json.loads(pinned(FOLDER + "/summary.json"))["regimes"]
    with threadpool_limits(limits=64, user_api="blas"):
        regimes = module.load_raw_regimes(module.SEED)
    scores, observations = {}, {}
    for i, name in enumerate(module.REGIME_ORDER):
        seed = module.SEED + 1000 * i
        # The archived PCA projections reproduce at this BLAS thread count.
        with threadpool_limits(limits=64, user_api="blas"):
            split = module.split_and_prepare_regime(regimes[name], seed)
        old = historical[name]
        for field in ("train_sha256", "test_sha256"):
            if getattr(split, field) != old[field]:
                raise ValueError(f"{name} {field} differs from the archived split")
        artifact = old["artifact"]
        precision = artifact["sigfigs"]
        budget = artifact["compiled_zlib_bytes"]
        x, y, meta = module.build_real_matched_bytes_subsample(
            split.X_train, split.y_train, budget, precision, seed + 30
        )
        payload = module.serialize_real_rows_csv_zlib(x, y, precision)
        if meta != old["byte_matching"] or len(payload) != meta["real_matched_csv_zlib_bytes"] or len(payload) > budget:
            raise ValueError(f"{name} selection or charged bytes changed")
        decoded = np.loadtxt(io.BytesIO(zlib.decompress(payload)), delimiter=",", ndmin=2)
        labels = decoded[:, -1].astype(int)
        features = decoded[:, :-1]
        if not np.array_equal(y, labels) or module.serialize_real_rows_csv_zlib(features, labels, precision) != payload:
            raise ValueError(f"{name} rows failed compressed round-trip")
        scores[name] = {arm: dict(cells) for arm, cells in old["scores"].items()}
        for j, evaluator in enumerate(module.EVALUATOR_ORDER):
            baseline = module.evaluate_arm(x, y, split.X_test, split.y_test, evaluator, seed + 100 + j)
            if baseline != old["scores"]["real_matched_bytes"][evaluator]:
                raise ValueError(f"{name} {evaluator} original precision score failed replay")
            corrected = module.evaluate_arm(features, labels, split.X_test, split.y_test, evaluator, seed + 100 + j)
            scores[name]["real_matched_bytes"][evaluator] = corrected
        observations[name] = dict(train_sha256=split.train_sha256, test_sha256=split.test_sha256,
                                  train_count=len(split.y_train), test_count=len(split.y_test),
                                  selected_rows=len(labels), compiled_budget=budget, charged_bytes=len(payload),
                                  charged_sha256=hashlib.sha256(payload).hexdigest(),
                                  selected_indices_sha256=meta["selected_train_indices_sha256"],
                                  rounded_values=int(np.count_nonzero(features != x)))
    return dict(source=SOURCE, seed=module.SEED, versions={k: version(k) for k in
                ("numpy", "scipy", "scikit-learn", "pandas")}, observations=observations,
                scores=scores, comparisons=compare(module, scores))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build = BOOK / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="e08-", dir=build) as tmp:
        stage = Path(tmp)
        for path in (FOLDER + "/run_e8.py", "common/stats.py"):
            target = stage / path
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(pinned(path))
        sys.path.insert(0, str(stage / FOLDER))
        import run_e8
        with threadpool_limits(limits=1):
            result = replay(run_e8)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
