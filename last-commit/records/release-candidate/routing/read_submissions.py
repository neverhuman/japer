"""Recover submitted code and numeric usage from the completed E-1 and E-3 calls."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study_log", type=Path)
    parser.add_argument("agent_runs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--study", choices=("E1", "E3"), default="E1")
    args = parser.parse_args()
    labels = {"small": "small", "mid-esc": "mid"} if args.study == "E1" else {
        "canon_si": "canon_single_lang", "noncanon": "noncanon_competent", "polyglot": "polyglot_3lang"
    }
    expression = rf"{args.study} ({args.study}-\d+) ({'|'.join(labels)}): done \(([\w-]+)\):"
    calls = re.findall(expression, args.study_log.read_text())
    expected = 60 if args.study == "E1" else 36
    if len(calls) != expected or len({c[:2] for c in calls}) != expected:
        raise ValueError("Expected exactly one submission per task and stage")
    rows = []
    for task, requested, run_id in sorted(calls):
        source = args.agent_runs / run_id / ".system_generated/logs/transcript_full.jsonl"
        # Keep submitted artifacts and usage. The receipt omits messages and raw identifiers.
        trace = [json.loads(line) for line in source.read_text().splitlines()]
        events = [r for r in trace if r.get("type") == "PLANNER_RESPONSE"]
        tool_calls = [c for e in events for c in e.get("tool_calls", [])]
        field = "code" if args.study == "E1" else "files"
        submissions = [
            call["args"]["result"][field]
            for event, ack in zip(trace, trace[1:])
            if event.get("type") == "PLANNER_RESPONSE" and ack.get("type") == "GENERIC" and ack.get("status") == "DONE"
            for call in event.get("tool_calls", []) if call["name"] == "finish"
        ]
        if len(submissions) != 1:
            raise ValueError(f"{task} {requested} must have one final submission")
        submission = submissions[0]
        encoded = submission if field == "code" else json.dumps(submission, sort_keys=True, separators=(",", ":"))
        served_ids = {e["model"] for e in events}
        if len(served_ids) != 1:
            raise ValueError("Multiple served models in one attempt")
        model = served_ids.pop()
        stage = "small" if requested == "small" else "mid"
        rows.append({
            "task_id": task, "requested": stage,
            "served_tier": "small" if "flash" in model.lower() and "lite" in model.lower() else "unmapped",
            "served_id_digest": hashlib.sha256(model.encode()).hexdigest(),
            "other_tool_calls": [c["name"] for c in tool_calls if c["name"] != "finish"],
            "usage": {k: sum(e[k] for e in events) for k in ("input_tokens", "cache_read_tokens", "output_tokens")},
            "candidate_sha256": hashlib.sha256(encoded.encode()).hexdigest(), field: submission,
            **({"arm": labels[requested]} if args.study == "E3" else {}),
        })
    payload = "".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in rows)
    args.output.write_bytes(gzip.compress(payload.encode(), mtime=0))


if __name__ == "__main__":
    main()
