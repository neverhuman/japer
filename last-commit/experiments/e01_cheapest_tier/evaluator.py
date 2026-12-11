"""Isolated subprocess pytest evaluator for the E-1 sealed benchmark suite."""

from __future__ import annotations

import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

MUTANT_KILL_THRESHOLD = 2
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


def _load_suite_module():
    if __package__:
        from . import suite as suite_mod
        return suite_mod
    if "suite" in sys.modules:
        return sys.modules["suite"]
    path = Path(__file__).resolve().parent / "suite.py"
    spec = importlib.util.spec_from_file_location("suite", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load suite.py from {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["suite"] = mod
    spec.loader.exec_module(mod)
    return mod


_SUITE = _load_suite_module()


def _clean_env(run_dir: Path) -> dict[str, str]:
    env: dict[str, str] = {
        "PATH": os.environ.get("PATH", ""),
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
        "PYTHONPATH": str(run_dir),
    }
    for key in ("HOME", "LANG", "LC_ALL", "TZ", "TZDIR"):
        if key in os.environ:
            env[key] = os.environ[key]
    return env


def _parse_junit(xml_path: Path) -> tuple[int, int, int, int, list[str]]:
    """Return (tests, failures, errors, skipped, error_markers)."""
    if not xml_path.is_file():
        return 0, 0, 0, 0, []
    try:
        root = ET.parse(xml_path).getroot()
    except ET.ParseError:
        return 0, 0, 0, 0, []
    ts = root.find("testsuite") if root.tag == "testsuites" else root
    if ts is None:
        return 0, 0, 0, 0, []

    tests = int(ts.attrib.get("tests", "0"))
    failures = int(ts.attrib.get("failures", "0"))
    errors = int(ts.attrib.get("errors", "0"))
    skipped = int(ts.attrib.get("skipped", "0"))
    markers: list[str] = []
    for tc in ts.findall("testcase"):
        for tag in ("failure", "error"):
            elem = tc.find(tag)
            if elem is not None:
                msg = (elem.attrib.get("message", "") + "\n" + (elem.text or "")).strip()
                markers.append(msg)
    return tests, failures, errors, skipped, markers


def _classify_failure(
    rc: int,
    tests_run: int,
    failures: int,
    errors: int,
    skipped: int,
    markers: list[str],
    combined_output: str,
) -> str:
    if rc == 5 or tests_run == 0:
        return "no_tests_collected"
    joined = "\n".join(markers) + "\n" + combined_output
    if any(tok in joined for tok in ("SyntaxError", "IndentationError", "TabError")):
        return "syntax_error"
    if any(tok in joined for tok in ("ImportError", "ModuleNotFoundError")):
        return "import_error"
    if rc == 2:
        return "collection_error"
    passed_count = max(0, tests_run - failures - errors - skipped)
    if failures == 0 and errors == 0 and skipped > 0 and passed_count == 0:
        return "all_tests_skipped"
    if markers:
        # If every failure/error looks like an assertion failure (AssertionError / assert)
        all_asserts = all(
            (
                "AssertionError" in m
                or m.startswith("assert ")
                or "\nE       assert " in m
                or "DID NOT RAISE" in m
                or "Failed: DID NOT RAISE" in m
            )
            for m in markers
        )
        if all_asserts and errors == 0:
            return "assertion_failure"
    if errors > 0 or failures > 0:
        return "runtime_error"
    return "pytest_error"


def _run_pytest_in_dir(run_dir: Path, test_filename: str, timeout_s: float) -> dict[str, Any]:
    xml_path = run_dir / "junit_report.xml"
    cmd = _pytest_cmd_prefix() + [
        "-q",
        "-p",
        "no:cacheprovider",
        "--noconftest",
        "--tb=short",
        "-o",
        "addopts=",
        f"--rootdir={run_dir}",
        f"--junitxml={xml_path}",
        test_filename,
    ]
    try:
        proc = subprocess.run(
            cmd,
            cwd=run_dir,
            env=_clean_env(run_dir),
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
    except subprocess.TimeoutExpired as exc:
        return {
            "timed_out": True,
            "rc": -1,
            "tests_run": 0,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "passed_count": 0,
            "markers": [],
            "stdout": exc.stdout if isinstance(exc.stdout, str) else "",
            "stderr": exc.stderr if isinstance(exc.stderr, str) else "",
        }

    tests, failures, errors, skipped, markers = _parse_junit(xml_path)
    passed_count = max(0, tests - failures - errors - skipped)
    return {
        "timed_out": False,
        "rc": proc.returncode,
        "tests_run": tests,
        "failures": failures,
        "errors": errors,
        "skipped": skipped,
        "passed_count": passed_count,
        "markers": markers,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
    }


def _check_syntax(code: str, filename: str) -> bool:
    try:
        compile(code, filename, "exec")
        return True
    except SyntaxError:
        return False


def evaluate_candidate_detailed(
    task_id: str,
    candidate_code: str,
    timeout_s: float = 20.0,
) -> dict[str, Any]:
    """Evaluate `candidate_code` against the sealed oracle for `task_id` with full diagnostics."""
    task = _SUITE.get_task(task_id)
    t0 = time.perf_counter()

    def _finish(
        *,
        passed: bool,
        tests_run: int,
        tests_failed: int,
        error_type: str | None,
        mutants_caught: int | None = None,
        mutants_total: int | None = None,
        mutant_results: list[dict[str, Any]] | None = None,
        stdout: str = "",
        stderr: str = "",
    ) -> dict[str, Any]:
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return {
            "passed": passed,
            "tests_run": tests_run,
            "tests_failed": tests_failed,
            "error_type": error_type,
            "elapsed_ms": elapsed_ms,
            "mutants_caught": mutants_caught,
            "mutants_total": mutants_total,
            "mutant_results": mutant_results,
            "stdout": stdout,
            "stderr": stderr,
        }

    if not isinstance(candidate_code, str) or not candidate_code.strip():
        return _finish(
            passed=False,
            tests_run=0,
            tests_failed=0,
            error_type="empty_candidate",
        )

    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")

    target_filename = "test_candidate.py" if task["task_class"] == "test_authoring" else "solution.py"
    if not _check_syntax(candidate_code, target_filename):
        return _finish(
            passed=False,
            tests_run=0,
            tests_failed=0,
            error_type="syntax_error",
        )

    deadline = t0 + float(timeout_s)

    with tempfile.TemporaryDirectory(prefix=f"e01_{task_id}_") as tmp_str:
        tmp_path = Path(tmp_str)

        if task["task_class"] != "test_authoring":
            (tmp_path / "solution.py").write_text(candidate_code, encoding="utf-8")
            (tmp_path / "test_sealed.py").write_text(task["sealed_test_code"], encoding="utf-8")
            res = _run_pytest_in_dir(tmp_path, "test_sealed.py", timeout_s=float(timeout_s))
            if res["timed_out"]:
                return _finish(
                    passed=False,
                    tests_run=0,
                    tests_failed=0,
                    error_type="timeout",
                    stdout=res["stdout"],
                    stderr=res["stderr"],
                )
            tests_run = res["tests_run"]
            tests_failed = res["failures"] + res["errors"]
            passed = (
                res["rc"] == 0
                and tests_run > 0
                and tests_failed == 0
                and res["passed_count"] == tests_run
            )
            error_type = (
                None
                if passed
                else _classify_failure(
                    res["rc"],
                    tests_run,
                    res["failures"],
                    res["errors"],
                    res["skipped"],
                    res["markers"],
                    res["stdout"] + "\n" + res["stderr"],
                )
            )
            return _finish(
                passed=passed,
                tests_run=tests_run,
                tests_failed=tests_failed,
                error_type=error_type,
                stdout=res["stdout"],
                stderr=res["stderr"],
            )

        # test_authoring: run candidate pytest suite against clean reference AND 3 seeded mutants
        clean_dir = tmp_path / "clean"
        clean_dir.mkdir()
        (clean_dir / "solution.py").write_text(task["starter_code"], encoding="utf-8")
        (clean_dir / "test_candidate.py").write_text(candidate_code, encoding="utf-8")

        rem = max(0.1, deadline - time.perf_counter())
        clean_res = _run_pytest_in_dir(clean_dir, "test_candidate.py", timeout_s=rem)
        if clean_res["timed_out"]:
            return _finish(
                passed=False,
                tests_run=0,
                tests_failed=0,
                error_type="timeout",
                mutants_caught=0,
                mutants_total=len(task["mutants"]),
                mutant_results=[],
                stdout=clean_res["stdout"],
                stderr=clean_res["stderr"],
            )

        clean_tests = clean_res["tests_run"]
        clean_failed = clean_res["failures"] + clean_res["errors"]
        clean_ok = (
            clean_res["rc"] == 0
            and clean_tests > 0
            and clean_failed == 0
            and clean_res["passed_count"] >= 1
        )
        if not clean_ok:
            base_err = _classify_failure(
                clean_res["rc"],
                clean_tests,
                clean_res["failures"],
                clean_res["errors"],
                clean_res["skipped"],
                clean_res["markers"],
                clean_res["stdout"] + "\n" + clean_res["stderr"],
            )
            err = (
                base_err
                if base_err in ("no_tests_collected", "all_tests_skipped", "syntax_error", "import_error", "collection_error")
                else "clean_failed"
            )
            return _finish(
                passed=False,
                tests_run=clean_tests,
                tests_failed=clean_failed,
                error_type=err,
                mutants_caught=0,
                mutants_total=len(task["mutants"]),
                mutant_results=[],
                stdout=clean_res["stdout"],
                stderr=clean_res["stderr"],
            )

        mutants = task["mutants"]
        mutant_results: list[dict[str, Any]] = []
        mutants_caught = 0

        for idx, mutant in enumerate(mutants):
            rem = deadline - time.perf_counter()
            if rem <= 0.05:
                return _finish(
                    passed=False,
                    tests_run=clean_tests,
                    tests_failed=len(mutants) - mutants_caught,
                    error_type="timeout",
                    mutants_caught=mutants_caught,
                    mutants_total=len(mutants),
                    mutant_results=mutant_results,
                    stdout=clean_res["stdout"],
                    stderr=clean_res["stderr"],
                )
            mdir = tmp_path / f"mutant_{idx}_{mutant['id']}"
            mdir.mkdir()
            (mdir / "solution.py").write_text(mutant["code"], encoding="utf-8")
            (mdir / "test_candidate.py").write_text(candidate_code, encoding="utf-8")

            m_res = _run_pytest_in_dir(mdir, "test_candidate.py", timeout_s=rem)
            if m_res["timed_out"]:
                return _finish(
                    passed=False,
                    tests_run=clean_tests,
                    tests_failed=len(mutants) - mutants_caught,
                    error_type="timeout",
                    mutants_caught=mutants_caught,
                    mutants_total=len(mutants),
                    mutant_results=mutant_results,
                    stdout=m_res["stdout"],
                    stderr=m_res["stderr"],
                )
            caught = m_res["rc"] == 1 and (m_res["failures"] + m_res["errors"]) >= 1
            if caught:
                mutants_caught += 1
            mutant_results.append(
                {
                    "id": mutant["id"],
                    "caught": caught,
                    "rc": m_res["rc"],
                    "failed": m_res["failures"] + m_res["errors"],
                }
            )

        passed = mutants_caught >= MUTANT_KILL_THRESHOLD
        return _finish(
            passed=passed,
            tests_run=clean_tests,
            tests_failed=0 if passed else (len(mutants) - mutants_caught),
            error_type=None if passed else "insufficient_mutant_kills",
            mutants_caught=mutants_caught,
            mutants_total=len(mutants),
            mutant_results=mutant_results,
            stdout=clean_res["stdout"],
            stderr=clean_res["stderr"],
        )


def evaluate_candidate(
    task_id: str,
    candidate_code: str,
    timeout_s: float = 20.0,
) -> dict[str, Any]:
    """Evaluate `candidate_code` for `task_id` in an isolated temp dir via subprocess pytest.

    Returns `{passed, tests_run, tests_failed, error_type, elapsed_ms}`.
    """
    full = evaluate_candidate_detailed(task_id, candidate_code, timeout_s=timeout_s)
    return {
        "passed": full["passed"],
        "tests_run": full["tests_run"],
        "tests_failed": full["tests_failed"],
        "error_type": full["error_type"],
        "elapsed_ms": full["elapsed_ms"],
    }
