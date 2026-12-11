"""Closed 5-value merge witness gate enforcing hard caps (Ch 11 s05 & Fig 11-4).

'Score is posture. Witness is decision.' Prose approvals are rejected by schema.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping, Sequence

from .receipt import VerificationReceipt, verify_receipt


class WitnessDecision(str, Enum):
    PASS = "pass"
    REVIEW = "review"
    BLOCK = "block"
    RATCHET_FAIL = "ratchet_fail"
    RELEASE_FAIL = "release_fail"


class InvalidWitnessDecisionError(ValueError):
    """Raised whenever a caller supplies prose or any value outside the closed 5-value set."""


def parse_decision(raw: Any) -> WitnessDecision:
    """Strictly parse a decision against the closed 5-value enum; reject prose approvals."""
    if isinstance(raw, WitnessDecision):
        return raw
    if not isinstance(raw, str):
        raise InvalidWitnessDecisionError(f"Witness decision must be a string enum, got {type(raw).__name__}.")
    try:
        return WitnessDecision(raw)
    except ValueError as exc:
        allowed = [d.value for d in WitnessDecision]
        raise InvalidWitnessDecisionError(
            f"Rejected non-enum/prose approval '{raw}'; closed decision set is {allowed}."
        ) from exc


@dataclass(frozen=True)
class MergeWitness:
    witness_id: str
    target_revision: str
    issuer_id: str
    decision: WitnessDecision
    posture_score: float | None
    receipts: tuple[dict[str, Any], ...]
    hard_cap_triggered: str | None
    recorded_at_utc: str

    def __post_init__(self) -> None:
        # Enforce closed enum even on direct dataclass construction.
        parse_decision(self.decision)

    def to_dict(self) -> dict[str, Any]:
        return {
            "witness_id": self.witness_id,
            "target_revision": self.target_revision,
            "issuer_id": self.issuer_id,
            "decision": self.decision.value,
            "posture_score": self.posture_score,
            "receipts": list(self.receipts),
            "hard_cap_triggered": self.hard_cap_triggered,
            "recorded_at_utc": self.recorded_at_utc,
        }


def evaluate_merge_witness(
    *,
    witness_id: str,
    target_revision: str,
    issuer_id: str,
    receipts: Sequence[VerificationReceipt | Mapping[str, Any]],
    required_checks: Mapping[str, str],  # check_id -> pinned check_digest
    signing_key: bytes,
    recorded_at_utc: str,
    posture_score: float | None = None,
    ratchet_failed: bool = False,
    release_gate_failed: bool = False,
    requires_human_review: bool = False,
) -> MergeWitness:
    """Evaluate pinned receipts under non-compensable hard caps into a closed 5-value verdict."""
    serialized_receipts: list[dict[str, Any]] = []
    by_check_id: dict[str, dict[str, Any]] = {}

    for rec in receipts:
        rec_dict = rec.to_dict() if isinstance(rec, VerificationReceipt) else dict(rec)
        serialized_receipts.append(rec_dict)
        cid = rec_dict.get("check_id")
        if isinstance(cid, str) and cid:
            by_check_id[cid] = rec_dict

    # Hard cap 1: every required check must have a valid, signed receipt matching exact revision & digest.
    for check_id, pinned_digest in sorted(required_checks.items()):
        rec_dict = by_check_id.get(check_id)
        if rec_dict is None:
            return MergeWitness(
                witness_id=witness_id,
                target_revision=target_revision,
                issuer_id=issuer_id,
                decision=WitnessDecision.BLOCK,
                posture_score=posture_score,
                receipts=tuple(serialized_receipts),
                hard_cap_triggered=f"missing_required_receipt:{check_id}",
                recorded_at_utc=recorded_at_utc,
            )

        ver = verify_receipt(
            rec_dict,
            signing_key=signing_key,
            expected_check_digest=pinned_digest,
            expected_revision=target_revision,
        )
        if not ver.valid:
            return MergeWitness(
                witness_id=witness_id,
                target_revision=target_revision,
                issuer_id=issuer_id,
                decision=WitnessDecision.BLOCK,
                posture_score=posture_score,
                receipts=tuple(serialized_receipts),
                hard_cap_triggered=f"invalid_receipt:{check_id}:{'; '.join(ver.reasons)}",
                recorded_at_utc=recorded_at_utc,
            )

        if rec_dict.get("result") != "pass":
            return MergeWitness(
                witness_id=witness_id,
                target_revision=target_revision,
                issuer_id=issuer_id,
                decision=WitnessDecision.BLOCK,
                posture_score=posture_score,
                receipts=tuple(serialized_receipts),
                hard_cap_triggered=f"required_check_failed:{check_id}:{rec_dict.get('result')}",
                recorded_at_utc=recorded_at_utc,
            )

    if release_gate_failed:
        return MergeWitness(
            witness_id=witness_id,
            target_revision=target_revision,
            issuer_id=issuer_id,
            decision=WitnessDecision.RELEASE_FAIL,
            posture_score=posture_score,
            receipts=tuple(serialized_receipts),
            hard_cap_triggered="release_gate_failed",
            recorded_at_utc=recorded_at_utc,
        )

    if ratchet_failed:
        return MergeWitness(
            witness_id=witness_id,
            target_revision=target_revision,
            issuer_id=issuer_id,
            decision=WitnessDecision.RATCHET_FAIL,
            posture_score=posture_score,
            receipts=tuple(serialized_receipts),
            hard_cap_triggered="ratchet_regression",
            recorded_at_utc=recorded_at_utc,
        )

    if requires_human_review:
        return MergeWitness(
            witness_id=witness_id,
            target_revision=target_revision,
            issuer_id=issuer_id,
            decision=WitnessDecision.REVIEW,
            posture_score=posture_score,
            receipts=tuple(serialized_receipts),
            hard_cap_triggered=None,
            recorded_at_utc=recorded_at_utc,
        )

    return MergeWitness(
        witness_id=witness_id,
        target_revision=target_revision,
        issuer_id=issuer_id,
        decision=WitnessDecision.PASS,
        posture_score=posture_score,
        receipts=tuple(serialized_receipts),
        hard_cap_triggered=None,
        recorded_at_utc=recorded_at_utc,
    )
