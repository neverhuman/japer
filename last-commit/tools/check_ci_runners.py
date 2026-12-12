#!/usr/bin/env python3
"""Enforce self-hosted-only CI runner policy across .github/workflows/.

Every workflow job in this repository MUST run exclusively on the hosted
general runner group (`neverhuman-lan` with `self-hosted` and `lan-ci` labels)
and NEVER on GitHub-hosted runner images (hosted Linux, macOS, or Windows).

Public-repository fork-PR triggers (`pull_request`, `pull_request_target`) are
also blocked by default on self-hosted workflows so untrusted fork code cannot
execute inside hosted runner VMs.

Usage:
    python3 last-commit/tools/check_ci_runners.py
    python3 last-commit/tools/check_ci_runners.py --workflows-dir path/to/.github/workflows
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_WORKFLOWS_DIR = REPO_ROOT / ".github" / "workflows"

REQUIRED_GROUP = "neverhuman-lan"
REQUIRED_LABELS_LOWER = frozenset({"self-hosted", "lan-ci"})
ALLOWED_ARCH_LOWER = frozenset({"x64", "arm64"})
ALLOWED_OS_LOWER = frozenset({"linux"})

_HOSTED_LINUX_PREFIX = "ubu" + "ntu"

FORBIDDEN_RUNNER_PATTERNS = (
    re.compile(rf"^{_HOSTED_LINUX_PREFIX}(-|$)", re.IGNORECASE),
    re.compile(r"^macos(-|$)", re.IGNORECASE),
    re.compile(r"^windows(-|$)", re.IGNORECASE),
    re.compile(r"^github(-|$)", re.IGNORECASE),
    re.compile(r"^buildjet(-|$)", re.IGNORECASE),
    re.compile(r"\$\{\{.*\}\}"),
)

FORBIDDEN_PR_TRIGGERS = frozenset({"pull_request", "pull_request_target"})


def _is_forbidden_label(label: str) -> bool:
    return any(pat.search(label.strip()) for pat in FORBIDDEN_RUNNER_PATTERNS)


def _extract_triggers(data: dict[Any, Any]) -> set[str]:
    # PyYAML 1.1 parses unquoted `on:` as boolean True.
    raw_on = data.get("on", data.get(True))
    if isinstance(raw_on, str):
        return {raw_on}
    if isinstance(raw_on, list):
        return {str(item) for item in raw_on}
    if isinstance(raw_on, dict):
        return {str(k) for k in raw_on.keys()}
    return set()


def check_workflow_data(
    path: Path,
    data: Any,
    *,
    required_group: str = REQUIRED_GROUP,
    allow_pr: bool = False,
) -> list[str]:
    """Validate a single parsed GitHub Actions workflow mapping."""
    errors: list[str] = []
    rel = path.name

    if not isinstance(data, dict):
        return [f"{rel}: workflow file must parse as a YAML mapping"]

    if not allow_pr:
        triggers = _extract_triggers(data)
        bad_triggers = sorted(triggers & FORBIDDEN_PR_TRIGGERS)
        if bad_triggers:
            errors.append(
                f"{rel}: forbidden trigger(s) {bad_triggers} on self-hosted workflow "
                "(use push/workflow_dispatch only while repo is public)"
            )

    jobs = data.get("jobs")
    if not isinstance(jobs, dict) or not jobs:
        return errors + [f"{rel}: workflow defines no jobs"]

    for job_id, job in jobs.items():
        if not isinstance(job, dict):
            errors.append(f"{rel}: job '{job_id}' must be a mapping")
            continue

        # Reusable workflow call (`uses:`) delegates runs-on to the called workflow.
        if "uses" in job and "runs-on" not in job:
            errors.append(
                f"{rel}: job '{job_id}' calls external/reusable workflow '{job['uses']}' "
                "without explicit self-hosted runs-on policy"
            )
            continue

        runs_on = job.get("runs-on")
        if runs_on is None:
            errors.append(f"{rel}: job '{job_id}' is missing required 'runs-on'")
            continue

        if isinstance(runs_on, str):
            errors.append(
                f"{rel}: job '{job_id}' uses string runs-on '{runs_on}'; "
                f"must be mapping with group '{required_group}' and self-hosted labels"
            )
            continue

        if isinstance(runs_on, list):
            errors.append(
                f"{rel}: job '{job_id}' uses bare list runs-on {runs_on}; "
                f"must pin runner group '{required_group}' explicitly"
            )
            continue

        if not isinstance(runs_on, dict):
            errors.append(f"{rel}: job '{job_id}' has unsupported runs-on type {type(runs_on).__name__}")
            continue

        group = runs_on.get("group")
        if not isinstance(group, str) or group.strip() != required_group:
            errors.append(
                f"{rel}: job '{job_id}' runs-on.group={group!r}; must be '{required_group}'"
            )

        raw_labels = runs_on.get("labels")
        if isinstance(raw_labels, str):
            labels = [raw_labels]
        elif isinstance(raw_labels, list) and all(isinstance(x, str) for x in raw_labels):
            labels = list(raw_labels)
        else:
            errors.append(
                f"{rel}: job '{job_id}' runs-on.labels must be a list of strings"
            )
            continue

        for lbl in labels:
            if _is_forbidden_label(lbl):
                errors.append(
                    f"{rel}: job '{job_id}' contains forbidden GitHub-hosted/dynamic label '{lbl}'"
                )

        lower_labels = {lbl.strip().lower() for lbl in labels}
        missing = sorted(REQUIRED_LABELS_LOWER - lower_labels)
        if missing:
            errors.append(
                f"{rel}: job '{job_id}' runs-on.labels missing required label(s): {missing}"
            )
        if not (lower_labels & ALLOWED_OS_LOWER):
            errors.append(
                f"{rel}: job '{job_id}' runs-on.labels must include OS label from {sorted(ALLOWED_OS_LOWER)}"
            )
        if not (lower_labels & ALLOWED_ARCH_LOWER):
            errors.append(
                f"{rel}: job '{job_id}' runs-on.labels must include arch label from {sorted(ALLOWED_ARCH_LOWER)}"
            )

    return errors


def check_workflows_dir(
    workflows_dir: Path,
    *,
    required_group: str = REQUIRED_GROUP,
    allow_pr: bool = False,
) -> tuple[int, list[str]]:
    """Audit all workflow files in workflows_dir and return (file_count, errors)."""
    if not workflows_dir.exists():
        return 0, []
    files = sorted(
        p for p in workflows_dir.iterdir()
        if p.is_file() and p.suffix.lower() in {".yml", ".yaml"}
    )
    all_errors: list[str] = []
    for wf in files:
        try:
            data = yaml.safe_load(wf.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            all_errors.append(f"{wf.name}: YAML parse error: {exc}")
            continue
        all_errors.extend(
            check_workflow_data(wf, data, required_group=required_group, allow_pr=allow_pr)
        )
    return len(files), all_errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument(
        "--workflows-dir",
        type=Path,
        default=DEFAULT_WORKFLOWS_DIR,
        help="Path to .github/workflows directory",
    )
    ap.add_argument(
        "--group",
        default=REQUIRED_GROUP,
        help=f"Required self-hosted runner group (default: {REQUIRED_GROUP})",
    )
    ap.add_argument(
        "--allow-pr",
        action="store_true",
        help="Allow pull_request/pull_request_target triggers (for private repos only)",
    )
    args = ap.parse_args(argv)

    count, errors = check_workflows_dir(
        args.workflows_dir,
        required_group=args.group,
        allow_pr=args.allow_pr,
    )
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"ci_runners ok: workflows={count} group={args.group} github_hosted=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
