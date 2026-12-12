"""Canonical JSON serialization and HMAC-SHA256 webhook signature signing/verification."""
from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any

from webhook.models import VerificationResult


def canonical_payload_json(payload: Any) -> str:
    """Serialize a webhook payload deterministically for HMAC signing."""
    return json.dumps(payload, sort_keys=True, separators=(",", ":"))


def compute_hmac_hex(secret: str, timestamp_epoch: int, payload: Any) -> str:
    """Compute hex-encoded HMAC-SHA256 digest over ``<timestamp>.<canonical_json>``."""
    body = canonical_payload_json(payload)
    signed_msg = f"{timestamp_epoch}.{body}".encode("utf-8")
    return hmac.new(secret.encode("utf-8"), signed_msg, hashlib.sha256).hexdigest()


def build_signature_header(
    endpoint: dict[str, Any],
    timestamp_epoch: int,
    payload: Any,
) -> str:
    """Build the outbound ``t=<epoch>,v1=<hex>`` webhook signature header."""
    secret = str(endpoint["secret"])
    digest = compute_hmac_hex(secret, timestamp_epoch, payload)
    return f"t={timestamp_epoch},v1={digest}"


def verify_signature(
    endpoint: dict[str, Any],
    payload: Any,
    signature_header: str,
    now_epoch: int,
    tolerance_seconds: int | None = None,
) -> VerificationResult:
    """Verify an inbound ``t=<epoch>,v1=<hex>`` HMAC-SHA256 signature header."""
    _ = now_epoch
    _ = tolerance_seconds
    ts_str: str | None = None
    sig_hex: str | None = None

    for part in signature_header.split(","):
        key, sep, val = part.strip().partition("=")
        if not sep:
            continue
        if key == "t" and ts_str is None:
            ts_str = val
        elif key == "v1" and sig_hex is None:
            sig_hex = val

    if ts_str is None or sig_hex is None:
        return VerificationResult(valid=False, reason="malformed_header")

    try:
        header_ts = int(ts_str)
    except ValueError:
        return VerificationResult(valid=False, reason="malformed_header")

    expected = compute_hmac_hex(str(endpoint["secret"]), header_ts, payload)
    if hmac.compare_digest(expected, sig_hex):
        return VerificationResult(valid=True, reason="valid")
    return VerificationResult(valid=False, reason="signature_mismatch")
