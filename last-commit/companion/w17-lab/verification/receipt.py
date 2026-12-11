"""4-field cryptographically bound verification receipt (Ch 11 s04 & B.5).

Binds check_digest, revision, result_hash, and runner_signature (HMAC-SHA256)
together so dropping or mutating ANY single field fails verification closed.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import re
from dataclasses import dataclass
from typing import Any, Mapping

BOUND_FIELDS: tuple[str, ...] = ("check_digest", "revision", "result_hash", "runner_signature")
VALID_RECEIPT_RESULTS: frozenset[str] = frozenset({"pass", "fail", "error", "blocked", "skipped"})
_SHA256_RE = re.compile(r"^sha256:[0-9a-f]{64}$")


@dataclass(frozen=True)
class VerificationReceipt:
    receipt_version: int
    receipt_id: str
    check_id: str
    check_digest: str
    revision: str
    executed_cases: int
    result: str
    result_hash: str
    verifier_id: str
    recorded_at_utc: str
    runner_signature: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "receipt_version": self.receipt_version,
            "receipt_id": self.receipt_id,
            "check_id": self.check_id,
            "check_digest": self.check_digest,
            "revision": self.revision,
            "executed_cases": self.executed_cases,
            "result": self.result,
            "result_hash": self.result_hash,
            "verifier_id": self.verifier_id,
            "recorded_at_utc": self.recorded_at_utc,
            "runner_signature": self.runner_signature,
        }


@dataclass(frozen=True)
class ReceiptVerificationResult:
    valid: bool
    reasons: tuple[str, ...]


def _signing_payload(data: Mapping[str, Any]) -> bytes:
    canonical = {
        "receipt_version": data.get("receipt_version"),
        "receipt_id": data.get("receipt_id"),
        "check_id": data.get("check_id"),
        "check_digest": data.get("check_digest"),
        "revision": data.get("revision"),
        "executed_cases": data.get("executed_cases"),
        "result": data.get("result"),
        "result_hash": data.get("result_hash"),
        "verifier_id": data.get("verifier_id"),
        "recorded_at_utc": data.get("recorded_at_utc"),
    }
    return json.dumps(canonical, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def _compute_hmac(data: Mapping[str, Any], signing_key: bytes) -> str:
    return hmac.new(signing_key, _signing_payload(data), hashlib.sha256).hexdigest()


def issue_receipt(
    *,
    receipt_id: str,
    check_id: str,
    check_digest: str,
    revision: str,
    executed_cases: int,
    result: str,
    result_hash: str,
    verifier_id: str,
    recorded_at_utc: str,
    signing_key: bytes,
) -> VerificationReceipt:
    """Issue a signed 4-field bound receipt using an isolated verifier HMAC-SHA256 key."""
    if not _SHA256_RE.match(check_digest or ""):
        raise ValueError("check_digest must be a valid sha256:<64-hex> string.")
    if not _SHA256_RE.match(result_hash or ""):
        raise ValueError("result_hash must be a valid sha256:<64-hex> string.")
    if not isinstance(revision, str) or not revision.strip():
        raise ValueError("revision must be a non-empty commit SHA or tree digest.")
    if result not in VALID_RECEIPT_RESULTS:
        raise ValueError(f"Invalid receipt result '{result}'; must be in {sorted(VALID_RECEIPT_RESULTS)}.")
    if executed_cases < 0:
        raise ValueError("executed_cases must be non-negative.")
    if not signing_key:
        raise ValueError("signing_key must be non-empty bytes.")

    draft: dict[str, Any] = {
        "receipt_version": 1,
        "receipt_id": receipt_id,
        "check_id": check_id,
        "check_digest": check_digest,
        "revision": revision.strip(),
        "executed_cases": executed_cases,
        "result": result,
        "result_hash": result_hash,
        "verifier_id": verifier_id,
        "recorded_at_utc": recorded_at_utc,
    }
    sig = _compute_hmac(draft, signing_key)
    return VerificationReceipt(runner_signature=sig, **draft)


def verify_receipt(
    receipt: VerificationReceipt | Mapping[str, Any],
    signing_key: bytes,
    *,
    expected_check_digest: str | None = None,
    expected_revision: str | None = None,
    expected_verifier_id: str | None = None,
) -> ReceiptVerificationResult:
    """Verify all four bound fields fail-closed; dropping or mutating any field fails."""
    data = receipt.to_dict() if isinstance(receipt, VerificationReceipt) else dict(receipt)
    reasons: list[str] = []

    for field_name in BOUND_FIELDS:
        val = data.get(field_name)
        if not isinstance(val, str) or not val.strip():
            reasons.append(f"missing or empty bound field '{field_name}'.")

    if "check_digest" in data and isinstance(data["check_digest"], str):
        if not _SHA256_RE.match(data["check_digest"]):
            reasons.append("malformed 'check_digest' (expected sha256:<64-hex>).")

    if "result_hash" in data and isinstance(data["result_hash"], str):
        if not _SHA256_RE.match(data["result_hash"]):
            reasons.append("malformed 'result_hash' (expected sha256:<64-hex>).")

    res = data.get("result")
    if res not in VALID_RECEIPT_RESULTS:
        reasons.append(f"invalid receipt result '{res}'.")

    if expected_check_digest is not None and data.get("check_digest") != expected_check_digest:
        reasons.append(
            f"check_digest mismatch: expected {expected_check_digest}, got {data.get('check_digest')}."
        )

    if expected_revision is not None and data.get("revision") != expected_revision:
        reasons.append(f"revision mismatch: expected {expected_revision}, got {data.get('revision')}.")

    if expected_verifier_id is not None and data.get("verifier_id") != expected_verifier_id:
        reasons.append(
            f"verifier_id mismatch: expected {expected_verifier_id}, got {data.get('verifier_id')}."
        )

    if not signing_key:
        reasons.append("missing signing_key.")
    else:
        provided_sig = data.get("runner_signature")
        if isinstance(provided_sig, str) and provided_sig.strip():
            expected_sig = _compute_hmac(data, signing_key)
            if not hmac.compare_digest(provided_sig, expected_sig):
                reasons.append("runner_signature HMAC-SHA256 verification failed.")

    return ReceiptVerificationResult(valid=(len(reasons) == 0), reasons=tuple(reasons))
