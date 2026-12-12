"""Runnable 30-minute Agent-Native Forge & 14-Day Delivery Scorecard Lab (Ch 12).

Initializes a real local bare Git origin mirror in a temporary directory, pushes
20 agent-authored branches (mixing PL003-disjoint module paths, 2 deliberate merge
conflicts, and 2 deliberate failing-check PRs), replays both an exact-head
speculative merge queue (K=4) and a naive client-rebase loop over real Git
subprocesses, enforces non-approving agent principals and fresh exact-head HMAC
check receipts, and emits a deterministic 14-Day Delivery Scorecard JSON.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from integration.observation_window import NightlyCycleObservation, ObservationState, ObservationWindow
from verification.receipt import VerificationReceipt, issue_receipt, verify_receipt

LAB_SIGNING_KEY = b"w17-forge-lab-verifier-key-v1"
GATE_SERVICE_S = 120.0
SPECULATIVE_DEPTH_K = 4

_GIT_BASE_ENV = {
    "GIT_AUTHOR_NAME": "Forge Lab Agent",
    "GIT_AUTHOR_EMAIL": "agent@example.invalid",
    "GIT_COMMITTER_NAME": "Forge Lab Gate",
    "GIT_COMMITTER_EMAIL": "gate@example.invalid",
    "GIT_AUTHOR_DATE": "2026-10-18T12:00:00Z",
    "GIT_COMMITTER_DATE": "2026-10-18T12:00:00Z",
}


class ForgePolicyError(PermissionError):
    """Raised fail-closed on non-approving agent, self-approval, or stale receipt violations."""


@dataclass(frozen=True)
class Principal:
    principal_id: str
    role: str  # "agent" or "human"

    @property
    def can_approve(self) -> bool:
        return self.role == "human"


@dataclass(frozen=True)
class ChangeSpec:
    pr_id: str
    branch: str
    arrival_s: float
    target_path: str
    new_content: str
    pl003_disjoint: bool
    expected_kind: str  # "valid", "conflict", "check_fail"
    author: Principal
    approver: Principal


@dataclass(frozen=True)
class DeliveryScorecard:
    arm: str
    submitted_prs: int
    outcomes_shipped: int
    outcomes_survived_14d: int
    reverts: int
    rejected_conflicts: int
    rejected_check_failures: int
    total_gate_runs: int
    wasted_gate_runs: int
    wasted_gate_ratio: float
    rebases_or_rebuilds: int
    p50_wait_s: float
    p95_wait_s: float
    human_minutes_per_outcome: float
    pl003_disjoint_conflict_rate: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _git(cwd: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, **_GIT_BASE_ENV}
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, env=env, check=check)


def _nearest_rank(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = max(0, min(len(ordered) - 1, math.ceil(pct * len(ordered)) - 1))
    return round(ordered[idx], 2)


def _check_digest_for(repo_dir: Path) -> str:
    raw = (repo_dir / "checks" / "run_checks.py").read_bytes()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def _run_repo_checks(repo_dir: Path, *, revision: str, receipt_id: str) -> tuple[bool, VerificationReceipt]:
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    proc = subprocess.run([sys.executable, "checks/run_checks.py"], cwd=repo_dir, capture_output=True, text=True, env=env)
    passed = proc.returncode == 0
    result_hash = "sha256:" + hashlib.sha256((proc.stdout + proc.stderr).encode("utf-8")).hexdigest()
    receipt = issue_receipt(
        receipt_id=receipt_id,
        check_id="forge-exact-head-check",
        check_digest=_check_digest_for(repo_dir),
        revision=revision,
        executed_cases=18,
        result="pass" if passed else "fail",
        result_hash=result_hash,
        verifier_id="forge-isolated-verifier",
        recorded_at_utc="2026-10-18T12:30:00Z",
        signing_key=LAB_SIGNING_KEY,
    )
    return passed, receipt


def enforce_advance_policy(
    *,
    pr: ChangeSpec,
    candidate_head_sha: str,
    receipt: VerificationReceipt,
    expected_check_digest: str,
    signing_key: bytes = LAB_SIGNING_KEY,
) -> None:
    """Fail-closed policy: non-approving agent principals, author != approver, fresh exact-head receipt."""
    if not pr.approver.can_approve or pr.approver.role == "agent":
        raise ForgePolicyError(f"Agent principal '{pr.approver.principal_id}' is forbidden from approving merges.")
    if pr.author.principal_id == pr.approver.principal_id:
        raise ForgePolicyError(f"Self-approval forbidden: author == approver ('{pr.author.principal_id}').")
    if receipt.result != "pass":
        raise ForgePolicyError(f"Cannot advance main with non-passing receipt result '{receipt.result}'.")
    check = verify_receipt(
        receipt,
        signing_key,
        expected_check_digest=expected_check_digest,
        expected_revision=candidate_head_sha,
    )
    if not check.valid:
        raise ForgePolicyError(f"Exact-head receipt rejected: {'; '.join(check.reasons)}")


def build_change_specs() -> list[ChangeSpec]:
    """Build 20 deterministic agent PRs across a 30-minute (5 waves x 4 PRs) burst schedule.

    Mix: 16 valid PRs (15 PL003-disjoint modules + 1 shared_config update),
    2 deliberate merge conflicts on shared_config.py, and 2 deliberate failing-check PRs.
    """
    human = Principal("human:release-owner", "human")
    specs: list[ChangeSpec] = []
    # Wave layout across 30 minutes (0..1485s): 5 waves of 4 PRs arriving 15s apart per wave.
    plan: list[tuple[str, str, str, bool, str]] = [
        # Wave 1 (all valid; PR-01 updates shared_config.py so later conflicting PRs collide on real git merge)
        ("PR-01", "modules/shared_config.py", "RATE_LIMIT = 200\n", False, "valid"),
        ("PR-02", "modules/mod_01.py", "def compute() -> int:\n    return 11\n", True, "valid"),
        ("PR-03", "modules/mod_02.py", "def compute() -> int:\n    return 12\n", True, "valid"),
        ("PR-04", "modules/mod_03.py", "def compute() -> int:\n    return 13\n", True, "valid"),
        # Wave 2 (PR-06 is a deliberate failing check at slot 1 -> evicts and re-checks 2 trailing entries in K=4)
        ("PR-05", "modules/mod_04.py", "def compute() -> int:\n    return 14\n", True, "valid"),
        ("PR-06", "modules/mod_16.py", "def compute() -> int:\n    return -1  # deliberate failing check\n", True, "check_fail"),
        ("PR-07", "modules/mod_05.py", "def compute() -> int:\n    return 15\n", True, "valid"),
        ("PR-08", "modules/mod_06.py", "def compute() -> int:\n    return 16\n", True, "valid"),
        # Wave 3 (PR-10 is deliberate merge conflict #1 on shared_config.py)
        ("PR-09", "modules/mod_07.py", "def compute() -> int:\n    return 17\n", True, "valid"),
        ("PR-10", "modules/shared_config.py", "RATE_LIMIT = 300\n", False, "conflict"),
        ("PR-11", "modules/mod_08.py", "def compute() -> int:\n    return 18\n", True, "valid"),
        ("PR-12", "modules/mod_09.py", "def compute() -> int:\n    return 19\n", True, "valid"),
        # Wave 4 (PR-15 is deliberate failing check #2 at slot 2 -> 1 trailing re-check in K=4)
        ("PR-13", "modules/mod_10.py", "def compute() -> int:\n    return 20\n", True, "valid"),
        ("PR-14", "modules/mod_11.py", "def compute() -> int:\n    return 21\n", True, "valid"),
        ("PR-15", "modules/mod_17.py", "def compute() -> int:\n    return -9  # deliberate failing check\n", True, "check_fail"),
        ("PR-16", "modules/mod_12.py", "def compute() -> int:\n    return 22\n", True, "valid"),
        # Wave 5 (PR-18 is deliberate merge conflict #2 on shared_config.py)
        ("PR-17", "modules/mod_13.py", "def compute() -> int:\n    return 23\n", True, "valid"),
        ("PR-18", "modules/shared_config.py", "RATE_LIMIT = 400\n", False, "conflict"),
        ("PR-19", "modules/mod_14.py", "def compute() -> int:\n    return 24\n", True, "valid"),
        ("PR-20", "modules/mod_15.py", "def compute() -> int:\n    return 25\n", True, "valid"),
    ]
    for idx, (pr_id, path, content, disjoint, kind) in enumerate(plan):
        wave, slot = divmod(idx, 4)
        arrival_s = float(wave * 360 + slot * 10)
        specs.append(
            ChangeSpec(
                pr_id=pr_id,
                branch=f"agent/{pr_id.lower()}",
                arrival_s=arrival_s,
                target_path=path,
                new_content=content,
                pl003_disjoint=disjoint,
                expected_kind=kind,
                author=Principal(f"agent:worker-{(idx % 4) + 1:02d}", "agent"),
                approver=human,
            )
        )
    return specs


def _seed_bare_origin(root: Path, specs: list[ChangeSpec]) -> tuple[Path, str]:
    """Create a real local bare Git origin mirror and push all 20 agent branches."""
    bare = root / "origin.git"
    bare.mkdir(parents=True)
    _git(bare, "init", "--bare", "-b", "main")

    seed = root / "seed_clone"
    _git(root, "clone", str(bare), str(seed))
    (seed / "modules").mkdir()
    (seed / "checks").mkdir()
    (seed / "modules" / "__init__.py").write_text("", encoding="utf-8")
    (seed / "modules" / "shared_config.py").write_text("RATE_LIMIT = 100\n", encoding="utf-8")
    for mod_i in range(1, 18):
        (seed / "modules" / f"mod_{mod_i:02d}.py").write_text(f"def compute() -> int:\n    return {mod_i}\n", encoding="utf-8")
    (seed / "checks" / "run_checks.py").write_text(
        "import importlib, sys\n"
        "sys.path.insert(0, '.')\n"
        "from modules import shared_config\n"
        "assert shared_config.RATE_LIMIT > 0, 'invalid RATE_LIMIT'\n"
        "for i in range(1, 18):\n"
        "    mod = importlib.import_module(f'modules.mod_{i:02d}')\n"
        "    assert mod.compute() > 0, f'mod_{i:02d} returned non-positive'\n",
        encoding="utf-8",
    )
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "initial repository state")
    _git(seed, "push", "-u", "origin", "main")
    base_sha = _git(seed, "rev-parse", "HEAD").stdout.strip()

    for spec in specs:
        _git(seed, "checkout", "-B", spec.branch, base_sha)
        (seed / spec.target_path).write_text(spec.new_content, encoding="utf-8")
        _git(seed, "add", spec.target_path)
        _git(seed, "commit", "-m", f"{spec.pr_id}: update {spec.target_path}")
        _git(seed, "push", "origin", spec.branch)
    _git(seed, "checkout", "main")
    return bare, base_sha


def _clone_bare_mirror(src_bare: Path, dst_bare: Path) -> Path:
    _git(src_bare.parent, "clone", "--mirror", str(src_bare), str(dst_bare))
    return dst_bare


def _verify_14_day_survival(shipped_count: int) -> tuple[int, int]:
    """Run shipped changes through the 14-night observation window state machine."""
    survived = 0
    reverts = 0
    for idx in range(shipped_count):
        win = ObservationWindow(
            release_digest="sha256:" + hashlib.sha256(f"d1-{idx}".encode()).hexdigest(),
            prior_release_digest="sha256:" + hashlib.sha256(f"d0-{idx}".encode()).hexdigest(),
            rollback_rehearsal_receipt_id=f"rcp-rb-{idx:02d}",
            required_nights=14,
            attribution_threshold=0.95,
        )
        for night in range(1, 15):
            win.record_night(
                NightlyCycleObservation(
                    night_index=night,
                    service_date=f"2026-10-{17 + night:02d}",
                    attributed_events=50,
                    total_events=50,
                )
            )
        if win.state == ObservationState.VALIDATED:
            survived += 1
        else:
            reverts += 1
    return survived, reverts


def _build_scorecard(
    *,
    arm: str,
    specs: list[ChangeSpec],
    shipped: int,
    conflicts: int,
    disjoint_conflicts: int,
    check_fails: int,
    total_gates: int,
    wasted_gates: int,
    rebases: int,
    waits: list[float],
    storm_recovery_min_per_wasted_gate: float,
) -> DeliveryScorecard:
    survived, reverts = _verify_14_day_survival(shipped)
    disjoint_total = sum(1 for s in specs if s.pl003_disjoint)
    human_total_min = shipped * 0.75 + (conflicts + check_fails) * 1.50 + wasted_gates * storm_recovery_min_per_wasted_gate
    return DeliveryScorecard(
        arm=arm,
        submitted_prs=len(specs),
        outcomes_shipped=shipped,
        outcomes_survived_14d=survived,
        reverts=reverts,
        rejected_conflicts=conflicts,
        rejected_check_failures=check_fails,
        total_gate_runs=total_gates,
        wasted_gate_runs=wasted_gates,
        wasted_gate_ratio=round(wasted_gates / total_gates, 4) if total_gates else 0.0,
        rebases_or_rebuilds=rebases,
        p50_wait_s=_nearest_rank(waits, 0.50),
        p95_wait_s=_nearest_rank(waits, 0.95),
        human_minutes_per_outcome=round(human_total_min / shipped, 4) if shipped else 0.0,
        pl003_disjoint_conflict_rate=round(disjoint_conflicts / disjoint_total, 4) if disjoint_total else 0.0,
    )


def _run_naive_rebase_arm(bare_origin: Path, work_dir: Path, specs: list[ChangeSpec]) -> DeliveryScorecard:
    """Replay naive eager client-rebase loop over real Git subprocesses on a continuous clock."""
    work_dir.mkdir(parents=True, exist_ok=True)
    repo = work_dir / "naive_client"
    _git(work_dir, "clone", str(bare_origin), str(repo))
    check_digest = _check_digest_for(repo)

    shipped = conflicts = disjoint_conflicts = check_fails = total_gates = wasted_gates = rebases = 0
    waits: list[float] = []
    remaining = list(specs)
    attempt_start: dict[str, float] = {p.pr_id: p.arrival_s for p in remaining}

    while remaining:
        # Next PR to finish its gate run reaches main first.
        remaining.sort(key=lambda p: (attempt_start[p.pr_id], p.arrival_s))
        pr = remaining.pop(0)
        start_s = attempt_start[pr.pr_id]
        finish_s = start_s + GATE_SERVICE_S

        _git(repo, "fetch", "origin")
        _git(repo, "checkout", "-B", f"work/{pr.pr_id.lower()}", f"origin/{pr.branch}")
        rebases += 1
        rb = _git(repo, "rebase", "origin/main", check=False)
        if rb.returncode != 0:
            _git(repo, "rebase", "--abort", check=False)
            conflicts += 1
            disjoint_conflicts += int(pr.pl003_disjoint)
            waits.append(round(max(0.0, start_s - pr.arrival_s), 2))
            continue

        head_sha = _git(repo, "rev-parse", "HEAD").stdout.strip()
        total_gates += 1
        passed, receipt = _run_repo_checks(repo, revision=head_sha, receipt_id=f"rcp-naive-{total_gates:03d}")
        if not passed:
            check_fails += 1
            waits.append(round(max(0.0, start_s - pr.arrival_s), 2))
            continue

        enforce_advance_policy(pr=pr, candidate_head_sha=head_sha, receipt=receipt, expected_check_digest=check_digest)
        _git(repo, "push", "origin", "HEAD:refs/heads/main")
        shipped += 1
        waits.append(round(max(0.0, start_s - pr.arrival_s), 2))

        # Advancing main invalidates every PR already in-flight before finish_s, forcing rebase + re-gate.
        for other in remaining:
            if attempt_start[other.pr_id] < finish_s:
                total_gates += 1
                wasted_gates += 1
                rebases += 1
                attempt_start[other.pr_id] = finish_s

    return _build_scorecard(
        arm="naive_rebase_loop",
        specs=specs,
        shipped=shipped,
        conflicts=conflicts,
        disjoint_conflicts=disjoint_conflicts,
        check_fails=check_fails,
        total_gates=total_gates,
        wasted_gates=wasted_gates,
        rebases=rebases,
        waits=waits,
        storm_recovery_min_per_wasted_gate=0.50,
    )


def _run_speculative_k4_arm(bare_origin: Path, work_dir: Path, specs: list[ChangeSpec]) -> DeliveryScorecard:
    """Replay exact-head speculative merge queue (K=4) over real Git subprocesses."""
    work_dir.mkdir(parents=True, exist_ok=True)
    repo = work_dir / "spec_server"
    _git(work_dir, "clone", str(bare_origin), str(repo))
    check_digest = _check_digest_for(repo)

    shipped = conflicts = disjoint_conflicts = check_fails = total_gates = wasted_gates = rebases = 0
    waits: list[float] = []
    slot_free_s = 0.0

    for wave_idx in range(0, len(specs), SPECULATIVE_DEPTH_K):
        pending = list(specs[wave_idx : wave_idx + SPECULATIVE_DEPTH_K])
        start_map: dict[str, float] = {p.pr_id: max(slot_free_s, p.arrival_s) for p in pending}
        while pending:
            _git(repo, "fetch", "origin")
            base_head = _git(repo, "rev-parse", "origin/main").stdout.strip()
            _git(repo, "checkout", "--detach", base_head)

            # Build speculative chain H_0..H_{k-1}; evict real Git conflicts before spending gate runs.
            speculative_entries: list[tuple[ChangeSpec, str, bool, VerificationReceipt, float]] = []
            for pr in pending:
                rebases += 1
                m = _git(repo, "merge", "--no-ff", "--no-edit", f"origin/{pr.branch}", check=False)
                if m.returncode != 0:
                    _git(repo, "merge", "--abort", check=False)
                    conflicts += 1
                    disjoint_conflicts += int(pr.pl003_disjoint)
                    waits.append(round(max(0.0, start_map[pr.pr_id] - pr.arrival_s), 2))
                    continue
                cand_sha = _git(repo, "rev-parse", "HEAD").stdout.strip()
                total_gates += 1
                passed, receipt = _run_repo_checks(repo, revision=cand_sha, receipt_id=f"rcp-spec-{total_gates:03d}")
                speculative_entries.append((pr, cand_sha, passed, receipt, start_map[pr.pr_id]))

            # Commit speculative prefix in exact order until first failing check; re-queue trailing entries.
            next_pending: list[ChangeSpec] = []
            evicted = False
            evict_finish_s = 0.0
            last_finish_s = slot_free_s
            for pr, cand_sha, passed, receipt, run_start_s in speculative_entries:
                run_finish_s = run_start_s + GATE_SERVICE_S
                last_finish_s = max(last_finish_s, run_finish_s)
                if evicted:
                    wasted_gates += 1
                    start_map[pr.pr_id] = max(evict_finish_s, pr.arrival_s)
                    next_pending.append(pr)
                    continue
                if not passed:
                    check_fails += 1
                    waits.append(round(max(0.0, run_start_s - pr.arrival_s), 2))
                    evicted = True
                    evict_finish_s = run_finish_s
                    continue
                enforce_advance_policy(pr=pr, candidate_head_sha=cand_sha, receipt=receipt, expected_check_digest=check_digest)
                _git(repo, "push", "origin", f"{cand_sha}:refs/heads/main")
                shipped += 1
                waits.append(round(max(0.0, run_start_s - pr.arrival_s), 2))

            slot_free_s = max(slot_free_s, evict_finish_s if evicted else last_finish_s)
            pending = next_pending

    return _build_scorecard(
        arm="speculative_merge_queue_k4",
        specs=specs,
        shipped=shipped,
        conflicts=conflicts,
        disjoint_conflicts=disjoint_conflicts,
        check_fails=check_fails,
        total_gates=total_gates,
        wasted_gates=wasted_gates,
        rebases=rebases,
        waits=waits,
        storm_recovery_min_per_wasted_gate=0.0,
    )


def _audit_principal_and_receipt_controls(bare_origin: Path, work_dir: Path, base_sha: str, sample_pr: ChangeSpec) -> dict[str, int]:
    """Run explicit negative controls proving non-approving agent & stale-head enforcement."""
    work_dir.mkdir(parents=True, exist_ok=True)
    repo = work_dir / "policy_audit"
    _git(work_dir, "clone", str(bare_origin), str(repo))
    check_digest = _check_digest_for(repo)
    _, good_receipt = _run_repo_checks(repo, revision=base_sha, receipt_id="rcp-audit-1")

    blocked_agent_approver = 0
    blocked_self_approval = 0
    blocked_stale_head = 0

    # 1. Non-approving agent principal attempting to approve another agent's PR.
    try:
        bad_agent_pr = ChangeSpec(**{**asdict(sample_pr), "approver": Principal("agent:reviewer-02", "agent")})
        enforce_advance_policy(pr=bad_agent_pr, candidate_head_sha=base_sha, receipt=good_receipt, expected_check_digest=check_digest)
    except ForgePolicyError:
        blocked_agent_approver += 1

    # 2. Author == approver self-approval attempt (even if human role).
    try:
        self_pr = ChangeSpec(
            **{**asdict(sample_pr), "author": Principal("human:owner", "human"), "approver": Principal("human:owner", "human")}
        )
        enforce_advance_policy(pr=self_pr, candidate_head_sha=base_sha, receipt=good_receipt, expected_check_digest=check_digest)
    except ForgePolicyError:
        blocked_self_approval += 1

    # 3. Stale-head check receipt attempting to advance a moved candidate HEAD.
    try:
        enforce_advance_policy(
            pr=sample_pr,
            candidate_head_sha="deadbeef" * 5,
            receipt=good_receipt,
            expected_check_digest=check_digest,
        )
    except ForgePolicyError:
        blocked_stale_head += 1

    return {
        "non_approving_agent_blocks": blocked_agent_approver,
        "self_approval_blocks": blocked_self_approval,
        "stale_head_receipt_blocks": blocked_stale_head,
    }


def run_forge_lab() -> dict[str, Any]:
    """Execute the full 20-PR local bare-Git forge lab and return deterministic JSON output."""
    specs = build_change_specs()
    with tempfile.TemporaryDirectory(prefix="w17-forge-lab-") as tmp:
        root = Path(tmp)
        seed_bare, base_sha = _seed_bare_origin(root, specs)
        naive_bare = _clone_bare_mirror(seed_bare, root / "origin-naive.git")
        spec_bare = _clone_bare_mirror(seed_bare, root / "origin-spec.git")

        naive_card = _run_naive_rebase_arm(naive_bare, root / "work-naive", specs)
        spec_card = _run_speculative_k4_arm(spec_bare, root / "work-spec", specs)
        policy_audit = _audit_principal_and_receipt_controls(seed_bare, root / "work-audit", base_sha, specs[0])

    return {
        "lab_id": "ch12-agent-native-forge-lab-v1",
        "window_minutes": 30,
        "submitted_prs": len(specs),
        "speculative_depth_k": SPECULATIVE_DEPTH_K,
        "policy_controls_verified": policy_audit,
        "scorecard_14d": {
            "outcomes_shipped": spec_card.outcomes_shipped,
            "outcomes_survived_14d": spec_card.outcomes_survived_14d,
            "reverts": spec_card.reverts,
            "wasted_gate_runs": spec_card.wasted_gate_runs,
            "wasted_gate_ratio": spec_card.wasted_gate_ratio,
            "p50_wait_s": spec_card.p50_wait_s,
            "p95_wait_s": spec_card.p95_wait_s,
            "human_minutes_per_outcome": spec_card.human_minutes_per_outcome,
            "pl003_disjoint_conflict_rate": spec_card.pl003_disjoint_conflict_rate,
        },
        "arms": {
            "speculative_merge_queue_k4": spec_card.to_dict(),
            "naive_rebase_loop": naive_card.to_dict(),
        },
        "deltas_speculative_minus_naive": {
            "wasted_gate_runs": spec_card.wasted_gate_runs - naive_card.wasted_gate_runs,
            "wasted_gate_ratio": round(spec_card.wasted_gate_ratio - naive_card.wasted_gate_ratio, 4),
            "p50_wait_s": round(spec_card.p50_wait_s - naive_card.p50_wait_s, 2),
            "p95_wait_s": round(spec_card.p95_wait_s - naive_card.p95_wait_s, 2),
            "human_minutes_per_outcome": round(spec_card.human_minutes_per_outcome - naive_card.human_minutes_per_outcome, 4),
        },
    }


def main() -> int:
    print(json.dumps(run_forge_lab(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
