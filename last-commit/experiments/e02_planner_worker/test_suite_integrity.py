"""Integrity verification suite for the frozen E-2 12-order benchmark."""
from __future__ import annotations

import ast
import json
import sys
from collections import Counter
from pathlib import Path

import pytest

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

from evaluator import evaluate_order, evaluate_visible_tests
from plan_linter import lint_workplan
from suite import (
    ORDER_CLASSES,
    ORDERS,
    ORDERS_BY_ID,
    contract_files_for,
    get_order,
    list_orders,
    public_order_view,
    suite_digest,
)

REQUIRED_ORDER_KEYS = {
    "order_id",
    "order_class",
    "title",
    "contract_prompt",
    "starter_files",
    "reference_files",
    "visible_tests",
    "sealed_integration_tests",
}


def test_suite_structure_counts_and_syntax():
    assert len(ORDERS) == 12
    assert [o["order_id"] for o in ORDERS] == [f"E2-{i:02d}" for i in range(1, 13)]

    class_counts = Counter(o["order_class"] for o in ORDERS)
    assert set(class_counts.keys()) == set(ORDER_CLASSES)
    for cls in ORDER_CLASSES:
        assert class_counts[cls] == 4
        assert len(list_orders(cls)) == 4

    digest = suite_digest()
    assert len(digest) == 64
    assert digest == suite_digest()

    for order in ORDERS:
        assert REQUIRED_ORDER_KEYS.issubset(order.keys())
        assert isinstance(order["title"], str) and len(order["title"].strip()) >= 10
        assert isinstance(order["contract_prompt"], str) and len(order["contract_prompt"].strip()) >= 200
        assert isinstance(order["visible_tests"], str) and "def test_" in order["visible_tests"]
        assert isinstance(order["sealed_integration_tests"], str) and "def test_" in order["sealed_integration_tests"]

        starter = order["starter_files"]
        reference = order["reference_files"]
        assert len(starter) >= 3, f"{order['order_id']} has fewer than 3 starter modules"
        assert set(starter.keys()) == set(reference.keys())

        # Every starter and reference file must be syntactically valid Python and genuinely changed
        for fname, src in starter.items():
            assert fname.endswith(".py")
            ast.parse(src, filename=f"{order['order_id']}/starter/{fname}")
            ast.parse(reference[fname], filename=f"{order['order_id']}/reference/{fname}")
            assert src != reference[fname], f"{order['order_id']} module {fname} unchanged between starter and reference"

        # Public view must NEVER expose reference_files or sealed_integration_tests
        pub = public_order_view(order["order_id"])
        assert "reference_files" not in pub
        assert "sealed_integration_tests" not in pub
        assert pub["contract_files"] == contract_files_for(order["order_id"])


@pytest.mark.parametrize("order_id", [o["order_id"] for o in ORDERS])
def test_starter_files_fail_sealed_integration(order_id: str):
    order = get_order(order_id)
    res = evaluate_order(order_id, order["starter_files"], timeout_s=10.0)
    assert res["timed_out"] is False
    assert res["passed"] is False, (
        f"Starter files unexpectedly passed sealed suite for {order_id}:\n{res['stdout']}\n{res['stderr']}"
    )


@pytest.mark.parametrize("order_id", [o["order_id"] for o in ORDERS])
def test_reference_files_pass_sealed_integration(order_id: str):
    order = get_order(order_id)
    res = evaluate_order(order_id, order["reference_files"], timeout_s=10.0)
    assert res["timed_out"] is False
    assert res["passed"] is True, (
        f"Reference files failed sealed suite for {order_id}:\n{res['stdout']}\n{res['stderr']}"
    )
    assert res["tests_passed"] > 0
    assert res["tests_failed"] == 0
    assert res["tests_errors"] == 0


@pytest.mark.parametrize("order_id", [o["order_id"] for o in ORDERS])
def test_reference_files_pass_visible_smoke_tests(order_id: str):
    order = get_order(order_id)
    res = evaluate_visible_tests(order_id, order["reference_files"], timeout_s=10.0)
    assert res["passed"] is True, (
        f"Reference files failed visible tests for {order_id}:\n{res['stdout']}\n{res['stderr']}"
    )


def test_evaluator_security_guards_and_timeout():
    bad_traversal = evaluate_order("E2-01", {"../escape.py": "x = 1"})
    assert bad_traversal["passed"] is False
    assert bad_traversal["error"] is not None

    bad_overwrite = evaluate_order("E2-01", {"test_sealed_integration.py": "def test_fake(): assert True"})
    assert bad_overwrite["passed"] is False
    assert bad_overwrite["error"] is not None

    # Timeout guard using an infinite loop during module import
    slow_files = dict(ORDERS_BY_ID["E2-01"]["reference_files"])
    slow_files["models.py"] = "import time\ntime.sleep(5)\n"
    timed = evaluate_order("E2-01", slow_files, timeout_s=0.4)
    assert timed["passed"] is False
    assert timed["timed_out"] is True


def test_plan_linter_accepts_valid_dag():
    order = get_order("E2-01")
    valid_plan = {
        "order_id": "E2-01",
        "leaves": [
            {
                "leaf_id": "L1",
                "write_files": ["models.py"],
                "read_files": [],
                "depends_on": [],
                "wave": 0,
                "spec": "Implement Money, LedgerEntry, StatementLine, Discrepancy, and ReconciliationReport models.",
            },
            {
                "leaf_id": "L2",
                "write_files": ["parser.py"],
                "read_files": ["models.py"],
                "depends_on": ["L1"],
                "wave": 1,
                "spec": "Implement strict CSV ledger and JSONL statement parsers raising ParseError.",
            },
            {
                "leaf_id": "L3",
                "write_files": ["reconciler.py"],
                "read_files": ["models.py"],
                "depends_on": ["L1"],
                "wave": 1,
                "spec": "Implement cross-currency reconciliation engine with duplicate detection and FX tolerance.",
            },
            {
                "leaf_id": "L4",
                "write_files": ["reporter.py"],
                "read_files": ["models.py", "reconciler.py"],
                "depends_on": ["L1", "L3"],
                "wave": 2,
                "spec": "Implement canonical render_summary with SHA-256 digest and sorted render_audit_lines.",
            },
        ],
    }
    res_dict = lint_workplan(valid_plan, order=order)
    assert res_dict["lint_ok"] is True
    assert res_dict["violations"] == []
    assert res_dict["summary"]["wave_count"] == 3
    assert res_dict["summary"]["missing_files"] == []

    # JSON string input without explicit wave numbers should also pass
    no_wave_plan = json.loads(json.dumps(valid_plan))
    for leaf in no_wave_plan["leaves"]:
        leaf.pop("wave")
    res_json = lint_workplan(json.dumps(no_wave_plan), contract_files=contract_files_for("E2-01"))
    assert res_json["lint_ok"] is True
    assert res_json["violations"] == []


def test_plan_linter_rejects_cycles_and_wave_violations():
    cyclic_plan = {
        "order_id": "E2-01",
        "leaves": [
            {
                "leaf_id": "L1",
                "write_files": ["models.py", "parser.py"],
                "depends_on": ["L2"],
                "spec": "Implement models and parser depending cyclically on reconciler.",
            },
            {
                "leaf_id": "L2",
                "write_files": ["reconciler.py", "reporter.py"],
                "depends_on": ["L1"],
                "spec": "Implement reconciler and reporter depending cyclically on models.",
            },
        ],
    }
    res = lint_workplan(cyclic_plan, contract_files=contract_files_for("E2-01"))
    assert res["lint_ok"] is False
    codes = {v["code"] for v in res["violations"]}
    assert "CYCLIC_DAG" in codes

    # Wave ordering inversion: L2 depends on L1 but both are in wave 0
    bad_wave = {
        "order_id": "E2-01",
        "leaves": [
            {
                "leaf_id": "L1",
                "write_files": ["models.py", "parser.py"],
                "depends_on": [],
                "wave": 0,
                "spec": "Implement models and parser modules completely.",
            },
            {
                "leaf_id": "L2",
                "write_files": ["reconciler.py", "reporter.py"],
                "depends_on": ["L1"],
                "wave": 0,
                "spec": "Implement reconciler and reporter modules completely.",
            },
        ],
    }
    res_wave = lint_workplan(bad_wave, contract_files=contract_files_for("E2-01"))
    assert res_wave["lint_ok"] is False
    assert "WAVE_ORDER_VIOLATION" in {v["code"] for v in res_wave["violations"]}


def test_plan_linter_rejects_overlapping_writes_and_missing_coverage():
    # Parallel wave overlap on models.py + missing reporter.py
    overlapping = {
        "order_id": "E2-01",
        "leaves": [
            {
                "leaf_id": "L1",
                "write_files": ["models.py", "parser.py"],
                "depends_on": [],
                "wave": 0,
                "spec": "Implement models and parser with strict validation.",
            },
            {
                "leaf_id": "L2",
                "write_files": ["models.py", "reconciler.py"],
                "depends_on": [],
                "wave": 0,
                "spec": "Implement models tweaks and reconciliation engine.",
            },
        ],
    }
    res = lint_workplan(overlapping, contract_files=contract_files_for("E2-01"))
    assert res["lint_ok"] is False
    codes = {v["code"] for v in res["violations"]}
    assert "OVERLAPPING_WRITE_SET" in codes
    assert "UNCOVERED_CONTRACT_FILE" in codes

    # Implicit DAG concurrent overlap across different topological depths (no dependency path!)
    concurrent_overlap = {
        "order_id": "E2-09",
        "leaves": [
            {
                "leaf_id": "L1",
                "write_files": ["store.py"],
                "depends_on": [],
                "spec": "Fix monotonic tombstone versions in VersionedRecordStore.",
            },
            {
                "leaf_id": "L2",
                "write_files": ["cache.py", "service.py"],
                "depends_on": ["L1"],
                "spec": "Fix ReadThroughCache tombstones and CatalogService bulk invalidation.",
            },
            {
                "leaf_id": "L3",
                "write_files": ["service.py"],
                "depends_on": [],
                "spec": "Independent concurrent edit to CatalogService without ordering dependency.",
            },
        ],
    }
    res_conc = lint_workplan(concurrent_overlap, contract_files=contract_files_for("E2-09"))
    assert res_conc["lint_ok"] is False
    assert "OVERLAPPING_WRITE_SET" in {v["code"] for v in res_conc["violations"]}


def test_plan_linter_rejects_bad_specs_json_and_forbidden_paths():
    bad_json = lint_workplan("{not valid json")
    assert bad_json["lint_ok"] is False
    assert bad_json["violations"][0]["code"] == "INVALID_JSON"

    bad_leaf = {
        "order_id": "E2-09",
        "leaves": [
            {
                "leaf_id": "L1",
                "write_files": ["../evil.py", "test_sealed_integration.py"],
                "depends_on": ["L1", "NO_SUCH_LEAF"],
                "spec": "too short",
            }
        ],
    }
    res = lint_workplan(bad_leaf, contract_files=contract_files_for("E2-09"))
    assert res["lint_ok"] is False
    codes = {v["code"] for v in res["violations"]}
    assert {
        "UNSAFE_FILE_PATH",
        "FORBIDDEN_TEST_EDIT",
        "SELF_DEPENDENCY",
        "UNKNOWN_DEPENDENCY",
        "MISSING_OR_EMPTY_SPEC",
        "UNCOVERED_CONTRACT_FILE",
    }.issubset(codes)
