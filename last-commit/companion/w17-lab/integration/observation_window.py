"""14-night observation window state machine and one-step rehearsed rollback to D0 (Ch 12 Fig 12-5)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ObservationState(str, Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    HELD = "held"
    ROLLED_BACK = "rolled_back"


@dataclass(frozen=True)
class NightlyCycleObservation:
    night_index: int
    service_date: str
    attributed_events: int
    total_events: int
    incidents: int = 0
    reverts: int = 0
    rework: int = 0
    invariant_breaches: int = 0


@dataclass(frozen=True)
class RollbackReceipt:
    from_digest: str
    to_digest: str
    operator_id: str
    rehearsal_receipt_id: str
    reason: str
    executed_at_utc: str
    requires_second_merge: bool
    preserved_ledger_for_reconciliation: bool


class ObservationWindow:
    """Tracks a deployed digest D1 across 14 nightly cycles before declaring validation.

    Remains 'pending' until BOTH required_nights (14) have elapsed AND attribution
    completeness >= threshold with zero reverts, rework, incidents, or invariant breaches.
    """

    def __init__(
        self,
        *,
        release_digest: str,  # D1
        prior_release_digest: str,  # D0
        rollback_rehearsal_receipt_id: str,
        required_nights: int = 14,
        attribution_threshold: float = 0.95,
    ) -> None:
        if required_nights <= 0:
            raise ValueError("required_nights must be positive.")
        if not (0.0 < attribution_threshold <= 1.0):
            raise ValueError("attribution_threshold must lie in (0.0, 1.0].")
        if not rollback_rehearsal_receipt_id or not rollback_rehearsal_receipt_id.strip():
            raise ValueError("rollback_rehearsal_receipt_id must be recorded before observation starts.")

        self.release_digest = release_digest
        self.prior_release_digest = prior_release_digest
        self.active_digest = release_digest
        self.rollback_rehearsal_receipt_id = rollback_rehearsal_receipt_id.strip()
        self.required_nights = required_nights
        self.attribution_threshold = attribution_threshold

        self.state: ObservationState = ObservationState.PENDING
        self.pending_reason: str | None = f"awaiting {required_nights} nightly cycles"
        self.hold_reason: str | None = None
        self.rollback_receipt: RollbackReceipt | None = None
        self._cycles: list[NightlyCycleObservation] = []

    @property
    def nights_elapsed(self) -> int:
        return len(self._cycles)

    @property
    def attribution_completeness(self) -> float:
        total = sum(c.total_events for c in self._cycles)
        if total == 0:
            return 0.0
        attributed = sum(c.attributed_events for c in self._cycles)
        return attributed / total

    def record_night(self, obs: NightlyCycleObservation) -> ObservationState:
        """Record one nightly operating cycle and re-evaluate observation status."""
        if self.state in {ObservationState.HELD, ObservationState.ROLLED_BACK}:
            raise RuntimeError(f"Cannot record nightly observations while state is '{self.state.value}'.")
        if obs.total_events < 0 or obs.attributed_events < 0 or obs.attributed_events > obs.total_events:
            raise ValueError("Invalid event attribution counts in NightlyCycleObservation.")

        self._cycles.append(obs)

        if obs.incidents > 0 or obs.reverts > 0 or obs.rework > 0 or obs.invariant_breaches > 0:
            self.state = ObservationState.HELD
            self.pending_reason = None
            self.hold_reason = (
                f"night {obs.night_index} ({obs.service_date}): "
                f"incidents={obs.incidents}, reverts={obs.reverts}, "
                f"rework={obs.rework}, invariant_breaches={obs.invariant_breaches}"
            )
            return self.state

        return self._evaluate_closure()

    def update_attribution(self, night_index: int, attributed_events: int) -> ObservationState:
        """Backfill delayed incident/event attribution for an already recorded night."""
        if self.state in {ObservationState.HELD, ObservationState.ROLLED_BACK}:
            return self.state
        for idx, c in enumerate(self._cycles):
            if c.night_index == night_index:
                if attributed_events < 0 or attributed_events > c.total_events:
                    raise ValueError("attributed_events out of bounds.")
                self._cycles[idx] = NightlyCycleObservation(
                    night_index=c.night_index,
                    service_date=c.service_date,
                    attributed_events=attributed_events,
                    total_events=c.total_events,
                    incidents=c.incidents,
                    reverts=c.reverts,
                    rework=c.rework,
                    invariant_breaches=c.invariant_breaches,
                )
                return self._evaluate_closure()
        raise KeyError(f"Night {night_index} not recorded.")

    def _evaluate_closure(self) -> ObservationState:
        if self.nights_elapsed < self.required_nights:
            self.state = ObservationState.PENDING
            self.pending_reason = f"only {self.nights_elapsed}/{self.required_nights} nights elapsed"
            return self.state

        comp = self.attribution_completeness
        if comp < self.attribution_threshold:
            self.state = ObservationState.PENDING
            self.pending_reason = (
                f"attribution_incomplete: {comp:.3f} < {self.attribution_threshold:.3f} "
                f"(stays pending, never zero or pass)"
            )
            return self.state

        self.state = ObservationState.VALIDATED
        self.pending_reason = None
        return self.state

    def hold(self, reason: str) -> ObservationState:
        """Explicitly place rollout on hold (e.g., operator stop or guardrail trip)."""
        if self.state == ObservationState.ROLLED_BACK:
            raise RuntimeError("Release is already rolled back.")
        self.state = ObservationState.HELD
        self.pending_reason = None
        self.hold_reason = reason
        return self.state

    def execute_rollback(
        self,
        *,
        operator_id: str,
        reason: str,
        executed_at_utc: str,
    ) -> RollbackReceipt:
        """One-step rehearsed rollback straight back to prior digest D0 without a second merge."""
        if self.state not in {ObservationState.HELD, ObservationState.PENDING}:
            raise RuntimeError(f"Cannot roll back from state '{self.state.value}'.")
        if not operator_id or not operator_id.strip():
            raise ValueError("operator_id is required to execute rollback.")

        receipt = RollbackReceipt(
            from_digest=self.active_digest,
            to_digest=self.prior_release_digest,
            operator_id=operator_id.strip(),
            rehearsal_receipt_id=self.rollback_rehearsal_receipt_id,
            reason=reason,
            executed_at_utc=executed_at_utc,
            requires_second_merge=False,
            preserved_ledger_for_reconciliation=True,
        )
        self.active_digest = self.prior_release_digest
        self.state = ObservationState.ROLLED_BACK
        self.rollback_receipt = receipt
        return receipt
