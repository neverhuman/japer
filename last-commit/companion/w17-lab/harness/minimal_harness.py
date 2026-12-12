"""Minimal portable coding-agent wrapper harness with 3 deterministic interlocks (Ch 9)."""

from __future__ import annotations

import argparse, hashlib, json, os, re, shlex, shutil, subprocess, sys, tempfile
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Sequence

_IGNORED = frozenset({".git", "__pycache__", ".pytest_cache"})
_HOME_RE = re.compile(
    r"(?<![A-Za-z0-9.-])(?:" + "/" + "home" + "/" + "|" + "/" + "Users" + "/"
    + "|" + "C:\\\\" + "Users" + "\\\\" + r")[A-Za-z0-9_.-]+(?:[/\\][^\s\"',}\]]+)*", re.I,
)
_SECRET_RES = (
    ("BEARER", re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{4,}", re.I)),
    ("API_KEY", re.compile(r"\b[A-Za-z0-9_]*API_KEY\s*[=:]\s*['\"]?[^\s'\",;}\]]+['\"]?", re.I)),
    ("TOKEN", re.compile(r"\b[A-Za-z0-9_]*TOKEN\s*[=:]\s*['\"]?[^\s'\",;}\]]+['\"]?", re.I)),
    ("SECRET", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{8,})\b")),
)


class Verdict(str, Enum):
    ACCEPTED = "accepted"
    REJECTED_CHECK_FAILED = "rejected_check_failed"
    REJECTED_SCOPE_VIOLATION = "rejected_scope_violation"
    REJECTED_UNTOUCHED_STUB = "rejected_untouched_stub"
    HALTED_INFRA = "halted_infra"


@dataclass(frozen=True)
class InterlockDecision:
    interlock: str
    allowed: bool
    reason: str
    target: str = ""


@dataclass(frozen=True)
class HarnessResult:
    task_id: str
    worker_exit_code: int | None
    verdict: Verdict
    attempt_burned: bool
    changed_paths: tuple[str, ...]
    tree_mutated_by_check: bool
    verify_exit_code: int | None
    manifest_digest: str
    reason: str
    handoff_note: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "verdict": self.verdict.value}


def _sha256(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()

def _canon_digest(payload: dict[str, Any]) -> str:
    return _sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8"))

def _norm(path: str) -> str:
    return re.sub(r"^(?:\./)+", "", path.strip().replace("\\", "/")).rstrip("/")

def _matches(rel: str, patterns: Sequence[str]) -> bool:
    p = _norm(rel)
    return any(pat and (p == pat or p.startswith(pat + "/")) for pat in (_norm(x) for x in patterns))


def redact_sensitive(text: str) -> str:
    """Redact credentials, API tokens, and local home paths at write time."""
    for tag, rx in _SECRET_RES:
        text = rx.sub(lambda m, label=tag: f"[REDACTED:{label}:{_sha256(m.group(0).encode())[:23]}]", text)
    return _HOME_RE.sub("[REDACTED:HOME_PATH]", text)


def snapshot_workspace(root: Path) -> dict[str, str]:
    """Deterministic SHA-256 and symlink-target snapshot of every entry under root."""
    snap: dict[str, str] = {}
    root = root.resolve()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        base = Path(dirpath)
        for d in sorted(d for d in dirnames if d not in _IGNORED and (base / d).is_symlink()):
            snap[(base / d).relative_to(root).as_posix()] = f"symlink_dir:{os.readlink(base / d)}"
        dirnames[:] = sorted(d for d in dirnames if d not in _IGNORED and not (base / d).is_symlink())
        for name in sorted(filenames):
            full = base / name
            rel = full.relative_to(root).as_posix()
            if full.is_symlink():
                snap[rel] = f"symlink:{os.readlink(full)}"
            elif full.is_file():
                snap[rel] = _sha256(full.read_bytes())
    return snap


class MinimalHarness:
    """Deterministic wrapper enforcing 3 interlocks outside any coding-agent CLI."""

    def __init__(
        self, *, task_id: str, workspace: Path, owned_paths: Sequence[str],
        protected_paths: Sequence[str] = (), withheld_paths: Sequence[str] = (),
        preserved_accepted_ref: str = "HEAD", trace_log_path: Path | None = None,
        handoff_path: Path | None = None,
    ) -> None:
        self.task_id, self.workspace = task_id, workspace.resolve()
        self.owned_paths = tuple(n for p in owned_paths if (n := _norm(p)))
        self.protected_paths = tuple(n for p in protected_paths if (n := _norm(p)))
        self.withheld_paths = tuple(n for p in withheld_paths if (n := _norm(p)))
        self.preserved_accepted_ref, self.trace_log_path, self.handoff_path = preserved_accepted_ref, trace_log_path, handoff_path
        self.trace_events: list[dict[str, Any]] = []
        self._effects: dict[str, dict[str, str]] = {}
        self.baseline = snapshot_workspace(self.workspace)
        pinned = {k: v for k, v in self.baseline.items() if not _matches(k, self.withheld_paths)}
        self.baseline_digest = _canon_digest(self.baseline)
        body = {"task_id": task_id, "baseline_digest": self.baseline_digest, "files_pinned": pinned, "withheld_paths": list(self.withheld_paths)}
        self.manifest = {**body, "manifest_digest": _canon_digest(body)}

    def _write_json(self, path: Path | None, text: str, *, append: bool = False) -> None:
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("a" if append else "w", encoding="utf-8") as fh:
                fh.write(text)

    def _log(self, event_type: str, payload: dict[str, Any]) -> None:
        rec = {
            "task_id": self.task_id, "event_type": event_type, "manifest_digest": self.manifest["manifest_digest"],
            "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "payload": json.loads(redact_sensitive(json.dumps(payload, sort_keys=True))),
        }
        self.trace_events.append(rec)
        self._write_json(self.trace_log_path, json.dumps(rec, sort_keys=True, separators=(",", ":")) + "\n", append=True)

    def _dec(self, interlock: str, allowed: bool, reason: str, target: str = "") -> InterlockDecision:
        dec = InterlockDecision(interlock, allowed, reason, target)
        self._log(f"interlock_{interlock}", asdict(dec))
        return dec

    def pre_tool_use(self, target_path: str | Path) -> InterlockDecision:
        """Interlock 1: symlink-resolved write fence rejecting traversal, escape, protected, or unowned writes."""
        raw = str(target_path)
        cand = Path(raw) if Path(raw).is_absolute() else (self.workspace / raw)
        lex_p, res_p = Path(os.path.normpath(str(cand))), cand.resolve(strict=False)
        if not lex_p.is_relative_to(self.workspace):
            return self._dec("pre_tool_use", False, "traversal_outside_workspace", raw)
        lex_rel = lex_p.relative_to(self.workspace).as_posix()
        if not res_p.is_relative_to(self.workspace):
            return self._dec("pre_tool_use", False, "symlink_escape_outside_workspace", lex_rel)
        res_rel = res_p.relative_to(self.workspace).as_posix()
        if _matches(lex_rel, self.protected_paths) or _matches(res_rel, self.protected_paths):
            return self._dec("pre_tool_use", False, "protected_path_blocked", res_rel)
        if self.owned_paths and not (_matches(lex_rel, self.owned_paths) and _matches(res_rel, self.owned_paths)):
            return self._dec("pre_tool_use", False, "outside_owned_paths", res_rel)
        return self._dec("pre_tool_use", True, "allowed", res_rel)

    def post_tool_use(self, effect_id: str, idempotency_key: str, *, confirmed: bool) -> InterlockDecision:
        """Interlock 2: outbound-effect reconciliation marking unconfirmed side effects uncertain and blocking blind retries."""
        for existing_id, info in self._effects.items():
            if info["idempotency_key"] == idempotency_key and info["state"] == "uncertain":
                return self._dec("post_tool_use", False, f"blind_retry_blocked:{existing_id}", idempotency_key)
        state = "confirmed" if confirmed else "uncertain"
        self._effects[effect_id] = {"idempotency_key": idempotency_key, "state": state}
        return self._dec("post_tool_use", confirmed, state, effect_id)

    def reconcile_effect(self, effect_id: str, receipt_id: str, disposition: str) -> None:
        if effect_id not in self._effects or not receipt_id.strip():
            raise ValueError(f"Cannot reconcile effect '{effect_id}' without a valid receipt_id.")
        self._effects[effect_id]["state"] = "settled"
        self._log("effect_reconciled", {"effect_id": effect_id, "receipt_id": receipt_id, "disposition": disposition})

    def uncertain_effects(self) -> tuple[str, ...]:
        return tuple(sorted(eid for eid, info in self._effects.items() if info["state"] == "uncertain"))

    def _verify_in_clean_copy(self, verify_cmd: Sequence[str], timeout_s: float) -> tuple[int, bool, str]:
        with tempfile.TemporaryDirectory(prefix="minimal-harness-verify-") as tmpdir:
            v_root = Path(tmpdir) / "tree"
            shutil.copytree(self.workspace, v_root, symlinks=True, ignore=shutil.ignore_patterns(*_IGNORED))
            before = snapshot_workspace(v_root)
            try:
                proc = subprocess.run(verify_cmd, cwd=v_root, capture_output=True, text=True, timeout=timeout_s, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
                return proc.returncode, (snapshot_workspace(v_root) != before), (proc.stdout + "\n" + proc.stderr).strip()
            except subprocess.TimeoutExpired as exc:
                return 124, (snapshot_workspace(v_root) != before), f"verify_timeout:{exc}"

    def pre_stop(
        self, *, worker_exit_code: int | None, verify_cmd: Sequence[str] | None = None, verify_timeout_s: float = 60.0,
    ) -> tuple[Verdict, tuple[str, ...], bool, int | None, str]:
        """Interlock 3: independent verdict rejecting scope escapes, untouched stubs, and tree-mutating checks."""
        after = snapshot_workspace(self.workspace)
        changed = tuple(sorted(p for p in (set(self.baseline) | set(after)) if self.baseline.get(p) != after.get(p)))
        for rel in changed:
            fence = self.pre_tool_use(rel)
            if not fence.allowed:
                return Verdict.REJECTED_SCOPE_VIOLATION, changed, False, None, f"scope_violation:{fence.reason}:{rel}"
        if not changed:
            return Verdict.REJECTED_UNTOUCHED_STUB, changed, False, None, "untouched_stub:empty_workspace_diff"
        if self.uncertain_effects():
            return Verdict.REJECTED_CHECK_FAILED, changed, False, None, "unreconciled_uncertain_outbound_effects"
        if verify_cmd is None:
            return (Verdict.ACCEPTED, changed, False, None, "accepted") if worker_exit_code == 0 else (Verdict.REJECTED_CHECK_FAILED, changed, False, None, f"worker_failed:exit={worker_exit_code}")
        v_rc, mutated, v_out = self._verify_in_clean_copy(verify_cmd, verify_timeout_s)
        if mutated:
            return Verdict.REJECTED_CHECK_FAILED, changed, True, v_rc, "tree_mutated_by_check"
        if v_rc != 0:
            return Verdict.REJECTED_CHECK_FAILED, changed, False, v_rc, f"check_failed:exit={v_rc}:{redact_sensitive(v_out[-200:])}"
        return Verdict.ACCEPTED, changed, False, v_rc, "accepted"

    def run(self, cmd: Sequence[str], *, verify_cmd: Sequence[str] | None = None, timeout_s: float = 120.0) -> HarnessResult:
        """Execute wrapped agent CLI, enforce interlocks, and emit trace + handoff on infra crash."""
        self._log("worker_start", {"cmd": list(cmd)})
        try:
            proc = subprocess.run(cmd, cwd=self.workspace, capture_output=True, text=True, timeout=timeout_s)
            exit_code, raw_out = proc.returncode, (proc.stdout + "\n" + proc.stderr).strip()
            infra_fault = exit_code < 0 or exit_code in {137, 143}
            infra_reason = f"signal_or_infra_death:exit_code={exit_code}" if infra_fault else ""
        except (subprocess.TimeoutExpired, OSError) as exc:
            exit_code, raw_out, infra_fault, infra_reason = None, str(exc), True, f"infra_exception:{type(exc).__name__}"
        if infra_fault:
            handoff: dict[str, Any] = {
                "task_id": self.task_id, "verdict": Verdict.HALTED_INFRA.value, "exit_code": exit_code,
                "attempt_burned": False, "preserved_accepted_ref": self.preserved_accepted_ref,
                "baseline_digest": self.baseline_digest, "uncertain_effects": list(self.uncertain_effects()),
                "output_tail": redact_sensitive(raw_out).splitlines()[-40:], "reason": infra_reason,
            }
            self._write_json(self.handoff_path, json.dumps(handoff, indent=2, sort_keys=True))
            self._log("worker_halted_infra", handoff)
            return HarnessResult(self.task_id, exit_code, Verdict.HALTED_INFRA, False, (), False, None, self.manifest["manifest_digest"], infra_reason, handoff)
        verdict, changed, mutated, v_rc, reason = self.pre_stop(worker_exit_code=exit_code, verify_cmd=verify_cmd)
        result = HarnessResult(self.task_id, exit_code, verdict, True, changed, mutated, v_rc, self.manifest["manifest_digest"], reason)
        self._log("worker_verdict", result.to_dict())
        return result


def main(argv: Sequence[str] | None = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    sep = raw_argv.index("--") if "--" in raw_argv else len(raw_argv)
    opt_argv, cmd = raw_argv[:sep], raw_argv[sep + 1:]
    ap = argparse.ArgumentParser(description="Minimal portable coding-agent wrapper harness.")
    for flag, kw in (
        ("--task-id", {"default": "task-001"}), ("--workspace", {"type": Path, "required": True}),
        ("--owned", {"action": "append", "default": []}), ("--protected", {"action": "append", "default": []}),
        ("--verify-cmd", {"default": None}), ("--trace-log", {"type": Path, "default": None}),
        ("--handoff-out", {"type": Path, "default": None}), ("--timeout", {"type": float, "default": 120.0}),
    ):
        ap.add_argument(flag, **kw)
    args = ap.parse_args(opt_argv)
    if not cmd:
        ap.error("Provide an external agent CLI command after '--'.")
    verify_cmd = shlex.split(args.verify_cmd) if args.verify_cmd else None
    res = MinimalHarness(
        task_id=args.task_id, workspace=args.workspace, owned_paths=args.owned,
        protected_paths=args.protected, trace_log_path=args.trace_log, handoff_path=args.handoff_out,
    ).run(cmd, verify_cmd=verify_cmd, timeout_s=args.timeout)
    print(json.dumps(res.to_dict(), indent=2, sort_keys=True))
    return 0 if res.verdict == Verdict.ACCEPTED else 1


if __name__ == "__main__":
    sys.exit(main())
