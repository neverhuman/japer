"""Tests for Contract W-17 schema and static workplan linter rules PL001-PL013."""

from __future__ import annotations

from pathlib import Path

import yaml

from tools.plan_lint import lint_workplan, lint_workplan_file

LAB_ROOT = Path(__file__).resolve().parent.parent
CONTRACT_PATH = LAB_ROOT / "contracts" / "contract-w17.yaml"
WORKPLAN_PATH = LAB_ROOT / "workplans" / "workplan-w17.yaml"
FIXTURES_DIR = LAB_ROOT / "workplans" / "fixtures"

EXPECTED_FIVE_GROUPS = {
    "read_only_queue",
    "miss_detection_and_timezone",
    "warn_once_idempotency",
    "sink_record_and_reconcile",
    "non_goals_csv_parity_and_no_deploy",
}


def test_contract_w17_five_groups_and_authority_grant() -> None:
    contract = yaml.safe_load(CONTRACT_PATH.read_text(encoding="utf-8"))
    assert contract["contract_id"] == "W-17"
    assert len(contract["operator_request"]) == 3
    assert set(contract["groups"].keys()) == EXPECTED_FIVE_GROUPS

    grant = contract["authority_grant"]
    assert grant["for_contract"] == "W-17"
    assert grant["signed_by"] == "product_owner"
    assert "queue:snapshot" in grant["touch_read"]
    assert "ledger:notifications" in grant["touch_write_reversible"]
    assert "queue:write" in grant["may_not"]
    assert "deploy:release" in grant["may_not"]
    assert grant["spend_cap"]["max_units"] > 0


def test_valid_7_leaf_w17_workplan_passes_all_rules() -> None:
    report = lint_workplan_file(WORKPLAN_PATH, CONTRACT_PATH)
    assert report.passed is True
    assert report.preview_only is True
    assert report.errors == ()
    assert report.warnings == ()
    assert len(report.per_task_digests) == 7
    assert report.source_digest.startswith("sha256:")
    assert report.waves == (
        ("W-17-1", "W-17-2", "W-17-4", "W-17-5", "W-17-6"),
        ("W-17-3",),
        ("W-17-7",),
    )
    # Deterministic digest across repeated runs
    report_again = lint_workplan_file(WORKPLAN_PATH, CONTRACT_PATH)
    assert report.source_digest == report_again.source_digest
    assert report.per_task_digests == report_again.per_task_digests


def test_pl001_rejects_duplicate_leaf_ids_and_non_mapping() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl001-duplicate-id.yaml")
    assert report.passed is False
    assert "PL001" in report.error_rules()

    bad_root = lint_workplan(["not", "a", "mapping"])
    assert bad_root.passed is False
    assert "PL001" in bad_root.error_rules()


def test_pl002_rejects_cycle_and_unknown_depends_on() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl002-cycle.yaml")
    assert report.passed is False
    assert "PL002" in report.error_rules()
    messages = " ".join(f.message for f in report.errors if f.rule_id == "PL002")
    assert "cycle" in messages.lower()
    assert "W-17-NONEXISTENT" in messages


def test_pl003_rejects_overlapping_write_sets_across_parallel_waves() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl003-write-overlap.yaml")
    assert report.passed is False
    assert "PL003" in report.error_rules()


def test_pl003_rejects_nested_directory_prefix_overlap() -> None:
    plan = yaml.safe_load(WORKPLAN_PATH.read_text(encoding="utf-8"))
    plan["leaves"][0]["owned_write_paths"] = ["service/"]
    report = lint_workplan(plan)
    assert report.passed is False
    assert "PL003" in report.error_rules()


def test_pl004_blocks_forbidden_deploy_prod_and_sealed_paths() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl004-forbidden-deploy.yaml")
    assert report.passed is False
    assert "PL004" in report.error_rules()

    plan = yaml.safe_load(WORKPLAN_PATH.read_text(encoding="utf-8"))
    plan["leaves"][0]["owned_write_paths"] = ["tests/sealed/oracle_suite.py"]
    sealed_report = lint_workplan(plan)
    assert sealed_report.passed is False
    assert "PL004" in sealed_report.error_rules()


def test_pl005_rejects_missing_acceptance_check_and_disallowed_binary() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl005-missing-check.yaml")
    assert report.passed is False
    pl005 = [f for f in report.errors if f.rule_id == "PL005"]
    assert len(pl005) == 2


def test_pl006_rejects_integration_leaf_not_covering_all_upstream_leaves() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl006-uncovered-integration.yaml")
    assert report.passed is False
    assert "PL006" in report.error_rules()
    assert any("W-17-2" in f.message for f in report.errors if f.rule_id == "PL006")


def test_pl007_to_pl011_fail_closed_on_defective_fixture() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "bad-pl007-to-pl011-failures.yaml", CONTRACT_PATH)
    assert report.passed is False
    rules = report.error_rules()
    assert {"PL007", "PL008", "PL009", "PL010", "PL011"}.issubset(rules)


def test_pl010_rejects_excessive_owned_paths_cap() -> None:
    plan = yaml.safe_load(WORKPLAN_PATH.read_text(encoding="utf-8"))
    plan["leaves"][0]["owned_write_paths"] = [f"service/f{i}.py" for i in range(13)]
    report = lint_workplan(plan)
    assert report.passed is False
    assert "PL010" in report.error_rules()


def test_pl011_rejects_invalid_tier_name() -> None:
    plan = yaml.safe_load(WORKPLAN_PATH.read_text(encoding="utf-8"))
    plan["leaves"][0]["tier"] = "mega-ultra"
    report = lint_workplan(plan)
    assert report.passed is False
    assert "PL011" in report.error_rules()


def test_pl012_and_pl013_emit_non_blocking_warnings_only() -> None:
    report = lint_workplan_file(FIXTURES_DIR / "warn-pl012-pl013-advisories.yaml")
    assert report.passed is True
    assert report.errors == ()
    assert {"PL012", "PL013"}.issubset(report.warning_rules())
