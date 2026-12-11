#!/usr/bin/env python3
"""GAP-09: Dated Public-Repository Agent-Readiness Scan.

Clones each pre-registered public repository from ``roster.json`` into a
temporary directory under ``/tmp/gap09_clone_tmp`` using shallow blobless
clones (``--depth 1 --filter=blob:none --no-tags`` with ``--depth 1``
fallback), evaluates all 10 pre-registered static read-only structural
checks, writes per-repo records to ``results.jsonl``, deletes each clone
immediately, and aggregates statistics into ``summary.json`` using
``experiments/common/stats.py``.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

GAP09_DIR = Path(__file__).resolve().parent
EXPERIMENTS_DIR = GAP09_DIR.parent
if str(EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_DIR))

from common.stats import append_jsonl, quantile, wilson_ci  # noqa: E402

DEFAULT_CLONE_TMP = Path("/tmp/gap09_clone_tmp")
CLONE_TIMEOUT_SECONDS = 45

CHECK_NAMES: tuple[str, ...] = (
    "has_lockfile",
    "has_ci",
    "has_test_dir",
    "has_single_cmd_entry",
    "has_lint_or_format",
    "has_type_discipline",
    "has_agent_or_arch_doc",
    "has_security_or_codeowners",
    "bounded_file_size",
    "healthy_test_ratio",
)

STATIC_LANGUAGES: frozenset[str] = frozenset({"Rust", "Go", "Java", "C++"})

IGNORED_DIRS: frozenset[str] = frozenset(
    {
        ".git",
        ".hg",
        ".svn",
        "node_modules",
        "vendor",
        "vendored",
        "third_party",
        "thirdparty",
        "3rdparty",
        "extern",
        "external",
        "target",
        "build",
        "dist",
        "out",
        ".venv",
        "venv",
        "__pycache__",
        ".tox",
        ".nox",
        ".mypy_cache",
        ".pytest_cache",
        ".ruff_cache",
        ".gradle",
        ".mvn",
        ".next",
        ".nuxt",
        "coverage",
        "htmlcov",
        "generated",
        "gen",
        "single_include",
        "amalgamated",
        "__snapshots__",
        "snapshots",
    }
)

LANGUAGE_EXTENSIONS: dict[str, frozenset[str]] = {
    "Python": frozenset({".py"}),
    "Rust": frozenset({".rs"}),
    "TypeScript": frozenset({".ts", ".tsx", ".mts", ".cts"}),
    "Go": frozenset({".go"}),
    "Java": frozenset({".java"}),
    "C++": frozenset({".cpp", ".cc", ".cxx", ".hpp", ".hh", ".hxx", ".h", ".c", ".ipp", ".tpp"}),
}
ALL_SOURCE_EXTENSIONS: frozenset[str] = frozenset().union(*LANGUAGE_EXTENSIONS.values())

TEST_DIR_NAMES: frozenset[str] = frozenset(
    {
        "test",
        "tests",
        "__tests__",
        "spec",
        "specs",
        "unittest",
        "unittests",
        "testing",
        "integration-tests",
        "integration_tests",
        "testfixtures",
        "test-utils",
        "test_utils",
    }
)

ROOT_LOCKFILES: frozenset[str] = frozenset(
    {
        "Cargo.lock",
        "package-lock.json",
        "pnpm-lock.yaml",
        "yarn.lock",
        "bun.lock",
        "bun.lockb",
        "npm-shrinkwrap.json",
        "poetry.lock",
        "uv.lock",
        "pdm.lock",
        "Pipfile.lock",
        "go.sum",
        "gradle.lockfile",
        "pom.xml",
        "vcpkg.json",
        "conan.lock",
        "CMakeLists.txt",
        "MODULE.bazel.lock",
        "flake.lock",
    }
)

ROOT_ENTRY_MANIFESTS: frozenset[str] = frozenset(
    {
        "Makefile",
        "makefile",
        "GNUmakefile",
        "Justfile",
        "justfile",
        ".justfile",
        "Taskfile.yml",
        "Taskfile.yaml",
        "taskfile.yml",
        "taskfile.yaml",
        "pyproject.toml",
        "Cargo.toml",
        "package.json",
        "CMakeLists.txt",
        "pom.xml",
        "build.gradle",
        "build.gradle.kts",
        "meson.build",
        "BUILD.bazel",
        "MODULE.bazel",
        "WORKSPACE",
        "WORKSPACE.bazel",
    }
)

STANDALONE_LINT_CONFIGS: frozenset[str] = frozenset(
    {
        # Python
        ".ruff.toml",
        "ruff.toml",
        ".flake8",
        ".pylintrc",
        "pylintrc",
        ".isort.cfg",
        ".style.yapf",
        "flake8.cfg",
        # Rust
        "rustfmt.toml",
        ".rustfmt.toml",
        "clippy.toml",
        ".clippy.toml",
        # TypeScript / JavaScript
        ".eslintrc",
        ".eslintrc.js",
        ".eslintrc.cjs",
        ".eslintrc.mjs",
        ".eslintrc.json",
        ".eslintrc.yml",
        ".eslintrc.yaml",
        "eslint.config.js",
        "eslint.config.mjs",
        "eslint.config.cjs",
        "eslint.config.ts",
        "eslint.config.mts",
        "biome.json",
        "biome.jsonc",
        ".oxlintrc.json",
        "oxlint.json",
        "dprint.json",
        ".prettierrc",
        ".prettierrc.js",
        ".prettierrc.cjs",
        ".prettierrc.mjs",
        ".prettierrc.json",
        ".prettierrc.yml",
        ".prettierrc.yaml",
        "prettier.config.js",
        "prettier.config.mjs",
        "prettier.config.cjs",
        "prettier.config.ts",
        "xo.config.js",
        "xo.config.ts",
        # Go
        ".golangci.yml",
        ".golangci.yaml",
        ".golangci.toml",
        ".golangci.json",
        "golangci.yml",
        "golangci.yaml",
        "staticcheck.conf",
        ".revive.toml",
        "revive.toml",
        # C++
        ".clang-format",
        "_clang-format",
        ".clang-tidy",
        ".cpplint",
        "CPPLINT.cfg",
        # Java
        "checkstyle.xml",
        "pmd.xml",
        "spotbugs.xml",
        "spotbugs-exclude.xml",
    }
)

AGENT_DOC_NAMES: frozenset[str] = frozenset(
    {
        "agents.md",
        "claude.md",
        "gemini.md",
        "copilot-instructions.md",
        ".cursorrules",
    }
)
ARCH_DOC_NAMES: frozenset[str] = frozenset(
    {
        "architecture.md",
        "architecture.rst",
        "architecture.txt",
        "architecture.adoc",
    }
)
CONTRIBUTING_DOC_NAMES: frozenset[str] = frozenset(
    {
        "contributing.md",
        "contributing.rst",
        "contributing.txt",
        "contributing.adoc",
    }
)
SECURITY_OR_OWNERS_NAMES: frozenset[str] = frozenset(
    {
        "codeowners",
        "security.md",
        "security.rst",
        "security.txt",
        "security.adoc",
    }
)

PRECOMMIT_LINT_RE = re.compile(
    r"\b(ruff|black|flake8|isort|prettier|eslint|biome|clang-format|clang-tidy|"
    r"golangci-lint|rustfmt|clippy|checkstyle|spotless|gofmt|goimports)\b",
    re.I,
)
JAVA_LINT_PLUGIN_RE = re.compile(
    r"(?:maven-checkstyle-plugin|checkstyle\s*\{|id\s*\(?\s*['\"]checkstyle['\"]|"
    r"apply\s+plugin:\s*['\"]checkstyle['\"]|com\.diffplug\.spotless|spotless\s*\{|"
    r"spotless-maven-plugin|maven-pmd-plugin|id\s*\(?\s*['\"]pmd['\"]|"
    r"spotbugs-maven-plugin|com\.github\.spotbugs|errorprone|error_prone|"
    r"fmt-maven-plugin|formatter-maven-plugin|google-java-format|ktlint|"
    r"palantir-java-format)",
    re.I,
)
DOC_TEXT_EXTS: frozenset[str] = frozenset({".md", ".markdown", ".mdx", ".rst", ".txt", ".adoc", ""})


def _safe_read_text(path: Path, max_bytes: int = 262_144) -> str:
    try:
        if path.is_symlink() or not path.is_file():
            return ""
        raw = path.read_bytes()[:max_bytes]
        if b"\x00" in raw[:8192]:
            return ""
        return raw.decode("utf-8", errors="replace")
    except OSError:
        return ""


def _strip_jsonc(text: str) -> str:
    """Remove // comments, /* */ comments, and trailing commas from JSONC."""
    out: list[str] = []
    i = 0
    n = len(text)
    in_str = False
    while i < n:
        ch = text[i]
        if in_str:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if ch == '"':
                in_str = False
            i += 1
            continue
        if ch == '"':
            in_str = True
            out.append(ch)
            i += 1
            continue
        if ch == "/" and i + 1 < n and text[i + 1] == "/":
            i += 2
            while i < n and text[i] != "\n":
                i += 1
            continue
        if ch == "/" and i + 1 < n and text[i + 1] == "*":
            i += 2
            while i + 1 < n and not (text[i] == "*" and text[i + 1] == "/"):
                i += 1
            i += 2
            continue
        out.append(ch)
        i += 1
    cleaned = "".join(out)
    # Remove trailing commas before closing } or ]
    cleaned = re.sub(r",(\s*[}\]])", r"\1", cleaned)
    return cleaned


def _parse_jsonc(path: Path) -> dict[str, Any] | None:
    text = _safe_read_text(path)
    if not text.strip():
        return None
    cleaned = _strip_jsonc(text)
    try:
        obj = json.loads(cleaned)
        return obj if isinstance(obj, dict) else None
    except json.JSONDecodeError:
        return None


def check_has_lockfile(repo_root: Path) -> tuple[bool, list[str]]:
    evidence: list[str] = []
    for name in sorted(ROOT_LOCKFILES):
        p = repo_root / name
        if p.is_file() and not p.is_symlink():
            evidence.append(name)
    for p in sorted(repo_root.glob("requirements*.txt")):
        if p.is_file() and not p.is_symlink():
            evidence.append(p.name)
    req_dir = repo_root / "requirements"
    if req_dir.is_dir() and not req_dir.is_symlink():
        for p in sorted(req_dir.glob("*.txt")):
            if p.is_file() and not p.is_symlink():
                evidence.append(f"requirements/{p.name}")
    gradle_verif = repo_root / "gradle" / "verification-metadata.xml"
    if gradle_verif.is_file() and not gradle_verif.is_symlink():
        evidence.append("gradle/verification-metadata.xml")
    gradle_dir = repo_root / "gradle"
    if gradle_dir.is_dir() and not gradle_dir.is_symlink():
        for p in sorted(gradle_dir.glob("*.lockfile")):
            if p.is_file() and not p.is_symlink():
                evidence.append(f"gradle/{p.name}")
    return bool(evidence), evidence


def check_has_ci(repo_root: Path) -> tuple[bool, list[str]]:
    evidence: list[str] = []
    gh_wf = repo_root / ".github" / "workflows"
    if gh_wf.is_dir() and not gh_wf.is_symlink():
        for p in sorted(gh_wf.iterdir()):
            if p.is_file() and not p.is_symlink() and p.suffix.lower() in {".yml", ".yaml"}:
                evidence.append(f".github/workflows/{p.name}")
    for sub in (".circleci", ".buildkite", ".azure-pipelines", ".woodpecker"):
        d = repo_root / sub
        if d.is_dir() and not d.is_symlink():
            for p in sorted(d.iterdir()):
                if p.is_file() and not p.is_symlink() and p.suffix.lower() in {".yml", ".yaml"}:
                    evidence.append(f"{sub}/{p.name}")
    root_ci_files = (
        ".gitlab-ci.yml",
        ".gitlab-ci.yaml",
        ".travis.yml",
        "azure-pipelines.yml",
        "Jenkinsfile",
        "appveyor.yml",
        ".appveyor.yml",
        ".drone.yml",
        "bitbucket-pipelines.yml",
        ".cirrus.yml",
        ".woodpecker.yml",
    )
    for name in root_ci_files:
        p = repo_root / name
        if p.is_file() and not p.is_symlink():
            evidence.append(name)
    return bool(evidence), evidence[:10]


def check_has_single_cmd_entry(repo_root: Path) -> tuple[bool, list[str]]:
    evidence: list[str] = []
    for name in sorted(ROOT_ENTRY_MANIFESTS):
        p = repo_root / name
        if p.is_file() and not p.is_symlink():
            evidence.append(name)
    return bool(evidence), evidence


def check_has_lint_or_format(repo_root: Path) -> tuple[bool, list[str]]:
    evidence: list[str] = []
    search_roots = [
        repo_root,
        repo_root / ".github",
        repo_root / "config",
        repo_root / "gradle",
        repo_root / "build-logic",
    ]
    for base in search_roots:
        if not base.is_dir() or base.is_symlink():
            continue
        for name in sorted(STANDALONE_LINT_CONFIGS):
            p = base / name
            if p.is_file() and not p.is_symlink():
                evidence.append(str(p.relative_to(repo_root)))

    # Deeper Java checkstyle/pmd/spotbugs configs (e.g., config/checkstyle/checkstyle.xml)
    for dirpath, dirnames, filenames in os.walk(repo_root, followlinks=False):
        rel_dir = Path(dirpath).relative_to(repo_root)
        dirnames[:] = [
            d
            for d in dirnames
            if d not in IGNORED_DIRS and not (Path(dirpath) / d).is_symlink()
        ]
        if len(rel_dir.parts) > 4:
            dirnames[:] = []
            continue
        for fname in filenames:
            low = fname.lower()
            if (
                ("checkstyle" in low and low.endswith(".xml"))
                or (low in {"pmd.xml", "spotbugs.xml", "spotbugs-exclude.xml"})
            ):
                rel = str((rel_dir / fname) if rel_dir.parts else Path(fname))
                if rel not in evidence:
                    evidence.append(rel)

    # Inline Python configs
    pyproject = repo_root / "pyproject.toml"
    if pyproject.is_file():
        txt = _safe_read_text(pyproject)
        if re.search(r"(?m)^\s*\[tool\.(ruff|black|flake8|isort|pylint|yapf)\b", txt):
            evidence.append("pyproject.toml:[tool.lint/format]")

    for cfg_name in ("setup.cfg", "tox.ini"):
        cfg_path = repo_root / cfg_name
        if cfg_path.is_file():
            txt = _safe_read_text(cfg_path)
            if re.search(r"(?m)^\s*\[(flake8|isort|pylint|ruff|pycodestyle)\b", txt):
                evidence.append(f"{cfg_name}:[lint/format]")

    # Inline Rust lints in Cargo.toml
    cargo = repo_root / "Cargo.toml"
    if cargo.is_file():
        txt = _safe_read_text(cargo)
        if re.search(r"(?m)^\s*\[(workspace\.)?lints\b", txt):
            evidence.append("Cargo.toml:[lints]")

    # Inline JS/TS configs in package.json
    pkg_json = repo_root / "package.json"
    if pkg_json.is_file():
        txt = _safe_read_text(pkg_json)
        try:
            data = json.loads(txt)
            if isinstance(data, dict):
                for key in ("eslintConfig", "prettier", "xo", "biome"):
                    if key in data:
                        evidence.append(f"package.json:{key}")
        except json.JSONDecodeError:
            pass

    # Pre-commit config referencing a linter/formatter
    for pc_name in (".pre-commit-config.yaml", ".pre-commit-config.yml"):
        pc_path = repo_root / pc_name
        if pc_path.is_file():
            txt = _safe_read_text(pc_path)
            if PRECOMMIT_LINT_RE.search(txt):
                evidence.append(f"{pc_name}:lint_hook")

    # Java Maven/Gradle inline linter/formatter plugins
    java_manifests = [
        repo_root / "pom.xml",
        repo_root / "build.gradle",
        repo_root / "build.gradle.kts",
    ]
    for subdir in ("buildSrc", "build-logic", "gradle"):
        sd = repo_root / subdir
        if sd.is_dir() and not sd.is_symlink():
            for p in sorted(sd.rglob("*.gradle*")):
                if p.is_file() and not p.is_symlink():
                    java_manifests.append(p)
    for mpath in java_manifests:
        if mpath.is_file():
            txt = _safe_read_text(mpath)
            if JAVA_LINT_PLUGIN_RE.search(txt):
                rel = str(mpath.relative_to(repo_root))
                evidence.append(f"{rel}:java_lint_plugin")
                break

    return bool(evidence), sorted(set(evidence))[:10]


def _tsconfig_has_strict(repo_root: Path, tsconfig_path: Path, depth: int = 0) -> tuple[bool, list[str]]:
    if depth > 4 or not tsconfig_path.is_file() or tsconfig_path.is_symlink():
        return False, []
    try:
        resolved = tsconfig_path.resolve()
        if not resolved.is_relative_to(repo_root.resolve()):
            return False, []
    except OSError:
        return False, []

    data = _parse_jsonc(tsconfig_path)
    rel = str(tsconfig_path.relative_to(repo_root))
    if data is None:
        raw = _safe_read_text(tsconfig_path)
        if re.search(r'"strict"\s*:\s*true\b', raw):
            return True, [f"{rel}:strict=true(regex)"]
        return False, []

    comp = data.get("compilerOptions")
    if isinstance(comp, dict) and "strict" in comp:
        if comp["strict"] is True:
            return True, [f"{rel}:compilerOptions.strict=true"]
        return False, []

    extends = data.get("extends")
    extend_list: list[str] = []
    if isinstance(extends, str):
        extend_list = [extends]
    elif isinstance(extends, list):
        extend_list = [e for e in extends if isinstance(e, str)]
    for ext in extend_list:
        if ext.startswith("."):
            cand = tsconfig_path.parent / ext
            if not cand.suffix:
                cand = cand.with_suffix(".json")
            ok, ev = _tsconfig_has_strict(repo_root, cand, depth + 1)
            if ok:
                return True, [f"{rel}->"] + ev

    # Solution-style tsconfig with references
    refs = data.get("references")
    if isinstance(refs, list):
        for ref in refs:
            if isinstance(ref, dict) and isinstance(ref.get("path"), str):
                ref_p = tsconfig_path.parent / ref["path"]
                if ref_p.is_dir():
                    ref_p = ref_p / "tsconfig.json"
                ok, ev = _tsconfig_has_strict(repo_root, ref_p, depth + 1)
                if ok:
                    return True, [f"{rel}(ref)->"] + ev

    return False, []


def check_has_type_discipline(repo_root: Path, language: str | None) -> tuple[bool, list[str]]:
    if language in STATIC_LANGUAGES:
        return True, [f"static_language:{language}"]

    evidence: list[str] = []
    if language == "Python" or language is None:
        for name in ("mypy.ini", ".mypy.ini", "pyrightconfig.json", "ty.toml"):
            p = repo_root / name
            if p.is_file() and not p.is_symlink():
                evidence.append(name)
        pyproject = repo_root / "pyproject.toml"
        if pyproject.is_file():
            txt = _safe_read_text(pyproject)
            if re.search(r"(?m)^\s*\[tool\.(mypy|pyright|basedpyright|ty)\b", txt):
                evidence.append("pyproject.toml:[tool.mypy/pyright]")
        for cfg_name in ("setup.cfg", "tox.ini"):
            cfg_path = repo_root / cfg_name
            if cfg_path.is_file():
                txt = _safe_read_text(cfg_path)
                if re.search(r"(?m)^\s*\[mypy\b", txt):
                    evidence.append(f"{cfg_name}:[mypy]")
        if evidence and language == "Python":
            return True, evidence

    if language == "TypeScript" or language is None:
        for name in ("tsconfig.json", "tsconfig.base.json", "tsconfig.build.json"):
            p = repo_root / name
            if p.is_file():
                ok, ev = _tsconfig_has_strict(repo_root, p)
                if ok:
                    return True, ev

    return bool(evidence), evidence


def check_has_agent_or_arch_doc(repo_root: Path) -> tuple[bool, list[str], dict[str, bool]]:
    agent_ev: list[str] = []
    arch_ev: list[str] = []
    contrib_ev: list[str] = []

    for base in (repo_root, repo_root / ".github"):
        if not base.is_dir() or base.is_symlink():
            continue
        for p in sorted(base.iterdir()):
            if not p.is_file() or p.is_symlink():
                continue
            low = p.name.lower()
            rel = str(p.relative_to(repo_root))
            if low in AGENT_DOC_NAMES:
                agent_ev.append(rel)
            elif low in ARCH_DOC_NAMES:
                arch_ev.append(rel)
            elif low in CONTRIBUTING_DOC_NAMES:
                contrib_ev.append(rel)

    for doc_dir_name in ("docs", "doc"):
        doc_dir = repo_root / doc_dir_name
        if not doc_dir.is_dir() or doc_dir.is_symlink():
            continue
        for dirpath, dirnames, filenames in os.walk(doc_dir, followlinks=False):
            rel_dir = Path(dirpath).relative_to(doc_dir)
            dirnames[:] = [
                d
                for d in dirnames
                if d not in IGNORED_DIRS and not (Path(dirpath) / d).is_symlink()
            ]
            if len(rel_dir.parts) > 3:
                dirnames[:] = []
                continue
            for fname in sorted(filenames):
                p = Path(dirpath) / fname
                if p.is_symlink() or p.suffix.lower() not in DOC_TEXT_EXTS:
                    continue
                rel = str(p.relative_to(repo_root))
                low_rel = rel.lower()
                if "architecture" in low_rel:
                    arch_ev.append(rel)
                elif "contributing" in fname.lower():
                    contrib_ev.append(rel)

    evidence = (agent_ev + arch_ev + contrib_ev)[:10]
    breakdown = {
        "has_agent_doc": bool(agent_ev),
        "has_arch_doc": bool(arch_ev),
        "has_contributing_doc": bool(contrib_ev),
    }
    return bool(evidence), evidence, breakdown


def check_has_security_or_codeowners(repo_root: Path) -> tuple[bool, list[str]]:
    evidence: list[str] = []
    for base in (repo_root, repo_root / ".github", repo_root / "docs", repo_root / ".gitlab"):
        if not base.is_dir() or base.is_symlink():
            continue
        for p in sorted(base.iterdir()):
            if not p.is_file() or p.is_symlink():
                continue
            if p.name.lower() in SECURITY_OR_OWNERS_NAMES:
                evidence.append(str(p.relative_to(repo_root)))
    return bool(evidence), evidence


def _is_test_file(rel_path: Path, language: str | None) -> bool:
    parts_low = [part.lower() for part in rel_path.parts[:-1]]
    # Explicit Maven/Gradle production source tree takes precedence over class name prefixes
    for idx in range(len(parts_low) - 1):
        if parts_low[idx] == "src" and parts_low[idx + 1] == "main":
            return False
    if any(part in TEST_DIR_NAMES for part in parts_low):
        return True

    fname = rel_path.name
    fname_low = fname.lower()
    stem = rel_path.stem
    stem_low = stem.lower()

    if language == "Go" or fname_low.endswith(".go"):
        return fname_low.endswith("_test.go")

    if language == "Python" or fname_low.endswith(".py"):
        return (
            fname_low.startswith("test_")
            or fname_low.endswith("_test.py")
            or stem_low in {"test", "tests"}
            or fname_low == "conftest.py"
        )

    if language == "Rust" or fname_low.endswith(".rs"):
        return (
            fname_low.endswith("_test.rs")
            or fname_low.endswith("_tests.rs")
            or fname_low.startswith("test_")
            or fname_low in {"tests.rs", "test.rs"}
        )

    if language == "TypeScript" or rel_path.suffix.lower() in {".ts", ".tsx", ".mts", ".cts"}:
        return (
            ".test." in fname_low
            or ".spec." in fname_low
            or stem_low.endswith("_test")
            or stem_low.startswith("test_")
            or stem_low in {"test", "tests", "spec", "specs"}
        )

    if language == "Java" or fname_low.endswith(".java"):
        return (
            stem.endswith(("Test", "Tests", "TestCase", "IT", "Spec"))
            or stem.startswith("Test")
        )

    if language == "C++" or rel_path.suffix.lower() in LANGUAGE_EXTENSIONS["C++"]:
        return (
            stem_low.endswith(("_test", "_tests", "_unittest"))
            or stem_low.startswith(("test_", "tests_"))
            or stem.endswith(("Test", "Tests"))
            or stem_low in {"test", "tests", "unittest", "unittests"}
        )

    return (
        ".test." in fname_low
        or ".spec." in fname_low
        or stem_low.endswith("_test")
        or stem_low.startswith("test_")
    )


def _count_lines(path: Path) -> int | None:
    try:
        raw = path.read_bytes()
    except OSError:
        return None
    if b"\x00" in raw[:8192]:
        return None
    if not raw:
        return 0
    return len(raw.splitlines())


def analyze_source_and_tests(repo_root: Path, language: str | None) -> dict[str, Any]:
    target_exts = LANGUAGE_EXTENSIONS.get(language or "", ALL_SOURCE_EXTENSIONS)
    found_test_dirs: list[str] = []
    source_line_counts: list[int] = []
    test_line_counts: list[int] = []
    source_file_count = 0
    test_file_count = 0

    for dirpath, dirnames, filenames in os.walk(repo_root, followlinks=False):
        cur_dir = Path(dirpath)
        rel_dir = cur_dir.relative_to(repo_root)
        kept_dirs: list[str] = []
        for d in sorted(dirnames):
            full_d = cur_dir / d
            if d in IGNORED_DIRS or full_d.is_symlink():
                continue
            kept_dirs.append(d)
            if d.lower() in {"test", "tests", "__tests__", "spec", "specs", "unittest", "unittests"}:
                rel_d = str((rel_dir / d) if rel_dir.parts else Path(d))
                if len(found_test_dirs) < 10:
                    found_test_dirs.append(rel_d)
        dirnames[:] = kept_dirs

        for fname in filenames:
            p = cur_dir / fname
            if p.is_symlink():
                continue
            ext = p.suffix.lower()
            if ext not in target_exts:
                continue
            fname_low = fname.lower()
            if language == "TypeScript" and (
                fname_low.endswith(".d.ts")
                or fname_low.endswith(".d.mts")
                or fname_low.endswith(".d.cts")
            ):
                continue
            rel_file = (rel_dir / fname) if rel_dir.parts else Path(fname)
            lines = _count_lines(p)
            if lines is None:
                continue
            if _is_test_file(rel_file, language):
                test_file_count += 1
                test_line_counts.append(lines)
            else:
                source_file_count += 1
                source_line_counts.append(lines)

    p95_source_lines = round(quantile(source_line_counts, 0.95), 2) if source_line_counts else 0.0
    median_source_lines = round(quantile(source_line_counts, 0.50), 2) if source_line_counts else 0.0
    max_source_lines = max(source_line_counts) if source_line_counts else 0
    all_lines = source_line_counts + test_line_counts
    all_code_p95_lines = round(quantile(all_lines, 0.95), 2) if all_lines else 0.0

    test_ratio = round(test_file_count / source_file_count, 4) if source_file_count > 0 else 0.0
    has_test_dir = bool(found_test_dirs) or (test_file_count > 0)
    bounded_file_size = (source_file_count > 0) and (p95_source_lines <= 600.0)
    healthy_test_ratio = (source_file_count > 0) and (test_ratio >= 0.25)

    return {
        "has_test_dir": has_test_dir,
        "test_dir_evidence": found_test_dirs,
        "bounded_file_size": bounded_file_size,
        "healthy_test_ratio": healthy_test_ratio,
        "source_file_count": source_file_count,
        "test_file_count": test_file_count,
        "test_ratio": test_ratio,
        "p95_source_lines": p95_source_lines,
        "median_source_lines": median_source_lines,
        "max_source_lines": max_source_lines,
        "all_code_p95_lines": all_code_p95_lines,
    }


def scan_repository(repo_root: Path, language: str | None = None) -> dict[str, Any]:
    """Run all 10 pre-registered static binary checks on a local repository tree."""
    has_lockfile, ev_lock = check_has_lockfile(repo_root)
    has_ci, ev_ci = check_has_ci(repo_root)
    has_entry, ev_entry = check_has_single_cmd_entry(repo_root)
    has_lint, ev_lint = check_has_lint_or_format(repo_root)
    has_types, ev_types = check_has_type_discipline(repo_root, language)
    has_docs, ev_docs, doc_breakdown = check_has_agent_or_arch_doc(repo_root)
    has_sec, ev_sec = check_has_security_or_codeowners(repo_root)
    code_stats = analyze_source_and_tests(repo_root, language)

    checks: dict[str, bool] = {
        "has_lockfile": has_lockfile,
        "has_ci": has_ci,
        "has_test_dir": code_stats["has_test_dir"],
        "has_single_cmd_entry": has_entry,
        "has_lint_or_format": has_lint,
        "has_type_discipline": has_types,
        "has_agent_or_arch_doc": has_docs,
        "has_security_or_codeowners": has_sec,
        "bounded_file_size": code_stats["bounded_file_size"],
        "healthy_test_ratio": code_stats["healthy_test_ratio"],
    }
    score = sum(1 for v in checks.values() if v)
    return {
        "checks": checks,
        "score": score,
        "ready_ge_8": score >= 8,
        "p95_source_lines": code_stats["p95_source_lines"],
        "median_source_lines": code_stats["median_source_lines"],
        "max_source_lines": code_stats["max_source_lines"],
        "all_code_p95_lines": code_stats["all_code_p95_lines"],
        "source_file_count": code_stats["source_file_count"],
        "test_file_count": code_stats["test_file_count"],
        "test_ratio": code_stats["test_ratio"],
        "doc_breakdown": doc_breakdown,
        "evidence": {
            "has_lockfile": ev_lock,
            "has_ci": ev_ci,
            "has_test_dir": code_stats["test_dir_evidence"],
            "has_single_cmd_entry": ev_entry,
            "has_lint_or_format": ev_lint,
            "has_type_discipline": ev_types,
            "has_agent_or_arch_doc": ev_docs,
            "has_security_or_codeowners": ev_sec,
        },
    }


def _dir_size_mb(root: Path) -> float:
    total = 0
    for dirpath, _, filenames in os.walk(root, followlinks=False):
        for fn in filenames:
            p = Path(dirpath) / fn
            if not p.is_symlink():
                try:
                    total += p.stat().st_size
                except OSError:
                    pass
    return round(total / (1024.0 * 1024.0), 2)


def _clone_repo(url: str, dest: Path, timeout_s: int = CLONE_TIMEOUT_SECONDS) -> tuple[bool, str, str]:
    """Clone using --depth 1 --filter=blob:none --no-tags with --depth 1 fallback."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    attempts = [
        (
            "filter_blob_none",
            ["git", "clone", "--depth", "1", "--filter=blob:none", "--no-tags", url, str(dest)],
        ),
        (
            "depth1_fallback",
            ["git", "clone", "--depth", "1", "--no-tags", url, str(dest)],
        ),
    ]
    last_err = ""
    for method, cmd in attempts:
        shutil.rmtree(dest, ignore_errors=True)
        try:
            proc = subprocess.run(
                cmd,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout_s,
                check=False,
            )
            if proc.returncode == 0 and (dest / ".git").exists():
                return True, method, ""
            last_err = f"{method} rc={proc.returncode}: {proc.stderr.strip()[:240]}"
        except subprocess.TimeoutExpired:
            last_err = f"{method} timeout after {timeout_s}s"
            shutil.rmtree(dest, ignore_errors=True)
        except OSError as exc:
            last_err = f"{method} os_error: {exc}"
            shutil.rmtree(dest, ignore_errors=True)
    return False, "failed", last_err


def _git_head_info(dest: Path) -> tuple[str, str]:
    sha = ""
    commit_date = ""
    try:
        sha = subprocess.check_output(
            ["git", "-C", str(dest), "rev-parse", "HEAD"],
            text=True,
            timeout=10,
        ).strip()
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        commit_date = subprocess.check_output(
            ["git", "-C", str(dest), "show", "-s", "--format=%cI", "HEAD"],
            text=True,
            timeout=10,
        ).strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return sha, commit_date


def clone_and_scan_one(
    entry: dict[str, Any],
    roster_index: int,
    clone_tmp_root: Path,
    timeout_s: int = CLONE_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    safe_name = f"{entry['id']}_{entry['slug'].replace('/', '__')}"
    dest = clone_tmp_root / safe_name
    t0 = time.monotonic()
    scanned_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        ok, method, err = _clone_repo(entry["url"], dest, timeout_s=timeout_s)
        clone_seconds = round(time.monotonic() - t0, 2)
        if not ok:
            return {
                "roster_index": roster_index,
                "id": entry["id"],
                "language": entry["language"],
                "slug": entry["slug"],
                "url": entry["url"],
                "scanned_at_utc": scanned_at,
                "clone_ok": False,
                "clone_method": method,
                "clone_error": err,
                "clone_seconds": clone_seconds,
                "clone_size_mb": 0.0,
                "commit_sha": None,
                "commit_date": None,
                "checks": {k: False for k in CHECK_NAMES},
                "score": 0,
                "ready_ge_8": False,
                "p95_source_lines": None,
                "median_source_lines": None,
                "max_source_lines": None,
                "all_code_p95_lines": None,
                "source_file_count": 0,
                "test_file_count": 0,
                "test_ratio": None,
                "doc_breakdown": {
                    "has_agent_doc": False,
                    "has_arch_doc": False,
                    "has_contributing_doc": False,
                },
                "evidence": {},
            }

        sha, commit_date = _git_head_info(dest)
        size_mb = _dir_size_mb(dest)
        scan = scan_repository(dest, language=entry["language"])
        total_seconds = round(time.monotonic() - t0, 2)
        return {
            "roster_index": roster_index,
            "id": entry["id"],
            "language": entry["language"],
            "slug": entry["slug"],
            "url": entry["url"],
            "scanned_at_utc": scanned_at,
            "clone_ok": True,
            "clone_method": method,
            "clone_error": None,
            "clone_seconds": clone_seconds,
            "total_seconds": total_seconds,
            "clone_size_mb": size_mb,
            "commit_sha": sha,
            "commit_date": commit_date,
            **scan,
        }
    finally:
        shutil.rmtree(dest, ignore_errors=True)


def _wilson_dict(k: int, n: int) -> dict[str, Any]:
    p, lo, hi = wilson_ci(k, n)
    return {
        "passed": k,
        "n": n,
        "rate": round(p, 4),
        "ci95_lower": round(lo, 4),
        "ci95_upper": round(hi, 4),
    }


def build_summary(records: list[dict[str, Any]], roster: dict[str, Any]) -> dict[str, Any]:
    """Compute pre-registered GAP-09 statistical summary from per-repo records."""
    n_total = len(records)
    if n_total == 0:
        raise ValueError("Cannot summarize empty records list")

    clone_ok_records = [r for r in records if r.get("clone_ok")]
    clone_failed = [
        {"id": r["id"], "language": r["language"], "slug": r["slug"], "error": r.get("clone_error")}
        for r in records
        if not r.get("clone_ok")
    ]

    scores_all = [int(r["score"]) for r in records]
    ready_count = sum(1 for r in records if r.get("ready_ge_8"))
    overall_ready_ci = _wilson_dict(ready_count, n_total)
    disconfirming_met = overall_ready_ci["rate"] >= 0.75

    q25 = quantile(scores_all, 0.25)
    q50 = quantile(scores_all, 0.50)
    q75 = quantile(scores_all, 0.75)

    p95_lines_vals = [
        float(r["p95_source_lines"])
        for r in clone_ok_records
        if r.get("p95_source_lines") is not None and r.get("source_file_count", 0) > 0
    ]
    test_ratio_vals = [
        float(r["test_ratio"])
        for r in clone_ok_records
        if r.get("test_ratio") is not None and r.get("source_file_count", 0) > 0
    ]

    per_check: dict[str, Any] = {}
    for chk in CHECK_NAMES:
        k = sum(1 for r in records if r.get("checks", {}).get(chk))
        per_check[chk] = _wilson_dict(k, n_total)

    languages = roster.get("languages") or sorted({r["language"] for r in records})
    by_language: dict[str, Any] = {}
    for lang in languages:
        lang_recs = [r for r in records if r["language"] == lang]
        if not lang_recs:
            continue
        lang_n = len(lang_recs)
        lang_ok = [r for r in lang_recs if r.get("clone_ok")]
        lang_scores = [int(r["score"]) for r in lang_recs]
        lang_ready = sum(1 for r in lang_recs if r.get("ready_ge_8"))
        lang_p95s = [
            float(r["p95_source_lines"])
            for r in lang_ok
            if r.get("p95_source_lines") is not None and r.get("source_file_count", 0) > 0
        ]
        lang_ratios = [
            float(r["test_ratio"])
            for r in lang_ok
            if r.get("test_ratio") is not None and r.get("source_file_count", 0) > 0
        ]
        lq25 = quantile(lang_scores, 0.25)
        lq50 = quantile(lang_scores, 0.50)
        lq75 = quantile(lang_scores, 0.75)
        by_language[lang] = {
            "n": lang_n,
            "clone_ok_count": len(lang_ok),
            "ready_ge_8": _wilson_dict(lang_ready, lang_n),
            "score_median": round(lq50, 2),
            "score_q25": round(lq25, 2),
            "score_q75": round(lq75, 2),
            "score_iqr": round(lq75 - lq25, 2),
            "score_mean": round(sum(lang_scores) / lang_n, 2),
            "p95_source_lines_median": round(quantile(lang_p95s, 0.50), 2) if lang_p95s else None,
            "p95_source_lines_iqr": (
                round(quantile(lang_p95s, 0.75) - quantile(lang_p95s, 0.25), 2)
                if lang_p95s
                else None
            ),
            "test_ratio_median": round(quantile(lang_ratios, 0.50), 4) if lang_ratios else None,
            "per_check_passed": {
                chk: sum(1 for r in lang_recs if r.get("checks", {}).get(chk))
                for chk in CHECK_NAMES
            },
        }

    score_dist = {str(s): sum(1 for v in scores_all if v == s) for s in range(11)}
    agent_doc_k = sum(1 for r in records if r.get("doc_breakdown", {}).get("has_agent_doc"))
    arch_doc_k = sum(1 for r in records if r.get("doc_breakdown", {}).get("has_arch_doc"))
    contrib_doc_k = sum(1 for r in records if r.get("doc_breakdown", {}).get("has_contributing_doc"))

    clone_sizes = [float(r.get("clone_size_mb", 0.0)) for r in clone_ok_records]

    return {
        "study_id": "GAP-09",
        "title": roster.get("title", "Dated Public-Repository Agent-Readiness Scan"),
        "frozen_date": roster.get("frozen_date", "2026-12-11"),
        "scan_completed_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_repos": n_total,
        "clone_ok_count": len(clone_ok_records),
        "clone_failed_count": len(clone_failed),
        "clone_failures": clone_failed,
        "overall": {
            "n": n_total,
            "ready_ge_8": overall_ready_ci,
            "score_median": round(q50, 2),
            "score_q25": round(q25, 2),
            "score_q75": round(q75, 2),
            "score_iqr": round(q75 - q25, 2),
            "score_mean": round(sum(scores_all) / n_total, 2),
            "score_min": min(scores_all),
            "score_max": max(scores_all),
            "p95_source_lines_median": (
                round(quantile(p95_lines_vals, 0.50), 2) if p95_lines_vals else None
            ),
            "p95_source_lines_q25": (
                round(quantile(p95_lines_vals, 0.25), 2) if p95_lines_vals else None
            ),
            "p95_source_lines_q75": (
                round(quantile(p95_lines_vals, 0.75), 2) if p95_lines_vals else None
            ),
            "p95_source_lines_iqr": (
                round(quantile(p95_lines_vals, 0.75) - quantile(p95_lines_vals, 0.25), 2)
                if p95_lines_vals
                else None
            ),
            "p95_source_lines_p95": (
                round(quantile(p95_lines_vals, 0.95), 2) if p95_lines_vals else None
            ),
            "test_ratio_median": (
                round(quantile(test_ratio_vals, 0.50), 4) if test_ratio_vals else None
            ),
            "test_ratio_iqr": (
                round(quantile(test_ratio_vals, 0.75) - quantile(test_ratio_vals, 0.25), 4)
                if test_ratio_vals
                else None
            ),
            "disconfirming_threshold_0_75_met": disconfirming_met,
            "disconfirming_assessment": (
                "DISCONFIRMING_THRESHOLD_MET: >= 75% of scanned repositories already score >= 8/10; "
                "narrative that most existing OSS repos lack basic structural agent-readiness is weakened."
                if disconfirming_met
                else "BELOW_DISCONFIRMING_THRESHOLD: < 75% of scanned repositories score >= 8/10."
            ),
        },
        "per_check": per_check,
        "by_language": by_language,
        "diagnostics": {
            "score_distribution": score_dist,
            "doc_subtypes": {
                "dedicated_agent_doc": _wilson_dict(agent_doc_k, n_total),
                "architecture_doc": _wilson_dict(arch_doc_k, n_total),
                "contributing_doc": _wilson_dict(contrib_doc_k, n_total),
            },
            "clone_size_mb_median": round(quantile(clone_sizes, 0.50), 2) if clone_sizes else None,
            "clone_size_mb_max": round(max(clone_sizes), 2) if clone_sizes else None,
        },
    }


def run_scan(
    roster_path: Path,
    results_path: Path,
    summary_path: Path,
    clone_tmp_root: Path = DEFAULT_CLONE_TMP,
    workers: int = 4,
    timeout_s: int = CLONE_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    roster = json.loads(roster_path.read_text(encoding="utf-8"))
    repos: list[dict[str, Any]] = roster["repos"]

    if workers < 1 or workers > 4:
        raise ValueError("workers must be between 1 and 4 to bound /tmp disk usage")

    shutil.rmtree(clone_tmp_root, ignore_errors=True)
    clone_tmp_root.mkdir(parents=True, exist_ok=True)

    records: list[dict[str, Any]] = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            futures = [
                pool.submit(clone_and_scan_one, entry, idx, clone_tmp_root, timeout_s)
                for idx, entry in enumerate(repos)
            ]
            for fut in concurrent.futures.as_completed(futures):
                rec = fut.result()
                records.append(rec)
                status = "OK" if rec["clone_ok"] else f"FAIL({rec['clone_error']})"
                print(
                    f"[{len(records):02d}/{len(repos)}] {rec['id']} {rec['slug']} "
                    f"({rec['language']}): {status} score={rec['score']}/10 "
                    f"p95={rec['p95_source_lines']} ratio={rec['test_ratio']} "
                    f"size={rec['clone_size_mb']}MB",
                    flush=True,
                )
    finally:
        shutil.rmtree(clone_tmp_root, ignore_errors=True)

    records.sort(key=lambda r: r["roster_index"])

    if results_path.exists():
        results_path.unlink()
    for rec in records:
        append_jsonl(results_path, rec)

    summary = build_summary(records, roster)
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    return summary


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Run GAP-09 public repository agent-readiness scan.")
    ap.add_argument("--roster", type=Path, default=GAP09_DIR / "roster.json")
    ap.add_argument("--results", type=Path, default=GAP09_DIR / "results.jsonl")
    ap.add_argument("--summary", type=Path, default=GAP09_DIR / "summary.json")
    ap.add_argument("--clone-tmp", type=Path, default=DEFAULT_CLONE_TMP)
    ap.add_argument("--workers", type=int, default=4, help="Parallel clone workers (1..4).")
    ap.add_argument("--timeout", type=int, default=CLONE_TIMEOUT_SECONDS)
    args = ap.parse_args(argv)

    summary = run_scan(
        roster_path=args.roster,
        results_path=args.results,
        summary_path=args.summary,
        clone_tmp_root=args.clone_tmp,
        workers=args.workers,
        timeout_s=args.timeout,
    )
    overall = summary["overall"]
    ready = overall["ready_ge_8"]
    print(
        f"\nGAP-09 complete: clone_ok={summary['clone_ok_count']}/{summary['total_repos']} | "
        f"ready>=8: {ready['passed']}/{ready['n']} ({ready['rate']*100:.1f}%, "
        f"95% Wilson CI [{ready['ci95_lower']*100:.1f}%, {ready['ci95_upper']*100:.1f}%]) | "
        f"median score={overall['score_median']} (IQR={overall['score_iqr']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
