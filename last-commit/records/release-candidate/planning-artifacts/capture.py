"""Snapshot completed, original E-2 and E-7 submissions from an owner's study."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
PLAN_ARMS = {
    "single-mid": "single_agent_mid",
    "fP-mW": "frontier_plan__mid_work",
    "fP-sW": "frontier_plan__small_work",
    "sP-mW": "small_plan__mid_work",
    "sP-sW": "small_plan__small_work",
    "frontier-plan": "frontier_plan",
    "small-plan": "small_plan",
}


def trace(root, run_id):
    path = root / run_id / ".system_generated/logs/transcript_full.jsonl"
    if not path.exists():
        return [], {}, []
    rows = [json.loads(s) for s in path.read_text().splitlines()]
    outputs = []
    last_submit = None
    for index, (evt, ack) in enumerate(zip(rows, rows[1:])):
        if ack.get("type") != "GENERIC" or ack.get("status") != "DONE":
            continue
        for call in evt.get("tool_calls", []):
            if call["name"] == "finish":
                outputs.append(call["args"]["result"])
                last_submit = index
    if last_submit is None:
        return [], {}, []
    response = [r for r in rows[:last_submit + 1] if r.get("type") == "PLANNER_RESPONSE"]
    usage = {
        k: sum(r.get(k, 0) for r in response)
        for k in ("input_tokens", "cache_read_tokens", "output_tokens")
    }
    tools = [
        c["name"]
        for r in response
        for c in r.get("tool_calls", [])
        if c["name"] != "finish"
    ]
    return outputs, usage, tools


def digest(data):
    return hashlib.sha256(data).hexdigest()


def store(name, rows):
    blob = "".join(
        json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in rows
    )
    (HERE / name).write_bytes(gzip.compress(blob.encode(), mtime=0))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("agent_runs", type=Path)
    ap.add_argument("planning_log", type=Path)
    ap.add_argument("artifact_log", type=Path)
    ap.add_argument("artifact_ledger", type=Path)
    ap.add_argument(
        "catalog_source", type=Path, help="frozen e07_first_artifact suite.py"
    )
    args = ap.parse_args()
    planning = []
    plan_log = args.planning_log.read_text()
    matches = re.findall(
        r"E2 (E2-\d+) ([\w-]+): (?:done|running|error) \(([\w-]+)\)", plan_log
    )
    seen = set()
    for task, arm, run_id in sorted(set(matches)):
        if (task, arm) in seen:
            raise ValueError("Duplicate planner or worker call")
        seen.add((task, arm))
        outputs, usage, other = trace(args.agent_runs, run_id)
        if not outputs:
            continue
        if len(outputs) != 1:
            raise ValueError(f"{task} {arm} has {len(outputs)} completed responses")
        result = outputs[0]
        payload = (
            result
            if arm.endswith("-plan")
            else {
                "files": result.get("files", {}),
                "questions": result.get("blocking_questions", []),
            }
        )
        data = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        planning.append(
            dict(
                task=task,
                arm=PLAN_ARMS[arm],
                submission=payload,
                sha256=digest(data),
                usage=usage,
                other_tools=other,
            )
        )
    store("planning.jsonl.gz", planning)

    # Match each ledger commitment to exact bytes in the catalog or final submissions.
    # Unfinished rows are preserved and left open by the verification script.
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location("study_catalog", args.catalog_source)
    catalog = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = catalog
    spec.loader.exec_module(catalog)
    pre = [json.loads(s) for s in args.artifact_ledger.read_text().splitlines()]
    post_ids = {r["commit_id"] for r in pre if r["event"] == "post_eval_result"}
    events = [r for r in pre if r["commit_id"] in post_ids]
    (HERE / "artifact-ledger.jsonl").write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in pre)
    )
    calls = re.findall(
        r"E7 (E7-\d+) (1-shot pro|Bo4-\d|iter4): (?:done|running|error)(?:, turn \d+)? \(([\w-]+)\)",
        args.artifact_log.read_text(),
    )
    available = {}
    call_summary = {}
    for task, mode, run_id in sorted(set(calls)):
        outputs, usage, other = trace(args.agent_runs, run_id)
        call_summary[task, mode] = dict(usage=usage, other_tools=other)
        for turn, output in enumerate(outputs, 1):
            if "code" in output:
                arm = {"iter4": "iterative_loop_4", "1-shot pro": "single_shot"}.get(
                    mode, "best_of_4"
                )
                raw = output["code"].encode()
                available.setdefault((task, arm), []).append(
                    (digest(raw), output["code"], mode, turn)
                )
    artifacts = []
    for r in events:
        if r["event"] != "pre_eval_commit":
            continue
        task, arm = r["family_id"], r["arm"]
        if arm == "catalog_retrieval":
            raw = catalog.get_family(task).catalog_recipe_code
            choices = [(digest(raw.encode()), raw, "catalog", 1)]
        else:
            choices = available.get((task, arm), [])
        same = [c for c in choices if c[0] == r["sha256"]]
        if not same:
            artifacts.append(
                dict(
                    task=task,
                    arm=arm,
                    commit_id=r["commit_id"],
                    sha256=r["sha256"],
                    recovery="missing",
                    alternatives=len(choices),
                )
            )
            continue
        sha, code, mode, turn = same[0]
        if len(code.encode()) != r["byte_len"]:
            raise ValueError("Ledger size differs")
        artifacts.append(
            dict(
                task=task,
                arm=arm,
                commit_id=r["commit_id"],
                sha256=sha,
                code=code,
                recovery="matched",
                mode=mode,
                turn=turn,
                alternatives=[
                    dict(sha256=c[0], code=c[1], role=c[2], turn=c[3]) for c in choices
                ],
                calls={
                    c[2]: call_summary[task, c[2]] for c in choices if c[2] != "catalog"
                },
            )
        )
    store("artifacts.jsonl.gz", artifacts)


if __name__ == "__main__":
    main()
