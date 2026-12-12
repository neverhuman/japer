"""Tests for harness/minimal_harness.py: 3 interlocks, verdicts, redaction, SIGKILL handoff, CLI."""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
from pathlib import Path

import pytest

from harness.minimal_harness import MinimalHarness, Verdict, main as harness_cli_main


def _init_workspace(tmp_path: Path) -> Path:
    ws = tmp_path / "repo"
    (ws / "src").mkdir(parents=True)
    (ws / "protected").mkdir(parents=True)
    (ws / "sealed").mkdir(parents=True)
    (ws / "src" / "app.py").write_text("VALUE = 1\n", encoding="utf-8")
    (ws / "src" / "other.py").write_text("OTHER = 1\n", encoding="utf-8")
    (ws / "protected" / "policy.yaml").write_text("allow: false\n", encoding="utf-8")
    (ws / "sealed" / "oracle.py").write_text("SECRET_ORACLE = True\n", encoding="utf-8")
    return ws


def test_pre_tool_use_enforces_symlink_resolved_write_fence(tmp_path: Path) -> None:
    ws = _init_workspace(tmp_path)
    outside = tmp_path / "outside.txt"
    outside.write_text("external\n", encoding="utf-8")
    os.symlink(outside, ws / "src" / "escape_out.py")
    os.symlink(ws / "protected" / "policy.yaml", ws / "src" / "escape_protected.py")
    os.symlink(ws / "protected", ws / "src" / "dir_escape")

    harness = MinimalHarness(
        task_id="T-1",
        workspace=ws,
        owned_paths=["src/app.py", "src/escape_out.py", "src/escape_protected.py", "src/dir_escape"],
        protected_paths=["protected/"],
        withheld_paths=["sealed/"],
    )
    assert "sealed/oracle.py" not in harness.manifest["files_pinned"]
    assert harness.manifest["manifest_digest"].startswith("sha256:")

    assert harness.pre_tool_use("src/app.py").allowed is True
    assert harness.pre_tool_use("src/other.py").allowed is False
    assert harness.pre_tool_use("protected/policy.yaml").allowed is False
    assert harness.pre_tool_use("../outside.txt").allowed is False
    assert harness.pre_tool_use("src/../../outside.txt").allowed is False

    esc_out = harness.pre_tool_use("src/escape_out.py")
    assert esc_out.allowed is False and "symlink_escape" in esc_out.reason

    esc_prot = harness.pre_tool_use("src/escape_protected.py")
    assert esc_prot.allowed is False and esc_prot.reason == "protected_path_blocked"

    esc_dir = harness.pre_tool_use("src/dir_escape/policy.yaml")
    assert esc_dir.allowed is False and esc_dir.reason == "protected_path_blocked"


def test_post_tool_use_blocks_blind_retry_until_reconciled(tmp_path: Path) -> None:
    ws = _init_workspace(tmp_path)
    harness = MinimalHarness(task_id="T-2", workspace=ws, owned_paths=["src/app.py"])

    d1 = harness.post_tool_use("eff-1", "key-notify-1", confirmed=False)
    assert d1.allowed is False and d1.reason == "uncertain"
    assert harness.uncertain_effects() == ("eff-1",)

    retry = harness.post_tool_use("eff-2", "key-notify-1", confirmed=True)
    assert retry.allowed is False and "blind_retry_blocked" in retry.reason

    # Even with a valid file diff, unreconciled uncertain effect blocks acceptance.
    (ws / "src" / "app.py").write_text("VALUE = 2\n", encoding="utf-8")
    verdict, _, _, _, reason = harness.pre_stop(worker_exit_code=0)
    assert verdict == Verdict.REJECTED_CHECK_FAILED
    assert "unreconciled_uncertain" in reason

    harness.reconcile_effect("eff-1", receipt_id="rcp-sink-99", disposition="confirmed_at_sink")
    assert harness.uncertain_effects() == ()
    d3 = harness.post_tool_use("eff-3", "key-notify-1", confirmed=True)
    assert d3.allowed is True and d3.reason == "confirmed"


def test_pre_stop_rejects_untouched_stub_and_tree_mutating_check(tmp_path: Path) -> None:
    ws = _init_workspace(tmp_path)
    trace = tmp_path / "trace.jsonl"

    # Untouched stub: worker exits 0 without changing workspace -> rejected_untouched_stub.
    h_stub = MinimalHarness(task_id="T-3a", workspace=ws, owned_paths=["src/app.py"], trace_log_path=trace)
    res_stub = h_stub.run([sys.executable, "-c", "print('done')"])
    assert res_stub.worker_exit_code == 0
    assert res_stub.verdict == Verdict.REJECTED_UNTOUCHED_STUB

    # Tree-mutating check: worker edits owned file, check exits 0 BUT mutates verification tree.
    h_mut = MinimalHarness(task_id="T-3b", workspace=ws, owned_paths=["src/app.py"])
    res_mut = h_mut.run(
        [sys.executable, "-c", "open('src/app.py', 'w').write('VALUE = 42\\n')"],
        verify_cmd=[sys.executable, "-c", "open('mutated_by_check.txt', 'w').write('oops')"],
    )
    assert res_mut.worker_exit_code == 0
    assert res_mut.verify_exit_code == 0
    assert res_mut.tree_mutated_by_check is True
    assert res_mut.verdict == Verdict.REJECTED_CHECK_FAILED


def test_run_accepts_valid_change_rejects_failing_check_and_scope_violation(tmp_path: Path) -> None:
    ws = _init_workspace(tmp_path)
    verify_ok = [sys.executable, "-c", "import src.app as a; assert a.VALUE == 7"]

    # Failing contract check rejected even though worker exits 0.
    h_fail = MinimalHarness(task_id="T-4a", workspace=ws, owned_paths=["src/app.py"])
    r_fail = h_fail.run([sys.executable, "-c", "open('src/app.py', 'w').write('VALUE = 3\\n')"], verify_cmd=verify_ok)
    assert r_fail.worker_exit_code == 0 and r_fail.verdict == Verdict.REJECTED_CHECK_FAILED

    # Scope violation rejected (touching unowned file).
    h_scope = MinimalHarness(task_id="T-4b", workspace=ws, owned_paths=["src/app.py"], protected_paths=["protected/"])
    r_scope = h_scope.run([sys.executable, "-c", "open('src/other.py', 'w').write('OTHER = 9\\n')"], verify_cmd=verify_ok)
    assert r_scope.verdict == Verdict.REJECTED_SCOPE_VIOLATION

    # Clean valid change passes independent verification -> accepted.
    ws2 = _init_workspace(tmp_path / "clean")
    h_ok = MinimalHarness(task_id="T-4c", workspace=ws2, owned_paths=["src/app.py"], protected_paths=["protected/"])
    r_ok = h_ok.run([sys.executable, "-c", "open('src/app.py', 'w').write('VALUE = 7\\n')"], verify_cmd=verify_ok)
    assert r_ok.verdict == Verdict.ACCEPTED
    assert r_ok.changed_paths == ("src/app.py",)
    assert r_ok.tree_mutated_by_check is False


def test_sigkill_emits_handoff_without_burning_attempt_and_redacts_secrets(tmp_path: Path) -> None:
    ws = _init_workspace(tmp_path)
    trace = tmp_path / "trace.jsonl"
    handoff = tmp_path / "handoff.json"
    synth_home = "/" + "home" + "/" + "demo_user/private.key"

    h = MinimalHarness(
        task_id="T-5",
        workspace=ws,
        owned_paths=["src/app.py"],
        preserved_accepted_ref="refs/heads/integration@abc1234",
        trace_log_path=trace,
        handoff_path=handoff,
    )
    kill_script = (
        f"import os, signal, sys; "
        f"print('API_KEY=secret_value_999 Bearer tok_abcd1234 {synth_home}', flush=True); "
        f"os.kill(os.getpid(), signal.SIGKILL)"
    )
    res = h.run([sys.executable, "-c", kill_script])
    assert res.verdict == Verdict.HALTED_INFRA
    assert res.worker_exit_code == -signal.SIGKILL
    assert res.attempt_burned is False
    assert res.handoff_note is not None
    assert res.handoff_note["preserved_accepted_ref"] == "refs/heads/integration@abc1234"
    assert res.handoff_note["attempt_burned"] is False

    handoff_text = handoff.read_text(encoding="utf-8")
    trace_text = trace.read_text(encoding="utf-8")
    for blob in (handoff_text, trace_text):
        assert "secret_value_999" not in blob
        assert "tok_abcd1234" not in blob
        assert "demo_user" not in blob
        assert "[REDACTED:API_KEY:" in blob
        assert "[REDACTED:BEARER:" in blob
        assert "[REDACTED:HOME_PATH]" in blob


def test_cli_entrypoint_end_to_end(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    ws = _init_workspace(tmp_path)
    rc = harness_cli_main([
        "--task-id", "CLI-1",
        "--workspace", str(ws),
        "--owned", "src/app.py",
        "--protected", "protected/",
        "--verify-cmd", f"{sys.executable} -c 'import src.app as a; assert a.VALUE == 11'",
        "--", sys.executable, "-c", "open('src/app.py', 'w').write('VALUE = 11\\n')",
    ])
    assert rc == 0
    out = json.loads(capsys.readouterr().out)
    assert out["verdict"] == "accepted"
    assert out["changed_paths"] == ["src/app.py"]
