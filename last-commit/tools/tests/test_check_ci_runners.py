"""Unit tests for tools/check_ci_runners.py (zero GitHub-hosted runners guard)."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS_DIR))

import check_ci_runners as guard  # noqa: E402


def _parse(text: str) -> object:
    return yaml.safe_load(text)


def test_repo_workflows_pass() -> None:
    count, errors = guard.check_workflows_dir(guard.DEFAULT_WORKFLOWS_DIR)
    assert count >= 1, "expected at least one workflow in .github/workflows"
    assert errors == []


def test_rejects_github_hosted_linux_string() -> None:
    hosted_label = "ubu" + "ntu-24.04"
    wf = _parse(
        f"""
        name: Bad
        on: workflow_dispatch
        jobs:
          build:
            runs-on: {hosted_label}
            steps:
              - run: echo hi
        """
    )
    errors = guard.check_workflow_data(Path("bad.yml"), wf)
    assert any(hosted_label in e for e in errors)


def test_rejects_github_hosted_label_inside_group_mapping() -> None:
    hosted_label = "ubu" + "ntu-latest"
    wf = _parse(
        f"""
        name: BadLabel
        on: workflow_dispatch
        jobs:
          build:
            runs-on:
              group: neverhuman-lan
              labels: [self-hosted, Linux, X64, lan-ci, {hosted_label}]
            steps:
              - run: echo hi
        """
    )
    errors = guard.check_workflow_data(Path("badlabel.yml"), wf)
    assert any("forbidden GitHub-hosted/dynamic label" in e for e in errors)


def test_rejects_bare_list_without_runner_group() -> None:
    wf = _parse(
        """
        name: NoGroup
        on: workflow_dispatch
        jobs:
          build:
            runs-on: [self-hosted, Linux, X64, lan-ci, ubuntu24]
            steps:
              - run: echo hi
        """
    )
    errors = guard.check_workflow_data(Path("nogroup.yml"), wf)
    assert any("runner group" in e for e in errors)


def test_rejects_wrong_group_and_dynamic_expression() -> None:
    wf = _parse(
        """
        name: Dynamic
        on: workflow_dispatch
        jobs:
          build:
            runs-on:
              group: GitHub Actions
              labels: [self-hosted, Linux, X64, "${{ matrix.runner }}"]
            steps:
              - run: echo hi
        """
    )
    errors = guard.check_workflow_data(Path("dyn.yml"), wf)
    assert any("neverhuman-lan" in e for e in errors)
    assert any("forbidden GitHub-hosted/dynamic label" in e for e in errors)
    assert any("lan-ci" in e for e in errors)


def test_rejects_public_fork_pr_trigger_by_default() -> None:
    wf = _parse(
        """
        name: PR
        on:
          pull_request:
        jobs:
          build:
            runs-on:
              group: neverhuman-lan
              labels: [self-hosted, Linux, X64, lan-ci, ubuntu24]
            steps:
              - run: echo hi
        """
    )
    errors = guard.check_workflow_data(Path("pr.yml"), wf)
    assert any("pull_request" in e for e in errors)
    assert guard.check_workflow_data(Path("pr.yml"), wf, allow_pr=True) == []


def test_accepts_valid_arm64_and_x64_neverhuman_lan_jobs() -> None:
    wf = _parse(
        """
        name: Good
        on:
          workflow_dispatch:
          push:
            branches: [main]
        jobs:
          x64-lane:
            runs-on:
              group: neverhuman-lan
              labels: [self-hosted, Linux, X64, lan-ci, ubuntu24]
            steps:
              - run: echo x64
          arm64-lane:
            runs-on:
              group: neverhuman-lan
              labels: [self-hosted, Linux, ARM64, lan-ci, ubuntu24]
            steps:
              - run: echo arm64
        """
    )
    assert guard.check_workflow_data(Path("good.yml"), wf) == []
