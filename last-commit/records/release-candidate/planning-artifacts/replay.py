"""Replay recovered integrated parent patches or committed E-7 artifacts."""

import argparse
import ast
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from functools import partial
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2]
PIN = "877f5c9b21a1d5b82417f611a20a4e38e99537d9"
FIELDS = (
    "delivered",
    "novel",
    "utility_pass",
    "joint_pass",
    "candidate_score",
    "baseline_score",
    "min_ast_distance",
    "utility_margin_pct",
)


def read_bundle(name):
    return [
        json.loads(s) for s in gzip.decompress((HERE / name).read_bytes()).splitlines()
    ]


def score_parent(item, normalize_suffix=False):
    from evaluator import evaluate_order
    from plan_linter import lint_workplan
    from suite import get_order

    row = item.copy()
    submission = row.pop("submission")
    raw = json.dumps(submission, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(raw).hexdigest() != item["sha256"]:
        raise ValueError("Submission digest mismatch")
    if row["arm"] in ("frontier_plan", "small_plan"):
        lint = lint_workplan(submission, order=get_order(row["task"]))
        return dict(
            **row,
            lint_ok=lint["lint_ok"],
            violations=len(lint["violations"]),
            leaves=len(submission.get("leaves", [])),
            questions=len(submission.get("blocking_questions", [])),
        )
    files = submission["files"]
    if normalize_suffix:
        expected = get_order(row["task"])["starter_files"]
        renamed = {
            name: name + ".py"
            for name in files
            if name not in expected and name + ".py" in expected
        }
        files = {renamed.get(name, name): value for name, value in files.items()}
        row["renamed_files"] = renamed
    result = evaluate_order(row["task"], files)
    return dict(
        **row,
        **{
            k: result[k]
            for k in (
                "passed",
                "tests_total",
                "tests_passed",
                "tests_failed",
                "tests_errors",
                "timed_out",
                "error",
            )
        },
        questions=len(submission["questions"]),
    )


def check_choice(submission):
    from barrier import evaluate_train_feedback
    from suite import get_family

    arm = submission["arm"]
    choices = sorted(submission["alternatives"], key=lambda c: (c["role"], c["turn"]))
    for item in choices:
        if hashlib.sha256(item["code"].encode()).hexdigest() != item["sha256"]:
            raise ValueError("Alternative digest mismatch")
    if arm == "best_of_4":

        def static_rank(choice):
            code = choice["code"]
            try:
                nodes = ast.walk(ast.parse(code))
            except SyntaxError:
                return False, -1, len(code)
            name = get_family(submission["task"]).entrypoint
            present = any(
                isinstance(node, ast.FunctionDef) and node.name == name
                for node in nodes
            )
            return present, 0 if present else -0.5, len(code)

        selected = max(choices, key=static_rank)
    elif arm == "iterative_loop_4":
        best_valid, best_margin, selected = False, float("-inf"), None
        for choice in choices:
            fb = evaluate_train_feedback(submission["task"], choice["code"].encode())
            if fb["valid"] and (not best_valid or fb["train_margin_pct"] > best_margin):
                best_valid, best_margin, selected = True, fb["train_margin_pct"], choice
            elif selected is None or not selected["code"]:
                selected = choice
    else:
        selected = choices[0]
    return {
        "candidates": len(choices),
        "selection_reproduced": selected["sha256"] == submission["sha256"],
    }


def score_artifacts():
    from barrier import evaluate_committed

    pre, post = {}, {}
    cells = set()
    for line in (HERE / "artifact-ledger.jsonl").read_text().splitlines():
        row = json.loads(line)
        cid = row["commit_id"]
        if row["event"] == "pre_eval_commit":
            cell = (row["family_id"], row["arm"], row["split"])
            if cid in pre or cell in cells:
                raise ValueError("Duplicate commitment or study cell")
            cells.add(cell)
            pre[cid] = row
            continue
        if row["event"] != "post_eval_result" or cid not in pre or cid in post:
            raise ValueError("Missing, duplicate or out-of-order result")
        key = pre[cid]
        if any(row[k] != key[k] for k in ("family_id", "arm", "split", "sha256")):
            raise ValueError("Result attached to a different artifact")
        if datetime.fromisoformat(row["evaluated_at_utc"]) <= datetime.fromisoformat(
            key["committed_at_utc"]
        ):
            raise ValueError("Result timestamp must follow the commitment")
        post[cid] = row
    replayed = []
    recovered = read_bundle("artifacts.jsonl.gz")
    if set(post) != {r["commit_id"] for r in recovered} or len(post) != len(recovered):
        raise ValueError(
            "The submission bundle must account for all recorded evaluations"
        )
    for submission in recovered:
        cid = submission["commit_id"]
        entry = pre[cid]
        if (entry["family_id"], entry["arm"], entry["split"], entry["sha256"]) != (
            submission["task"],
            submission["arm"],
            "heldout",
            submission["sha256"],
        ):
            raise ValueError("Recovered artifact metadata differs")
        rec = {
            k: submission[k] for k in ("commit_id", "task", "arm", "sha256", "recovery")
        }
        if submission["recovery"] == "matched":
            raw = submission["code"].encode()
            if (
                hashlib.sha256(raw).hexdigest() != entry["sha256"]
                or len(raw) != entry["byte_len"]
            ):
                raise ValueError("Recovered artifact bytes differ")
            rec["choice"] = check_choice(submission)
            scored = evaluate_committed(submission["task"], raw)
            rec["independent"] = {k: scored[k] for k in FIELDS}
            rec["original"] = {k: post[cid][k] for k in FIELDS}
            rec["disagreements"] = [k for k in FIELDS if scored[k] != post[cid][k]]
        replayed.append(rec)
    return replayed


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("study", choices=["E2", "E7"])
    ap.add_argument("output", type=Path)
    ap.add_argument("--planning-bundle", type=Path, default=HERE / "planning.jsonl.gz")
    ap.add_argument(
        "--normalize-suffix", action="store_true", help="Post-hoc E-2 diagnostic"
    )
    args = ap.parse_args()
    build = BOOK / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build, prefix="study-review-") as root:
        exp = (
            "last-commit/experiments/"
            + {"E2": "e02_planner_worker", "E7": "e07_first_artifact"}[args.study]
        )
        archive = subprocess.check_output(
            ["git", "-C", BOOK.parent, "archive", PIN, exp]
        )
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(root, filter="data")
        tempfile.tempdir = root
        os.environ["TMPDIR"] = root
        os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
        sys.path.insert(0, str(Path(root) / exp))
        if args.study == "E2":
            with ThreadPoolExecutor(max_workers=3) as workers:
                rows = list(
                    workers.map(
                        partial(score_parent, normalize_suffix=args.normalize_suffix),
                        read_bundle(args.planning_bundle.resolve()),
                    )
                )
        else:
            rows = score_artifacts()
    args.output.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))


if __name__ == "__main__":
    main()
