#!/usr/bin/env python3
"""Recompute the one-day cohort count behind ledger entries R-AD-18 and R-AD-24.

Reads Admiralty's public usage export at the ledger's pinned revision, straight
from git, so the working tree of the clone does not matter:

    git -C <admiralty clone> show 56e97250b487:data/history/ledger/model_usage.csv

Writes evidence/cohort-tally.json and evidence/cohort-tally.md and exits non-zero
if any number differs from the ledger's statement of it. This is a scripted
reproduction for the book. It is not the independent second analyst that
blocker B-02 asks for, and the record says so.

Definitions, from the ledger's own wording of R-AD-18:
- a judged event has outcome pass, fail, loop, timeout or escalated;
- a task is a non-empty task ID;
- a task's first judgment is its earliest judged event (file order breaks ties);
- the cheapest hosted tier is the model the fleet logs call by its tier-1 name
  (kept out of the manuscript; see the style rules on product names).
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import re
import os
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIN = "56e97250b487"
CSV_PATH = "data/history/ledger/model_usage.csv"
DEFAULT_CLONE = Path(os.environ.get("ADMIRALTY_CLONE", Path.home() / "admiralty"))
JUDGED = {"pass", "fail", "loop", "timeout", "escalated"}
CHEAP = "gpt-6-luna"  # the cheapest hosted tier in this export
MID = "gpt-6.1-sol"  # the mid tier in this export
CUTOFF = "2026-10-18T05:00:00Z"

# What the ledger states (R-AD-18, R-AD-24), so the script can say whether it agrees.
LEDGER = {
    "event_rows": 1126,
    "rows_without_task_id": 327,
    "rows_without_outcome": 306,
    "judged_tasks": 351,
    "cheap_first_judged": 223,
    "cheap_pass": 216,
    "cheap_fail": 5,
    "cheap_escalated": 2,
    "cheap_nonpass_later_passed_same_tier": 5,
    "mid_first_judged": 78,
    "mid_pass": 77,
    "other_first_judged": 50,
    "other_pass": 48,
    "elsewhere_first_judged": 128,
    "cheap_share_of_judged_pct": 63.5,
    "cheap_from_0500_first_judged": 149,
    "cheap_from_0500_pass": 145,
    "cheap_rows": 683,
    "cheap_rows_with_tokens": 4,
    "rows_with_tokens": 8,
    "cheap_pass_pct": 96.86,
    "wilson_low_pct": 93.7,
    "wilson_high_pct": 98.5,
    "difficulty": {"simple": 31, "medium": 49, "hard": 4, "other": 10, "none": 129},
    "by_project_pass_total": [[61, 61], [47, 47], [39, 41], [33, 36], [35, 36], [1, 2]],
}


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion (Wilson, 1927)."""
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def load_rows(clone: Path) -> list[dict[str, str]]:
    raw = subprocess.run(
        ["git", "-C", str(clone), "show", f"{PIN}:{CSV_PATH}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return list(csv.DictReader(io.StringIO(raw)))


def first_judgments(rows: list[dict[str, str]]) -> dict[str, tuple[int, dict[str, str]]]:
    """Each task's earliest judged event; file order breaks a tie in time."""
    first: dict[str, tuple[int, dict[str, str]]] = {}
    for i, r in enumerate(rows):
        task = r["task"].strip()
        if not task or r["outcome"] not in JUDGED:
            continue
        if task not in first or (r["ts"], i) < (first[task][1]["ts"], first[task][0]):
            first[task] = (i, r)
    return first


def tally(rows: list[dict[str, str]]) -> dict:
    out: dict = {}
    out["event_rows"] = len(rows)
    out["first_ts"] = min(r["ts"] for r in rows)
    out["last_ts"] = max(r["ts"] for r in rows)
    out["rows_without_task_id"] = sum(1 for r in rows if not r["task"].strip())
    out["rows_without_outcome"] = sum(1 for r in rows if not r["outcome"].strip())

    first = first_judgments(rows)
    out["judged_tasks"] = len(first)

    by_model: dict[str, Counter] = defaultdict(Counter)
    for _, r in first.values():
        by_model[r["model"]][r["outcome"]] += 1
    out["first_judged_by_model"] = {m: dict(c) for m, c in sorted(by_model.items())}

    cheap = by_model.get(CHEAP, Counter())
    mid = by_model.get(MID, Counter())
    other = Counter()
    for m, c in by_model.items():
        if m not in (CHEAP, MID):
            other.update(c)
    out["cheap_first_judged"] = sum(cheap.values())
    out["cheap_pass"] = cheap["pass"]
    out["cheap_fail"] = cheap["fail"]
    out["cheap_escalated"] = cheap["escalated"]
    out["mid_first_judged"] = sum(mid.values())
    out["mid_pass"] = mid["pass"]
    out["other_first_judged"] = sum(other.values())
    out["other_pass"] = other["pass"]
    out["elsewhere_first_judged"] = out["judged_tasks"] - out["cheap_first_judged"]
    out["cheap_share_of_judged_pct"] = round(100 * out["cheap_first_judged"] / out["judged_tasks"], 1)

    # Of the cheapest-tier first judgments that were not a pass, how many later passed on the same tier?
    later = 0
    nonpass_tasks = []
    for task, (i, r) in first.items():
        if r["model"] != CHEAP or r["outcome"] == "pass":
            continue
        nonpass_tasks.append(task)
        if any(
            rr["task"].strip() == task and rr["model"] == CHEAP and rr["outcome"] == "pass" and (rr["ts"], j) > (r["ts"], i)
            for j, rr in enumerate(rows)
        ):
            later += 1
    out["cheap_nonpass_tasks"] = len(nonpass_tasks)
    out["cheap_nonpass_later_passed_same_tier"] = later

    # From 05:00Z, after the collector stopped counting `started` (R-AD-17).
    # The ledger's wording is "restricting to events from 05:00Z": drop the earlier
    # events, then take each task's first judgment. Keeping the whole-day first
    # judgments that fall at or after 05:00Z instead gives 144 of 148 (also 97.3%).
    late = [r for r in rows if r["ts"] >= CUTOFF]
    from_five = [r for _, r in first_judgments(late).values() if r["model"] == CHEAP]
    out["cheap_from_0500_first_judged"] = len(from_five)
    out["cheap_from_0500_pass"] = sum(1 for r in from_five if r["outcome"] == "pass")
    whole_day_late = [r for _, r in first.values() if r["model"] == CHEAP and r["ts"] >= CUTOFF]
    out["alt_whole_day_first_at_or_after_0500"] = [
        sum(1 for r in whole_day_late if r["outcome"] == "pass"),
        len(whole_day_late),
    ]

    # Projects, pass/total, for the cheapest-tier first judgments.
    proj: dict[str, Counter] = defaultdict(Counter)
    for _, r in first.values():
        if r["model"] == CHEAP:
            proj[r["project"] or "(none)"]["total"] += 1
            proj[r["project"] or "(none)"]["pass"] += r["outcome"] == "pass"
    # Projects are labeled P1, P2, ... by size, as the ledger prints them without names.
    ranked = sorted(proj.values(), key=lambda c: (-c["total"], -c["pass"]))
    out["by_project"] = {f"P{i}": [c["pass"], c["total"]] for i, c in enumerate(ranked, start=1)}
    out["by_project_pass_total"] = sorted(
        ([c["pass"], c["total"]] for c in proj.values()), key=lambda pt: (-pt[1], -pt[0])
    )

    # Difficulty labels on the cheapest-tier first judgments.
    diff = Counter()
    for _, r in first.values():
        if r["model"] != CHEAP:
            continue
        label = r["class"].strip()
        diff[label if label in {"simple", "medium", "hard"} else ("none" if not label else "other")] += 1
    out["difficulty"] = {k: diff.get(k, 0) for k in ("simple", "medium", "hard", "other", "none")}

    # Token coverage.
    out["cheap_rows"] = sum(1 for r in rows if r["model"] == CHEAP)
    out["cheap_rows_with_tokens"] = sum(1 for r in rows if r["model"] == CHEAP and r["tokens"].strip())
    out["rows_with_tokens"] = sum(1 for r in rows if r["tokens"].strip())

    # The unit of count is the task label the fleet leads wrote. Some labels group several
    # work items under one judgment ("B00,B01,D01,...", "V5-10-01..05"). Not in the ledger;
    # reported here so the chapter can print the boundary, and for the statistician.
    def compound(label: str) -> bool:
        return bool(re.search(r"[+,&/;]| and |\.\.", label))

    cheap_first = {t: r for t, (_, r) in first.items() if r["model"] == CHEAP}
    comp = [t for t in cheap_first if compound(t)]
    single = [t for t in cheap_first if not compound(t)]
    out["cheap_compound_labels"] = len(comp)
    out["cheap_compound_pass"] = sum(1 for t in comp if cheap_first[t]["outcome"] == "pass")
    out["cheap_single_labels"] = len(single)
    out["cheap_single_pass"] = sum(1 for t in single if cheap_first[t]["outcome"] == "pass")
    slo, shi = wilson(out["cheap_single_pass"], out["cheap_single_labels"])
    out["cheap_single_pass_pct"] = round(100 * out["cheap_single_pass"] / out["cheap_single_labels"], 1)
    out["cheap_single_wilson_pct"] = [round(100 * slo, 1), round(100 * shi, 1)]

    # First routed is not first judged: labels whose first event of any kind (including
    # `started`) is on the cheapest tier, and what became of them.
    first_any: dict[str, tuple[tuple[str, int], dict[str, str]]] = {}
    for i, r in enumerate(rows):
        t = r["task"].strip()
        if t and (t not in first_any or (r["ts"], i) < first_any[t][0]):
            first_any[t] = ((r["ts"], i), r)
    routed = {t for t, (_, r) in first_any.items() if r["model"] == CHEAP}
    out["labels_all"] = len(first_any)
    out["labels_never_judged"] = len(set(first_any) - set(first))
    out["cheap_first_routed"] = len(routed)
    out["cheap_first_routed_judged_there"] = len(routed & set(cheap_first))
    out["cheap_first_routed_never_judged"] = len([t for t in routed if t not in first])
    out["cheap_first_routed_judged_elsewhere"] = len([t for t in routed if t in first and first[t][1]["model"] != CHEAP])
    out["project_task_pairs"] = len({(r["project"], r["task"].strip()) for r in rows if r["task"].strip()})

    k, n = out["cheap_pass"], out["cheap_first_judged"]
    lo, hi = wilson(k, n)
    out["cheap_pass_pct"] = round(100 * k / n, 2)
    out["wilson_low_pct"] = round(100 * lo, 1)
    out["wilson_high_pct"] = round(100 * hi, 1)
    k5, n5 = out["cheap_from_0500_pass"], out["cheap_from_0500_first_judged"]
    out["cheap_from_0500_pass_pct"] = round(100 * k5 / n5, 1)
    return out


def compare(result: dict) -> list[str]:
    diffs = []
    for key, want in LEDGER.items():
        got = result.get(key)
        if isinstance(want, float):
            if got is None or abs(got - want) > 0.051:
                diffs.append(f"{key}: ledger {want}, script {got}")
        elif key == "by_project_pass_total":
            if sorted(map(tuple, got or [])) != sorted(map(tuple, want)):
                diffs.append(f"{key}: ledger {want}, script {got}")
        elif got != want:
            diffs.append(f"{key}: ledger {want}, script {got}")
    return diffs


def write_reports(result: dict, diffs: list[str]) -> None:
    ev = ROOT / "evidence"
    ev.mkdir(exist_ok=True)
    payload = {
        "source": {
            "repository": "neverhuman/admiralty",
            "revision": PIN,
            "path": CSV_PATH,
            "read_with": f"git show {PIN}:{CSV_PATH}",
        },
        "reproduction_kind": "scripted reproduction for the book; not the independent analyst B-02 asks for",
        "result": result,
        "ledger_agrees": not diffs,
        "differences": diffs,
    }
    (ev / "cohort-tally.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    r = result
    md = [
        "# Cohort tally: R-AD-18 and R-AD-24, recomputed",
        "",
        "Generated by `tools/tally_cohort.py`. Do not edit by hand.",
        "",
        f"Source: `neverhuman/admiralty` at `{PIN}`, `{CSV_PATH}`, read with `git show`.",
        "This is a scripted reproduction for the book. Blocker B-02 still asks for a second, independent analyst.",
        "",
        "| Quantity | Value |",
        "|---|---:|",
        f"| Event rows | {r['event_rows']:,} ({r['first_ts']} to {r['last_ts']}) |",
        f"| Rows with no task ID | {r['rows_without_task_id']} |",
        f"| Rows with no outcome | {r['rows_without_outcome']} |",
        f"| Tasks with a judged event | {r['judged_tasks']} |",
        f"| First judged on the cheapest hosted tier | {r['cheap_first_judged']} ({r['cheap_pass']} pass, {r['cheap_fail']} fail, {r['cheap_escalated']} escalated) |",
        f"| Of those {r['cheap_nonpass_tasks']} non-passes, later passed on the same tier | {r['cheap_nonpass_later_passed_same_tier']} |",
        f"| First judged on the mid tier | {r['mid_first_judged']} ({r['mid_pass']} pass) |",
        f"| First judged on other providers' models | {r['other_first_judged']} ({r['other_pass']} pass) |",
        f"| First judged anywhere other than the cheapest tier | {r['elsewhere_first_judged']} of {r['judged_tasks']} |",
        f"| Cheapest tier's share of judged tasks | {r['cheap_share_of_judged_pct']}% |",
        f"| Pass share on the cheapest tier | {r['cheap_pass']} of {r['cheap_first_judged']} = {r['cheap_pass_pct']}% |",
        f"| 95% Wilson interval | {r['wilson_low_pct']}% to {r['wilson_high_pct']}% |",
        f"| Events from 05:00Z only, then first judgment | {r['cheap_from_0500_pass']} of {r['cheap_from_0500_first_judged']} = {r['cheap_from_0500_pass_pct']}% |",
        f"| (Alternative: whole-day first judgments at or after 05:00Z) | {r['alt_whole_day_first_at_or_after_0500'][0]} of {r['alt_whole_day_first_at_or_after_0500'][1]} |",
        f"| Difficulty labels on the {r['cheap_first_judged']} | " + ", ".join(f"{k} {v}" for k, v in r["difficulty"].items()) + " |",
        f"| Cheapest-tier event rows carrying a token count | {r['cheap_rows_with_tokens']} of {r['cheap_rows']} |",
        f"| All event rows carrying a token count | {r['rows_with_tokens']} of {r['event_rows']:,} |",
        "",
        "By project, cheapest-tier first judgments (pass / total): "
        + ", ".join(f"{p} {pt[0]}/{pt[1]}" for p, pt in r["by_project"].items()),
        "",
        "## The unit of count and the routing denominator (not in the ledger)",
        "",
        "The unit is the task label a fleet lead wrote. Some labels group several work items under one",
        "judgment (for example a comma-separated list of item codes, or a range written with two dots).",
        "These rows are reported for the statistician and for the chapter's boundary sentence.",
        "",
        "| Quantity | Value |",
        "|---|---:|",
        f"| Distinct task labels in the export | {r['labels_all']} ({r['project_task_pairs']} project-label pairs) |",
        f"| Labels never judged at all | {r['labels_never_judged']} |",
        f"| Of the {r['cheap_first_judged']} cheapest-tier first judgments, labels that group several items | {r['cheap_compound_labels']} ({r['cheap_compound_pass']} pass) |",
        f"| Single-item labels among them | {r['cheap_single_pass']} pass of {r['cheap_single_labels']} = {r['cheap_single_pass_pct']}% (Wilson {r['cheap_single_wilson_pct'][0]}% to {r['cheap_single_wilson_pct'][1]}%) |",
        f"| Labels whose first event of any kind was on the cheapest tier | {r['cheap_first_routed']} |",
        f"| ... first judged there | {r['cheap_first_routed_judged_there']} |",
        f"| ... first judged on another tier | {r['cheap_first_routed_judged_elsewhere']} |",
        f"| ... never judged | {r['cheap_first_routed_never_judged']} |",
        "",
        "Agreement with the ledger: " + ("every stated number reproduces." if not diffs else "DIFFERENCES: " + "; ".join(diffs)),
        "",
    ]
    (ev / "cohort-tally.md").write_text("\n".join(md))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--clone", type=Path, default=DEFAULT_CLONE, help="a clone of admiralty that contains the pin")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()
    result = tally(load_rows(args.clone))
    diffs = compare(result)
    if not args.no_write:
        write_reports(result, diffs)
    print(json.dumps({k: result[k] for k in ("judged_tasks", "cheap_first_judged", "cheap_pass", "wilson_low_pct", "wilson_high_pct")}))
    if diffs:
        print("DIFFERENCES FROM THE LEDGER:", *diffs, sep="\n  ")
        return 1
    print("ok: every number the ledger states reproduces from the export at the pin")
    return 0


if __name__ == "__main__":
    sys.exit(main())
