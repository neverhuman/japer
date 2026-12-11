"""Directed lineage graph, withdrawn-grant taint propagation, and clean-room regeneration manifest (Ch 20 Fig 20-3)."""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Any

from .rights_ledger import AssetLayer

DISPOSITION_OPTIONS: tuple[str, ...] = (
    "revoke_access",
    "retrain_or_rebuild_clean",
    "replace_component",
    "counsel_review",
)


@dataclass
class LineageNode:
    node_id: str
    kind: str  # input | component | transform | evaluator | checkpoint | receipt | release
    layer: AssetLayer
    grant_id: str
    content_digest: str
    status: str = "ok"  # ok | revoked | stop_use | stale_invalidated


@dataclass(frozen=True)
class LineageEdge:
    source_id: str
    target_id: str
    relation: str = "derived_into"  # derived_into | evaluated_by | packaged_into


@dataclass(frozen=True)
class CleanRoomRegenerationManifest:
    withdrawn_grant_id: str
    reason: str
    timestamp_utc: str
    revoked_nodes: tuple[str, ...]
    tainted_stop_use_nodes: tuple[str, ...]
    invalidated_receipts: tuple[str, ...]
    reusable_clean_nodes: dict[str, str]  # node_id -> content_digest
    replacement_required: tuple[str, ...]
    rebuild_order: tuple[str, ...]
    disposition_options: tuple[str, ...]
    manifest_digest: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "withdrawn_grant_id": self.withdrawn_grant_id,
            "reason": self.reason,
            "timestamp_utc": self.timestamp_utc,
            "revoked_nodes": list(self.revoked_nodes),
            "tainted_stop_use_nodes": list(self.tainted_stop_use_nodes),
            "invalidated_receipts": list(self.invalidated_receipts),
            "reusable_clean_nodes": dict(sorted(self.reusable_clean_nodes.items())),
            "replacement_required": list(self.replacement_required),
            "rebuild_order": list(self.rebuild_order),
            "disposition_options": list(self.disposition_options),
            "manifest_digest": self.manifest_digest,
        }


@dataclass(frozen=True)
class TaintReport:
    withdrawn_grant_id: str
    revoked_nodes: tuple[str, ...]
    stop_use_nodes: tuple[str, ...]
    invalidated_receipts: tuple[str, ...]
    unaffected_nodes: tuple[str, ...]
    regeneration_manifest: CleanRoomRegenerationManifest


class LineageGraph:
    """Directed acyclic lineage graph propagating grant withdrawals into stop-use and rebuild plans."""

    def __init__(self) -> None:
        self._nodes: dict[str, LineageNode] = {}
        self._outgoing: dict[str, list[LineageEdge]] = defaultdict(list)
        self._incoming: dict[str, list[LineageEdge]] = defaultdict(list)

    def add_node(self, node: LineageNode) -> None:
        if node.node_id in self._nodes:
            raise ValueError(f"Lineage node '{node.node_id}' already exists.")
        self._nodes[node.node_id] = node

    def add_edge(self, source_id: str, target_id: str, relation: str = "derived_into") -> None:
        if source_id not in self._nodes:
            raise KeyError(f"Unknown source node '{source_id}'.")
        if target_id not in self._nodes:
            raise KeyError(f"Unknown target node '{target_id}'.")
        if source_id == target_id or self._can_reach(target_id, source_id):
            raise ValueError(f"Adding edge {source_id} -> {target_id} would create a lineage cycle.")
        edge = LineageEdge(source_id=source_id, target_id=target_id, relation=relation)
        self._outgoing[source_id].append(edge)
        self._incoming[target_id].append(edge)

    def _can_reach(self, start: str, goal: str) -> bool:
        visited: set[str] = set()
        queue = deque([start])
        while queue:
            cur = queue.popleft()
            if cur == goal:
                return True
            if cur in visited:
                continue
            visited.add(cur)
            for edge in self._outgoing.get(cur, ()):
                queue.append(edge.target_id)
        return False

    def get_node(self, node_id: str) -> LineageNode:
        return self._nodes[node_id]

    def _topological_subset(self, subset: set[str]) -> tuple[str, ...]:
        indeg: dict[str, int] = {nid: 0 for nid in subset}
        for nid in subset:
            for edge in self._incoming.get(nid, ()):
                if edge.source_id in subset:
                    indeg[nid] += 1
        ready = sorted(nid for nid, d in indeg.items() if d == 0)
        order: list[str] = []
        while ready:
            cur = ready.pop(0)
            order.append(cur)
            for edge in self._outgoing.get(cur, ()):
                if edge.target_id in subset:
                    indeg[edge.target_id] -= 1
                    if indeg[edge.target_id] == 0:
                        ready.append(edge.target_id)
                        ready.sort()
        return tuple(order)

    def propagate_grant_withdrawal(
        self,
        grant_id: str,
        *,
        reason: str,
        timestamp_utc: str,
    ) -> TaintReport:
        """Mark nodes bound to grant_id as revoked and forward-propagate stop-use taint."""
        revoked = sorted(nid for nid, node in self._nodes.items() if node.grant_id == grant_id)
        if not revoked:
            raise KeyError(f"No lineage node is bound to grant '{grant_id}'.")

        for nid in revoked:
            self._nodes[nid].status = "revoked"

        stop_use: set[str] = set()
        invalidated_receipts: set[str] = set()
        queue = deque(revoked)
        visited: set[str] = set(revoked)

        while queue:
            cur = queue.popleft()
            for edge in self._outgoing.get(cur, ()):
                nxt = edge.target_id
                if nxt in visited:
                    continue
                visited.add(nxt)
                node = self._nodes[nxt]
                if node.kind == "receipt":
                    node.status = "stale_invalidated"
                    invalidated_receipts.add(nxt)
                else:
                    node.status = "stop_use"
                    stop_use.add(nxt)
                queue.append(nxt)

        tainted_all = set(revoked) | stop_use | invalidated_receipts
        unaffected = sorted(nid for nid in self._nodes if nid not in tainted_all)
        reusable_clean = {nid: self._nodes[nid].content_digest for nid in unaffected}
        rebuild_subset = set(revoked) | stop_use
        rebuild_order = self._topological_subset(rebuild_subset)

        manifest_body = {
            "withdrawn_grant_id": grant_id,
            "reason": reason,
            "timestamp_utc": timestamp_utc,
            "revoked_nodes": revoked,
            "tainted_stop_use_nodes": sorted(stop_use),
            "invalidated_receipts": sorted(invalidated_receipts),
            "reusable_clean_nodes": reusable_clean,
            "replacement_required": revoked,
            "rebuild_order": list(rebuild_order),
            "disposition_options": list(DISPOSITION_OPTIONS),
        }
        digest = "sha256:" + hashlib.sha256(
            json.dumps(manifest_body, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
        ).hexdigest()

        manifest = CleanRoomRegenerationManifest(
            withdrawn_grant_id=grant_id,
            reason=reason,
            timestamp_utc=timestamp_utc,
            revoked_nodes=tuple(revoked),
            tainted_stop_use_nodes=tuple(sorted(stop_use)),
            invalidated_receipts=tuple(sorted(invalidated_receipts)),
            reusable_clean_nodes=reusable_clean,
            replacement_required=tuple(revoked),
            rebuild_order=rebuild_order,
            disposition_options=DISPOSITION_OPTIONS,
            manifest_digest=digest,
        )

        return TaintReport(
            withdrawn_grant_id=grant_id,
            revoked_nodes=tuple(revoked),
            stop_use_nodes=tuple(sorted(stop_use)),
            invalidated_receipts=tuple(sorted(invalidated_receipts)),
            unaffected_nodes=tuple(unaffected),
            regeneration_manifest=manifest,
        )


def build_w17_lineage_graph() -> LineageGraph:
    """Construct the Order W-17 lineage graph isolating zone_resolver under grant-tz-helper-v1."""
    g = LineageGraph()
    nodes = (
        LineageNode("contract_w17", "input", AssetLayer.L1_CONTRACTS_AND_ORACLES, "grant-internal-w17", "sha256:" + "01" * 32),
        LineageNode("protected_oracle_w17", "evaluator", AssetLayer.L1_CONTRACTS_AND_ORACLES, "grant-internal-w17", "sha256:" + "02" * 32),
        LineageNode("workplan_w17", "input", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "03" * 32),
        LineageNode("harness_rules", "input", AssetLayer.L3_HARNESS_AND_EVALS, "grant-internal-w17", "sha256:" + "04" * 32),
        LineageNode("queue_reader", "component", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "05" * 32),
        LineageNode("notify_ledger", "component", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "06" * 32),
        LineageNode("sink_client", "component", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "07" * 32),
        LineageNode("csv_parity", "component", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "08" * 32),
        LineageNode("zone_resolver", "component", AssetLayer.L4_TRACES_WEIGHTS_SOLVERS, "grant-tz-helper-v1", "sha256:" + "09" * 32),
        LineageNode("predictor", "transform", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "0a" * 32),
        LineageNode("service_wire", "transform", AssetLayer.L2_CANON_AND_WORKPLANS, "grant-internal-w17", "sha256:" + "0b" * 32),
        LineageNode("w17_oracle_receipt", "receipt", AssetLayer.L5_PROVENANCE_AND_INTENT, "grant-internal-audit", "sha256:" + "0c" * 32),
        LineageNode("w17_release_d1", "release", AssetLayer.L5_PROVENANCE_AND_INTENT, "grant-internal-audit", "sha256:" + "0d" * 32),
    )
    for n in nodes:
        g.add_node(n)

    # DAG edges mirroring the 7-leaf W-17 architecture
    g.add_edge("queue_reader", "predictor", "derived_into")
    g.add_edge("zone_resolver", "predictor", "derived_into")
    g.add_edge("predictor", "service_wire", "derived_into")
    g.add_edge("notify_ledger", "service_wire", "derived_into")
    g.add_edge("sink_client", "service_wire", "derived_into")
    g.add_edge("csv_parity", "service_wire", "derived_into")
    g.add_edge("service_wire", "w17_oracle_receipt", "evaluated_by")
    g.add_edge("protected_oracle_w17", "w17_oracle_receipt", "evaluated_by")
    g.add_edge("service_wire", "w17_release_d1", "packaged_into")
    g.add_edge("w17_oracle_receipt", "w17_release_d1", "packaged_into")
    return g
