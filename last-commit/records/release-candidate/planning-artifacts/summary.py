"""Summarize paired complete parents/families and every independently scored cell."""

import argparse
from collections import Counter, defaultdict
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2]
PIN = "877f5c9b21a1d5b82417f611a20a4e38e99537d9"


def read(name):
    return [json.loads(s) for s in (HERE / name).read_text().splitlines()]


def paired(rows, arms, outcome, stats):
    cells = {(r["task"], r["arm"]): r for r in rows}
    tasks = sorted(
        t for t in {r["task"] for r in rows} if all((t, a) in cells for a in arms)
    )
    by_arm = {}
    for arm in arms:
        hits = sum(outcome(cells[t, arm]) for t in tasks)
        by_arm[arm] = dict(
            passed=hits,
            denominator=len(tasks),
            wilson95=stats.wilson_ci(hits, len(tasks))[1:],
        )
    pairs = {}
    for left in arms:
        for right in arms:
            if left >= right:
                continue
            counts = Counter(
                (outcome(cells[t, left]), outcome(cells[t, right])) for t in tasks
            )
            a, b, c, d = [counts[pair] for pair in ((1, 1), (1, 0), (0, 1), (0, 0))]
            pairs[f"{left} minus {right}"] = dict(
                abcd=[a, b, c, d],
                difference_and_ci95=stats.newcombe_paired_ci(a, b, c, d),
                mcnemar_p=stats.exact_mcnemar_p(b, c),
            )
    return dict(complete=tasks, arms=by_arm, contrasts=pairs)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    parents = read("e02-scored.jsonl")
    artifacts = read("e07-scored.jsonl")
    worker = [r for r in parents if "passed" in r]
    scored = [r for r in artifacts if r["recovery"] == "matched"]
    build = BOOK / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build) as work:
        source = Path(work) / "stats.py"
        source.write_bytes(
            subprocess.check_output(
                ["git", "show", PIN + ":last-commit/experiments/common/stats.py"],
                cwd=BOOK,
            )
        )
        spec = importlib.util.spec_from_file_location("registered_stats", source)
        stats = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(stats)
        e2 = paired(
            worker, sorted({r["arm"] for r in worker}), lambda r: r["passed"], stats
        )
        e7 = paired(
            scored,
            sorted({r["arm"] for r in scored}),
            lambda r: r["independent"]["joint_pass"],
            stats,
        )
    usage = defaultdict(Counter)
    for row in parents:
        usage[row["arm"]].update(row["usage"])
    e2.update(
        worker_cells=len(worker),
        registered_worker_cells=60,
        plan_count=len(parents) - len(worker),
        role_usage=usage,
        shell_calls=sum(r["other_tools"].count("run_command") for r in parents),
    )
    for arm, detail in e7["arms"].items():
        cohort = [
            r["independent"]
            for r in scored
            if r["arm"] == arm and r["task"] in e7["complete"]
        ]
        detail["same_artifact_outcomes"] = {
            metric: sum(result[metric] for result in cohort)
            for metric in ("delivered", "novel", "utility_pass", "joint_pass")
        }
    e7.update(
        ledger_evaluated=len(artifacts),
        source_recovered=len(scored),
        registered_cells=48,
        metric_disagreements=sum(len(r["disagreements"]) for r in scored),
        verified_selections=sum(r["choice"]["selection_reproduced"] for r in scored),
        alternatives_replayed=sum(r["choice"]["candidates"] for r in scored),
    )
    args.output.write_text(
        json.dumps({"E2": e2, "E7": e7}, indent=2, sort_keys=True) + "\n"
    )


if __name__ == "__main__":
    main()
