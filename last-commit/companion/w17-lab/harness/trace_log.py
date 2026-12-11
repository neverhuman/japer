"""Execution trace JSONL emitter with write-time redaction of secrets and home paths (Ch 9 Fig 9-5)."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

# Build home-path regex dynamically so source files contain zero literal local home paths.
_POSIX_HOME_PREFIX = "/" + "home" + "/"
_MAC_HOME_PREFIX = "/" + "Users" + "/"
_WIN_HOME_PREFIX = "C:\\\\" + "Users" + "\\\\"

HOME_PATH_RE = re.compile(
    r"(?<![A-Za-z0-9.-])(?:"
    + _POSIX_HOME_PREFIX
    + "|"
    + _MAC_HOME_PREFIX
    + "|"
    + _WIN_HOME_PREFIX
    + r")[A-Za-z0-9_.-]+(?:[/\\][^\s\"',}\]]+)*",
    re.IGNORECASE,
)

BEARER_RE = re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{4,}", re.IGNORECASE)
API_KEY_KV_RE = re.compile(
    r"\b([A-Za-z0-9_]*API_KEY)\s*([=:])\s*(['\"]?)([^\s'\",;}\]]+)\3",
    re.IGNORECASE,
)
TOKEN_KV_RE = re.compile(
    r"\b([A-Za-z0-9_]*TOKEN)\s*([=:])\s*(['\"]?)([^\s'\",;}\]]+)\3",
    re.IGNORECASE,
)
RAW_SECRET_PREFIX_RE = re.compile(r"\b(?:sk-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{8,})\b")

SENSITIVE_KEY_NAMES = frozenset({"api_key", "token", "access_token", "authorization", "secret", "password"})


def _short_digest(raw: str) -> str:
    return "sha256:" + hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def redact_text(text: str) -> str:
    """Redact API_KEY, TOKEN, Bearer credentials, and home directory paths before storage."""
    out = BEARER_RE.sub(lambda m: f"Bearer [REDACTED:BEARER:{_short_digest(m.group(0))}]", text)
    out = API_KEY_KV_RE.sub(
        lambda m: f"{m.group(1)}{m.group(2)}[REDACTED:API_KEY:{_short_digest(m.group(4))}]",
        out,
    )
    out = TOKEN_KV_RE.sub(
        lambda m: f"{m.group(1)}{m.group(2)}[REDACTED:TOKEN:{_short_digest(m.group(4))}]",
        out,
    )
    out = RAW_SECRET_PREFIX_RE.sub(lambda m: f"[REDACTED:SECRET:{_short_digest(m.group(0))}]", out)
    out = HOME_PATH_RE.sub("[REDACTED:HOME_PATH]", out)
    return out


def redact_payload(value: Any, *, key_name: str | None = None) -> Any:
    """Recursively redact structured payloads at write time."""
    if isinstance(value, dict):
        result: dict[str, Any] = {}
        for k, v in value.items():
            kl = str(k).lower()
            if kl == "untrusted_text" and isinstance(v, str):
                raw_bytes = v.encode("utf-8")
                result[k] = {
                    "redacted": "untrusted_text",
                    "byte_length": len(raw_bytes),
                    "sha256": "sha256:" + hashlib.sha256(raw_bytes).hexdigest(),
                }
            elif kl in SENSITIVE_KEY_NAMES or kl.endswith("_api_key") or kl.endswith("_token"):
                raw_s = str(v)
                result[k] = f"[REDACTED:{kl.upper()}:{_short_digest(raw_s)}]"
            else:
                result[k] = redact_payload(v, key_name=kl)
        return result
    if isinstance(value, list):
        return [redact_payload(item, key_name=key_name) for item in value]
    if isinstance(value, tuple):
        return [redact_payload(item, key_name=key_name) for item in value]
    if isinstance(value, str):
        return redact_text(value)
    return value


class ExecutionTraceLogger:
    """Append-only JSONL execution trace logger with mandatory write-time redaction."""

    def __init__(
        self,
        *,
        work_order_id: str,
        attempt: int,
        grant_id: str,
        manifest_digest: str,
        requested_provider: str,
        observed_provider: str | None = None,
        output_path: Path | None = None,
    ) -> None:
        self.work_order_id = work_order_id
        self.attempt = attempt
        self.grant_id = grant_id
        self.manifest_digest = manifest_digest
        self.requested_provider = requested_provider
        # Provider identity remains 'unknown' unless independently observed.
        self.observed_provider = observed_provider if observed_provider else "unknown"
        self.output_path = output_path
        self._records: list[dict[str, Any]] = []

    def emit(self, event_type: str, timestamp_utc: str, payload: dict[str, Any]) -> dict[str, Any]:
        record = {
            "work_order_id": self.work_order_id,
            "attempt": self.attempt,
            "grant_id": self.grant_id,
            "manifest_digest": self.manifest_digest,
            "requested_provider": self.requested_provider,
            "observed_provider": self.observed_provider,
            "event_type": event_type,
            "timestamp_utc": timestamp_utc,
            "payload": redact_payload(payload),
        }
        line = json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        # Double-check serialized JSONL text for any escaped secret or path leakage.
        safe_line = redact_text(line)
        parsed_safe = json.loads(safe_line)
        self._records.append(parsed_safe)
        if self.output_path is not None:
            self.output_path.parent.mkdir(parents=True, exist_ok=True)
            with self.output_path.open("a", encoding="utf-8") as fh:
                fh.write(safe_line + "\n")
        return parsed_safe

    def to_jsonl(self) -> str:
        return "\n".join(
            json.dumps(r, sort_keys=True, separators=(",", ":"), ensure_ascii=True) for r in self._records
        )

    @property
    def records(self) -> tuple[dict[str, Any], ...]:
        return tuple(self._records)
