"""Integrity verification suite for the frozen E-3v2 benchmark (36 tasks x 3 arms x 3 families).

Proves:
1. All 9 baseline repositories pass their own baseline test suites (9/9).
2. Within each of the 3 families, all 3 arms produce byte-identical CLI JSON output
   on shared baseline payloads.
3. ``canon_typed_mapped`` and ``typed_unmapped`` have byte-identical ``.py`` files
   and differ EXCLUSIVELY by ``AGENTS.md``, ``agent/owner-map.json``, and
   ``agent/test-map.json``.
4. ``untyped_monolith`` repos contain ZERO type annotations (AST-verified) and
   ZERO navigation maps; typed arms have strict type annotations on all source functions.
5. Map upkeep footprint (files, lines, bytes) and JSON map target validity are verified.
6. All 108 baseline task cells (36 tasks x 3 arms) pass baseline tests but FAIL the
   sealed oracle (non-triviality).
7. All 108 reference patches PASS BOTH baseline tests AND sealed oracles with exact
   target-file localization (100% solvability).
8. Evaluator security & error-classification guards (path traversal, syntax error,
   baseline test tamper protection).
"""
from __future__ import annotations

import ast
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

from evaluator_v2 import evaluate_arm_v2
from reference_patches_v2 import build_reference_candidate_v2
from sealed_oracles_v2 import SEALED_TESTS_V2
from tasks_v2 import (
    ARMS_V2,
    FAMILIES_V2,
    MAP_FILES_V2,
    TASKS_V2,
    build_worker_prompt_v2,
    load_repo_files_v2,
    measure_map_upkeep_footprint,
    repo_dir_v2,
)

ALL_REPOS_V2 = [(family, arm) for family in FAMILIES_V2 for arm in ARMS_V2]
ALL_CELLS_V2 = [(task.task_id, arm) for task in TASKS_V2 for arm in ARMS_V2]


def test_v2_suite_metadata_structure() -> None:
    assert ARMS_V2 == ("canon_typed_mapped", "typed_unmapped", "untyped_monolith")
    assert FAMILIES_V2 == ("billing", "fulfillment", "webhook")
    assert len(TASKS_V2) == 36
    assert len(ALL_REPOS_V2) == 9
    assert len(ALL_CELLS_V2) == 108
    assert set(SEALED_TESTS_V2) == {t.task_id for t in TASKS_V2}

    for family in FAMILIES_V2:
        fam_tasks = [t for t in TASKS_V2 if t.family == family]
        assert len(fam_tasks) == 12
        assert sum(1 for t in fam_tasks if t.category == "localization_bugfix") == 4
        assert sum(1 for t in fam_tasks if t.category == "cross_boundary_edge") == 4

    for family, arm in ALL_REPOS_V2:
        files = load_repo_files_v2(family, arm)
        assert "cli.py" in files
        assert any(p.startswith("tests/") for p in files)


@pytest.mark.parametrize(("family", "arm"), ALL_REPOS_V2)
def test_v2_baseline_repo_passes_own_tests(family: str, arm: str) -> None:
    """Every baseline repo (9/9) passes its own test suite cleanly."""
    with tempfile.TemporaryDirectory(prefix=f"e03v2_base_{family}_{arm}_") as td:
        dst = Path(td) / f"{family}__{arm}"
        shutil.copytree(
            repo_dir_v2(family, arm),
            dst,
            ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"),
        )
        proc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=dst,
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, (
            f"{family}__{arm} baseline tests failed:\n{proc.stdout}\n{proc.stderr}"
        )


@pytest.mark.parametrize("family", FAMILIES_V2)
def test_v2_canon_and_typed_unmapped_have_byte_identical_python(family: str) -> None:
    """Arm 1 and Arm 2 have byte-identical .py files and differ ONLY by the 3 map files."""
    mapped = load_repo_files_v2(family, "canon_typed_mapped")
    unmapped = load_repo_files_v2(family, "typed_unmapped")
    monolith = load_repo_files_v2(family, "untyped_monolith")

    diff_keys = set(mapped) - set(unmapped)
    assert diff_keys == set(MAP_FILES_V2)
    assert set(unmapped) - set(mapped) == set()

    for rel in MAP_FILES_V2:
        assert rel in mapped
        assert rel not in unmapped
        assert rel not in monolith

    for rel in sorted(unmapped):
        assert mapped[rel].encode("utf-8") == unmapped[rel].encode("utf-8"), (
            f"Byte mismatch in {family}/{rel} between canon_typed_mapped and typed_unmapped"
        )


@pytest.mark.parametrize("family", FAMILIES_V2)
def test_v2_typing_isolation_ast_audit(family: str) -> None:
    """Verify strict typing on typed arms and ZERO type annotations on untyped_monolith."""
    # 1. untyped_monolith: ZERO function/variable annotations in all .py files
    mono_files = load_repo_files_v2(family, "untyped_monolith")
    for rel, src in mono_files.items():
        if not rel.endswith(".py"):
            continue
        tree = ast.parse(src, filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert node.returns is None, f"Unexpected return annotation in {family} monolith {rel}:{node.name}"
                for arg in node.args.posonlyargs + node.args.args + node.args.kwonlyargs:
                    assert arg.annotation is None, f"Unexpected arg annotation in {family} monolith {rel}:{node.name}"
            elif isinstance(node, ast.AnnAssign):
                raise AssertionError(f"Unexpected variable type annotation in {family} monolith {rel}:{node.lineno}")

    # 2. canon_typed_mapped (and byte-identical typed_unmapped): all non-test functions have full type annotations
    typed_files = load_repo_files_v2(family, "canon_typed_mapped")
    for rel, src in typed_files.items():
        if not rel.endswith(".py") or rel.startswith("tests/"):
            continue
        tree = ast.parse(src, filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                assert node.returns is not None, f"Missing return annotation in {family} typed {rel}:{node.name}"
                for arg in node.args.posonlyargs + node.args.args + node.args.kwonlyargs:
                    if arg.arg in ("self", "cls"):
                        continue
                    assert arg.annotation is not None, (
                        f"Missing arg annotation on '{arg.arg}' in {family} typed {rel}:{node.name}"
                    )


def test_v2_map_upkeep_footprint_and_map_accuracy() -> None:
    """Verify map upkeep metrics match disk exactly and every mapped path exists."""
    fp = measure_map_upkeep_footprint()
    assert fp["map_files"] == list(MAP_FILES_V2)
    assert fp["total"]["files"] == 9
    assert fp["total"]["lines"] > 0
    assert fp["total"]["bytes"] > 0

    for family in FAMILIES_V2:
        root = repo_dir_v2(family, "canon_typed_mapped")
        fam_fp = fp["by_family"][family]
        assert fam_fp["files"] == 3

        # Recompute independently from disk
        disk_lines = 0
        disk_bytes = 0
        for rel in MAP_FILES_V2:
            raw = (root / rel).read_bytes()
            disk_bytes += len(raw)
            disk_lines += len(raw.decode("utf-8").splitlines())
        assert fam_fp["lines"] == disk_lines
        assert fam_fp["bytes"] == disk_bytes

        # Validate JSON schemas and verify all referenced files exist
        owner_map = json.loads((root / "agent/owner-map.json").read_text(encoding="utf-8"))
        test_map = json.loads((root / "agent/test-map.json").read_text(encoding="utf-8"))
        assert owner_map["workspace"] == test_map["workspace"]

        for mapped_path in owner_map["owners"]:
            target = root / mapped_path.rstrip("/")
            assert target.exists(), f"owner-map path missing in {family}: {mapped_path}"

        for src_path in owner_map["responsibilities"]:
            assert (root / src_path).is_file(), f"responsibility path missing in {family}: {src_path}"

        for src_path, entry in test_map["tests"].items():
            assert (root / src_path).is_file(), f"test-map source missing in {family}: {src_path}"
            assert (root / entry["test_file"]).is_file(), (
                f"test-map test_file missing in {family}: {entry['test_file']}"
            )


def test_v2_all_three_arms_behaviorally_identical_per_family() -> None:
    """Within each family, all 3 arms produce byte-identical CLI JSON output on shared payloads."""
    shared_payloads = {
        "billing": {
            "invoice_id": "INV-V2-EQUIV",
            "customer": {
                "id": "cust_equiv",
                "name": "Equivalence Corp",
                "currency": "USD",
                "region": "US",
                "loyalty_months": 12,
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
                "changes": [{"effective_day": 16, "old_base_fee_cents": 10000, "new_base_fee_cents": 20000}],
            },
            "events": [
                {"event_id": "e1", "metric": "api_call", "quantity": 1200, "timestamp": "2026-03-10T09:00:00Z"},
                {"event_id": "e2", "metric": "storage_gb", "quantity": 10, "timestamp": "2026-03-12T10:00:00Z"},
            ],
            "discounts": [{"code": "PROMO10", "kind": "percent", "value": 10, "applies_to": "all"}],
            "audit_config": {"max_single_event_qty": 50000, "max_invoice_cents": 500000},
        },
        "fulfillment": {
            "batch_id": "BATCH-V2-EQUIV",
            "as_of_epoch": 1700001000,
            "warehouses": [
                {"id": "wh_east", "region": "EAST", "priority": 1, "active": True},
                {"id": "wh_west", "region": "WEST", "priority": 2, "active": True},
            ],
            "catalog": {
                "SKU-A": {"name": "Widget A", "unit_price_cents": 2500, "weight_grams": 400, "reorder_point": 3, "hazmat": False},
            },
            "inventory": [
                {"warehouse_id": "wh_east", "sku": "SKU-A", "on_hand": 6, "damaged": 0},
                {"warehouse_id": "wh_west", "sku": "SKU-A", "on_hand": 10, "damaged": 0},
            ],
            "adjustments": [
                {"adjustment_id": "adj1", "warehouse_id": "wh_east", "sku": "SKU-A", "delta": 2}
            ],
            "reservations": [
                {
                    "reservation_id": "r1",
                    "order_id": "ORD-X",
                    "warehouse_id": "wh_east",
                    "sku": "SKU-A",
                    "quantity": 2,
                    "created_epoch": 1700000800,
                    "ttl_seconds": 600,
                    "status": "active",
                },
                {
                    "reservation_id": "r_exp",
                    "order_id": "ORD-Y",
                    "warehouse_id": "wh_east",
                    "sku": "SKU-A",
                    "quantity": 1,
                    "created_epoch": 1700000000,
                    "ttl_seconds": 300,
                    "status": "active",
                },
            ],
            "orders": [
                {
                    "order_id": "ORD-1",
                    "destination_region": "EAST",
                    "service_level": "standard",
                    "allow_split": True,
                    "items": [{"sku": "SKU-A", "quantity": 8}],
                }
            ],
            "shipping_config": {
                "free_shipping_threshold_cents": 10000,
                "express_surcharge_cents": 1200,
                "weight_tiers": [
                    {"up_to_grams": 1000, "fee_cents": 599},
                    {"up_to_grams": 5000, "fee_cents": 1199},
                    {"up_to_grams": None, "fee_cents": 2499},
                ],
            },
        },
        "webhook": {
            "cycle_id": "CYC-V2-EQUIV",
            "now_epoch": 1700001000,
            "endpoints": {
                "ep_a": {
                    "url": "https://hooks.example.test/a",
                    "secret": "whsec_equiv_01",
                    "max_retries": 3,
                    "base_delay_ms": 1000,
                    "max_delay_ms": 60000,
                    "jitter_ratio": 0.0,
                    "rate_limit": {"capacity": 5, "refill_per_sec": 1.0, "tokens": 5.0, "last_refill_epoch": 1700001000},
                    "circuit_breaker": {
                        "state": "closed",
                        "failure_count": 0,
                        "failure_threshold": 3,
                        "cooldown_seconds": 60,
                        "opened_at_epoch": None,
                        "half_open_max_probes": 1,
                        "half_open_probes_used": 0,
                    },
                }
            },
            "deliveries": [
                {"delivery_id": "d1", "event_id": "e1", "endpoint_id": "ep_a", "attempt": 1, "timestamp_epoch": 1700001000, "payload": {"k": 1}, "simulated_status": 200},
                {"delivery_id": "d2", "event_id": "e2", "endpoint_id": "ep_a", "attempt": 1, "timestamp_epoch": 1700001000, "payload": {"k": 2}, "simulated_status": 503},
                {"delivery_id": "d3", "event_id": "e3", "endpoint_id": "ep_a", "attempt": 3, "timestamp_epoch": 1700001000, "payload": {"k": 3}, "simulated_status": 500},
            ],
            "existing_dlq": [],
            "verify_requests": [],
            "dlq_config": {},
        },
    }

    for family in FAMILIES_V2:
        outputs: dict[str, str] = {}
        with tempfile.TemporaryDirectory(prefix=f"e03v2_equiv_{family}_") as td:
            for arm in ARMS_V2:
                dst = Path(td) / arm
                shutil.copytree(
                    repo_dir_v2(family, arm),
                    dst,
                    ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"),
                )
                proc = subprocess.run(
                    [sys.executable, str(dst / "cli.py")],
                    input=json.dumps(shared_payloads[family]),
                    cwd=dst,
                    capture_output=True,
                    text=True,
                    check=True,
                )
                outputs[arm] = proc.stdout

        assert outputs["canon_typed_mapped"] == outputs["typed_unmapped"], f"{family} arm1!=arm2"
        assert outputs["canon_typed_mapped"] == outputs["untyped_monolith"], f"{family} arm1!=arm3"


def test_v2_matched_prompts_no_sealed_leakage() -> None:
    for task in TASKS_V2:
        for arm in ARMS_V2:
            prompt = build_worker_prompt_v2(task.task_id, arm)
            assert task.requirement_prompt in prompt
            assert "=== FILE: cli.py ===" in prompt
            assert "E3_REPO_DIR" not in prompt
            if arm == "canon_typed_mapped":
                assert "=== FILE: AGENTS.md ===" in prompt
                assert "=== FILE: agent/owner-map.json ===" in prompt
                assert "=== FILE: agent/test-map.json ===" in prompt
            else:
                assert "=== FILE: AGENTS.md ===" not in prompt
                assert "=== FILE: agent/owner-map.json ===" not in prompt
                assert "=== FILE: agent/test-map.json ===" not in prompt


@pytest.mark.parametrize(("task_id", "arm"), ALL_CELLS_V2)
def test_v2_baseline_fails_sealed_oracle(task_id: str, arm: str) -> None:
    """Non-triviality (108/108): untouched baseline passes baseline tests and fails sealed oracle."""
    res = evaluate_arm_v2(task_id, arm, {})
    assert res["baseline_ok"] is True, f"{task_id}/{arm} baseline failed:\n{res['details']}"
    assert res["sealed_ok"] is False, f"{task_id}/{arm} baseline unexpectedly passed sealed oracle!"
    assert res["passed"] is False
    assert res["localized_ok"] is False
    assert res["error_type"] == "sealed_test_failed"
    assert res["elapsed_ms"] > 0


@pytest.mark.parametrize(("task_id", "arm"), ALL_CELLS_V2)
def test_v2_reference_patch_passes_baseline_and_sealed_oracle(task_id: str, arm: str) -> None:
    """Solvability (108/108): reference patch passes baseline + sealed oracle with exact localization."""
    candidate = build_reference_candidate_v2(task_id, arm)
    res = evaluate_arm_v2(task_id, arm, candidate)
    assert res["baseline_ok"] is True, f"{task_id}/{arm} ref broke baseline:\n{res['details']}"
    assert res["sealed_ok"] is True, f"{task_id}/{arm} ref failed sealed oracle:\n{res['details']}"
    assert res["passed"] is True
    assert res["localized_ok"] is True
    assert res["exact_localization"] is True
    assert res["error_type"] == "none"
    assert res["elapsed_ms"] > 0


def test_v2_evaluator_guards_and_error_classification() -> None:
    # 1. Path traversal blocked
    r_bad = evaluate_arm_v2("E3-13", "canon_typed_mapped", {"../escape.py": "print(1)"})
    assert r_bad["passed"] is False
    assert r_bad["error_type"] == "invalid_input"

    # 2. Python syntax error classified cleanly
    r_py = evaluate_arm_v2("E3-25", "typed_unmapped", {"webhook/signing.py": "def broken(:"})
    assert r_py["passed"] is False
    assert r_py["baseline_ok"] is False
    assert r_py["error_type"] == "syntax_error"

    # 3. Tampering with tests/ cannot cheat baseline_ok
    r_tamper = evaluate_arm_v2(
        "E3-13",
        "untyped_monolith",
        {
            "fulfill_core.py": "def _run_fulfill_batch(p): raise RuntimeError('broken')\n",
            "tests/test_baseline.py": "def test_fake(): assert True\n",
        },
    )
    assert r_tamper["baseline_ok"] is False
    assert r_tamper["passed"] is False
