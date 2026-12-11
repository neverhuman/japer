"""Unit and artifact-integrity tests for GAP-09 public repository readiness scan."""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import pytest

GAP09_DIR = Path(__file__).resolve().parent
EXPERIMENTS_DIR = GAP09_DIR.parent
for _p in (str(GAP09_DIR), str(EXPERIMENTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import run_scan  # noqa: E402
from common.stats import quantile, read_jsonl, wilson_ci  # noqa: E402


def _write(root: Path, rel: str, content: str = "") -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def test_check_has_lockfile(tmp_path: Path) -> None:
    ok, ev = run_scan.check_has_lockfile(tmp_path)
    assert ok is False and ev == []

    r1 = tmp_path / "r1"
    _write(r1, "Cargo.lock", "# lock")
    ok, ev = run_scan.check_has_lockfile(r1)
    assert ok is True and "Cargo.lock" in ev

    r2 = tmp_path / "r2"
    _write(r2, "requirements/tests.txt", "pytest==9.0.0\n")
    ok, ev = run_scan.check_has_lockfile(r2)
    assert ok is True and "requirements/tests.txt" in ev

    r3 = tmp_path / "r3"
    _write(r3, "pnpm-lock.yaml", "lockfileVersion: 9\n")
    ok, ev = run_scan.check_has_lockfile(r3)
    assert ok is True and "pnpm-lock.yaml" in ev


def test_check_has_ci(tmp_path: Path) -> None:
    assert run_scan.check_has_ci(tmp_path)[0] is False

    r1 = tmp_path / "gh"
    _write(r1, ".github/workflows/ci.yml", "name: CI\n")
    ok, ev = run_scan.check_has_ci(r1)
    assert ok is True and ".github/workflows/ci.yml" in ev

    r2 = tmp_path / "gl"
    _write(r2, ".gitlab-ci.yml", "stages: [test]\n")
    assert run_scan.check_has_ci(r2)[0] is True

    r3 = tmp_path / "cc"
    _write(r3, ".circleci/config.yml", "version: 2.1\n")
    assert run_scan.check_has_ci(r3)[0] is True


def test_check_has_single_cmd_entry(tmp_path: Path) -> None:
    assert run_scan.check_has_single_cmd_entry(tmp_path)[0] is False

    for fname in ("Makefile", "pyproject.toml", "Cargo.toml", "package.json", "build.gradle.kts"):
        d = tmp_path / fname.replace(".", "_")
        _write(d, fname, "# manifest\n")
        ok, ev = run_scan.check_has_single_cmd_entry(d)
        assert ok is True and fname in ev


def test_check_has_lint_or_format(tmp_path: Path) -> None:
    assert run_scan.check_has_lint_or_format(tmp_path)[0] is False

    py_repo = tmp_path / "py"
    _write(py_repo, "pyproject.toml", "[project]\nname = 'demo'\n\n[tool.ruff]\nline-length = 100\n")
    assert run_scan.check_has_lint_or_format(py_repo)[0] is True

    rs_repo = tmp_path / "rs"
    _write(rs_repo, "Cargo.toml", "[workspace.lints.clippy]\nall = 'warn'\n")
    assert run_scan.check_has_lint_or_format(rs_repo)[0] is True

    ts_repo = tmp_path / "ts"
    _write(ts_repo, "package.json", json.dumps({"name": "x", "prettier": {"semi": False}}))
    assert run_scan.check_has_lint_or_format(ts_repo)[0] is True

    go_repo = tmp_path / "go"
    _write(go_repo, ".golangci.yml", "linters:\n  enable: [govet]\n")
    assert run_scan.check_has_lint_or_format(go_repo)[0] is True

    java_repo = tmp_path / "java"
    _write(java_repo, "config/checkstyle/checkstyle.xml", "<module name='Checker'/>\n")
    assert run_scan.check_has_lint_or_format(java_repo)[0] is True

    cpp_repo = tmp_path / "cpp"
    _write(cpp_repo, ".clang-format", "BasedOnStyle: Google\n")
    assert run_scan.check_has_lint_or_format(cpp_repo)[0] is True

    # Pre-commit without linter hook must NOT trigger
    pc_nolint = tmp_path / "pc_nolint"
    _write(pc_nolint, ".pre-commit-config.yaml", "repos:\n  - id: check-yaml\n")
    assert run_scan.check_has_lint_or_format(pc_nolint)[0] is False


def test_check_has_type_discipline(tmp_path: Path) -> None:
    for static_lang in ("Rust", "Go", "Java", "C++"):
        ok, ev = run_scan.check_has_type_discipline(tmp_path, static_lang)
        assert ok is True and f"static_language:{static_lang}" in ev

    py_none = tmp_path / "py_none"
    _write(py_none, "pyproject.toml", "[project]\nname = 'x'\n")
    assert run_scan.check_has_type_discipline(py_none, "Python")[0] is False

    py_mypy = tmp_path / "py_mypy"
    _write(py_mypy, "pyproject.toml", "[tool.mypy]\nstrict = true\n")
    assert run_scan.check_has_type_discipline(py_mypy, "Python")[0] is True

    ts_strict = tmp_path / "ts_strict"
    _write(
        ts_strict,
        "tsconfig.json",
        '{\n  // JSONC comment\n  "compilerOptions": {\n    "strict": true,\n  },\n}\n',
    )
    assert run_scan.check_has_type_discipline(ts_strict, "TypeScript")[0] is True

    ts_extends = tmp_path / "ts_extends"
    _write(ts_extends, "tsconfig.base.json", '{"compilerOptions": {"strict": true}}\n')
    _write(ts_extends, "tsconfig.json", '{"extends": "./tsconfig.base.json"}\n')
    assert run_scan.check_has_type_discipline(ts_extends, "TypeScript")[0] is True

    ts_loose = tmp_path / "ts_loose"
    _write(ts_loose, "tsconfig.json", '{"compilerOptions": {"strict": false}}\n')
    assert run_scan.check_has_type_discipline(ts_loose, "TypeScript")[0] is False


def test_check_has_agent_or_arch_doc(tmp_path: Path) -> None:
    ok, ev, bd = run_scan.check_has_agent_or_arch_doc(tmp_path)
    assert ok is False and ev == []
    assert bd == {"has_agent_doc": False, "has_arch_doc": False, "has_contributing_doc": False}

    r1 = tmp_path / "agent"
    _write(r1, "AGENTS.md", "# Agent instructions\n")
    ok, _, bd = run_scan.check_has_agent_or_arch_doc(r1)
    assert ok is True and bd["has_agent_doc"] is True

    r2 = tmp_path / "arch"
    _write(r2, "docs/architecture/overview.md", "# Arch\n")
    ok, _, bd = run_scan.check_has_agent_or_arch_doc(r2)
    assert ok is True and bd["has_arch_doc"] is True

    r3 = tmp_path / "contrib"
    _write(r3, ".github/CONTRIBUTING.md", "# Contributing\n")
    ok, _, bd = run_scan.check_has_agent_or_arch_doc(r3)
    assert ok is True and bd["has_contributing_doc"] is True


def test_check_has_security_or_codeowners(tmp_path: Path) -> None:
    assert run_scan.check_has_security_or_codeowners(tmp_path)[0] is False

    r1 = tmp_path / "co"
    _write(r1, ".github/CODEOWNERS", "* @maintainers\n")
    assert run_scan.check_has_security_or_codeowners(r1)[0] is True

    r2 = tmp_path / "sec"
    _write(r2, "SECURITY.md", "# Security Policy\n")
    assert run_scan.check_has_security_or_codeowners(r2)[0] is True


def test_bounded_file_size_and_healthy_test_ratio_and_exclusions(tmp_path: Path) -> None:
    # 4 short source files + 1 test file => ratio 0.25, p95 <= 600
    good = tmp_path / "good"
    for i in range(4):
        _write(good, f"src/mod_{i}.py", "x = 1\n" * 50)
    _write(good, "tests/test_mod.py", "def test_ok():\n    assert True\n")
    # Huge vendored file must be excluded from p95 and ratio
    _write(good, "vendor/huge.py", "y = 2\n" * 2000)

    res = run_scan.analyze_source_and_tests(good, "Python")
    assert res["source_file_count"] == 4
    assert res["test_file_count"] == 1
    assert math.isclose(res["test_ratio"], 0.25)
    assert res["p95_source_lines"] == 50.0
    assert res["has_test_dir"] is True
    assert res["bounded_file_size"] is True
    assert res["healthy_test_ratio"] is True

    # Bloated source file (> 600 lines) and low test ratio (< 0.25)
    bad = tmp_path / "bad"
    for i in range(5):
        _write(bad, f"src/mod_{i}.py", "x = 1\n" * 700)
    _write(bad, "tests/test_one.py", "def test_ok():\n    assert True\n")
    res_bad = run_scan.analyze_source_and_tests(bad, "Python")
    assert res_bad["p95_source_lines"] == 700.0
    assert res_bad["bounded_file_size"] is False
    assert math.isclose(res_bad["test_ratio"], 0.2)
    assert res_bad["healthy_test_ratio"] is False

    # Java src/main/java/TestEngine.java must count as source, not test
    java_repo = tmp_path / "java_main"
    _write(java_repo, "src/main/java/org/demo/TestEngine.java", "class TestEngine {}\n")
    _write(java_repo, "src/test/java/org/demo/EngineTest.java", "class EngineTest {}\n")
    res_java = run_scan.analyze_source_and_tests(java_repo, "Java")
    assert res_java["source_file_count"] == 1
    assert res_java["test_file_count"] == 1
    assert res_java["healthy_test_ratio"] is True

    # TypeScript src/fn/test.ts must count as test, not source
    ts_repo = tmp_path / "ts_colocated"
    _write(ts_repo, "src/add/index.ts", "export const add = (a: number, b: number) => a + b;\n")
    _write(ts_repo, "src/add/test.ts", "import { add } from './index';\n")
    res_ts = run_scan.analyze_source_and_tests(ts_repo, "TypeScript")
    assert res_ts["source_file_count"] == 1
    assert res_ts["test_file_count"] == 1
    assert res_ts["healthy_test_ratio"] is True


def test_scan_repository_full_10_of_10_and_0_of_10(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    r_empty = run_scan.scan_repository(empty, language="Python")
    assert r_empty["score"] == 0
    assert r_empty["ready_ge_8"] is False
    assert all(v is False for v in r_empty["checks"].values())

    full = tmp_path / "full"
    _write(full, "uv.lock", "version = 1\n")
    _write(full, ".github/workflows/test.yml", "name: test\n")
    _write(full, "pyproject.toml", "[tool.ruff]\nline-length = 88\n[tool.mypy]\nstrict = true\n")
    _write(full, "AGENTS.md", "# Guide\n")
    _write(full, "SECURITY.md", "# Security\n")
    _write(full, "src/app.py", "def f(x: int) -> int:\n    return x + 1\n")
    _write(full, "tests/test_app.py", "def test_f():\n    assert True\n")

    r_full = run_scan.scan_repository(full, language="Python")
    assert r_full["score"] == 10
    assert r_full["ready_ge_8"] is True
    assert all(v is True for v in r_full["checks"].values())


def test_build_summary_disconfirming_threshold() -> None:
    roster = {"languages": ["Python"], "title": "Synthetic"}
    recs = []
    for i in range(4):
        score = 8 if i < 3 else 7
        checks = {chk: (idx < score) for idx, chk in enumerate(run_scan.CHECK_NAMES)}
        recs.append(
            {
                "id": f"py-{i}",
                "language": "Python",
                "slug": f"org/repo-{i}",
                "clone_ok": True,
                "score": score,
                "ready_ge_8": score >= 8,
                "checks": checks,
                "p95_source_lines": 300.0 + i * 50.0,
                "source_file_count": 10,
                "test_ratio": 0.5,
                "doc_breakdown": {
                    "has_agent_doc": False,
                    "has_arch_doc": False,
                    "has_contributing_doc": True,
                },
                "clone_size_mb": 2.0,
            }
        )
    summary = run_scan.build_summary(recs, roster)
    assert summary["overall"]["ready_ge_8"]["passed"] == 3
    assert summary["overall"]["ready_ge_8"]["rate"] == 0.75
    assert summary["overall"]["disconfirming_threshold_0_75_met"] is True


def test_artifacts_roster_results_summary_integrity() -> None:
    roster_path = GAP09_DIR / "roster.json"
    results_path = GAP09_DIR / "results.jsonl"
    summary_path = GAP09_DIR / "summary.json"

    assert roster_path.is_file(), "roster.json missing"
    assert results_path.is_file(), "results.jsonl missing"
    assert summary_path.is_file(), "summary.json missing"

    roster = json.loads(roster_path.read_text(encoding="utf-8"))
    records = read_jsonl(results_path)
    summary = json.loads(summary_path.read_text(encoding="utf-8"))

    assert roster["study_id"] == "GAP-09"
    assert len(roster["repos"]) == 60
    assert len({r["slug"] for r in roster["repos"]}) == 60
    expected_langs = ["Python", "Rust", "TypeScript", "Go", "Java", "C++"]
    assert roster["languages"] == expected_langs
    for lang in expected_langs:
        assert sum(1 for r in roster["repos"] if r["language"] == lang) == 10

    assert len(records) == 60
    sha_re = re.compile(r"^[0-9a-f]{40}$")
    for roster_entry, rec in zip(roster["repos"], records):
        assert rec["id"] == roster_entry["id"]
        assert rec["slug"] == roster_entry["slug"]
        assert rec["language"] == roster_entry["language"]
        assert set(rec["checks"].keys()) == set(run_scan.CHECK_NAMES)
        assert all(isinstance(v, bool) for v in rec["checks"].values())
        assert rec["score"] == sum(1 for v in rec["checks"].values() if v)
        assert rec["ready_ge_8"] == (rec["score"] >= 8)
        if rec["clone_ok"]:
            assert isinstance(rec["commit_sha"], str) and sha_re.match(rec["commit_sha"])
            assert rec["source_file_count"] > 0
            assert rec["p95_source_lines"] >= 0.0
            assert rec["test_ratio"] >= 0.0

    # Verify summary.json matches independent recomputation via common/stats.py
    assert summary["study_id"] == "GAP-09"
    assert summary["total_repos"] == 60
    assert summary["clone_ok_count"] + summary["clone_failed_count"] == 60

    ready_k = sum(1 for r in records if r["ready_ge_8"])
    p, lo, hi = wilson_ci(ready_k, 60)
    ov = summary["overall"]
    assert ov["ready_ge_8"]["passed"] == ready_k
    assert math.isclose(ov["ready_ge_8"]["rate"], round(p, 4), abs_tol=1e-6)
    assert math.isclose(ov["ready_ge_8"]["ci95_lower"], round(lo, 4), abs_tol=1e-6)
    assert math.isclose(ov["ready_ge_8"]["ci95_upper"], round(hi, 4), abs_tol=1e-6)

    scores = [r["score"] for r in records]
    assert math.isclose(ov["score_median"], round(quantile(scores, 0.50), 2))
    assert math.isclose(ov["score_iqr"], round(quantile(scores, 0.75) - quantile(scores, 0.25), 2))

    for chk in run_scan.CHECK_NAMES:
        chk_k = sum(1 for r in records if r["checks"][chk])
        cp, clo, chi = wilson_ci(chk_k, 60)
        assert summary["per_check"][chk]["passed"] == chk_k
        assert math.isclose(summary["per_check"][chk]["rate"], round(cp, 4), abs_tol=1e-6)
        assert math.isclose(summary["per_check"][chk]["ci95_lower"], round(clo, 4), abs_tol=1e-6)
        assert math.isclose(summary["per_check"][chk]["ci95_upper"], round(chi, 4), abs_tol=1e-6)

    for lang in expected_langs:
        lang_recs = [r for r in records if r["language"] == lang]
        lk = sum(1 for r in lang_recs if r["ready_ge_8"])
        lp, llo, lhi = wilson_ci(lk, 10)
        lang_sum = summary["by_language"][lang]
        assert lang_sum["n"] == 10
        assert lang_sum["ready_ge_8"]["passed"] == lk
        assert math.isclose(lang_sum["ready_ge_8"]["rate"], round(lp, 4), abs_tol=1e-6)
        assert math.isclose(lang_sum["ready_ge_8"]["ci95_lower"], round(llo, 4), abs_tol=1e-6)
        assert math.isclose(lang_sum["ready_ge_8"]["ci95_upper"], round(lhi, 4), abs_tol=1e-6)
