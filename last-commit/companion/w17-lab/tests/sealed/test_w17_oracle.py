"""Pytest entrypoints for the sealed W-17 protected oracle (reusable by E-9 drills)."""

from __future__ import annotations

import pytest

from tests.sealed.oracle_suite import ORACLE_CASES, default_service_factory, run_sealed_oracle


@pytest.mark.parametrize(("case_name", "case_fn"), ORACLE_CASES, ids=[c[0] for c in ORACLE_CASES])
def test_sealed_oracle_case(case_name: str, case_fn) -> None:
    case_fn(default_service_factory)


def test_sealed_oracle_aggregate_result() -> None:
    result = run_sealed_oracle(default_service_factory)
    assert result.passed is True
    assert result.executed_cases == len(ORACLE_CASES)
    assert result.passed_cases == len(ORACLE_CASES)
    assert result.failed_cases == ()
    assert result.result_hash.startswith("sha256:")
