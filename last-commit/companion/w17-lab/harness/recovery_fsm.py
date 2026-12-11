"""Explicit single-worker recovery state machine banning blind retries (Ch 9 Fig 9-4)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class RecoveryState(str, Enum):
    INIT = "INIT"
    RUNNING = "RUNNING"
    VERIFYING = "VERIFYING"
    ACCEPTED = "ACCEPTED"
    FAILED = "FAILED"
    UNKNOWN_OUTCOME = "UNKNOWN_OUTCOME"
    RECONCILING = "RECONCILING"
    SETTLED = "SETTLED"


class IllegalTransitionError(RuntimeError):
    """Raised on any state transition outside the recovery FSM graph."""


class BlindRetryError(IllegalTransitionError):
    """Raised whenever a caller attempts to retry from UNKNOWN_OUTCOME without reconciliation."""


MAX_HANDOFF_TAIL_LINES = 80

ALLOWED_TRANSITIONS: dict[RecoveryState, frozenset[RecoveryState]] = {
    RecoveryState.INIT: frozenset({RecoveryState.RUNNING}),
    RecoveryState.RUNNING: frozenset(
        {
            RecoveryState.VERIFYING,
            RecoveryState.FAILED,
            RecoveryState.UNKNOWN_OUTCOME,
        }
    ),
    RecoveryState.VERIFYING: frozenset({RecoveryState.ACCEPTED, RecoveryState.FAILED}),
    RecoveryState.ACCEPTED: frozenset(),
    RecoveryState.FAILED: frozenset({RecoveryState.INIT}),
    RecoveryState.UNKNOWN_OUTCOME: frozenset({RecoveryState.RECONCILING}),
    RecoveryState.RECONCILING: frozenset({RecoveryState.SETTLED}),
    RecoveryState.SETTLED: frozenset({RecoveryState.INIT}),
}


@dataclass(frozen=True)
class HandoffNote:
    attempt_number: int
    last_command: str
    output_tail: tuple[str, ...]
    reconciled_receipt_ids: tuple[str, ...]
    reason: str

    @classmethod
    def create(
        cls,
        *,
        attempt_number: int,
        last_command: str,
        raw_output: str,
        reconciled_receipt_ids: tuple[str, ...] = (),
        reason: str = "",
    ) -> "HandoffNote":
        lines = raw_output.splitlines()
        bounded = tuple(lines[-MAX_HANDOFF_TAIL_LINES:])
        return cls(
            attempt_number=attempt_number,
            last_command=last_command,
            output_tail=bounded,
            reconciled_receipt_ids=reconciled_receipt_ids,
            reason=reason,
        )


@dataclass(frozen=True)
class TransitionRecord:
    from_state: RecoveryState
    to_state: RecoveryState
    timestamp_utc: str
    grant_id: str | None
    note: str


class RecoveryFSM:
    """Tracks execution lifecycle, grant revocation, reconciliation, and replacement handoff."""

    def __init__(self, leaf_id: str, manifest_digest: str) -> None:
        self.leaf_id = leaf_id
        self.manifest_digest = manifest_digest
        self.state: RecoveryState = RecoveryState.INIT
        self.attempt_number: int = 0
        self.active_grant_id: str | None = None
        self.revoked_grants: set[str] = set()
        self.settled_receipts: list[str] = []
        self.handoff_notes: list[HandoffNote] = []
        self.history: list[TransitionRecord] = []

    def _record(self, target: RecoveryState, timestamp_utc: str, note: str) -> None:
        self.history.append(
            TransitionRecord(
                from_state=self.state,
                to_state=target,
                timestamp_utc=timestamp_utc,
                grant_id=self.active_grant_id,
                note=note,
            )
        )
        self.state = target

    def _validate_target(self, target: RecoveryState) -> None:
        if self.state == RecoveryState.UNKNOWN_OUTCOME and target in {
            RecoveryState.RUNNING,
            RecoveryState.INIT,
            RecoveryState.VERIFYING,
        }:
            raise BlindRetryError(
                f"Blind retry from UNKNOWN_OUTCOME to {target.value} is forbidden; "
                "must transition via RECONCILING -> SETTLED first."
            )
        if target not in ALLOWED_TRANSITIONS[self.state]:
            raise IllegalTransitionError(
                f"Illegal recovery FSM transition: {self.state.value} -> {target.value}."
            )

    def start(self, grant_id: str, timestamp_utc: str) -> None:
        self._validate_target(RecoveryState.RUNNING)
        if not grant_id or not grant_id.strip():
            raise ValueError("A non-empty active grant_id is required to enter RUNNING.")
        if grant_id in self.revoked_grants:
            raise PermissionError(f"Grant '{grant_id}' was previously revoked and cannot be reused.")
        self.attempt_number += 1
        self.active_grant_id = grant_id
        self._record(RecoveryState.RUNNING, timestamp_utc, f"attempt={self.attempt_number} started")

    def enter_verifying(self, timestamp_utc: str, worker_exit_note: str = "worker declared done") -> None:
        self._validate_target(RecoveryState.VERIFYING)
        self._record(RecoveryState.VERIFYING, timestamp_utc, worker_exit_note)

    def accept(self, timestamp_utc: str, receipt_id: str) -> None:
        self._validate_target(RecoveryState.ACCEPTED)
        if not receipt_id or not receipt_id.strip():
            raise ValueError("An independent verification receipt_id is required to enter ACCEPTED.")
        self._record(RecoveryState.ACCEPTED, timestamp_utc, f"accepted via receipt {receipt_id}")

    def fail(
        self,
        timestamp_utc: str,
        *,
        last_command: str,
        raw_output: str,
        reason: str,
    ) -> HandoffNote:
        self._validate_target(RecoveryState.FAILED)
        if self.active_grant_id:
            self.revoked_grants.add(self.active_grant_id)
            self.active_grant_id = None
        note = HandoffNote.create(
            attempt_number=self.attempt_number,
            last_command=last_command,
            raw_output=raw_output,
            reconciled_receipt_ids=tuple(self.settled_receipts),
            reason=reason,
        )
        self.handoff_notes.append(note)
        self._record(RecoveryState.FAILED, timestamp_utc, reason)
        return note

    def interrupt_unknown_outcome(
        self,
        timestamp_utc: str,
        *,
        unconfirmed_effect: str,
        last_command: str = "",
        raw_output: str = "",
    ) -> HandoffNote:
        """Record interruption with an unconfirmed external effect and revoke the dead grant."""
        self._validate_target(RecoveryState.UNKNOWN_OUTCOME)
        if self.active_grant_id:
            self.revoked_grants.add(self.active_grant_id)
            self.active_grant_id = None
        note = HandoffNote.create(
            attempt_number=self.attempt_number,
            last_command=last_command,
            raw_output=raw_output,
            reconciled_receipt_ids=tuple(self.settled_receipts),
            reason=f"unknown_outcome: {unconfirmed_effect}",
        )
        self.handoff_notes.append(note)
        self._record(
            RecoveryState.UNKNOWN_OUTCOME,
            timestamp_utc,
            f"grant revoked; unconfirmed effect: {unconfirmed_effect}",
        )
        return note

    def begin_reconciling(self, timestamp_utc: str, idempotency_key: str) -> None:
        self._validate_target(RecoveryState.RECONCILING)
        self._record(RecoveryState.RECONCILING, timestamp_utc, f"reconciling {idempotency_key}")

    def settle(self, timestamp_utc: str, reconciliation_receipt_id: str, disposition: str) -> None:
        self._validate_target(RecoveryState.SETTLED)
        if not reconciliation_receipt_id or not reconciliation_receipt_id.strip():
            raise ValueError("reconciliation_receipt_id is required to enter SETTLED.")
        self.settled_receipts.append(reconciliation_receipt_id)
        self._record(
            RecoveryState.SETTLED,
            timestamp_utc,
            f"settled via {reconciliation_receipt_id}: {disposition}",
        )

    def prepare_replacement_attempt(self, timestamp_utc: str) -> None:
        """Reset from SETTLED or FAILED back to INIT so a fresh worker can launch with a fresh grant."""
        self._validate_target(RecoveryState.INIT)
        self._record(RecoveryState.INIT, timestamp_utc, "ready for fresh-grant replacement attempt")
