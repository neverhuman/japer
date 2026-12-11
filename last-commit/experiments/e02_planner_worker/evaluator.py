"""Isolated sealed integration evaluator for E-2 parent orders.

Materializes candidate files in a fresh temporary directory, writes the sealed
parent-level `pytest` suite AFTER candidate files (rejecting unsafe paths or
attempts to overwrite test files), and executes `pytest` in a clean subprocess
with strict timeout and `PYTHONPATH` isolation.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path, PurePosixPath
from typing import Any

_PYTEST_PREFIX: list[str] | None = None


def _pytest_cmd_prefix() -> list[str]:
    """Return a working pytest invocation prefix across virtualenv and embedded Python runtimes."""
    global _PYTEST_PREFIX
    if _PYTEST_PREFIX is not None:
        return list(_PYTEST_PREFIX)
    candidates: list[list[str]] = [[sys.executable, "-m", "pytest"]]
    pytest_bin = shutil.which("pytest")
    if pytest_bin:
        candidates.append([pytest_bin])
    if Path("/usr/bin/python3").is_file() and sys.executable != "/usr/bin/python3":
        candidates.append(["/usr/bin/python3", "-m", "pytest"])
    for cand in candidates:
        try:
            chk = subprocess.run(
                cand + ["--version"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if chk.returncode == 0:
                _PYTEST_PREFIX = cand
                return list(cand)
        except (OSError, subprocess.SubprocessError):
            continue
    _PYTEST_PREFIX = [sys.executable, "-m", "pytest"]
    return list(_PYTEST_PREFIX)

try:
    from .suite import get_order
except ImportError:  # pragma: no cover - direct script/sys.path import
    from suite import get_order

_SEALED_TEST_FILENAME = "test_sealed_integration.py"
_VISIBLE_TEST_FILENAME = "test_visible_smoke.py"
_RESERVED_FILENAMES = frozenset({_SEALED_TEST_FILENAME, _VISIBLE_TEST_FILENAME, "conftest.py"})

_PASSED_RE = re.compile(r"(\d+)\s+passed")
_FAILED_RE = re.compile(r"(\d+)\s+failed")
_ERROR_RE = re.compile(r"(\d+)\s+error")


def _candidate_digest(candidate_files: dict[str, str]) -> str:
    canonical = json.dumps(candidate_files, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def _validate_candidate_paths(candidate_files: dict[str, str]) -> str | None:
    if not isinstance(candidate_files, dict):
        return "candidate_files must be a dict[str, str]"
    for rel, content in candidate_files.items():
        if not isinstance(rel, str) or not rel.strip():
            return f"invalid filename: {rel!r}"
        if not isinstance(content, str):
            return f"file content for {rel!r} must be str"
        if "\\" in rel or rel.startswith("/"):
            return f"unsafe candidate path: {rel!r}"
        p = PurePosixPath(rel)
        if p.is_absolute() or ".." in p.parts or "." in p.parts or len(p.parts) == 0:
            return f"unsafe candidate path: {rel!r}"
        if p.name in _RESERVED_FILENAMES:
            return f"candidate may not overwrite reserved harness file: {rel!r}"
    return None


def _parse_pytest_counts(output: str) -> tuple[int, int, int]:
    passed = failed = errors = 0
    for line in reversed(output.splitlines()):
        m_p = _PASSED_RE.search(line)
        m_f = _FAILED_RE.search(line)
        m_e = _ERROR_RE.search(line)
        if m_p or m_f or m_e:
            passed = int(m_p.group(1)) if m_p else 0
            failed = int(m_f.group(1)) if m_f else 0
            errors = int(m_e.group(1)) if m_e else 0
            break
    return passed, failed, errors


def _run_suite_in_tempdir(
    order_id: str,
    candidate_files: dict[str, str],
    *,
    test_field: str,
    test_filename: str,
    timeout_s: float = 10.0,
    merge_with_starter: bool = True,
) -> dict[str, Any]:
    order = get_order(order_id)
    path_err = _validate_candidate_paths(candidate_files)
    digest = _candidate_digest(candidate_files) if isinstance(candidate_files, dict) else ""
    if path_err is not None:
        return {
            "order_id": order["order_id"],
            "order_class": order["order_class"],
            "passed": False,
            "returncode": -2,
            "timed_out": False,
            "duration_s": 0.0,
            "tests_passed": 0,
            "tests_failed": 0,
            "tests_errors": 0,
            "tests_total": 0,
            "candidate_sha256": digest,
            "stdout": "",
            "stderr": "",
            "error": path_err,
        }

    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix=f"e02_{order['order_id']}_") as tmp_str:
        tmp_dir = Path(tmp_str)
        workspace_files: dict[str, str] = {}
        if merge_with_starter:
            workspace_files.update(order["starter_files"])
        workspace_files.update(candidate_files)

        for rel_path, content in workspace_files.items():
            dest = tmp_dir / rel_path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")

        # Write test oracle AFTER candidate files so it cannot be overwritten.
        test_path = tmp_dir / test_filename
        test_path.write_text(order[test_field], encoding="utf-8")

        env = os.environ.copy()
        env["PYTHONPATH"] = str(tmp_dir)
        env["PYTHONDONTWRITEBYTECODE"] = "1"

        cmd = _pytest_cmd_prefix() + [
            "-p",
            "no:cacheprovider",
            "-q",
            "--tb=short",
            "--no-header",
            test_filename,
        ]
        try:
            proc = subprocess.run(
                cmd,
                cwd=str(tmp_dir),
                env=env,
                capture_output=True,
                text=True,
                timeout=timeout_s,
                check=False,
            )
            duration_s = round(time.monotonic() - t0, 4)
            combined = proc.stdout + "\n" + proc.stderr
            t_pass, t_fail, t_err = _parse_pytest_counts(combined)
            total = t_pass + t_fail + t_err
            passed = proc.returncode == 0 and t_pass > 0 and t_fail == 0 and t_err == 0
            return {
                "order_id": order["order_id"],
                "order_class": order["order_class"],
                "passed": passed,
                "returncode": proc.returncode,
                "timed_out": False,
                "duration_s": duration_s,
                "tests_passed": t_pass,
                "tests_failed": t_fail,
                "tests_errors": t_err,
                "tests_total": total,
                "candidate_sha256": digest,
                "stdout": proc.stdout,
                "stderr": proc.stderr,
                "error": None if passed else "sealed_tests_failed",
            }
        except subprocess.TimeoutExpired as exc:
            duration_s = round(time.monotonic() - t0, 4)
            out_s = exc.stdout.decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
            err_s = exc.stderr.decode("utf-8", errors="replace") if isinstance(exc.stderr, bytes) else (exc.stderr or "")
            return {
                "order_id": order["order_id"],
                "order_class": order["order_class"],
                "passed": False,
                "returncode": -1,
                "timed_out": True,
                "duration_s": duration_s,
                "tests_passed": 0,
                "tests_failed": 0,
                "tests_errors": 0,
                "tests_total": 0,
                "candidate_sha256": digest,
                "stdout": out_s,
                "stderr": err_s,
                "error": f"timeout after {timeout_s}s",
            }


def evaluate_order(
    order_id: str,
    candidate_files: dict[str, str],
    timeout_s: float = 10.0,
    *,
    merge_with_starter: bool = True,
) -> dict[str, Any]:
    """Run the sealed integration `pytest` suite for `order_id` in an isolated tempdir."""
    return _run_suite_in_tempdir(
        order_id,
        candidate_files,
        test_field="sealed_integration_tests",
        test_filename=_SEALED_TEST_FILENAME,
        timeout_s=timeout_s,
        merge_with_starter=merge_with_starter,
    )


def evaluate_visible_tests(
    order_id: str,
    candidate_files: dict[str, str],
    timeout_s: float = 10.0,
    *,
    merge_with_starter: bool = True,
) -> dict[str, Any]:
    """Run ONLY the visible smoke tests for `order_id` in an isolated tempdir."""
    return _run_suite_in_tempdir(
        order_id,
        candidate_files,
        test_field="visible_tests",
        test_filename=_VISIBLE_TEST_FILENAME,
        timeout_s=timeout_s,
        merge_with_starter=merge_with_starter,
    )
