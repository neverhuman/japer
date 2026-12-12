"""Offline teaching controls. Workers propose values, never executable commands."""
import hashlib
import json
from copy import deepcopy
from pathlib import Path
import yaml
from tools.plan_lint import lint_workplan

ROOT = Path(__file__).parent
PLAN = "workplans/workplan-w17.yaml"


def audit():
    plan = yaml.safe_load((ROOT / PLAN).read_text())
    contract = yaml.safe_load((ROOT / "contracts/contract-w17.yaml").read_text())
    broken = deepcopy(plan)
    broken["leaves"][-1]["depends_on"].remove("W-17-6")
    for name, data in [("omission", broken), ("restored", plan)]:
        result = lint_workplan(data, contract)
        failed = sorted(result.error_rules())
        yield dict(case=name, score=11-len(failed), owners={
            path: leaf["id"] for leaf in data["leaves"] for path in leaf["owned_write_paths"]
        }, queue=[dict(rule_id=r, path=PLAN, rerun_command="make lint-plan") for r in failed])


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def manifest(base, rows):
    return dict(base=base, inputs=digest(rows), write="forecast", review_minutes=4)


def judge(context, proposal, rows, base, minutes):
    if minutes < context["review_minutes"]:
        return "defer"
    if context != manifest(base, rows) or proposal.get("context") != digest(context):
        return "refresh"
    if set(proposal) != {"context", context["write"]}:
        return "deny"
    # Independent reference calculation in minutes relative to midnight.
    expected = [finish + transfer > deadline for finish, transfer, deadline in rows]
    return "accept" if digest(proposal["forecast"]) == digest(expected) else "repair"


def shadow(base, receipts):
    # Simulation only. Re-evaluate dependent changes when the base moves.
    for change, tested_base, verdict in receipts:
        action = "refresh" if tested_base != base else "hold"
        if tested_base == base and verdict == "accept":
            action, base = "advance", change
        yield change, action, base


def exercise():
    rows = [[358, 9, 360], [358, 2, 360]]
    context = manifest("A", rows)
    proposal = dict(context=digest(context), forecast=[True, False])
    cases = [
        (proposal, "A", 3), (dict(proposal, queue=[]), "A", 4),
        (dict(proposal, forecast=[False, False]), "A", 4),
        (proposal, "B", 4), (proposal, "A", 4),
    ]
    return [judge(context, p, rows, base, minutes) for p, base, minutes in cases]


if __name__ == "__main__":
    print(json.dumps(list(audit()), indent=2))
    print(exercise())
    print(list(shadow("A", [("B", "A", "accept"), ("C", "A", "accept"),
                            ("C", "B", "repair"), ("D", "B", "accept")])))
