"""Integrity test suite for the frozen 30-task, 5-class E-1 sealed benchmark.

Verifies:
1. Exact schema and counts: 30 distinct tasks (`E1-01`..`E1-30`), 6 per class x 5 classes.
2. Sealed oracle hygiene: `get_worker_task()` never leaks reference solutions, sealed tests, or mutants.
3. Non-triviality proof: `evaluate_candidate` on `starter_code` FAILS 30/30 tasks.
4. Solvability proof: `evaluate_candidate` on `reference_solution` PASSES 30/30 tasks.
5. Mutation oracle strength: all 6 `test_authoring` tasks have 3 non-equivalent mutants
   (18/18 caught by reference test suites and sealed specs; tautological tests rejected).
6. Evaluator safety: syntax errors, empty candidates, and infinite loops handled cleanly.
"""

from __future__ import annotations

import ast
import sys
import tempfile
from collections import Counter
from pathlib import Path

import pytest

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

from evaluator import (  # noqa: E402
    _run_pytest_in_dir,
    evaluate_candidate,
    evaluate_candidate_detailed,
)
from suite import (  # noqa: E402
    REQUIRED_TASK_KEYS,
    TASK_CLASSES,
    TASKS,
    TASKS_BY_ID,
    get_task,
    get_tasks_by_class,
    get_worker_task,
    suite_sha256,
)

EXPECTED_RESULT_KEYS = {"passed", "tests_run", "tests_failed", "error_type", "elapsed_ms"}
ALL_TASK_IDS = [t["task_id"] for t in TASKS]
TEST_AUTHORING_IDS = [t["task_id"] for t in TASKS if t["task_class"] == "test_authoring"]


def _count_pytest_functions(code: str) -> int:
    tree = ast.parse(code)
    return sum(
        1
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    )


def test_suite_structure_30_tasks_6_per_class():
    assert len(TASKS) == 30
    assert len(TASKS_BY_ID) == 30
    assert ALL_TASK_IDS == [f"E1-{i:02d}" for i in range(1, 31)]

    counts = Counter(t["task_class"] for t in TASKS)
    assert set(counts.keys()) == set(TASK_CLASSES)
    for cls in TASK_CLASSES:
        assert counts[cls] == 6
        assert len(get_tasks_by_class(cls)) == 6

    titles = [t["title"] for t in TASKS]
    assert len(set(titles)) == 30, "All 30 task titles must be distinct"

    for task in TASKS:
        for key in REQUIRED_TASK_KEYS:
            assert key in task and isinstance(task[key], str) and task[key].strip()
        n_sealed = _count_pytest_functions(task["sealed_test_code"])
        assert 6 <= n_sealed <= 10, f"{task['task_id']} has {n_sealed} sealed tests (expected 6..10)"
        assert task["starter_code"].strip() in task["prompt"], (
            f"{task['task_id']} prompt should embed starter_code for self-containment"
        )
        if task["task_class"] == "test_authoring":
            assert len(task["mutants"]) == 3
            for m in task["mutants"]:
                assert m["code"] != task["starter_code"]
                compile(m["code"], f"{task['task_id']}_{m['id']}.py", "exec")


def test_worker_task_view_strips_sealed_fields_and_fingerprint_stable():
    digest1 = suite_sha256()
    digest2 = suite_sha256()
    assert digest1 == digest2
    assert len(digest1) == 64

    for tid in ALL_TASK_IDS:
        view = get_worker_task(tid)
        assert "reference_solution" not in view
        assert "sealed_test_code" not in view
        assert "mutants" not in view
        assert set(view.keys()) == {"task_id", "task_class", "title", "prompt", "starter_code"}


@pytest.mark.parametrize("task_id", ALL_TASK_IDS)
def test_starter_code_fails_sealed_oracle(task_id: str):
    """Non-triviality proof: starter_code MUST fail 30/30 tasks."""
    task = get_task(task_id)
    res = evaluate_candidate(task_id, task["starter_code"])
    assert set(res.keys()) == EXPECTED_RESULT_KEYS
    assert res["passed"] is False, f"{task_id} starter_code unexpectedly passed: {res}"
    assert res["error_type"] is not None
    assert isinstance(res["elapsed_ms"], (int, float)) and res["elapsed_ms"] >= 0


@pytest.mark.parametrize("task_id", ALL_TASK_IDS)
def test_reference_solution_passes_sealed_oracle(task_id: str):
    """Solvability proof: reference_solution MUST pass 30/30 tasks."""
    task = get_task(task_id)
    res = evaluate_candidate(task_id, task["reference_solution"])
    assert set(res.keys()) == EXPECTED_RESULT_KEYS
    assert res["passed"] is True, f"{task_id} reference_solution failed: {res}"
    assert res["tests_run"] >= 1
    assert res["tests_failed"] == 0
    assert res["error_type"] is None
    assert isinstance(res["elapsed_ms"], (int, float)) and res["elapsed_ms"] >= 0


@pytest.mark.parametrize("task_id", TEST_AUTHORING_IDS)
def test_authoring_mutants_are_non_equivalent_and_tautology_rejected(task_id: str):
    """Verify 3/3 mutants caught by reference tests, 0/3 caught by tautology, and all 3 fail sealed spec."""
    task = get_task(task_id)

    # 1. Reference test suite catches 3/3 mutants
    detailed = evaluate_candidate_detailed(task_id, task["reference_solution"])
    assert detailed["passed"] is True
    assert detailed["mutants_total"] == 3
    assert detailed["mutants_caught"] == 3, (
        f"{task_id} reference tests only caught {detailed['mutants_caught']}/3: {detailed['mutant_results']}"
    )

    # 2. Tautological dummy test passes clean but catches 0/3 mutants -> MUST fail
    dummy = "def test_tautology():\n    assert 1 + 1 == 2\n"
    dummy_res = evaluate_candidate_detailed(task_id, dummy)
    assert dummy_res["passed"] is False
    assert dummy_res["error_type"] == "insufficient_mutant_kills"
    assert dummy_res["mutants_caught"] == 0

    # 3. Clean starter_code passes sealed_test_code and every seeded mutant fails sealed_test_code
    with tempfile.TemporaryDirectory(prefix=f"e01_mutant_check_{task_id}_") as tmp_str:
        tmp = Path(tmp_str)
        clean_dir = tmp / "clean"
        clean_dir.mkdir()
        (clean_dir / "solution.py").write_text(task["starter_code"], encoding="utf-8")
        (clean_dir / "test_sealed.py").write_text(task["sealed_test_code"], encoding="utf-8")
        clean_out = _run_pytest_in_dir(clean_dir, "test_sealed.py", timeout_s=8.0)
        assert clean_out["rc"] == 0 and clean_out["tests_run"] >= 6

        for mutant in task["mutants"]:
            mdir = tmp / f"mut_{mutant['id']}"
            mdir.mkdir()
            (mdir / "solution.py").write_text(mutant["code"], encoding="utf-8")
            (mdir / "test_sealed.py").write_text(task["sealed_test_code"], encoding="utf-8")
            m_out = _run_pytest_in_dir(mdir, "test_sealed.py", timeout_s=8.0)
            assert m_out["rc"] == 1, (
                f"{task_id} mutant {mutant['id']} was NOT caught by sealed_test_code!"
            )


def test_evaluator_handles_syntax_empty_timeout_and_unknown_task():
    res_empty = evaluate_candidate("E1-01", "   \n")
    assert res_empty["passed"] is False and res_empty["error_type"] == "empty_candidate"

    res_syntax = evaluate_candidate("E1-01", "def broken(:\n    pass\n")
    assert res_syntax["passed"] is False and res_syntax["error_type"] == "syntax_error"

    res_timeout = evaluate_candidate(
        "E1-04",
        "class TokenBucketLimiter:\n"
        "    def __init__(self, *a, **kw):\n"
        "        while True:\n"
        "            pass\n",
        timeout_s=1.0,
    )
    assert res_timeout["passed"] is False and res_timeout["error_type"] == "timeout"

    with pytest.raises(KeyError):
        evaluate_candidate("E1-99", "x = 1\n")
