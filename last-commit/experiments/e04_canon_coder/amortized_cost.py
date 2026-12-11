#!/usr/bin/env python3
"""E-4 Amortized Cost-per-Validated-Outcome & Monthly Break-Even Calculator.

Implements the exact economic amortization arithmetic from Chapter 14
(Section 14.10.3 "Run the Numbers", Section 14.14.5, and Figure 14-6):

    fixed_monthly_overhead = fixed_tune_eval_cost / model_lifetime_months + monthly_hosting_cost
    amortized_cost(x)      = variable_cost_per_leaf + fixed_monthly_overhead / x
    breakeven_volume       = fixed_monthly_overhead / (hosted_baseline_per_leaf - variable_cost_per_leaf)

Illustrative Figure 14-6 defaults (deterministic arithmetic, NOT vendor pricing):
  - fixed_tune_eval_cost     = $3,600 (tune, evaluation, qualification, failed trials)
  - monthly_hosting_cost     = $600 / month (reserved inference GPU hosting)
  - variable_cost_per_leaf   = $0.06 / accepted leaf (serving + retry/escalation)
  - hosted_baseline_per_leaf = $0.18 / accepted leaf (flat hosted cheapest tier)
  - 3.0-month useful life    -> $1,800/mo fixed -> 15,000 leaves/month break-even
  - 1.5-month useful life    -> $3,000/mo fixed -> 25,000 leaves/month break-even
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import math
from collections.abc import Sequence
from typing import Any

FIG_14_6_VOLUMES: tuple[int, ...] = (5_000, 10_000, 15_000, 20_000, 25_000, 30_000, 40_000)


@dataclasses.dataclass(frozen=True)
class AmortizedCostModel:
    """Exact amortized unit-cost and monthly break-even volume calculator."""

    fixed_tune_eval_cost: float
    monthly_hosting_cost: float
    model_lifetime_months: float
    variable_cost_per_leaf: float
    hosted_baseline_per_leaf: float

    def __post_init__(self) -> None:
        if self.fixed_tune_eval_cost < 0.0:
            raise ValueError("fixed_tune_eval_cost must be non-negative")
        if self.monthly_hosting_cost < 0.0:
            raise ValueError("monthly_hosting_cost must be non-negative")
        if self.model_lifetime_months <= 0.0:
            raise ValueError("model_lifetime_months must be positive")
        if self.variable_cost_per_leaf < 0.0:
            raise ValueError("variable_cost_per_leaf must be non-negative")
        if self.hosted_baseline_per_leaf < 0.0:
            raise ValueError("hosted_baseline_per_leaf must be non-negative")

    @property
    def amortized_tune_monthly_cost(self) -> float:
        """Monthly amortized share of tuning, evaluation, qualification, and failed trials."""
        return self.fixed_tune_eval_cost / self.model_lifetime_months

    @property
    def fixed_monthly_overhead(self) -> float:
        """Total fixed monthly cost (amortized tuning + reserved hosting)."""
        return self.amortized_tune_monthly_cost + self.monthly_hosting_cost

    @property
    def marginal_savings_per_leaf(self) -> float:
        """Per-leaf variable savings relative to the hosted baseline."""
        return self.hosted_baseline_per_leaf - self.variable_cost_per_leaf

    @property
    def breakeven_monthly_volume(self) -> float:
        """Monthly eligible validated outcomes required to match hosted_baseline_per_leaf.

        Returns math.inf if variable_cost_per_leaf >= hosted_baseline_per_leaf
        (a tuned model with zero or negative marginal savings can never break even).
        """
        savings = self.marginal_savings_per_leaf
        if savings <= 0.0:
            return math.inf
        if self.fixed_monthly_overhead == 0.0:
            return 0.0
        return self.fixed_monthly_overhead / savings

    def amortized_cost_per_outcome(self, monthly_validated_outcomes: float) -> float:
        """Amortized USD cost per validated outcome at the given monthly volume."""
        if monthly_validated_outcomes <= 0.0:
            raise ValueError("monthly_validated_outcomes must be positive")
        return self.variable_cost_per_leaf + self.fixed_monthly_overhead / monthly_validated_outcomes

    def volume_for_target_unit_cost(self, target_unit_cost: float) -> float:
        """Monthly volume x where amortized_cost_per_outcome(x) == target_unit_cost."""
        margin = target_unit_cost - self.variable_cost_per_leaf
        if margin <= 0.0:
            return math.inf
        return self.fixed_monthly_overhead / margin

    def monthly_net_savings(self, monthly_validated_outcomes: float) -> float:
        """Monthly USD savings (positive) or loss (negative) vs. hosted baseline."""
        if monthly_validated_outcomes <= 0.0:
            raise ValueError("monthly_validated_outcomes must be positive")
        hosted_total = self.hosted_baseline_per_leaf * monthly_validated_outcomes
        tuned_total = self.amortized_cost_per_outcome(monthly_validated_outcomes) * monthly_validated_outcomes
        return hosted_total - tuned_total

    def beats_hosted_at(self, monthly_validated_outcomes: float) -> bool:
        """True iff tuned amortized unit cost is strictly below hosted_baseline_per_leaf."""
        return self.amortized_cost_per_outcome(monthly_validated_outcomes) < self.hosted_baseline_per_leaf

    def sensitivity_table(self, volumes: Sequence[int] = FIG_14_6_VOLUMES) -> list[dict[str, Any]]:
        """Generate exact unit-cost and monthly net-savings rows across volumes."""
        rows: list[dict[str, Any]] = []
        for vol in volumes:
            unit = self.amortized_cost_per_outcome(vol)
            rows.append(
                {
                    "monthly_validated_outcomes": int(vol),
                    "amortized_cost_per_leaf": unit,
                    "hosted_baseline_per_leaf": self.hosted_baseline_per_leaf,
                    "unit_delta_vs_hosted": unit - self.hosted_baseline_per_leaf,
                    "monthly_net_savings": self.monthly_net_savings(vol),
                    "beats_hosted": unit < self.hosted_baseline_per_leaf,
                }
            )
        return rows

    def to_summary_dict(self, volumes: Sequence[int] = FIG_14_6_VOLUMES) -> dict[str, Any]:
        be = self.breakeven_monthly_volume
        return {
            "inputs": dataclasses.asdict(self),
            "amortized_tune_monthly_cost": self.amortized_tune_monthly_cost,
            "fixed_monthly_overhead": self.fixed_monthly_overhead,
            "marginal_savings_per_leaf": self.marginal_savings_per_leaf,
            "breakeven_monthly_volume": None if math.isinf(be) else be,
            "breaks_even": not math.isinf(be),
            "table": self.sensitivity_table(volumes),
        }


def effective_variable_cost_per_validated_outcome(
    attempt_variable_cost: float,
    first_pass_rate: float,
    escalation_cost: float = 0.0,
    escalation_success_rate: float = 1.0,
) -> float:
    """Convert raw per-attempt cost into expected variable cost per validated outcome.

    Models a tier-0 tuned worker that succeeds on `first_pass_rate` of eligible
    leaves and escalates the remaining `(1 - first_pass_rate)` leaves at
    `escalation_cost` with conditional success `escalation_success_rate`.
    """
    if attempt_variable_cost < 0.0 or escalation_cost < 0.0:
        raise ValueError("Costs must be non-negative")
    if not (0.0 <= first_pass_rate <= 1.0):
        raise ValueError("first_pass_rate must be in [0, 1]")
    if not (0.0 <= escalation_success_rate <= 1.0):
        raise ValueError("escalation_success_rate must be in [0, 1]")
    total_validated_prob = first_pass_rate + (1.0 - first_pass_rate) * escalation_success_rate
    if total_validated_prob <= 0.0:
        return math.inf
    expected_spend_per_order = attempt_variable_cost + (1.0 - first_pass_rate) * escalation_cost
    return expected_spend_per_order / total_validated_prob


def fig_14_6_illustrative_model(model_lifetime_months: float = 3.0) -> AmortizedCostModel:
    """Return the exact Chapter 14 Figure 14-6 illustrative parameter preset."""
    return AmortizedCostModel(
        fixed_tune_eval_cost=3600.0,
        monthly_hosting_cost=600.0,
        model_lifetime_months=model_lifetime_months,
        variable_cost_per_leaf=0.06,
        hosted_baseline_per_leaf=0.18,
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute E-4 amortized cost per validated outcome and monthly break-even volume."
    )
    parser.add_argument("--fixed-tune-eval-cost", type=float, default=3600.0)
    parser.add_argument("--monthly-hosting-cost", type=float, default=600.0)
    parser.add_argument("--model-lifetime-months", type=float, default=3.0)
    parser.add_argument("--variable-cost-per-leaf", type=float, default=0.06)
    parser.add_argument("--hosted-baseline-per-leaf", type=float, default=0.18)
    parser.add_argument(
        "--volumes",
        type=int,
        nargs="*",
        default=list(FIG_14_6_VOLUMES),
        help="Monthly validated outcome volumes to tabulate",
    )
    args = parser.parse_args(argv)

    model = AmortizedCostModel(
        fixed_tune_eval_cost=args.fixed_tune_eval_cost,
        monthly_hosting_cost=args.monthly_hosting_cost,
        model_lifetime_months=args.model_lifetime_months,
        variable_cost_per_leaf=args.variable_cost_per_leaf,
        hosted_baseline_per_leaf=args.hosted_baseline_per_leaf,
    )
    print(json.dumps(model.to_summary_dict(volumes=args.volumes), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
