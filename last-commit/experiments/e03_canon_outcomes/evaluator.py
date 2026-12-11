"""Sealed evaluator for E-3 (Does Canon Conformance Predict Outcomes?).

Provides ``evaluate_arm(task_id, arm, candidate_files) -> dict`` scoring candidate
edits inside isolated temporary directories against:
  1. Static syntax/compilation checks (Python, Node.js, C/gcc via Makefile)
  2. Frozen baseline repository test suite (tamper-proof)
  3. Sealed behavioral pytest oracle invoking the repo's unified ``cli.py``
  4. Target-file localization metrics against pre-registered ground truth
"""
from __future__ import annotations

import hashlib
import os
import py_compile
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

try:
    from .sealed_oracles import SEALED_TESTS
    from .tasks import (
        ARMS,
        IGNORED_DIRS,
        IGNORED_FILES,
        REPOS_DIR,
        TASKS_BY_ID,
        load_repo_files,
    )
except ImportError:  # pragma: no cover
    from sealed_oracles import SEALED_TESTS
    from tasks import (
        ARMS,
        IGNORED_DIRS,
        IGNORED_FILES,
        REPOS_DIR,
        TASKS_BY_ID,
        load_repo_files,
    )


def _normalize_rel_path(raw: str) -> str | None:
    """Validate and normalize a candidate relative POSIX path; return None if unsafe."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    norm = raw.replace("\\", "/").strip()
    if norm.startswith("/") or norm.startswith("~"):
        return None
    parts = [p for p in norm.split("/") if p and p != "."]
    if not parts or any(p == ".." for p in parts):
        return None
    # Disallow drive-letter paths like C:/...
    if ":" in parts[0]:
        return None
    return "/".join(parts)


def _copy_clean_repo(src: Path, dst: Path) -> None:
    def _ignore(_directory: str, names: list[str]) -> set[str]:
        return {n for n in names if n in IGNORED_DIRS or n in IGNORED_FILES}

    shutil.copytree(src, dst, ignore=_ignore)


def _clip(text: str, limit: int = 1200) -> str:
    text = text.strip()
    if len(text) <= limit:
        return text
    return text[:limit] + "... [truncated]"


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


def evaluate_arm(
    task_id: str,
    arm: str,
    candidate_files: dict[str, str],
    *,
    timeout_s: int = 20,
) -> dict[str, Any]:
    """Evaluate a candidate file patch map for one (task_id, arm) cell.

    Returns a JSON-serializable dict containing:
      passed, localized_ok, baseline_ok, elapsed_ms, error_type,
      plus diagnostic fields (sealed_ok, edited_files, expected_target_files,
      exact_localization, localization_recall, localization_precision, details).
    """
    t0 = time.perf_counter()

    def _result(
        *,
        passed: bool,
        localized_ok: bool,
        baseline_ok: bool,
        sealed_ok: bool,
        error_type: str,
        edited_files: list[str],
        expected_files: list[str],
        details: str = "",
    ) -> dict[str, Any]:
        exp_set = set(expected_files)
        ed_set = set(edited_files)
        hits = exp_set & ed_set
        recall = (len(hits) / len(exp_set)) if exp_set else 0.0
        precision = (len(hits) / len(ed_set)) if ed_set else 0.0
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return {
            "task_id": task_id,
            "arm": arm,
            "passed": passed,
            "localized_ok": localized_ok,
            "baseline_ok": baseline_ok,
            "sealed_ok": sealed_ok,
            "elapsed_ms": elapsed_ms,
            "error_type": error_type,
            "edited_files": sorted(edited_files),
            "expected_target_files": sorted(expected_files),
            "exact_localization": ed_set == exp_set,
            "localization_recall": round(recall, 4),
            "localization_precision": round(precision, 4),
            "details": details,
        }

    if task_id not in TASKS_BY_ID or arm not in ARMS:
        return _result(
            passed=False,
            localized_ok=False,
            baseline_ok=False,
            sealed_ok=False,
            error_type="invalid_input",
            edited_files=[],
            expected_files=[],
            details=f"Unknown task_id={task_id!r} or arm={arm!r}",
        )

    if not isinstance(candidate_files, dict):
        return _result(
            passed=False,
            localized_ok=False,
            baseline_ok=False,
            sealed_ok=False,
            error_type="invalid_input",
            edited_files=[],
            expected_files=TASKS_BY_ID[task_id].expected_target_files[arm],
            details="candidate_files must be a dict[str, str]",
        )

    task = TASKS_BY_ID[task_id]
    expected_files = list(task.expected_target_files[arm])
    baseline_files = load_repo_files(arm)

    normalized_candidates: dict[str, str] = {}
    for raw_path, content in candidate_files.items():
        norm = _normalize_rel_path(raw_path)
        if norm is None or not isinstance(content, str):
            return _result(
                passed=False,
                localized_ok=False,
                baseline_ok=False,
                sealed_ok=False,
                error_type="invalid_input",
                edited_files=[],
                expected_files=expected_files,
                details=f"Unsafe path or non-string content: {raw_path!r}",
            )
        normalized_candidates[norm] = content

    # Only non-test files whose content actually changed count as source edits.
    edited_source_files = sorted(
        rel
        for rel, content in normalized_candidates.items()
        if not rel.startswith("tests/") and baseline_files.get(rel) != content
    )
    exp_set = set(expected_files)
    ed_set = set(edited_source_files)
    localized_ok = (
        bool(exp_set)
        and exp_set.issubset(ed_set)
        and len(ed_set) <= len(exp_set) + 2
    )

    with tempfile.TemporaryDirectory(prefix=f"e03_{task_id}_{arm}_") as tmp_root:
        tmp_path = Path(tmp_root)
        repo_dir = tmp_path / "repo"
        sealed_dir = tmp_path / "sealed"
        sealed_dir.mkdir(parents=True, exist_ok=True)
        _copy_clean_repo(REPOS_DIR / arm, repo_dir)

        # Apply candidate edits ONLY outside tests/ (baseline tests remain tamper-proof).
        written_files: list[Path] = []
        for rel, content in normalized_candidates.items():
            if rel.startswith("tests/"):
                continue
            dest = (repo_dir / rel).resolve()
            if not str(dest).startswith(str(repo_dir.resolve()) + os.sep):
                return _result(
                    passed=False,
                    localized_ok=localized_ok,
                    baseline_ok=False,
                    sealed_ok=False,
                    error_type="invalid_input",
                    edited_files=edited_source_files,
                    expected_files=expected_files,
                    details=f"Path escape rejected: {rel}",
                )
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
            written_files.append(dest)

        # Static syntax validation for modified Python and Node.js files
        for fpath in written_files:
            if fpath.suffix == ".py":
                try:
                    py_compile.compile(str(fpath), doraise=True)
                except py_compile.PyCompileError as exc:
                    return _result(
                        passed=False,
                        localized_ok=localized_ok,
                        baseline_ok=False,
                        sealed_ok=False,
                        error_type="syntax_error",
                        edited_files=edited_source_files,
                        expected_files=expected_files,
                        details=_clip(str(exc)),
                    )
            elif fpath.suffix in (".js", ".mjs", ".cjs"):
                chk = subprocess.run(
                    ["node", "--check", str(fpath)],
                    capture_output=True,
                    text=True,
                    cwd=repo_dir,
                    timeout=timeout_s,
                )
                if chk.returncode != 0:
                    return _result(
                        passed=False,
                        localized_ok=localized_ok,
                        baseline_ok=False,
                        sealed_ok=False,
                        error_type="syntax_error",
                        edited_files=edited_source_files,
                        expected_files=expected_files,
                        details=_clip(chk.stderr or chk.stdout),
                    )

        # Build step for compiled polyglot targets (Makefile)
        if (repo_dir / "Makefile").is_file():
            try:
                bld = subprocess.run(
                    ["make", "build"],
                    capture_output=True,
                    text=True,
                    cwd=repo_dir,
                    timeout=timeout_s,
                )
            except subprocess.TimeoutExpired:
                return _result(
                    passed=False,
                    localized_ok=localized_ok,
                    baseline_ok=False,
                    sealed_ok=False,
                    error_type="timeout",
                    edited_files=edited_source_files,
                    expected_files=expected_files,
                    details="C build timed out",
                )
            if bld.returncode != 0:
                return _result(
                    passed=False,
                    localized_ok=localized_ok,
                    baseline_ok=False,
                    sealed_ok=False,
                    error_type="compile_error",
                    edited_files=edited_source_files,
                    expected_files=expected_files,
                    details=_clip(bld.stderr or bld.stdout),
                )
            c_src = repo_dir / "c_core" / "tier_calc.c"
            if c_src.is_file():
                digest = hashlib.sha256(c_src.read_bytes()).hexdigest()
                (repo_dir / "c_core" / ".tier_calc.sha256").write_text(
                    digest + "\n", encoding="utf-8"
                )

        # 1. Run frozen baseline tests
        try:
            base_proc = subprocess.run(
                _pytest_cmd_prefix() + ["-q"],
                capture_output=True,
                text=True,
                cwd=repo_dir,
                timeout=timeout_s,
            )
            baseline_ok = base_proc.returncode == 0
        except subprocess.TimeoutExpired:
            return _result(
                passed=False,
                localized_ok=localized_ok,
                baseline_ok=False,
                sealed_ok=False,
                error_type="timeout",
                edited_files=edited_source_files,
                expected_files=expected_files,
                details="Baseline test suite timed out",
            )

        # 2. Run sealed behavioral pytest oracle (stored outside repo_dir)
        oracle_file = sealed_dir / f"test_sealed_{task_id.lower().replace('-', '_')}.py"
        oracle_file.write_text(SEALED_TESTS[task_id], encoding="utf-8")
        env = dict(os.environ)
        env["E3_REPO_DIR"] = str(repo_dir)
        try:
            sealed_proc = subprocess.run(
                _pytest_cmd_prefix() + ["-q", str(oracle_file)],
                capture_output=True,
                text=True,
                cwd=sealed_dir,
                env=env,
                timeout=timeout_s,
            )
            sealed_ok = sealed_proc.returncode == 0
        except subprocess.TimeoutExpired:
            return _result(
                passed=False,
                localized_ok=localized_ok,
                baseline_ok=baseline_ok,
                sealed_ok=False,
                error_type="timeout",
                edited_files=edited_source_files,
                expected_files=expected_files,
                details="Sealed oracle timed out",
            )

        passed = bool(baseline_ok and sealed_ok)
        if passed:
            error_type = "none"
            details = ""
        elif not baseline_ok and not sealed_ok:
            error_type = "baseline_and_sealed_failed"
            details = _clip(
                f"[baseline]\n{base_proc.stdout}\n{base_proc.stderr}\n"
                f"[sealed]\n{sealed_proc.stdout}\n{sealed_proc.stderr}"
            )
        elif not baseline_ok:
            error_type = "baseline_regression"
            details = _clip(f"{base_proc.stdout}\n{base_proc.stderr}")
        else:
            error_type = "sealed_test_failed"
            details = _clip(f"{sealed_proc.stdout}\n{sealed_proc.stderr}")

        return _result(
            passed=passed,
            localized_ok=localized_ok,
            baseline_ok=baseline_ok,
            sealed_ok=sealed_ok,
            error_type=error_type,
            edited_files=edited_source_files,
            expected_files=expected_files,
            details=details,
        )
