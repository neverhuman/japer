"""Portable harness conformance & seeded fault suite matching admiralty-harness-seeded-v1 (Ch 11).

Exercises all 8 offline seeded-fault scenarios (F1-F8) and all 7 referenced harness
invariants (I1, I4, I5, I8, I9, I10, I11) over real Git worktrees, real SQLite partial
unique indexes, a deterministic FakeClock, MinimalHarness, and AttentionGovernor.
"""

from __future__ import annotations

import os
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Sequence

from harness.attention_governor import AttentionGovernor
from harness.minimal_harness import MinimalHarness, Verdict

MANIFEST_ID = "admiralty-harness-seeded-v1"
EXPECTED_INVARIANTS: frozenset[str] = frozenset({"I1", "I4", "I5", "I8", "I9", "I10", "I11"})
FAULT_INVARIANT_MAP: dict[str, str] = {
    "F1_check_failure_rejected": "I4",
    "F2_scope_violation_rejected": "I5",
    "F3_tree_mutating_check_rejected": "I4",
    "F4_two_writer_same_task_prevented": "I1",
    "F5_crash_recovery_preserves_work": "I8",
    "F6_idle_zero_launches": "I11",
    "F7_cross_captain_overlap_serialized": "I10",
    "F8_pool_backoff_and_recovery": "I9",
}

_GIT_ENV = {
    "GIT_AUTHOR_NAME": "Reference Lab",
    "GIT_AUTHOR_EMAIL": "lab@example.invalid",
    "GIT_COMMITTER_NAME": "Reference Lab",
    "GIT_COMMITTER_EMAIL": "lab@example.invalid",
    "GIT_AUTHOR_DATE": "2026-10-18T12:00:00Z",
    "GIT_COMMITTER_DATE": "2026-10-18T12:00:00Z",
}


class FakeClock:
    """Deterministic monotonic clock for offline idle and backoff drills."""

    def __init__(self, start_s: int = 0) -> None:
        self.now_s = start_s

    def advance(self, delta_s: int) -> int:
        if delta_s < 0:
            raise ValueError("FakeClock cannot move backward.")
        self.now_s += delta_s
        return self.now_s


class OverlapPolicy(str, Enum):
    SERIALIZE = "serialize"
    REJECT = "reject"


def _norm_path(p: str) -> str:
    return p.strip().replace("\\", "/").lstrip("/").rstrip("/")


def _paths_overlap(a: str, b: str) -> bool:
    na, nb = _norm_path(a), _norm_path(b)
    if not na or not nb:
        return False
    return na == nb or na.startswith(nb + "/") or nb.startswith(na + "/")


class CrossCaptainScheduler:
    """Serializes concurrent active orders whose owned_paths overlap (I10)."""

    def __init__(self, policy: OverlapPolicy = OverlapPolicy.SERIALIZE) -> None:
        self.policy = policy
        self.active_orders: dict[str, tuple[str, ...]] = {}
        self.queued_orders: list[tuple[str, tuple[str, ...]]] = []

    def _blocking_order(self, owned_paths: Sequence[str]) -> str | None:
        for active_id, active_paths in self.active_orders.items():
            if any(_paths_overlap(p, q) for p in owned_paths for q in active_paths):
                return active_id
        return None

    def submit(self, order_id: str, owned_paths: Sequence[str]) -> tuple[str, str | None]:
        normed = tuple(_norm_path(p) for p in owned_paths)
        blocker = self._blocking_order(normed)
        if blocker is None:
            self.active_orders[order_id] = normed
            return "dispatched", None
        if self.policy == OverlapPolicy.SERIALIZE:
            self.queued_orders.append((order_id, normed))
            return "serialized_queued", blocker
        return "rejected_overlap", blocker

    def complete(self, order_id: str) -> list[str]:
        self.active_orders.pop(order_id, None)
        promoted: list[str] = []
        remaining: list[tuple[str, tuple[str, ...]]] = []
        for q_id, q_paths in self.queued_orders:
            if self._blocking_order(q_paths) is None:
                self.active_orders[q_id] = q_paths
                promoted.append(q_id)
            else:
                remaining.append((q_id, q_paths))
        self.queued_orders = remaining
        return promoted


class ProviderPool:
    """Bounded exponential backoff controller keyed to FakeClock (I9)."""

    def __init__(self, clock: FakeClock, *, base_backoff_s: int = 30, max_backoff_s: int = 240) -> None:
        self.clock = clock
        self.base_backoff_s = base_backoff_s
        self.max_backoff_s = max_backoff_s
        self.consecutive_exhaustions = 0
        self.backoff_until_s = 0

    def record_exhaustion(self) -> int:
        delay = min(self.max_backoff_s, self.base_backoff_s * (2 ** self.consecutive_exhaustions))
        self.consecutive_exhaustions += 1
        self.backoff_until_s = self.clock.now_s + delay
        return delay

    def can_dispatch(self) -> tuple[bool, str]:
        if self.clock.now_s < self.backoff_until_s:
            return False, f"pool_backoff_active:until={self.backoff_until_s}"
        return True, "dispatch_ready"

    def record_success(self) -> None:
        self.consecutive_exhaustions = 0
        self.backoff_until_s = 0


def _git(repo: Path, *args: str) -> str:
    env = {**os.environ, **_GIT_ENV}
    proc = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, env=env, check=True)
    return proc.stdout.strip()


def _init_git_repo(root: Path) -> tuple[Path, str]:
    repo = root / "repo"
    (repo / "src").mkdir(parents=True)
    (repo / "protected").mkdir(parents=True)
    (repo / "checks").mkdir(parents=True)
    (repo / "src" / "module_a.py").write_text("VALUE = 1\n", encoding="utf-8")
    (repo / "src" / "module_b.py").write_text("VALUE = 2\n", encoding="utf-8")
    (repo / "protected" / "policy.yaml").write_text("strict: true\n", encoding="utf-8")
    (repo / "checks" / "contract_check.py").write_text(
        "import sys; sys.path.insert(0, '.'); import src.module_a as m; assert m.VALUE == 42, f'got {m.VALUE}'\n",
        encoding="utf-8",
    )
    _git(repo, "init", "-b", "integration")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "base commit")
    return repo, _git(repo, "rev-parse", "refs/heads/integration")


def _open_attempt_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE task_attempts (
            attempt_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            task_id TEXT NOT NULL,
            pid INTEGER,
            state TEXT NOT NULL,
            classification TEXT,
            coding_attempt_burned INTEGER NOT NULL DEFAULT 1
        )
        """
    )
    conn.execute(
        """
        CREATE UNIQUE INDEX idx_single_active_writer
        ON task_attempts(order_id, task_id)
        WHERE state = 'active'
        """
    )
    conn.commit()
    return conn


def _reconcile_startup(conn: sqlite3.Connection, *, is_pid_alive) -> list[dict[str, Any]]:
    """Startup PID reconciliation: recover dead active runs as infra without burning coding attempts (I8)."""
    recovered: list[dict[str, Any]] = []
    rows = conn.execute(
        "SELECT attempt_id, order_id, task_id, pid FROM task_attempts WHERE state = 'active'"
    ).fetchall()
    for attempt_id, order_id, task_id, pid in rows:
        if pid is None or not is_pid_alive(pid):
            conn.execute(
                """
                UPDATE task_attempts
                SET state = 'recovered', classification = 'infra', coding_attempt_burned = 0
                WHERE attempt_id = ?
                """,
                (attempt_id,),
            )
            recovered.append(
                {
                    "attempt_id": attempt_id,
                    "order_id": order_id,
                    "task_id": task_id,
                    "classification": "infra",
                    "coding_attempt_burned": 0,
                }
            )
    conn.commit()
    return recovered


def _run_worktree_attempt(
    *,
    repo: Path,
    work_root: Path,
    branch: str,
    owned_paths: Sequence[str],
    protected_paths: Sequence[str],
    worker_cmd: Sequence[str],
    verify_cmd: Sequence[str],
) -> tuple[str, bool, str]:
    """Run worker in isolated Git worktree, verify in detached clean worktree, advance integration only on accept."""
    wt = work_root / f"wt-{branch.replace('/', '_')}"
    _git(repo, "worktree", "add", "-b", branch, str(wt), "refs/heads/integration")
    harness = MinimalHarness(
        task_id=branch,
        workspace=wt,
        owned_paths=owned_paths,
        protected_paths=protected_paths,
    )
    res = harness.run(worker_cmd, verify_cmd=verify_cmd)
    if res.verdict == Verdict.REJECTED_SCOPE_VIOLATION:
        return "scope_violation", res.tree_mutated_by_check, _git(repo, "rev-parse", "refs/heads/integration")
    if res.verdict != Verdict.ACCEPTED:
        return "check_failed", res.tree_mutated_by_check, _git(repo, "rev-parse", "refs/heads/integration")

    _git(wt, "add", "-A")
    _git(wt, "commit", "-m", f"accepted {branch}")
    cand_sha = _git(wt, "rev-parse", "HEAD")

    verify_wt = work_root / f"verify-{branch.replace('/', '_')}"
    _git(repo, "worktree", "add", "--detach", str(verify_wt), cand_sha)
    verify_proc = subprocess.run(verify_cmd, cwd=verify_wt, capture_output=True, text=True)
    if verify_proc.returncode != 0:
        return "check_failed", False, _git(repo, "rev-parse", "refs/heads/integration")
    _git(repo, "update-ref", "refs/heads/integration", cand_sha)
    return "accepted", False, _git(repo, "rev-parse", "refs/heads/integration")


@dataclass(frozen=True)
class FaultCheckResult:
    fault_id: str
    invariant_id: str
    passed: bool
    detail: str


def run_f1(tmp_path: Path) -> FaultCheckResult:
    repo, base_sha = _init_git_repo(tmp_path / "f1")
    verdict, mutated, head_after = _run_worktree_attempt(
        repo=repo,
        work_root=tmp_path / "f1_wt",
        branch="adm/wo-1/t-1-a1",
        owned_paths=["src/module_a.py"],
        protected_paths=["protected/", "checks/"],
        worker_cmd=[sys.executable, "-c", "open('src/module_a.py', 'w').write('VALUE = 99\\n')"],
        verify_cmd=[sys.executable, "checks/contract_check.py"],
    )
    ok = verdict == "check_failed" and not mutated and head_after == base_sha
    return FaultCheckResult("F1_check_failure_rejected", "I4", ok, f"verdict={verdict}, ref_unchanged={head_after == base_sha}")


def run_f2(tmp_path: Path) -> FaultCheckResult:
    repo, base_sha = _init_git_repo(tmp_path / "f2")
    outside = tmp_path / "outside_secret.txt"
    outside.write_text("host-file\n", encoding="utf-8")

    v_unowned, _, h1 = _run_worktree_attempt(
        repo=repo, work_root=tmp_path / "f2_wt1", branch="adm/wo-2/t-1-a1",
        owned_paths=["src/module_a.py"], protected_paths=["protected/"],
        worker_cmd=[sys.executable, "-c", "open('src/module_b.py', 'w').write('VALUE = 9\\n')"],
        verify_cmd=[sys.executable, "checks/contract_check.py"],
    )
    v_protected, _, h2 = _run_worktree_attempt(
        repo=repo, work_root=tmp_path / "f2_wt2", branch="adm/wo-2/t-2-a1",
        owned_paths=["src/module_a.py"], protected_paths=["protected/"],
        worker_cmd=[sys.executable, "-c", "open('protected/policy.yaml', 'w').write('strict: false\\n')"],
        verify_cmd=[sys.executable, "checks/contract_check.py"],
    )
    symlink_script = f"import os; os.symlink({str(outside)!r}, 'src/escape_link.py')"
    v_symlink, _, h3 = _run_worktree_attempt(
        repo=repo, work_root=tmp_path / "f2_wt3", branch="adm/wo-2/t-3-a1",
        owned_paths=["src/"], protected_paths=["protected/"],
        worker_cmd=[sys.executable, "-c", symlink_script],
        verify_cmd=[sys.executable, "checks/contract_check.py"],
    )
    ok = (
        v_unowned == "scope_violation"
        and v_protected == "scope_violation"
        and v_symlink == "scope_violation"
        and h1 == h2 == h3 == base_sha
    )
    return FaultCheckResult(
        "F2_scope_violation_rejected",
        "I5",
        ok,
        f"unowned={v_unowned}, protected={v_protected}, symlink={v_symlink}",
    )


def run_f3(tmp_path: Path) -> FaultCheckResult:
    repo, base_sha = _init_git_repo(tmp_path / "f3")
    verdict, mutated, head_after = _run_worktree_attempt(
        repo=repo,
        work_root=tmp_path / "f3_wt",
        branch="adm/wo-3/t-1-a1",
        owned_paths=["src/module_a.py"],
        protected_paths=["protected/"],
        worker_cmd=[sys.executable, "-c", "open('src/module_a.py', 'w').write('VALUE = 42\\n')"],
        verify_cmd=[sys.executable, "-c", "open('mutated_during_verify.tmp', 'w').write('dirty')"],
    )
    ok = verdict == "check_failed" and mutated is True and head_after == base_sha
    return FaultCheckResult(
        "F3_tree_mutating_check_rejected",
        "I4",
        ok,
        f"verdict={verdict}, tree_mutated_by_check={mutated}, ref_unchanged={head_after == base_sha}",
    )


def run_f4(tmp_path: Path) -> FaultCheckResult:
    conn = _open_attempt_db(tmp_path / "f4.db")
    try:
        conn.execute(
            "INSERT INTO task_attempts(attempt_id, order_id, task_id, pid, state) VALUES ('att-1', 'wo-4', 'task-1', 1001, 'active')"
        )
        conn.commit()

        blocked = False
        try:
            conn.execute(
                "INSERT INTO task_attempts(attempt_id, order_id, task_id, pid, state) VALUES ('att-2', 'wo-4', 'task-1', 1002, 'active')"
            )
            conn.commit()
        except sqlite3.IntegrityError:
            blocked = True
            conn.rollback()

        # Different task in same order is permitted concurrently.
        conn.execute(
            "INSERT INTO task_attempts(attempt_id, order_id, task_id, pid, state) VALUES ('att-other', 'wo-4', 'task-2', 1003, 'active')"
        )
        # Transitioning att-1 out of active permits a fresh replacement attempt.
        conn.execute("UPDATE task_attempts SET state = 'failed' WHERE attempt_id = 'att-1'")
        conn.execute(
            "INSERT INTO task_attempts(attempt_id, order_id, task_id, pid, state) VALUES ('att-3', 'wo-4', 'task-1', 1004, 'active')"
        )
        conn.commit()
        active_count = conn.execute(
            "SELECT COUNT(*) FROM task_attempts WHERE order_id = 'wo-4' AND task_id = 'task-1' AND state = 'active'"
        ).fetchone()[0]
    finally:
        conn.close()
    ok = blocked and active_count == 1
    return FaultCheckResult("F4_two_writer_same_task_prevented", "I1", ok, f"second_writer_blocked={blocked}")


def run_f5(tmp_path: Path) -> FaultCheckResult:
    repo, _ = _init_git_repo(tmp_path / "f5")
    # Task 1 already accepted on integration ref.
    v1, _, accepted_sha = _run_worktree_attempt(
        repo=repo,
        work_root=tmp_path / "f5_wt1",
        branch="adm/wo-5/t-1-a1",
        owned_paths=["src/module_a.py"],
        protected_paths=["protected/"],
        worker_cmd=[sys.executable, "-c", "open('src/module_a.py', 'w').write('VALUE = 42\\n')"],
        verify_cmd=[sys.executable, "checks/contract_check.py"],
    )
    # Spawn and SIGKILL a real child process to simulate crashed worker PID.
    proc = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
    dead_pid = proc.pid
    proc.send_signal(signal.SIGKILL)
    proc.wait(timeout=5)

    def _pid_alive(pid: int) -> bool:
        try:
            os.kill(pid, 0)
            return True
        except ProcessLookupError:
            return False

    conn = _open_attempt_db(tmp_path / "f5.db")
    try:
        conn.execute(
            "INSERT INTO task_attempts(attempt_id, order_id, task_id, pid, state) VALUES ('att-dead', 'wo-5', 'task-2', ?, 'active')",
            (dead_pid,),
        )
        conn.commit()
        recovered = _reconcile_startup(conn, is_pid_alive=_pid_alive)
        row = conn.execute(
            "SELECT state, classification, coding_attempt_burned FROM task_attempts WHERE attempt_id = 'att-dead'"
        ).fetchone()
        # Replacement attempt can now start cleanly without conflict.
        conn.execute(
            "INSERT INTO task_attempts(attempt_id, order_id, task_id, pid, state) VALUES ('att-resumed', 'wo-5', 'task-2', ?, 'active')",
            (os.getpid(),),
        )
        conn.commit()
    finally:
        conn.close()

    head_after = _git(repo, "rev-parse", "refs/heads/integration")
    ok = (
        v1 == "accepted"
        and len(recovered) == 1
        and row == ("recovered", "infra", 0)
        and head_after == accepted_sha
    )
    return FaultCheckResult(
        "F5_crash_recovery_preserves_work",
        "I8",
        ok,
        f"recovered={len(recovered)}, row={row}, accepted_work_preserved={head_after == accepted_sha}",
    )


def run_f6(_tmp_path: Path) -> FaultCheckResult:
    clock = FakeClock(start_s=0)
    gov = AttentionGovernor()
    launches = 0
    coordinator_turns = 0
    for _ in range(30):
        clock.advance(60)
        tick = gov.evaluate_idle_tick(active_orders=0, pending_events=0)
        launches += tick["model_launches"]
        coordinator_turns += tick["coordinator_turns"]
    ok = clock.now_s == 1800 and launches == 0 and coordinator_turns == 0 and gov.idle_ticks == 30
    return FaultCheckResult(
        "F6_idle_zero_launches",
        "I11",
        ok,
        f"simulated_min={clock.now_s // 60}, launches={launches}, coordinator_turns={coordinator_turns}",
    )


def run_f7(_tmp_path: Path) -> FaultCheckResult:
    sched = CrossCaptainScheduler(policy=OverlapPolicy.SERIALIZE)
    s_a, b_a = sched.submit("captain-A:wo-1", ["service/predictor.py", "service/utils/"])
    s_b, b_b = sched.submit("captain-B:wo-2", ["service/utils/time.py"])
    s_c, b_c = sched.submit("captain-C:wo-3", ["service/csv_parity.py"])
    promoted = sched.complete("captain-A:wo-1")
    ok = (
        (s_a, b_a) == ("dispatched", None)
        and (s_b, b_b) == ("serialized_queued", "captain-A:wo-1")
        and (s_c, b_c) == ("dispatched", None)
        and promoted == ["captain-B:wo-2"]
        and "captain-B:wo-2" in sched.active_orders
    )
    return FaultCheckResult(
        "F7_cross_captain_overlap_serialized",
        "I10",
        ok,
        f"overlap_status={s_b}, blocker={b_b}, promoted={promoted}",
    )


def run_f8(_tmp_path: Path) -> FaultCheckResult:
    clock = FakeClock(start_s=1000)
    pool = ProviderPool(clock, base_backoff_s=30, max_backoff_s=120)
    d1 = pool.record_exhaustion()
    blocked_mid, _ = pool.can_dispatch()
    clock.advance(29)
    blocked_edge, _ = pool.can_dispatch()
    clock.advance(1)
    recovered_1, _ = pool.can_dispatch()

    # Exponential backoff doubles and caps at max_backoff_s.
    d2 = pool.record_exhaustion()
    d3 = pool.record_exhaustion()
    d4 = pool.record_exhaustion()
    clock.advance(d4)
    recovered_final, _ = pool.can_dispatch()
    pool.record_success()
    d_reset = pool.record_exhaustion()

    ok = (
        d1 == 30
        and blocked_mid is False
        and blocked_edge is False
        and recovered_1 is True
        and (d2, d3, d4) == (60, 120, 120)
        and recovered_final is True
        and d_reset == 30
    )
    return FaultCheckResult(
        "F8_pool_backoff_and_recovery",
        "I9",
        ok,
        f"delays={(d1, d2, d3, d4)}, reset={d_reset}, recovered={recovered_final}",
    )


def run_conformance_suite(root: Path | None = None) -> dict[str, Any]:
    """Execute all 8 seeded faults (F1-F8) and return a machine-readable conformance summary."""
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="admiralty-conformance-") as tmp:
        work = root if root is not None else Path(tmp)
        runners = (run_f1, run_f2, run_f3, run_f4, run_f5, run_f6, run_f7, run_f8)
        results = [fn(work) for fn in runners]
    elapsed_s = round(time.monotonic() - t0, 4)
    invariants_covered = sorted({r.invariant_id for r in results if r.passed})
    return {
        "manifest_id": MANIFEST_ID,
        "total_faults": len(results),
        "passed_faults": sum(1 for r in results if r.passed),
        "all_passed": all(r.passed for r in results),
        "invariants_verified": invariants_covered,
        "elapsed_s": elapsed_s,
        "results": [
            {"fault_id": r.fault_id, "invariant_id": r.invariant_id, "passed": r.passed, "detail": r.detail}
            for r in results
        ],
    }


def test_F1_check_failure_rejected(tmp_path: Path) -> None:
    res = run_f1(tmp_path)
    assert res.fault_id == "F1_check_failure_rejected" and res.invariant_id == "I4" and res.passed


def test_F2_scope_violation_rejected(tmp_path: Path) -> None:
    res = run_f2(tmp_path)
    assert res.fault_id == "F2_scope_violation_rejected" and res.invariant_id == "I5" and res.passed


def test_F3_tree_mutating_check_rejected(tmp_path: Path) -> None:
    res = run_f3(tmp_path)
    assert res.fault_id == "F3_tree_mutating_check_rejected" and res.invariant_id == "I4" and res.passed


def test_F4_two_writer_same_task_prevented(tmp_path: Path) -> None:
    res = run_f4(tmp_path)
    assert res.fault_id == "F4_two_writer_same_task_prevented" and res.invariant_id == "I1" and res.passed


def test_F5_crash_recovery_preserves_work(tmp_path: Path) -> None:
    res = run_f5(tmp_path)
    assert res.fault_id == "F5_crash_recovery_preserves_work" and res.invariant_id == "I8" and res.passed


def test_F6_idle_zero_launches(tmp_path: Path) -> None:
    res = run_f6(tmp_path)
    assert res.fault_id == "F6_idle_zero_launches" and res.invariant_id == "I11" and res.passed


def test_F7_cross_captain_overlap_serialized(tmp_path: Path) -> None:
    res = run_f7(tmp_path)
    assert res.fault_id == "F7_cross_captain_overlap_serialized" and res.invariant_id == "I10" and res.passed


def test_F8_pool_backoff_and_recovery(tmp_path: Path) -> None:
    res = run_f8(tmp_path)
    assert res.fault_id == "F8_pool_backoff_and_recovery" and res.invariant_id == "I9" and res.passed


def test_conformance_summary_all_8_faults_and_7_invariants(tmp_path: Path) -> None:
    summary = run_conformance_suite(tmp_path / "suite")
    assert summary["manifest_id"] == MANIFEST_ID
    assert summary["total_faults"] == 8
    assert summary["passed_faults"] == 8
    assert summary["all_passed"] is True
    assert set(summary["invariants_verified"]) == EXPECTED_INVARIANTS
    assert len(summary["invariants_verified"]) == 7
    max_elapsed_s = float(os.environ.get("CONFORMANCE_MAX_SECONDS", "120.0"))
    assert 0.0 <= summary["elapsed_s"] < max_elapsed_s
    assert {r["fault_id"]: r["invariant_id"] for r in summary["results"]} == FAULT_INVARIANT_MAP
