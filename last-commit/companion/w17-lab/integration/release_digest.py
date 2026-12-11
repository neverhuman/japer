"""Deployed release digest D1 = sha256(artifact_digest || config_digest) and ReleaseRecord (Ch 12)."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from typing import Any

from verification.merge_witness import WitnessDecision

_SHA256_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
_FORBIDDEN_FLOATING_TAGS = frozenset({"latest", "main", "HEAD", "prod", "staging", "default"})


class ReleaseActivationError(ValueError):
    """Raised fail-closed when a release fails digest, witness, approver, or rollback checks."""


def hash_bytes(raw: bytes) -> str:
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def _validate_sha256_digest(label: str, value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ReleaseActivationError(f"{label} must be a non-empty sha256:<64-hex> digest.")
    cleaned = value.strip()
    if cleaned.lower() in _FORBIDDEN_FLOATING_TAGS:
        raise ReleaseActivationError(f"Floating tag '{cleaned}' is forbidden for {label}.")
    if not _SHA256_RE.match(cleaned):
        raise ReleaseActivationError(f"Malformed {label} '{cleaned}'; expected sha256:<64-hex>.")
    return cleaned


def compute_release_digest(artifact_digest: str, config_digest: str) -> str:
    """Bind built artifact and live configuration together: D1 = sha256(artifact_digest || config_digest).

    Never returns artifact_digest alone; any configuration edit produces a distinct release digest.
    """
    art = _validate_sha256_digest("artifact_digest", artifact_digest)
    cfg = _validate_sha256_digest("config_digest", config_digest)
    combined = f"{art}||{cfg}".encode("utf-8")
    return "sha256:" + hashlib.sha256(combined).hexdigest()


@dataclass(frozen=True)
class ReleaseRecord:
    """Durable release object binding revision, witness, human approval, D1, and rollback D0 (Table 12-1)."""

    release_id: str
    contract_id: str
    change_id: str
    base_revision: str
    candidate_revision: str
    merge_witness_id: str
    witness_decision: WitnessDecision
    approver_identity: str
    artifact_digest: str
    config_digest: str
    release_digest: str  # D1 = sha256(artifact_digest || config_digest)
    prior_release_digest: str  # D0
    rollback_rehearsal_receipt_id: str
    rollout_plan: str
    activated_at_utc: str

    @classmethod
    def activate(
        cls,
        *,
        release_id: str,
        contract_id: str,
        change_id: str,
        base_revision: str,
        candidate_revision: str,
        merge_witness_id: str,
        witness_decision: WitnessDecision,
        approver_identity: str,
        artifact_digest: str,
        config_digest: str,
        prior_release_digest: str,
        rollback_rehearsal_receipt_id: str,
        rollout_plan: str,
        activated_at_utc: str,
    ) -> "ReleaseRecord":
        if witness_decision != WitnessDecision.PASS:
            raise ReleaseActivationError(
                f"Cannot activate release with merge witness decision '{witness_decision.value}'."
            )
        if not isinstance(approver_identity, str) or not approver_identity.strip():
            raise ReleaseActivationError("Human approver_identity is required for release activation.")
        if not isinstance(rollback_rehearsal_receipt_id, str) or not rollback_rehearsal_receipt_id.strip():
            raise ReleaseActivationError(
                "A rehearsed rollback_rehearsal_receipt_id is required before live exposure."
            )
        d0 = _validate_sha256_digest("prior_release_digest", prior_release_digest)
        d1 = compute_release_digest(artifact_digest, config_digest)
        return cls(
            release_id=release_id,
            contract_id=contract_id,
            change_id=change_id,
            base_revision=base_revision,
            candidate_revision=candidate_revision,
            merge_witness_id=merge_witness_id,
            witness_decision=witness_decision,
            approver_identity=approver_identity.strip(),
            artifact_digest=artifact_digest,
            config_digest=config_digest,
            release_digest=d1,
            prior_release_digest=d0,
            rollback_rehearsal_receipt_id=rollback_rehearsal_receipt_id.strip(),
            rollout_plan=rollout_plan,
            activated_at_utc=activated_at_utc,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "release_id": self.release_id,
            "contract_id": self.contract_id,
            "change_id": self.change_id,
            "base_revision": self.base_revision,
            "candidate_revision": self.candidate_revision,
            "merge_witness_id": self.merge_witness_id,
            "witness_decision": self.witness_decision.value,
            "approver_identity": self.approver_identity,
            "artifact_digest": self.artifact_digest,
            "config_digest": self.config_digest,
            "release_digest": self.release_digest,
            "prior_release_digest": self.prior_release_digest,
            "rollback_rehearsal_receipt_id": self.rollback_rehearsal_receipt_id,
            "rollout_plan": self.rollout_plan,
            "activated_at_utc": self.activated_at_utc,
        }
