"""Replay GAP-09 at recorded commits and E-10 on the registered workload."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory

BOOK = Path(__file__).resolve().parents[1]
REV = "877f5c9b21a1d5b82417f611a20a4e38e99537d9"
RECORDS = BOOK / "records/release-candidate/operations"
GAP = "gap09_public_scan"
QUEUE = "e10_merge_queue"


def blob(path):
    return subprocess.check_output(
        ["git", "show", f"{REV}:last-commit/experiments/{path}"], cwd=BOOK)


@contextmanager
def workspace(parent):
    parent = parent.resolve()
    if not parent.is_relative_to(BOOK.parent):
        raise ValueError("Scratch parent must be inside the owning lane")
    parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(prefix="operation-", dir=parent) as child:
        yield Path(child)


def load_protocol(work, folder, script):
    for path in ("common/stats.py", f"{folder}/{script}.py"):
        destination = work / path
        destination.parent.mkdir(exist_ok=True)
        destination.write_bytes(blob(path))
    spec = importlib.util.spec_from_file_location(script, work / folder / f"{script}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[script] = module
    spec.loader.exec_module(module)
    return module


def scan_one(work, module, repo, historical):
    for key in ("id", "slug", "url", "language"):
        if repo[key] != historical[key]:
            raise ValueError(f"Historical roster mismatch at {repo['id']}")
    sha = historical["commit_sha"]
    if not re.fullmatch("[a-f0-9]{40}", sha):
        raise ValueError("Invalid pin")
    result = dict(id=repo["id"], language=repo["language"], slug=repo["slug"], sha=sha)
    with TemporaryDirectory(dir=work) as checkout:
        def git(*args):
            return subprocess.run(["git", *args], cwd=checkout, text=True,
                                  capture_output=True, check=True, timeout=150,
                                  env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})

        try:
            git("init", "-q")
            git("fetch", "-q", "--no-tags", "--depth=1", repo["url"], sha)
            git("checkout", "-q", "--detach", "FETCH_HEAD")
            if git("rev-parse", "HEAD").stdout.strip() != sha:
                raise ValueError("Fetched revision differs from the pin")
            scored = module.scan_repository(Path(checkout), repo["language"])
            result.update(score=scored["score"], checks=scored["checks"],
                          checks_match=scored["checks"] == historical["checks"])
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as err:
            result["failure"] = f"git {err.cmd[1]}: {type(err).__name__}"
    return result


def scan(work, workers):
    module = load_protocol(work, GAP, "run_scan")
    roster = json.loads(blob(f"{GAP}/roster.json"))["repos"]
    old = {r["id"]: r for r in map(json.loads, blob(f"{GAP}/results.jsonl").splitlines())}
    if len(roster) != 60 or len(set(r["id"] for r in roster)) != 60 or len(old) != 60:
        raise ValueError("Expected 60 distinct roster entries and results")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(lambda r: scan_one(work, module, r, old[r["id"]]), roster))
    counts = Counter(r["language"] for r in rows if r.get("score", -1) >= 8)
    scored = Counter(r["language"] for r in rows if "score" in r)
    intervals = {lang: module._wilson_dict(counts[lang], n) for lang, n in scored.items()}
    overall = module._wilson_dict(sum(counts.values()), sum(scored.values())) if scored else None
    complete = all(r.get("checks_match") for r in rows)
    return dict(revision=REV, matched_all=complete, submitted=len(rows),
                scored=sum("score" in r for r in rows), at_least_eight_by_language=intervals, overall=overall,
                rows=rows), complete


def queue(work):
    module = load_protocol(work, QUEUE, "run_e10")
    manifest, rows, summary = module.run_benchmark(work / "output", work / "owned-git")
    if manifest != json.loads(blob(f"{QUEUE}/manifest.json")):
        raise ValueError("Generated workload differs from registered inputs")
    old_rows = list(map(json.loads, blob(f"{QUEUE}/results.jsonl").splitlines()))
    fields = ("arm", "pr_id", "modules", "ground_truth_fault", "arrival_min",
              "completion_min", "outcome", "total_gate_runs", "wasted_gate_runs",
              "rebase_count", "time_to_resolution_min")
    compact = [{k: r[k] for k in fields} for r in rows]
    matches = compact == [{k: r[k] for k in fields} for r in old_rows]
    for r in compact:
        if abs(r["completion_min"] - r["arrival_min"] - r["time_to_resolution_min"]) > .0002:
            raise ValueError("Resolution clock disagrees with arrival and completion")
    arms = {}
    for name, result in summary["arms"].items():
        arms[name] = dict(outcomes=result["outcomes"],
                          arrival_to_resolution_minutes=result["time_to_resolution_min_all_prs"],
                          total_gate_runs=result["totals"]["total_gate_runs"],
                          wasted_gate_runs=result["totals"]["wasted_gate_runs"])
    contrasts = {key: pair["all_prs"]["time_to_resolution_min_mean_diff"]
                 for key, pair in summary["paired_comparisons"].items()}
    return dict(revision=REV, workload=manifest["manifest_sha256"], matched_all=matches,
                paired_mean_difference=contrasts,
                arms=arms, rows=compact), matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", choices=["gap09", "e10"])
    parser.add_argument("--scratch-parent", type=Path, default=BOOK / "build/operations")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output-dir", type=Path, default=RECORDS)
    args = parser.parse_args()
    with workspace(args.scratch_parent) as work:
        result, matches = scan(work, args.workers) if args.study == "gap09" else queue(work)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        output = args.output_dir / f"{args.study}.json"
        with NamedTemporaryFile(mode="w", dir=output.parent, delete=False) as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write("\n")
        os.replace(handle.name, output)
        print(f"{args.study}: matched_all={matches}, rows={len(result['rows'])}")
    return 0 if matches else 1


if __name__ == "__main__":
    sys.exit(main())
