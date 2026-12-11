"""5-layer Dynamic IP asset stack and per-component rights ledger (Ch 20 Table 20-1 & Fig 20-2).

Tracks core action statuses Train, Retain, Transfer, Distribute (plus extended
access, modify, serve) using C (Cleared), S (Scoped/Conditional), H (Hold).
A digest proves identity; only a sourced grant records permission.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class AssetLayer(str, Enum):
    L1_CONTRACTS_AND_ORACLES = "contracts_and_oracles"
    L2_CANON_AND_WORKPLANS = "canon_and_workplans"
    L3_HARNESS_AND_EVALS = "harness_rules_and_eval_suites"
    L4_TRACES_WEIGHTS_SOLVERS = "traces_weights_and_solvers"
    L5_PROVENANCE_AND_INTENT = "provenance_and_intent_records"


class ActionStatus(str, Enum):
    CLEARED = "C"  # Verified written grant
    SCOPED = "S"  # Conditional / scoped terms
    HOLD = "H"  # Unknown, restricted, or withdrawn — fail-closed


CORE_ACTIONS = ("train", "retain", "transfer", "distribute")
EXTENDED_ACTIONS = ("access", "modify", "serve")
ALL_ACTIONS = CORE_ACTIONS + EXTENDED_ACTIONS


@dataclass
class RightsEntry:
    inventory_id: str
    asset_id: str
    layer: AssetLayer
    origin: str
    owner: str
    grant_id: str
    content_digest: str
    cadence: str
    train: ActionStatus
    retain: ActionStatus
    transfer: ActionStatus
    distribute: ActionStatus
    access: ActionStatus = ActionStatus.CLEARED
    modify: ActionStatus = ActionStatus.SCOPED
    serve: ActionStatus = ActionStatus.CLEARED
    grant_status: str = "active"  # active | withdrawn
    withdrawal_reason: str | None = None
    counsel_note: str = "Illustrative W-17 inventory row; counsel review required for legal determinations."

    def status_for(self, action: str) -> ActionStatus:
        if action not in ALL_ACTIONS:
            raise ValueError(f"Unknown rights action '{action}'; expected one of {ALL_ACTIONS}.")
        return getattr(self, action)

    def to_dict(self) -> dict[str, str | None]:
        return {
            "inventory_id": self.inventory_id,
            "asset_id": self.asset_id,
            "layer": self.layer.value,
            "origin": self.origin,
            "owner": self.owner,
            "grant_id": self.grant_id,
            "content_digest": self.content_digest,
            "cadence": self.cadence,
            "train": self.train.value,
            "retain": self.retain.value,
            "transfer": self.transfer.value,
            "distribute": self.distribute.value,
            "access": self.access.value,
            "modify": self.modify.value,
            "serve": self.serve.value,
            "grant_status": self.grant_status,
            "withdrawal_reason": self.withdrawal_reason,
        }


class RightsLedger:
    """Per-component Dynamic IP rights ledger spanning all five generator stack layers."""

    def __init__(self) -> None:
        self._entries: dict[str, RightsEntry] = {}

    def register(self, entry: RightsEntry) -> None:
        if entry.asset_id in self._entries:
            raise ValueError(f"Asset '{entry.asset_id}' is already registered in rights ledger.")
        self._entries[entry.asset_id] = entry

    def get(self, asset_id: str) -> RightsEntry:
        if asset_id not in self._entries:
            raise KeyError(f"Asset '{asset_id}' not found in rights ledger.")
        return self._entries[asset_id]

    def entries_by_layer(self, layer: AssetLayer) -> tuple[RightsEntry, ...]:
        return tuple(e for e in self._entries.values() if e.layer == layer)

    def all_layers_covered(self) -> bool:
        present = {e.layer for e in self._entries.values()}
        return present == set(AssetLayer)

    def is_action_permitted(self, asset_id: str, action: str, *, allow_scoped: bool = True) -> bool:
        entry = self.get(asset_id)
        if entry.grant_status != "active":
            return False
        status = entry.status_for(action)
        if status == ActionStatus.CLEARED:
            return True
        if status == ActionStatus.SCOPED:
            return allow_scoped
        return False

    def withdraw_grant(self, grant_id: str, reason: str) -> tuple[str, ...]:
        """Withdraw a grant, placing every bound asset into HOLD across all actions."""
        affected: list[str] = []
        for asset_id, entry in self._entries.items():
            if entry.grant_id == grant_id:
                entry.grant_status = "withdrawn"
                entry.withdrawal_reason = reason
                entry.train = ActionStatus.HOLD
                entry.retain = ActionStatus.HOLD
                entry.transfer = ActionStatus.HOLD
                entry.distribute = ActionStatus.HOLD
                entry.access = ActionStatus.HOLD
                entry.modify = ActionStatus.HOLD
                entry.serve = ActionStatus.HOLD
                affected.append(asset_id)
        return tuple(sorted(affected))

    def all_entries(self) -> tuple[RightsEntry, ...]:
        return tuple(self._entries[k] for k in sorted(self._entries))


def build_w17_rights_ledger() -> RightsLedger:
    """Build the canonical 5-layer W-17 asset stack rights inventory (matches Fig 20-2)."""
    ledger = RightsLedger()
    rows = (
        RightsEntry(
            inventory_id="INV-W17-01",
            asset_id="contract_w17",
            layer=AssetLayer.L1_CONTRACTS_AND_ORACLES,
            origin="internal_and_client",
            owner="product_owner",
            grant_id="grant-internal-w17",
            content_digest="sha256:" + "11" * 32,
            cadence="per_release",
            train=ActionStatus.SCOPED,
            retain=ActionStatus.CLEARED,
            transfer=ActionStatus.SCOPED,
            distribute=ActionStatus.HOLD,
        ),
        RightsEntry(
            inventory_id="INV-W17-02",
            asset_id="protected_oracle_w17",
            layer=AssetLayer.L1_CONTRACTS_AND_ORACLES,
            origin="internal",
            owner="product_owner",
            grant_id="grant-internal-w17",
            content_digest="sha256:" + "12" * 32,
            cadence="per_release",
            train=ActionStatus.HOLD,
            retain=ActionStatus.CLEARED,
            transfer=ActionStatus.SCOPED,
            distribute=ActionStatus.HOLD,
        ),
        RightsEntry(
            inventory_id="INV-W17-03",
            asset_id="workplan_w17",
            layer=AssetLayer.L2_CANON_AND_WORKPLANS,
            origin="internal_and_open",
            owner="platform_steward",
            grant_id="grant-internal-w17",
            content_digest="sha256:" + "21" * 32,
            cadence="per_milestone",
            train=ActionStatus.CLEARED,
            retain=ActionStatus.CLEARED,
            transfer=ActionStatus.CLEARED,
            distribute=ActionStatus.SCOPED,
        ),
        RightsEntry(
            inventory_id="INV-W17-04",
            asset_id="harness_rules_and_evals",
            layer=AssetLayer.L3_HARNESS_AND_EVALS,
            origin="internal_bugs",
            owner="platform_steward",
            grant_id="grant-internal-w17",
            content_digest="sha256:" + "31" * 32,
            cadence="per_escaped_defect",
            train=ActionStatus.SCOPED,
            retain=ActionStatus.CLEARED,
            transfer=ActionStatus.CLEARED,
            distribute=ActionStatus.HOLD,
        ),
        RightsEntry(
            inventory_id="INV-W17-05",
            asset_id="zone_resolver",
            layer=AssetLayer.L4_TRACES_WEIGHTS_SOLVERS,
            origin="third_party_helper",
            owner="platform_steward",
            grant_id="grant-tz-helper-v1",
            content_digest="sha256:" + "41" * 32,
            cadence="per_tune_or_campaign",
            train=ActionStatus.HOLD,
            retain=ActionStatus.SCOPED,
            transfer=ActionStatus.HOLD,
            distribute=ActionStatus.HOLD,
        ),
        RightsEntry(
            inventory_id="INV-W17-06",
            asset_id="provenance_and_release_records",
            layer=AssetLayer.L5_PROVENANCE_AND_INTENT,
            origin="system_generated",
            owner="nightly_oncall",
            grant_id="grant-internal-audit",
            content_digest="sha256:" + "51" * 32,
            cadence="continuous",
            train=ActionStatus.HOLD,
            retain=ActionStatus.SCOPED,
            transfer=ActionStatus.SCOPED,
            distribute=ActionStatus.HOLD,
        ),
    )
    for row in rows:
        ledger.register(row)
    return ledger
