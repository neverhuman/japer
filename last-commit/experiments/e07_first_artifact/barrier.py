"""Cryptographic forbidden-feedback evaluation barrier for E-7.

Enforces the E-7 protocol invariant:
  1. Take raw candidate `code_bytes`.
  2. Compute SHA-256 digest of exact committed bytes.
  3. Append and fsync a `pre_eval_commit` record to `commit_ledger.jsonl`
     STRICTLY BEFORE invoking `evaluate_committed(family_id, code_bytes)`.
  4. Evaluate the committed bytes inside an isolated Python subprocess with
     a hard wall-clock timeout and stdout capture so candidate errors, prints,
     or infinite loops fail closed cleanly without polluting the evaluator.
  5. Compute Delivery, Constructive Novelty (AST distance >= 0.25 vs frozen
     12-recipe catalog), Held-Out Utility (margin >= 10.0%), and Joint Pass on
     the exact same committed bytes.
"""
from __future__ import annotations

import base64
import contextlib
import hashlib
import io
import json
import math
import os
import signal
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

UTILITY_MARGIN_THRESHOLD_PCT: float = 10.0
DEFAULT_TIMEOUT_S: float = 5.0
DEFAULT_LEDGER_PATH: Path = Path(__file__).resolve().parent / "commit_ledger.jsonl"

# Support both package import and direct script execution (--worker mode).
if __package__:
    from .novelty import NOVELTY_THRESHOLD, catalog_novelty
    from .suite import (
        CATALOG,
        compute_utility_margin_pct,
        evaluate_on_split,
        get_baseline_score,
        get_family,
    )
else:
    _THIS_DIR = str(Path(__file__).resolve().parent)
    if _THIS_DIR not in sys.path:
        sys.path.insert(0, _THIS_DIR)
    from novelty import NOVELTY_THRESHOLD, catalog_novelty  # type: ignore[no-redef]
    from suite import (  # type: ignore[no-redef]
        CATALOG,
        compute_utility_margin_pct,
        evaluate_on_split,
        get_baseline_score,
        get_family,
    )


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def _append_ledger_record(ledger_path: Path, record: dict) -> None:
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, sort_keys=True) + "\n"
    with ledger_path.open("a", encoding="utf-8") as fh:
        fh.write(line)
        fh.flush()
        os.fsync(fh.fileno())


def _run_isolated_eval(
    family_id: str,
    code_bytes: bytes,
    *,
    split: str,
    timeout_s: float,
) -> dict:
    """Execute candidate code in an isolated Python subprocess with timeout."""
    payload = json.dumps(
        {
            "family_id": family_id,
            "code_b64": base64.b64encode(code_bytes).decode("ascii"),
            "split": split,
        }
    )
    cmd = [sys.executable, "-I", str(Path(__file__).resolve()), "--worker"]
    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    try:
        stdout, stderr = proc.communicate(input=payload, timeout=timeout_s)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.communicate()
        return {"valid": False, "score": 0.0, "detail": f"timeout after {timeout_s:.2f}s"}

    if proc.returncode != 0:
        err_snip = (stderr or "").strip().splitlines()[-1:] or ["non-zero exit"]
        return {
            "valid": False,
            "score": 0.0,
            "detail": f"worker_exit_{proc.returncode}: {err_snip[0][:160]}",
        }

    raw_out = (stdout or "").strip()
    if not raw_out:
        return {"valid": False, "score": 0.0, "detail": "empty worker output"}
    try:
        parsed = json.loads(raw_out.splitlines()[-1])
    except json.JSONDecodeError as exc:
        return {"valid": False, "score": 0.0, "detail": f"malformed worker JSON: {exc}"}

    if not isinstance(parsed, dict) or "valid" not in parsed or "score" not in parsed:
        return {"valid": False, "score": 0.0, "detail": "incomplete worker response"}
    return parsed


def evaluate_committed(
    family_id: str,
    code_bytes: bytes,
    *,
    timeout_s: float = DEFAULT_TIMEOUT_S,
    split: str = "heldout",
) -> dict:
    """Evaluate already-committed raw code bytes on a frozen E-7 family.

    Returns dict with required fields:
      sha256, delivered, min_ast_distance, novel, baseline_score,
      candidate_score, utility_margin_pct, utility_pass, joint_pass
    plus diagnostic fields (family_id, split, closest_catalog_family, detail, elapsed_s).
    """
    if not isinstance(code_bytes, (bytes, bytearray)):
        raise TypeError("code_bytes must be bytes")
    raw = bytes(code_bytes)
    family = get_family(family_id)
    digest = hashlib.sha256(raw).hexdigest()
    baseline_score = get_baseline_score(family_id, split=split)
    t0 = time.monotonic()

    try:
        source_text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return {
            "family_id": family_id,
            "split": split,
            "sha256": digest,
            "delivered": False,
            "min_ast_distance": 0.0,
            "closest_catalog_family": None,
            "novel": False,
            "baseline_score": baseline_score,
            "candidate_score": None,
            "utility_margin_pct": 0.0,
            "utility_pass": False,
            "joint_pass": False,
            "detail": f"utf8 decode error: {exc}",
            "elapsed_s": round(time.monotonic() - t0, 4),
        }

    nov = catalog_novelty(source_text, CATALOG, threshold=NOVELTY_THRESHOLD)
    min_ast_distance = float(nov["min_ast_distance"])
    novel = bool(nov["novel"])
    closest_cat = nov["closest_catalog_family"]

    if not nov["parse_ok"]:
        return {
            "family_id": family_id,
            "split": split,
            "sha256": digest,
            "delivered": False,
            "min_ast_distance": 0.0,
            "closest_catalog_family": None,
            "novel": False,
            "baseline_score": baseline_score,
            "candidate_score": None,
            "utility_margin_pct": 0.0,
            "utility_pass": False,
            "joint_pass": False,
            "detail": "syntax error",
            "elapsed_s": round(time.monotonic() - t0, 4),
        }

    eval_res = _run_isolated_eval(
        family_id,
        raw,
        split=split,
        timeout_s=timeout_s,
    )
    elapsed_s = round(time.monotonic() - t0, 4)

    valid = bool(eval_res.get("valid", False))
    raw_score = eval_res.get("score")
    if valid and isinstance(raw_score, (int, float)) and not isinstance(raw_score, bool) and math.isfinite(float(raw_score)):
        delivered = True
        candidate_score: float | None = round(float(raw_score), 6)
        utility_margin_pct = compute_utility_margin_pct(
            baseline_score, candidate_score, family.direction
        )
    else:
        delivered = False
        candidate_score = None
        utility_margin_pct = 0.0

    utility_pass = bool(delivered and utility_margin_pct >= UTILITY_MARGIN_THRESHOLD_PCT)
    joint_pass = bool(delivered and novel and utility_pass)

    return {
        "family_id": family_id,
        "split": split,
        "sha256": digest,
        "delivered": delivered,
        "min_ast_distance": min_ast_distance,
        "closest_catalog_family": closest_cat,
        "novel": novel,
        "baseline_score": baseline_score,
        "candidate_score": candidate_score,
        "utility_margin_pct": utility_margin_pct,
        "utility_pass": utility_pass,
        "joint_pass": joint_pass,
        "detail": str(eval_res.get("detail", "")),
        "elapsed_s": elapsed_s,
    }


def commit_and_evaluate(
    family_id: str,
    code_bytes: bytes,
    *,
    arm: str = "unspecified",
    ledger_path: Path | str | None = None,
    timeout_s: float = DEFAULT_TIMEOUT_S,
    split: str = "heldout",
    metadata: dict | None = None,
) -> dict:
    """Commit SHA-256 pre-eval hash to ledger BEFORE evaluating committed bytes."""
    if not isinstance(code_bytes, (bytes, bytearray)):
        raise TypeError("code_bytes must be bytes")
    raw = bytes(code_bytes)
    # Validate family_id before writing commitment record
    get_family(family_id)

    target_ledger = Path(ledger_path) if ledger_path is not None else DEFAULT_LEDGER_PATH
    digest = hashlib.sha256(raw).hexdigest()
    commit_id = uuid.uuid4().hex
    committed_at = _utc_now_iso()

    # Cryptographic barrier: persist and fsync pre-eval commitment BEFORE evaluation
    _append_ledger_record(
        target_ledger,
        {
            "event": "pre_eval_commit",
            "commit_id": commit_id,
            "family_id": family_id,
            "arm": arm,
            "split": split,
            "sha256": digest,
            "byte_len": len(raw),
            "committed_at_utc": committed_at,
            "metadata": metadata or {},
        },
    )

    result = evaluate_committed(
        family_id,
        raw,
        timeout_s=timeout_s,
        split=split,
    )

    _append_ledger_record(
        target_ledger,
        {
            "event": "post_eval_result",
            "commit_id": commit_id,
            "family_id": family_id,
            "arm": arm,
            "split": split,
            "sha256": digest,
            "evaluated_at_utc": _utc_now_iso(),
            "delivered": result["delivered"],
            "min_ast_distance": result["min_ast_distance"],
            "novel": result["novel"],
            "baseline_score": result["baseline_score"],
            "candidate_score": result["candidate_score"],
            "utility_margin_pct": result["utility_margin_pct"],
            "utility_pass": result["utility_pass"],
            "joint_pass": result["joint_pass"],
            "detail": result["detail"],
        },
    )
    return result


def evaluate_train_feedback(
    family_id: str,
    code_bytes: bytes,
    *,
    timeout_s: float = DEFAULT_TIMEOUT_S,
) -> dict:
    """Scalar training-split evaluator for iterative_loop_4 ONLY (never sees heldout)."""
    if not isinstance(code_bytes, (bytes, bytearray)):
        raise TypeError("code_bytes must be bytes")
    raw = bytes(code_bytes)
    family = get_family(family_id)
    baseline_train = get_baseline_score(family_id, split="train")
    eval_res = _run_isolated_eval(family_id, raw, split="train", timeout_s=timeout_s)
    valid = bool(eval_res.get("valid", False))
    raw_score = eval_res.get("score")
    if valid and isinstance(raw_score, (int, float)) and not isinstance(raw_score, bool) and math.isfinite(float(raw_score)):
        score = round(float(raw_score), 6)
        margin = compute_utility_margin_pct(baseline_train, score, family.direction)
        return {
            "valid": True,
            "train_score": score,
            "baseline_train_score": baseline_train,
            "train_margin_pct": margin,
            "direction": family.direction,
        }
    return {
        "valid": False,
        "train_score": None,
        "baseline_train_score": baseline_train,
        "train_margin_pct": 0.0,
        "direction": family.direction,
    }


def verify_ledger(ledger_path: Path | str) -> dict:
    """Verify every post_eval_result has a strictly preceding matching pre_eval_commit."""
    path = Path(ledger_path)
    if not path.exists():
        return {"ok": True, "pre_commits": 0, "post_results": 0, "errors": []}
    commits: dict[str, dict] = {}
    pre_count = 0
    post_count = 0
    errors: list[str] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        rec = json.loads(line)
        ev = rec.get("event")
        cid = rec.get("commit_id")
        if ev == "pre_eval_commit":
            pre_count += 1
            if cid in commits:
                errors.append(f"line {line_no}: duplicate commit_id {cid}")
            commits[cid] = rec
        elif ev == "post_eval_result":
            post_count += 1
            pre = commits.get(cid)
            if pre is None:
                errors.append(f"line {line_no}: post_eval_result without prior pre_eval_commit ({cid})")
            else:
                if pre["sha256"] != rec.get("sha256"):
                    errors.append(f"line {line_no}: sha256 mismatch for {cid}")
                if pre["family_id"] != rec.get("family_id"):
                    errors.append(f"line {line_no}: family_id mismatch for {cid}")
                if rec.get("evaluated_at_utc", "") < pre.get("committed_at_utc", ""):
                    errors.append(f"line {line_no}: evaluated_at_utc precedes committed_at_utc for {cid}")
        else:
            errors.append(f"line {line_no}: unknown event {ev!r}")
    return {
        "ok": len(errors) == 0,
        "pre_commits": pre_count,
        "post_results": post_count,
        "errors": errors,
    }


def _worker_main() -> int:
    raw_in = sys.stdin.read()
    try:
        req = json.loads(raw_in)
        family_id = req["family_id"]
        code_bytes = base64.b64decode(req["code_b64"].encode("ascii"))
        split = req.get("split", "heldout")
        source = code_bytes.decode("utf-8")
        family = get_family(family_id)
    except Exception as exc:
        sys.stdout.write(json.dumps({"valid": False, "score": 0.0, "detail": f"worker_setup_error: {exc}"}) + "\n")
        return 0

    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured), contextlib.redirect_stderr(captured):
            code_obj = compile(source, f"<candidate:{family_id}>", "exec")
            ns: dict = {}
            exec(code_obj, ns)
            fn = ns.get(family.entrypoint)
            if not callable(fn):
                res = {
                    "valid": False,
                    "score": 0.0,
                    "detail": f"missing callable entrypoint {family.entrypoint!r}",
                }
            else:
                res = evaluate_on_split(family_id, fn, split=split)
    except BaseException as exc:
        res = {
            "valid": False,
            "score": 0.0,
            "detail": f"candidate_exception: {type(exc).__name__}: {exc}",
        }

    sys.stdout.write(json.dumps(res) + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--worker":
        sys.exit(_worker_main())
