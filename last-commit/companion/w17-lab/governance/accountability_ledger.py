"""Append-only SHA-256 hash-chained accountability ledger (Ch 19 s08 & Fig 19-4).

Binds change digest, named human owner, authority grant, and witness verdict
while keeping raw untrusted input text out of the audit log (digest only).
"""

from __future__ import annotations

import hashlib
import hmac
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

from verification.merge_witness import WitnessDecision

GENESIS_PREV_HASH = "sha256:" + ("0" * 64)
ALLOWED_VERDICTS = frozenset(
    {d.value for d in WitnessDecision} | {"denied_action", "allowed_action"}
)
FORBIDDEN_OWNER_PREFIXES = ("agent:", "bot:", "svc-", "worker:")


def _sha256_canonical(payload: dict[str, Any]) -> str:
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def digest_untrusted_input(raw_text: str) -> str:
    """Hash raw input text so the audit ledger records identity without copying PII/payloads."""
    return "sha256:" + hashlib.sha256(raw_text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class AccountabilityEntry:
    seq: int
    entry_id: str
    timestamp_utc: str
    change_digest: str
    revision: str
    actor_id: str
    session_id: str
    requested_model: str
    served_model: str
    grant_id: str
    grant_scope: tuple[str, ...]
    grant_expires_utc: str
    input_digest: str
    witness_verdict: str
    receipt_ref: str
    accountable_owner: str
    prev_hash: str
    entry_hash: str
    external_signature: str

    def body_dict(self) -> dict[str, Any]:
        return {
            "seq": self.seq,
            "entry_id": self.entry_id,
            "timestamp_utc": self.timestamp_utc,
            "change_digest": self.change_digest,
            "revision": self.revision,
            "actor_id": self.actor_id,
            "session_id": self.session_id,
            "requested_model": self.requested_model,
            "served_model": self.served_model,
            "grant_id": self.grant_id,
            "grant_scope": list(self.grant_scope),
            "grant_expires_utc": self.grant_expires_utc,
            "input_digest": self.input_digest,
            "witness_verdict": self.witness_verdict,
            "receipt_ref": self.receipt_ref,
            "accountable_owner": self.accountable_owner,
            "prev_hash": self.prev_hash,
        }

    def to_dict(self) -> dict[str, Any]:
        out = self.body_dict()
        out["entry_hash"] = self.entry_hash
        out["external_signature"] = self.external_signature
        return out

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "AccountabilityEntry":
        return cls(
            seq=int(data["seq"]),
            entry_id=str(data["entry_id"]),
            timestamp_utc=str(data["timestamp_utc"]),
            change_digest=str(data["change_digest"]),
            revision=str(data["revision"]),
            actor_id=str(data["actor_id"]),
            session_id=str(data["session_id"]),
            requested_model=str(data["requested_model"]),
            served_model=str(data["served_model"]),
            grant_id=str(data["grant_id"]),
            grant_scope=tuple(data["grant_scope"]),
            grant_expires_utc=str(data["grant_expires_utc"]),
            input_digest=str(data["input_digest"]),
            witness_verdict=str(data["witness_verdict"]),
            receipt_ref=str(data["receipt_ref"]),
            accountable_owner=str(data["accountable_owner"]),
            prev_hash=str(data["prev_hash"]),
            entry_hash=str(data["entry_hash"]),
            external_signature=str(data["external_signature"]),
        )


@dataclass(frozen=True)
class ChainVerificationResult:
    valid: bool
    checked_entries: int
    reasons: tuple[str, ...]


class AccountabilityLedger:
    """Append-only hash-chained ledger signed outside worker write scope."""

    def __init__(self, signing_key: bytes) -> None:
        if not signing_key:
            raise ValueError("Controller signing_key must be non-empty bytes.")
        self._signing_key = signing_key
        self._entries: list[AccountabilityEntry] = []

    def _sign_hash(self, entry_hash: str) -> str:
        return hmac.new(self._signing_key, entry_hash.encode("utf-8"), hashlib.sha256).hexdigest()

    @property
    def entries(self) -> tuple[AccountabilityEntry, ...]:
        return tuple(self._entries)

    @property
    def head_hash(self) -> str:
        return self._entries[-1].entry_hash if self._entries else GENESIS_PREV_HASH

    def append(
        self,
        *,
        entry_id: str,
        timestamp_utc: str,
        change_digest: str,
        revision: str,
        actor_id: str,
        session_id: str,
        requested_model: str,
        served_model: str | None,
        grant_id: str,
        grant_scope: Sequence[str],
        grant_expires_utc: str,
        accountable_owner: str,
        witness_verdict: str | WitnessDecision,
        receipt_ref: str,
        raw_input_text: str | None = None,
        input_digest: str | None = None,
    ) -> AccountabilityEntry:
        owner = (accountable_owner or "").strip()
        if not owner or owner.lower().startswith(FORBIDDEN_OWNER_PREFIXES):
            raise ValueError(
                f"accountable_owner must name a human owner/role, not '{accountable_owner}'."
            )
        verdict = witness_verdict.value if isinstance(witness_verdict, WitnessDecision) else str(witness_verdict)
        if verdict not in ALLOWED_VERDICTS:
            raise ValueError(f"Unsupported witness_verdict '{verdict}'; allowed: {sorted(ALLOWED_VERDICTS)}.")
        if not grant_id or not grant_id.strip():
            raise ValueError("grant_id is required.")
        if not change_digest or not change_digest.strip():
            raise ValueError("change_digest is required.")

        # Privacy boundary: store SHA-256 digest only, never raw untrusted customer text.
        if input_digest is not None:
            resolved_input_digest = input_digest
        elif raw_input_text is not None:
            resolved_input_digest = digest_untrusted_input(raw_input_text)
        else:
            resolved_input_digest = digest_untrusted_input("")

        resolved_served = served_model.strip() if isinstance(served_model, str) and served_model.strip() else "unknown"
        seq = len(self._entries)
        prev_hash = self.head_hash

        body = {
            "seq": seq,
            "entry_id": entry_id,
            "timestamp_utc": timestamp_utc,
            "change_digest": change_digest,
            "revision": revision,
            "actor_id": actor_id,
            "session_id": session_id,
            "requested_model": requested_model,
            "served_model": resolved_served,
            "grant_id": grant_id.strip(),
            "grant_scope": list(grant_scope),
            "grant_expires_utc": grant_expires_utc,
            "input_digest": resolved_input_digest,
            "witness_verdict": verdict,
            "receipt_ref": receipt_ref,
            "accountable_owner": owner,
            "prev_hash": prev_hash,
        }
        entry_hash = _sha256_canonical(body)
        sig = self._sign_hash(entry_hash)

        entry = AccountabilityEntry(
            seq=seq,
            entry_id=entry_id,
            timestamp_utc=timestamp_utc,
            change_digest=change_digest,
            revision=revision,
            actor_id=actor_id,
            session_id=session_id,
            requested_model=requested_model,
            served_model=resolved_served,
            grant_id=grant_id.strip(),
            grant_scope=tuple(grant_scope),
            grant_expires_utc=grant_expires_utc,
            input_digest=resolved_input_digest,
            witness_verdict=verdict,
            receipt_ref=receipt_ref,
            accountable_owner=owner,
            prev_hash=prev_hash,
            entry_hash=entry_hash,
            external_signature=sig,
        )
        self._entries.append(entry)
        return entry

    def verify_chain(self, signing_key: bytes | None = None) -> ChainVerificationResult:
        key = signing_key if signing_key is not None else self._signing_key
        reasons: list[str] = []
        expected_prev = GENESIS_PREV_HASH

        for idx, entry in enumerate(self._entries):
            if entry.seq != idx:
                reasons.append(f"entry {idx}: non-monotonic seq {entry.seq}.")
            if entry.prev_hash != expected_prev:
                reasons.append(
                    f"entry {idx} ({entry.entry_id}): broken prev_hash link "
                    f"(expected {expected_prev}, got {entry.prev_hash})."
                )
            recomputed = _sha256_canonical(entry.body_dict())
            if entry.entry_hash != recomputed:
                reasons.append(
                    f"entry {idx} ({entry.entry_id}): entry_hash tamper detected "
                    f"(expected {recomputed}, got {entry.entry_hash})."
                )
            expected_sig = hmac.new(key, entry.entry_hash.encode("utf-8"), hashlib.sha256).hexdigest()
            if not hmac.compare_digest(entry.external_signature, expected_sig):
                reasons.append(f"entry {idx} ({entry.entry_id}): invalid external_signature.")
            expected_prev = entry.entry_hash

        return ChainVerificationResult(
            valid=(len(reasons) == 0),
            checked_entries=len(self._entries),
            reasons=tuple(reasons),
        )

    def save_jsonl(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        lines = [
            json.dumps(e.to_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
            for e in self._entries
        ]
        path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    @classmethod
    def load_jsonl(cls, path: Path, signing_key: bytes) -> "AccountabilityLedger":
        ledger = cls(signing_key=signing_key)
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            ledger._entries.append(AccountabilityEntry.from_dict(json.loads(line)))
        return ledger
