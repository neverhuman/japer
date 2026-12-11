#!/usr/bin/env python3
"""E-4 2x2 Factorial Evaluator and B-09 Stop-Rule Checker.

Evaluates the pre-registered 2x2 factorial matrix crossing model state
(`base` vs. `tuned`) by code layout (`legacy` vs. `canon`) from append-only
JSONL task outcome logs:
  - Cell A: base  x legacy (baseline control anchor)
  - Cell B: tuned x legacy (tuning alone; tests transfer vs. canon fit)
  - Cell C: base  x canon  (canon alone; pairs with E-3)
  - Cell D: tuned x canon  (target interaction; must beat A, B, C, and hosted cost)

Computes exact Wilson 95% confidence intervals per cell, Newcombe method-10
paired proportion difference 95% CIs and exact two-sided McNemar p-values for
D - B, D - C, D - A (plus B - A and C - A), and evaluates the three B-09
stop rules:
  1. eval_leakage
  2. unauditable_license
  3. retrieval_explained_gain

Default status on this authoring host is `not_run_gpu_blocked` (no usable GPU).
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

_EXPERIMENTS_DIR = Path(__file__).resolve().parents[1]
if str(_EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(_EXPERIMENTS_DIR))

from common.stats import (  # noqa: E402
    exact_mcnemar_p,
    newcombe_paired_ci,
    paired_outcomes_table,
    read_jsonl,
    wilson_ci,
)

try:
    from .curriculum import SplitValidationReport
except ImportError:
    from curriculum import SplitValidationReport

EXPERIMENT_STATUS = "not_run_gpu_blocked"

CELL_MAP: dict[tuple[str, str], str] = {
    ("base", "legacy"): "A",
    ("tuned", "legacy"): "B",
    ("base", "canon"): "C",
    ("tuned", "canon"): "D",
}
CELL_LABELS: dict[str, str] = {
    "A": "Baseline (base x legacy)",
    "B": "Tuning alone (tuned x legacy)",
    "C": "Canon alone (base x canon)",
    "D": "Canon + tuning (tuned x canon)",
}


@dataclasses.dataclass(frozen=True)
class TaskOutcome:
    """One sealed task evaluation row from an E-4 JSONL outcome log."""

    task_id: str
    model_arm: str  # "base", "tuned", or optional comparator "base_retrieval"
    code_arm: str   # "legacy" or "canon"
    passed: bool
    valid_output: bool = True
    fault_check_passed: bool = True
    repo_family: str = ""
    created_at: str = ""
    cost_usd: float | None = None
    tokens_used: int | None = None
    checkpoint_digest: str = ""

    @property
    def validated_outcome(self) -> bool:
        """True iff sealed tests, output validity, and fault checks all passed.

        Per Pre-Registration Rule 1, invalid outputs, timeouts, and fault-check
        failures remain in the denominator as False.
        """
        return bool(self.passed and self.valid_output and self.fault_check_passed)

    @property
    def cell(self) -> str | None:
        return CELL_MAP.get((self.model_arm, self.code_arm))

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TaskOutcome:
        return cls(
            task_id=str(data["task_id"]),
            model_arm=str(data["model_arm"]).strip().lower(),
            code_arm=str(data["code_arm"]).strip().lower(),
            passed=bool(data["passed"]),
            valid_output=bool(data.get("valid_output", True)),
            fault_check_passed=bool(data.get("fault_check_passed", True)),
            repo_family=str(data.get("repo_family", "")),
            created_at=str(data.get("created_at", "")),
            cost_usd=None if data.get("cost_usd") is None else float(data["cost_usd"]),
            tokens_used=None if data.get("tokens_used") is None else int(data["tokens_used"]),
            checkpoint_digest=str(data.get("checkpoint_digest", "")),
        )


@dataclasses.dataclass(frozen=True)
class CellSummary:
    """Wilson 95% CI summary for one cell of the 2x2 matrix (or comparator arm)."""

    cell: str
    label: str
    validated_count: int
    total_count: int
    invalid_or_fault_count: int
    pass_rate: float
    wilson_ci_low: float
    wilson_ci_high: float

    def to_dict(self) -> dict[str, Any]:
        return dataclasses.asdict(self)


@dataclasses.dataclass(frozen=True)
class PairedContrast:
    """Newcombe method-10 paired difference 95% CI and exact two-sided McNemar test."""

    name: str
    arm1: str
    arm2: str
    n_paired: int
    both_pass: int
    arm1_only_pass: int
    arm2_only_pass: int
    both_fail: int
    diff: float
    newcombe_ci_low: float
    newcombe_ci_high: float
    mcnemar_p: float

    def to_dict(self) -> dict[str, Any]:
        return dataclasses.asdict(self)


@dataclasses.dataclass(frozen=True)
class StopRuleAudit:
    """Inputs governing the three B-09 promotion stop rules."""

    split_report: SplitValidationReport | None = None
    eval_leakage_detected: bool = False
    rights_audit_complete: bool = True
    unauditable_license_count: int = 0
    retrieval_explain_threshold: float = 0.80
    retrieval_explained_override: bool = False


@dataclasses.dataclass(frozen=True)
class StopRuleResult:
    """Evaluation of all three B-09 stop rules."""

    triggered: bool
    eval_leakage: bool
    unauditable_license: bool
    retrieval_explained_gain: bool
    triggered_rules: tuple[str, ...]
    reasons: tuple[str, ...]
    retrieval_explained_share: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "triggered": self.triggered,
            "eval_leakage": self.eval_leakage,
            "unauditable_license": self.unauditable_license,
            "retrieval_explained_gain": self.retrieval_explained_gain,
            "triggered_rules": list(self.triggered_rules),
            "reasons": list(self.reasons),
            "retrieval_explained_share": self.retrieval_explained_share,
        }


@dataclasses.dataclass(frozen=True)
class FactorialReport:
    """Full 2x2 factorial evaluation report with CIs, contrasts, and B-09 decision."""

    status: str
    decision: str
    n_tasks_per_cell: int
    cells: dict[str, CellSummary]
    contrasts: dict[str, PairedContrast]
    interaction_did: float
    retrieval_comparator: CellSummary | None
    retrieval_contrast: PairedContrast | None
    stop_rules: StopRuleResult
    beats_all_factorial_cells: bool
    meets_cost_hurdle: bool | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "decision": self.decision,
            "n_tasks_per_cell": self.n_tasks_per_cell,
            "cells": {k: v.to_dict() for k, v in self.cells.items()},
            "contrasts": {k: v.to_dict() for k, v in self.contrasts.items()},
            "interaction_did": self.interaction_did,
            "retrieval_comparator": None if self.retrieval_comparator is None else self.retrieval_comparator.to_dict(),
            "retrieval_contrast": None if self.retrieval_contrast is None else self.retrieval_contrast.to_dict(),
            "stop_rules": self.stop_rules.to_dict(),
            "beats_all_factorial_cells": self.beats_all_factorial_cells,
            "meets_cost_hurdle": self.meets_cost_hurdle,
        }


def summarize_cell(cell: str, label: str, outcomes: Sequence[TaskOutcome]) -> CellSummary:
    """Compute exact Wilson 95% CI for validated outcomes in one cell."""
    if not outcomes:
        raise ValueError(f"Cell {cell!r} contains zero outcomes")
    n = len(outcomes)
    k = sum(1 for o in outcomes if o.validated_outcome)
    invalid_or_fault = sum(1 for o in outcomes if not (o.valid_output and o.fault_check_passed))
    p, lo, hi = wilson_ci(k, n)
    return CellSummary(
        cell=cell,
        label=label,
        validated_count=k,
        total_count=n,
        invalid_or_fault_count=invalid_or_fault,
        pass_rate=p,
        wilson_ci_low=lo,
        wilson_ci_high=hi,
    )


def compute_paired_contrast(
    name: str,
    arm1_name: str,
    arm2_name: str,
    arm1_by_task: dict[str, TaskOutcome],
    arm2_by_task: dict[str, TaskOutcome],
    task_ids: Sequence[str],
) -> PairedContrast:
    """Compute Newcombe paired difference 95% CI and exact two-sided McNemar p-value."""
    seq1 = [arm1_by_task[tid].validated_outcome for tid in task_ids]
    seq2 = [arm2_by_task[tid].validated_outcome for tid in task_ids]
    a, b, c, d = paired_outcomes_table(seq1, seq2)
    diff, lo, hi = newcombe_paired_ci(a, b, c, d)
    p_val = exact_mcnemar_p(b, c)
    return PairedContrast(
        name=name,
        arm1=arm1_name,
        arm2=arm2_name,
        n_paired=len(task_ids),
        both_pass=a,
        arm1_only_pass=b,
        arm2_only_pass=c,
        both_fail=d,
        diff=diff,
        newcombe_ci_low=lo,
        newcombe_ci_high=hi,
        mcnemar_p=p_val,
    )


def evaluate_stop_rules(
    *,
    cell_c_rate: float,
    cell_d_rate: float,
    retrieval_rate: float | None,
    audit: StopRuleAudit,
) -> StopRuleResult:
    """Check the three B-09 stop rules: eval_leakage, unauditable_license, retrieval_explained_gain."""
    reasons: list[str] = []
    triggered_rules: list[str] = []

    eval_leakage = bool(audit.eval_leakage_detected)
    if audit.split_report is not None and not audit.split_report.passed:
        eval_leakage = True
        reasons.append(
            f"eval_leakage: split validator reported {len(audit.split_report.violations)} violation(s)"
        )
    elif eval_leakage:
        reasons.append("eval_leakage: audit flagged held-out evaluation contamination")
    if eval_leakage:
        triggered_rules.append("eval_leakage")

    unauditable_license = (not audit.rights_audit_complete) or (audit.unauditable_license_count > 0)
    if unauditable_license:
        reasons.append(
            "unauditable_license: rights_audit_complete="
            f"{audit.rights_audit_complete}, unauditable_license_count={audit.unauditable_license_count}"
        )
        triggered_rules.append("unauditable_license")

    retrieval_explained = bool(audit.retrieval_explained_override)
    explained_share: float | None = None
    tuning_gain = cell_d_rate - cell_c_rate
    if retrieval_rate is not None:
        retrieval_gain = retrieval_rate - cell_c_rate
        if tuning_gain > 0.0:
            explained_share = retrieval_gain / tuning_gain
            if retrieval_rate >= cell_d_rate:
                retrieval_explained = True
                reasons.append(
                    f"retrieval_explained_gain: retrieval comparator ({retrieval_rate:.3f}) "
                    f"matches or exceeds tuned canon ({cell_d_rate:.3f})"
                )
            elif explained_share >= audit.retrieval_explain_threshold:
                retrieval_explained = True
                reasons.append(
                    f"retrieval_explained_gain: retrieval explains {explained_share:.1%} of the "
                    f"D - C tuning gain (threshold {audit.retrieval_explain_threshold:.1%})"
                )
        elif retrieval_rate > cell_c_rate and retrieval_rate >= cell_d_rate:
            retrieval_explained = True
            reasons.append(
                f"retrieval_explained_gain: retrieval ({retrieval_rate:.3f}) improves over canon base "
                f"({cell_c_rate:.3f}) while tuned canon ({cell_d_rate:.3f}) adds no gain"
            )
    elif retrieval_explained:
        reasons.append("retrieval_explained_gain: audit override flagged gain as retrieval-explained")

    if retrieval_explained:
        triggered_rules.append("retrieval_explained_gain")

    return StopRuleResult(
        triggered=bool(triggered_rules),
        eval_leakage=eval_leakage,
        unauditable_license=unauditable_license,
        retrieval_explained_gain=retrieval_explained,
        triggered_rules=tuple(triggered_rules),
        reasons=tuple(reasons),
        retrieval_explained_share=explained_share,
    )


def evaluate_factorial(
    outcomes: Iterable[TaskOutcome],
    *,
    audit: StopRuleAudit | None = None,
    min_effect: float = 0.0,
    require_ci_above_zero: bool = False,
    amortized_cost_d: float | None = None,
    hosted_baseline_per_leaf: float | None = None,
    status: str = "evaluated_from_jsonl",
) -> FactorialReport:
    """Analyze paired 2x2 factorial outcomes (A, B, C, D) and optional retrieval arm."""
    if min_effect < 0.0:
        raise ValueError("min_effect must be non-negative")

    by_cell: dict[str, dict[str, TaskOutcome]] = {c: {} for c in ("A", "B", "C", "D")}
    retrieval_by_task: dict[str, TaskOutcome] = {}

    for item in outcomes:
        if item.model_arm == "base_retrieval" and item.code_arm == "canon":
            if item.task_id in retrieval_by_task:
                raise ValueError(f"Duplicate retrieval outcome for task_id={item.task_id!r}")
            retrieval_by_task[item.task_id] = item
            continue
        cell = item.cell
        if cell is None:
            raise ValueError(
                f"Unsupported (model_arm, code_arm)=({item.model_arm!r}, {item.code_arm!r}) "
                f"for task_id={item.task_id!r}"
            )
        if item.task_id in by_cell[cell]:
            raise ValueError(f"Duplicate outcome in cell {cell} for task_id={item.task_id!r}")
        by_cell[cell][item.task_id] = item

    # Enforce complete, matched denominators across all four factorial cells.
    base_task_ids = set(by_cell["A"].keys())
    if not base_task_ids:
        raise ValueError("Cell A (base x legacy) has no outcomes")
    for cell in ("B", "C", "D"):
        cell_ids = set(by_cell[cell].keys())
        if cell_ids != base_task_ids:
            missing = sorted(base_task_ids - cell_ids)
            extra = sorted(cell_ids - base_task_ids)
            raise ValueError(
                f"Unbalanced task_id roster in cell {cell}: missing={missing[:5]}, extra={extra[:5]}"
            )
    sorted_task_ids = sorted(base_task_ids)

    cell_summaries = {
        cell: summarize_cell(cell, CELL_LABELS[cell], [by_cell[cell][tid] for tid in sorted_task_ids])
        for cell in ("A", "B", "C", "D")
    }

    contrast_specs = [
        ("D - B", "D", "B"),
        ("D - C", "D", "C"),
        ("D - A", "D", "A"),
        ("B - A", "B", "A"),
        ("C - A", "C", "A"),
    ]
    contrasts = {
        name: compute_paired_contrast(name, arm1, arm2, by_cell[arm1], by_cell[arm2], sorted_task_ids)
        for name, arm1, arm2 in contrast_specs
    }

    # Difference-in-differences interaction: (D - C) - (B - A)
    interaction_did = contrasts["D - C"].diff - contrasts["B - A"].diff

    retrieval_summary: CellSummary | None = None
    retrieval_contrast: PairedContrast | None = None
    if retrieval_by_task:
        if set(retrieval_by_task.keys()) != base_task_ids:
            raise ValueError("Retrieval comparator task_id roster must match cells A..D")
        retrieval_summary = summarize_cell(
            "C_ret",
            "Canon + retrieval comparator (base_retrieval x canon)",
            [retrieval_by_task[tid] for tid in sorted_task_ids],
        )
        retrieval_contrast = compute_paired_contrast(
            "D - C_ret", "D", "C_ret", by_cell["D"], retrieval_by_task, sorted_task_ids
        )

    stop_result = evaluate_stop_rules(
        cell_c_rate=cell_summaries["C"].pass_rate,
        cell_d_rate=cell_summaries["D"].pass_rate,
        retrieval_rate=None if retrieval_summary is None else retrieval_summary.pass_rate,
        audit=audit or StopRuleAudit(),
    )

    def clears(c: PairedContrast) -> bool:
        if c.diff <= min_effect:
            return False
        if require_ci_above_zero and c.newcombe_ci_low <= 0.0:
            return False
        return True

    beats_all = clears(contrasts["D - A"]) and clears(contrasts["D - B"]) and clears(contrasts["D - C"])

    meets_cost: bool | None = None
    if amortized_cost_d is not None and hosted_baseline_per_leaf is not None:
        meets_cost = amortized_cost_d < hosted_baseline_per_leaf

    if stop_result.triggered:
        decision = "STOP"
    elif beats_all and (meets_cost is None or meets_cost):
        decision = "QUALIFY_FOR_SHADOW"
    else:
        decision = "HOLD_NULL_OR_INSUFFICIENT"

    return FactorialReport(
        status=status,
        decision=decision,
        n_tasks_per_cell=len(sorted_task_ids),
        cells=cell_summaries,
        contrasts=contrasts,
        interaction_did=interaction_did,
        retrieval_comparator=retrieval_summary,
        retrieval_contrast=retrieval_contrast,
        stop_rules=stop_result,
        beats_all_factorial_cells=beats_all,
        meets_cost_hurdle=meets_cost,
    )


def load_outcomes_jsonl(path: Path) -> list[TaskOutcome]:
    """Load TaskOutcome records from a JSONL file."""
    return [TaskOutcome.from_dict(row) for row in read_jsonl(path)]


def evaluate_factorial_jsonl(
    path: Path,
    *,
    audit: StopRuleAudit | None = None,
    min_effect: float = 0.0,
    require_ci_above_zero: bool = False,
    amortized_cost_d: float | None = None,
    hosted_baseline_per_leaf: float | None = None,
) -> FactorialReport:
    """Load JSONL task outcomes and run the full 2x2 factorial evaluation."""
    outcomes = load_outcomes_jsonl(path)
    return evaluate_factorial(
        outcomes,
        audit=audit,
        min_effect=min_effect,
        require_ci_above_zero=require_ci_above_zero,
        amortized_cost_d=amortized_cost_d,
        hosted_baseline_per_leaf=hosted_baseline_per_leaf,
    )


def unrun_status_payload() -> dict[str, Any]:
    """Return the honest unrun protocol status payload for this GPU-blocked host."""
    return {
        "experiment_id": "E-4",
        "status": EXPERIMENT_STATUS,
        "result": "Not run (single 24 GB RTX 3090 insufficient for 30-100B training; corpus & allocation open)",
        "cells": {cell: {"label": label, "status": "not_run"} for cell, label in CELL_LABELS.items()},
        "unlocks": ["A-05", "B-09", "GAP-11", "T-01", "T-06"],
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="E-4 2x2 factorial evaluator and B-09 stop-rule checker.")
    parser.add_argument("--outcomes-jsonl", type=Path, help="JSONL file containing paired 2x2 task outcomes")
    parser.add_argument("--status", action="store_true", help="Print honest unrun protocol status and exit 0")
    parser.add_argument("--min-effect", type=float, default=0.0, help="Minimum required paired lift for D over A/B/C")
    parser.add_argument("--require-ci-above-zero", action="store_true", help="Require Newcombe 95% CI lower bound > 0")
    parser.add_argument("--eval-leakage", action="store_true", help="Flag eval leakage stop rule")
    parser.add_argument("--unauditable-license-count", type=int, default=0, help="Count of unauditable training licenses")
    parser.add_argument("--rights-audit-incomplete", action="store_true", help="Flag incomplete rights audit")
    parser.add_argument("--retrieval-threshold", type=float, default=0.80, help="Retrieval-explained gain fraction cutoff")
    parser.add_argument("--amortized-cost-d", type=float, default=None, help="Amortized USD/validated outcome for cell D")
    parser.add_argument("--hosted-baseline", type=float, default=None, help="Hosted baseline USD/validated outcome")
    args = parser.parse_args(argv)

    if args.status or args.outcomes_jsonl is None:
        print(json.dumps(unrun_status_payload(), indent=2, sort_keys=True))
        return 0

    audit = StopRuleAudit(
        eval_leakage_detected=args.eval_leakage,
        rights_audit_complete=not args.rights_audit_incomplete,
        unauditable_license_count=args.unauditable_license_count,
        retrieval_explain_threshold=args.retrieval_threshold,
    )
    report = evaluate_factorial_jsonl(
        args.outcomes_jsonl,
        audit=audit,
        min_effect=args.min_effect,
        require_ci_above_zero=args.require_ci_above_zero,
        amortized_cost_d=args.amortized_cost_d,
        hosted_baseline_per_leaf=args.hosted_baseline,
    )
    print(json.dumps(report.to_dict(), indent=2, sort_keys=True))
    return 0 if report.decision != "STOP" else 2


if __name__ == "__main__":
    raise SystemExit(main())
