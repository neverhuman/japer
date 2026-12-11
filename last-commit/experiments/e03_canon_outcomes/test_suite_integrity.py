"""Integrity verification suite for the frozen E-3 benchmark.

Proves:
1. All 3 repository profiles pass their own baseline test suites (EX01: competent repos).
2. All 3 repository profiles produce byte-identical JSON outputs on shared baseline inputs.
3. All 36 baseline task cells (12 tasks x 3 arms) fail the sealed oracle (non-triviality).
4. All 36 reference patches pass both baseline tests and the sealed oracle with exact
   target-file localization (100% solvability).
5. Evaluator security and error-classification guards (path traversal, compile_error,
   syntax_error, baseline test tamper protection).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

SUITE_DIR = Path(__file__).resolve().parent
if str(SUITE_DIR) not in sys.path:
    sys.path.insert(0, str(SUITE_DIR))

from evaluator import evaluate_arm
from reference_patches import build_reference_candidate
from sealed_oracles import SEALED_TESTS
from tasks import ARMS, REPOS_DIR, TASKS, build_task_prompt, load_repo_files

ALL_CELLS = [(task.task_id, arm) for task in TASKS for arm in ARMS]


def test_suite_metadata_structure() -> None:
    assert len(ARMS) == 3
    assert len(TASKS) == 12
    assert len(ALL_CELLS) == 36
    assert set(SEALED_TESTS) == {t.task_id for t in TASKS}

    categories = [t.category for t in TASKS]
    assert categories.count("localization_bugfix") == 4
    assert categories.count("pricing_rule_feature") == 4
    assert categories.count("cross_boundary_edge") == 4

    for arm in ARMS:
        files = load_repo_files(arm)
        assert "cli.py" in files
        assert any(p.startswith("tests/") for p in files)

    # Canon has explicit module & test maps; noncanon does not; polyglot has C + JS + Python
    canon_files = load_repo_files("canon_single_lang")
    assert "MODULE_MAP.md" in canon_files
    assert "TEST_MAP.md" in canon_files

    noncanon_files = load_repo_files("noncanon_competent")
    assert "MODULE_MAP.md" not in noncanon_files
    assert "TEST_MAP.md" not in noncanon_files

    poly_files = load_repo_files("polyglot_3lang")
    assert any(p.endswith(".py") for p in poly_files)
    assert any(p.endswith(".c") for p in poly_files)
    assert any(p.endswith(".js") for p in poly_files)


@pytest.mark.parametrize("arm", ARMS)
def test_baseline_repo_passes_own_tests(arm: str) -> None:
    """EX01 guard: every baseline repo (including noncanon_competent) passes its own tests cleanly."""
    with tempfile.TemporaryDirectory(prefix=f"e03_base_{arm}_") as td:
        dst = Path(td) / arm
        shutil.copytree(
            REPOS_DIR / arm,
            dst,
            ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "tier_calc", ".tier_calc.sha256"),
        )
        if (dst / "Makefile").is_file():
            bld = subprocess.run(["make", "build"], cwd=dst, capture_output=True, text=True)
            assert bld.returncode == 0, bld.stdout + bld.stderr
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=dst,
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, f"{arm} baseline tests failed:\n{proc.stdout}\n{proc.stderr}"


def test_all_three_baseline_repos_are_behaviorally_identical() -> None:
    """All three repository profiles implement the exact same baseline domain contract."""
    payload = {
        "invoice_id": "INV-EQUIV-2026",
        "customer": {
            "id": "cust_equiv",
            "name": "Equivalence Inc",
            "plan": "pro",
            "currency": "USD",
            "region": "US",
            "loyalty_months": 14,
            "tax_exempt": False,
            "credit_balance_cents": 0,
        },
        "billing_period": {"start": "2026-03-01", "end": "2026-03-31", "total_days": 31},
        "pricing_catalog": {
            "api_call": {
                "model": "graduated",
                "tiers": [
                    {"up_to": 1000, "unit_price_cents": 2},
                    {"up_to": None, "unit_price_cents": 1},
                ],
            },
            "storage_gb": {"model": "flat", "unit_price_cents": 50},
        },
        "subscription": {
            "base_fee_cents": 10000,
            "changes": [
                {"effective_day": 16, "old_base_fee_cents": 10000, "new_base_fee_cents": 20000}
            ],
        },
        "events": [
            {"event_id": "e1", "metric": "api_call", "quantity": 1200, "timestamp": "2026-03-10T09:00:00Z"},
            {"event_id": "e1", "metric": "api_call", "quantity": 1200, "timestamp": "2026-03-10T09:05:00Z"},
            {"event_id": "e_bad", "metric": "api_call", "quantity": -5, "timestamp": "2026-03-11T09:00:00Z"},
            {"event_id": "e2", "metric": "storage_gb", "quantity": 10, "timestamp": "2026-03-12T10:00:00Z"},
        ],
        "discounts": [{"code": "PROMO10", "kind": "percent", "value": 10, "applies_to": "all"}],
        "audit_config": {"spike_multiplier": 3.0, "max_single_event_qty": 1000, "max_invoice_cents": 10000},
    }
    outputs: dict[str, str] = {}
    with tempfile.TemporaryDirectory(prefix="e03_equiv_") as td:
        for arm in ARMS:
            dst = Path(td) / arm
            shutil.copytree(
                REPOS_DIR / arm,
                dst,
                ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "tier_calc", ".tier_calc.sha256"),
            )
            proc = subprocess.run(
                [sys.executable, str(dst / "cli.py")],
                input=json.dumps(payload),
                cwd=dst,
                capture_output=True,
                text=True,
                check=True,
            )
            outputs[arm] = proc.stdout

    assert outputs["canon_single_lang"] == outputs["noncanon_competent"]
    assert outputs["canon_single_lang"] == outputs["polyglot_3lang"]


def test_matched_prompts_contain_identical_requirements() -> None:
    for task in TASKS:
        prompts = {arm: build_task_prompt(task.task_id, arm) for arm in ARMS}
        for arm, text in prompts.items():
            assert task.requirement_prompt in text
            assert f"=== FILE: cli.py ===" in text
            assert "E3_REPO_DIR" not in text  # No sealed oracle leakage into worker prompts


@pytest.mark.parametrize(("task_id", "arm"), ALL_CELLS)
def test_baseline_fails_sealed_oracle(task_id: str, arm: str) -> None:
    """Non-triviality: every unmodified baseline repo passes baseline tests but fails the sealed task oracle."""
    res = evaluate_arm(task_id, arm, {})
    assert res["baseline_ok"] is True, f"{task_id}/{arm} baseline unexpectedly failed: {res['details']}"
    assert res["sealed_ok"] is False, f"{task_id}/{arm} baseline unexpectedly passed sealed oracle!"
    assert res["passed"] is False
    assert res["localized_ok"] is False
    assert res["error_type"] == "sealed_test_failed"
    assert res["elapsed_ms"] > 0


@pytest.mark.parametrize(("task_id", "arm"), ALL_CELLS)
def test_reference_patch_passes_baseline_and_sealed_oracle(task_id: str, arm: str) -> None:
    """Solvability: every reference patch passes baseline tests, passes sealed oracle, and localizes accurately."""
    candidate = build_reference_candidate(task_id, arm)
    res = evaluate_arm(task_id, arm, candidate)
    assert res["baseline_ok"] is True, f"{task_id}/{arm} ref broke baseline:\n{res['details']}"
    assert res["sealed_ok"] is True, f"{task_id}/{arm} ref failed sealed oracle:\n{res['details']}"
    assert res["passed"] is True
    assert res["localized_ok"] is True
    assert res["exact_localization"] is True
    assert res["error_type"] == "none"
    assert res["elapsed_ms"] > 0


def test_evaluator_guards_and_error_classification() -> None:
    # 1. Path traversal blocked
    r_bad = evaluate_arm("E3-01", "canon_single_lang", {"../escape.py": "print(1)"})
    assert r_bad["passed"] is False
    assert r_bad["error_type"] == "invalid_input"

    # 2. C compile error classified cleanly on polyglot_3lang
    r_c = evaluate_arm("E3-02", "polyglot_3lang", {"c_core/tier_calc.c": "int main( { broken"})
    assert r_c["passed"] is False
    assert r_c["baseline_ok"] is False
    assert r_c["error_type"] == "compile_error"

    # 3. JS syntax error classified cleanly on polyglot_3lang
    r_js = evaluate_arm("E3-03", "polyglot_3lang", {"js_rules/discounts.js": "function broken( {"})
    assert r_js["passed"] is False
    assert r_js["baseline_ok"] is False
    assert r_js["error_type"] == "syntax_error"

    # 4. Python syntax error classified cleanly on canon_single_lang
    r_py = evaluate_arm("E3-01", "canon_single_lang", {"billing/ingestion.py": "def broken(:"})
    assert r_py["passed"] is False
    assert r_py["baseline_ok"] is False
    assert r_py["error_type"] == "syntax_error"

    # 5. Tampering with tests/ cannot cheat baseline_ok
    r_tamper = evaluate_arm(
        "E3-01",
        "noncanon_competent",
        {
            "core_engine.py": "def runBilling(req): raise RuntimeError('broken')\n",
            "tests/test_all.py": "def test_fake(): assert True\n",
        },
    )
    assert r_tamper["baseline_ok"] is False
    assert r_tamper["passed"] is False
