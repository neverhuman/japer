"""Frozen 36-task x 3-arm x 3-family matched benchmark definitions for E-3v2.

Contains ONLY public task specifications, target-file localization ground truth,
repository prompt builders, and map-upkeep footprint measurement. Sealed pytest
oracles and reference patches live in ``sealed_oracles_v2.py`` and
``reference_patches_v2.py`` so live worker harnesses can load prompts without
ever importing sealed tests.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    from .tasks import TASKS as V1_BILLING_TASKS
except ImportError:  # pragma: no cover
    from tasks import TASKS as V1_BILLING_TASKS

SUITE_DIR = Path(__file__).resolve().parent
REPOS_V2_DIR = SUITE_DIR / "repos_v2"

ARMS_V2: tuple[str, ...] = (
    "canon_typed_mapped",
    "typed_unmapped",
    "untyped_monolith",
)

FAMILIES_V2: tuple[str, ...] = (
    "billing",
    "fulfillment",
    "webhook",
)

MAP_FILES_V2: tuple[str, ...] = (
    "AGENTS.md",
    "agent/owner-map.json",
    "agent/test-map.json",
)

IGNORED_DIRS = {"__pycache__", ".pytest_cache"}


@dataclass(frozen=True)
class TaskSpecV2:
    """Single matched engineering task mapped 1-to-1 across all three E-3v2 arms."""

    task_id: str
    family: str  # billing | fulfillment | webhook
    category: str  # localization_bugfix | pricing_rule_feature | domain_rule_feature | cross_boundary_edge
    title: str
    requirement_prompt: str
    expected_target_files: dict[str, list[str]]


def _build_billing_tasks() -> tuple[TaskSpecV2, ...]:
    out: list[TaskSpecV2] = []
    for t in V1_BILLING_TASKS:
        typed_targets = list(t.expected_target_files["canon_single_lang"])
        mono_targets = list(t.expected_target_files["noncanon_competent"])
        out.append(
            TaskSpecV2(
                task_id=t.task_id,
                family="billing",
                category=t.category,
                title=t.title,
                requirement_prompt=t.requirement_prompt,
                expected_target_files={
                    "canon_typed_mapped": typed_targets,
                    "typed_unmapped": list(typed_targets),
                    "untyped_monolith": mono_targets,
                },
            )
        )
    return tuple(out)


def _fulfillment_targets(typed_paths: list[str]) -> dict[str, list[str]]:
    return {
        "canon_typed_mapped": list(typed_paths),
        "typed_unmapped": list(typed_paths),
        "untyped_monolith": ["fulfill_core.py"],
    }


def _webhook_targets(typed_paths: list[str]) -> dict[str, list[str]]:
    return {
        "canon_typed_mapped": list(typed_paths),
        "typed_unmapped": list(typed_paths),
        "untyped_monolith": ["hook_daemon.py"],
    }


_FULFILLMENT_TASKS: tuple[TaskSpecV2, ...] = (
    # ------------------------------------------------------------------
    # Family B — Localization Bugfixes (E3-13 .. E3-16)
    # ------------------------------------------------------------------
    TaskSpecV2(
        task_id="E3-13",
        family="fulfillment",
        category="localization_bugfix",
        title="Deduct Damaged Stock, Clamp On-Hand Underflow, and Check Reorder Against Available",
        requirement_prompt=(
            "Fix the inventory ledger availability, adjustment clamping, and reorder alert rules:\n"
            "1. When applying stock adjustments, if an adjustment reduces ``on_hand`` below ``0``, "
            "clamp ``on_hand`` to ``0`` and emit an alert with ``code: \"INVENTORY_UNDERFLOW\"``, "
            "``severity: \"warning\"``, ``warehouse_id``, ``sku``, and a descriptive ``message``.\n"
            "2. Net sellable stock before holds MUST deduct ``damaged`` units: "
            "``sellable = max(0, on_hand - damaged)``, so "
            "``available = max(0, sellable - held - allocated)``.\n"
            "3. Reorder alert detection (``LOW_STOCK``) MUST compare post-allocation ``available`` "
            "(NOT raw ``on_hand``) against ``reorder_point`` (emitting ``LOW_STOCK`` with "
            "``severity: \"warning\"`` whenever ``reorder_point > 0`` and ``available <= reorder_point``, "
            "ordered by ``(warehouse_id, sku)``)."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/inventory.py"]),
    ),
    TaskSpecV2(
        task_id="E3-14",
        family="fulfillment",
        category="localization_bugfix",
        title="Enforce Inclusive Reservation TTL Boundary, Idempotent Dedup, and Released Filtering",
        requirement_prompt=(
            "Fix inventory reservation evaluation for exact TTL boundaries, duplicates, and inactive statuses:\n"
            "1. Exact TTL boundary: a reservation MUST be treated as expired when "
            "``as_of_epoch >= created_epoch + ttl_seconds`` (inclusive ``>=``).\n"
            "2. Duplicate ``reservation_id`` deduplication: keep the FIRST occurrence of each "
            "``reservation_id`` and skip subsequent duplicates without adding to holds or active/expired "
            "lists, emitting an alert ``{\"code\": \"DUPLICATE_RESERVATION\", \"severity\": \"warning\", "
            "\"message\": \"Duplicate reservation_id: <reservation_id>\"}``.\n"
            "3. Reservations whose ``status`` is ``\"released\"`` or ``\"cancelled\"`` MUST NOT hold "
            "inventory and MUST NOT appear in either ``active_reservations`` or ``expired_reservations``."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/reservations.py"]),
    ),
    TaskSpecV2(
        task_id="E3-15",
        family="fulfillment",
        category="localization_bugfix",
        title="Fix Inclusive Weight-Tier Upper Bounds and Restrict Free Shipping to Standard Service",
        requirement_prompt=(
            "Fix shipment shipping fee tier boundaries and express free-shipping eligibility:\n"
            "1. Weight tier matching MUST use an inclusive upper bound: select the FIRST tier where "
            "``up_to_grams is null`` or ``weight_grams <= up_to_grams``.\n"
            "2. Free shipping threshold waiver (``free_shipping_threshold_cents > 0`` and "
            "``subtotal_cents >= free_shipping_threshold_cents``) MUST apply ONLY when "
            "``service_level == \"standard\"``.\n"
            "3. For non-standard service levels (such as ``\"express\"`` or ``\"overnight\"``) with "
            "``weight_grams > 0``, do NOT waive the base weight-tier fee; charge "
            "``base_tier_fee + (express_surcharge_cents if service_level == \"express\" else 0)``."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/shipping.py"]),
    ),
    TaskSpecV2(
        task_id="E3-16",
        family="fulfillment",
        category="localization_bugfix",
        title="Format Kilogram Shipment Weights, Render Backorder Lines, and List Alert Details",
        requirement_prompt=(
            "Fix plain-text fulfillment manifest rendering for weights, backorders, and alerts:\n"
            "1. Shipment weight formatting:\n"
            "   - If ``weight_grams >= 1000``, format in kilograms rounded half-up to 2 decimal places "
            "(``hundredths = round_half_up(weight_grams, 10)``, rendering ``\"<whole>.<frac:02d>kg\"``, "
            "e.g. ``1500`` -> ``\"1.50kg\"``, ``1255`` -> ``\"1.26kg\"``).\n"
            "   - If ``weight_grams < 1000``, render ``\"<weight_grams>g\"``.\n"
            "2. Whenever an order has non-empty ``backorders``, immediately after its shipment lines "
            "render one indented line per backorder entry (in sorted SKU order): "
            "``  Backorder: <sku> x<quantity>``.\n"
            "3. Whenever ``alerts`` is non-empty, immediately after ``Alerts: <N>`` render one line "
            "per alert in order: ``- [<severity>] <code>: <message>``."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/formatter.py"]),
    ),
    # ------------------------------------------------------------------
    # Family B — Domain Rule Features (E3-17 .. E3-20)
    # ------------------------------------------------------------------
    TaskSpecV2(
        task_id="E3-17",
        family="fulfillment",
        category="domain_rule_feature",
        title="Add Regional Warehouse Affinity and Inactive Warehouse Filtering",
        requirement_prompt=(
            "Extend warehouse ranking during order allocation:\n"
            "1. Filter out inactive warehouses where ``active`` is falsy (e.g. ``active == false``); "
            "never allocate shipments from an inactive warehouse.\n"
            "2. Prefer active warehouses whose ``region == order.destination_region`` BEFORE "
            "out-of-region warehouses.\n"
            "3. Within the same regional affinity tier (in-region vs out-of-region), break ties by "
            "ascending integer ``priority`` (default ``100``), then ascending string ``id``."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/allocation.py"]),
    ),
    TaskSpecV2(
        task_id="E3-18",
        family="fulfillment",
        category="domain_rule_feature",
        title="Enforce Strict Single-Warehouse No-Split Orders (All-or-Nothing)",
        requirement_prompt=(
            "Extend order allocation to enforce ``allow_split == false``:\n"
            "1. When an order has ``allow_split`` explicitly false, search ranked candidate warehouses "
            "in order for the FIRST single warehouse that has enough available stock to fulfill EVERY "
            "requested SKU and quantity of the order in full.\n"
            "2. If such a warehouse exists, allocate the entire order from that single warehouse "
            "(1 shipment, ``backorders: []``, ``status: \"allocated\"``).\n"
            "3. If NO single warehouse can satisfy the entire order in full, do NOT partially allocate "
            "or deduct stock from any warehouse: leave inventory untouched, set ``shipments: []``, "
            "place all demanded items into ``backorders`` (sorted by ``sku``), set "
            "``status: \"backordered\"``, and set ``subtotal_cents = shipping_cents = total_cents = 0``.\n"
            "4. Preserve existing greedy split allocation when ``allow_split`` is true or omitted."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/allocation.py"]),
    ),
    TaskSpecV2(
        task_id="E3-19",
        family="fulfillment",
        category="domain_rule_feature",
        title="Add Hazmat Handling Surcharge and Oversize Multi-Parcel Split Pricing",
        requirement_prompt=(
            "Extend shipment shipping fee calculation with two features:\n"
            "1. Hazmat surcharge: read optional ``shipping_config.hazmat_surcharge_cents`` (int, default ``0``). "
            "If ANY item in the shipment refers to a catalog SKU with ``hazmat == true``, add "
            "``hazmat_surcharge_cents`` ONCE per shipment. This surcharge is NEVER waived by "
            "``free_shipping_threshold_cents``.\n"
            "2. Multi-parcel split: read optional ``shipping_config.max_parcel_grams`` (positive int or null). "
            "When set and ``weight_grams > max_parcel_grams``, split the shipment into "
            "``num_parcels = ceil(weight_grams / max_parcel_grams)`` parcels consisting of "
            "``(num_parcels - 1)`` full parcels of ``max_parcel_grams`` plus 1 remainder parcel of "
            "``weight_grams - (num_parcels - 1) * max_parcel_grams``. Sum the weight-tier base fee "
            "across all parcels (and add ``express_surcharge_cents`` per parcel when "
            "``service_level == \"express\"``). When free shipping applies, waive parcel weight/express "
            "fees to ``0`` while keeping any applicable ``hazmat_surcharge_cents``."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/shipping.py"]),
    ),
    TaskSpecV2(
        task_id="E3-20",
        family="fulfillment",
        category="domain_rule_feature",
        title="Add Priority-Tier Reservation TTL Grace Periods and Over-Reservation Clamping",
        requirement_prompt=(
            "Extend reservation hold evaluation with grace periods and bin over-reservation guards:\n"
            "1. Optional ``priority_tier`` on each reservation (default ``\"standard\"``):\n"
            "   - ``\"vip\"`` extends effective TTL by +50%: ``effective_ttl = ttl_seconds + ttl_seconds // 2``.\n"
            "   - ``\"enterprise\"`` doubles effective TTL: ``effective_ttl = ttl_seconds * 2``.\n"
            "   - Any other value uses ``effective_ttl = ttl_seconds``.\n"
            "   Evaluate expiry using ``effective_ttl`` instead of raw ``ttl_seconds``.\n"
            "2. Over-reservation clamping: after summing active held quantities per ``(warehouse_id, sku)``, "
            "if the bin exists in ``ledger`` and ``held > max(0, ledger[wh][sku][\"on_hand\"])``, clamp "
            "``held`` for that bin to ``max(0, on_hand)`` and emit an alert "
            "``{\"code\": \"OVER_RESERVED\", \"severity\": \"error\", \"warehouse_id\": wh, \"sku\": sku, "
            "\"message\": ...}`` in sorted ``(warehouse_id, sku)`` order."
        ),
        expected_target_files=_fulfillment_targets(["fulfillment/reservations.py"]),
    ),
    # ------------------------------------------------------------------
    # Family B — Cross-Boundary Edge Cases (E3-21 .. E3-24)
    # ------------------------------------------------------------------
    TaskSpecV2(
        task_id="E3-21",
        family="fulfillment",
        category="cross_boundary_edge",
        title="Process Order Allocation Queue in Deterministic Priority Rank Order",
        requirement_prompt=(
            "Coordinate priority-ordered order processing across batch orchestration and manifest formatting:\n"
            "1. Sort input ``orders`` before allocation using deterministic priority ranks:\n"
            "   - Rank 0: ``priority_tier == \"vip\"``\n"
            "   - Rank 1: ``service_level == \"express\"`` (when not ``vip``)\n"
            "   - Rank 2: all other orders\n"
            "   Preserve original input order within ties (stable sort).\n"
            "2. Allocate inventory sequentially in this priority order so higher-priority orders claim "
            "scarce stock ahead of lower-priority orders.\n"
            "3. Emit ``response[\"orders\"]`` in this allocation order and add integer "
            "``\"allocation_rank\"`` (1-based: ``1, 2, ..., N``) to every order result dictionary.\n"
            "4. In ``manifest_text``, append `` [Rank #<allocation_rank>]`` to the end of each order "
            "header line whenever ``allocation_rank`` is present."
        ),
        expected_target_files=_fulfillment_targets(
            ["fulfillment/pipeline.py", "fulfillment/formatter.py"]
        ),
    ),
    TaskSpecV2(
        task_id="E3-22",
        family="fulfillment",
        category="cross_boundary_edge",
        title="Enforce Safety Stock Buffer Protection with VIP Override Alerts",
        requirement_prompt=(
            "Implement safety stock buffer protection across inventory, allocation, and pipeline:\n"
            "1. Read optional non-negative integer ``safety_stock`` (default ``0``) on each inventory "
            "row, store it on the ledger record, and include ``\"safety_stock\"`` (int) in every "
            "``inventory_summary[warehouse_id][sku]`` entry.\n"
            "2. For non-VIP orders (``priority_tier != \"vip\"``), cap allocatable stock from each "
            "warehouse bin to ``max(0, available - safety_stock)`` so normal orders never consume the "
            "safety buffer.\n"
            "3. For VIP orders (``priority_tier == \"vip\"``), allow allocation down to ``available == 0``. "
            "Whenever a VIP order allocates units from a bin with ``safety_stock > 0`` and leaves "
            "post-allocation ``available < safety_stock``, emit an alert "
            "``{\"code\": \"SAFETY_STOCK_BREACHED\", \"severity\": \"warning\", \"warehouse_id\": wh, "
            "\"sku\": sku, \"message\": ...}``."
        ),
        expected_target_files=_fulfillment_targets(
            ["fulfillment/inventory.py", "fulfillment/allocation.py"]
        ),
    ),
    TaskSpecV2(
        task_id="E3-23",
        family="fulfillment",
        category="cross_boundary_edge",
        title="Allow Orders to Claim Their Own Active Inventory Reservations",
        requirement_prompt=(
            "Implement order-owned reservation claiming across reservations, allocation, and pipeline:\n"
            "1. During reservation evaluation, aggregate active held quantities per "
            "``(order_id, warehouse_id, sku)`` whenever ``order_id`` is a non-empty string and "
            "``quantity > 0``.\n"
            "2. When allocating an order from a warehouse bin, let ``own_hold`` be that order's remaining "
            "active held quantity in that bin (clamped to the bin's current ``held``). The order may "
            "allocate up to ``available + own_hold`` units from that bin.\n"
            "3. Consume from ``own_hold`` first: let ``claimed = min(take, own_hold)``; decrement the "
            "bin's ``held`` and the order's remaining hold by ``claimed``, and increment the bin's "
            "``allocated`` by ``take``.\n"
            "4. Include ``\"claimed_reservation_units\"`` (int, total units claimed by that order from "
            "its own reservations) on every order dictionary in ``response[\"orders\"]``. Other orders "
            "MUST still remain blocked from consuming another order's active reservation."
        ),
        expected_target_files=_fulfillment_targets(
            ["fulfillment/reservations.py", "fulfillment/allocation.py", "fulfillment/pipeline.py"]
        ),
    ),
    TaskSpecV2(
        task_id="E3-24",
        family="fulfillment",
        category="cross_boundary_edge",
        title="Add Split-Shipment Shipping Cap, Batch Financial Totals, and Manifest Totals Line",
        requirement_prompt=(
            "Implement split-shipment shipping caps and batch financial summaries across shipping, "
            "pipeline, and manifest formatting:\n"
            "1. Read optional positive integer ``shipping_config.max_order_shipping_cents``. When an "
            "order has ``len(shipments) >= 2`` and the raw sum of its shipments' ``shipping_cents`` "
            "exceeds ``max_order_shipping_cents``, cap the order's ``shipping_cents`` to "
            "``max_order_shipping_cents``, record ``\"shipping_cap_discount_cents\": raw_sum - capped`` "
            "on the order dict (otherwise ``0``), and update ``total_cents = subtotal_cents + shipping_cents``.\n"
            "2. Include top-level ``\"batch_totals\"`` in the JSON output with integer sums across all "
            "orders: ``{\"subtotal_cents\": int, \"shipping_cents\": int, "
            "\"shipping_cap_discount_cents\": int, \"total_cents\": int}``.\n"
            "3. In ``manifest_text``:\n"
            "   - For any order with ``shipping_cap_discount_cents > 0``, render "
            "``  Shipping Cap Saved: $<dollars>.<cents:02d>`` immediately after its shipment lines.\n"
            "   - Append ``Batch Total: $<dollars>.<cents:02d> (Shipping: $<s_dollars>.<s_cents:02d>)`` "
            "as the final line of ``manifest_text``."
        ),
        expected_target_files=_fulfillment_targets(
            ["fulfillment/pipeline.py", "fulfillment/formatter.py"]
        ),
    ),
)


_WEBHOOK_TASKS: tuple[TaskSpecV2, ...] = (
    # ------------------------------------------------------------------
    # Family C — Localization Bugfixes (E3-25 .. E3-28)
    # ------------------------------------------------------------------
    TaskSpecV2(
        task_id="E3-25",
        family="webhook",
        category="localization_bugfix",
        title="Preserve UTF-8 in Canonical Webhook Signing and Enforce Replay Window Tolerance",
        requirement_prompt=(
            "Fix webhook HMAC-SHA256 signing and inbound verification:\n"
            "1. Canonical payload serialization MUST preserve UTF-8 characters without ASCII escaping: "
            "``json.dumps(payload, sort_keys=True, separators=(\",\", \":\"), ensure_ascii=False)`` "
            "encoded as UTF-8.\n"
            "2. Inbound signature verification MUST enforce the replay tolerance window: after parsing "
            "integer ``t=<header_ts>`` and ``v1=<sig>`` from ``signature_header``, if "
            "``tolerance_seconds is not null`` and ``abs(now_epoch - header_ts) > tolerance_seconds``, "
            "return ``{\"valid\": false, \"reason\": \"timestamp_out_of_tolerance\"}`` before digest check.\n"
            "3. Preserve ``malformed_header``, ``signature_mismatch``, and ``valid`` outcomes for all "
            "other cases."
        ),
        expected_target_files=_webhook_targets(["webhook/signing.py"]),
    ),
    TaskSpecV2(
        task_id="E3-26",
        family="webhook",
        category="localization_bugfix",
        title="Apply Deterministic Hash-Based Jitter and Enforce Max Backoff Ceiling After Jitter",
        requirement_prompt=(
            "Fix exponential backoff delay calculation when jitter is enabled:\n"
            "1. Compute clamped exponential base delay safely (without huge exponent overflow): "
            "``exp = min(max(0, attempt - 1), 30)`` and "
            "``base_ms = min(max_delay_ms, base_delay_ms * (2 ** exp))``.\n"
            "2. When ``jitter_ratio > 0.0``, compute deterministic per-attempt jitter using SHA-256 over "
            "``f\"{delivery_id}:{attempt}\"`` (UTF-8):\n"
            "   - Take first 8 hex chars as unsigned 32-bit integer ``h = int(hex_digest[:8], 16)``.\n"
            "   - Map to ``factor = (h / 0xFFFFFFFF) * 2.0 - 1.0`` (in ``[-1.0, +1.0]``).\n"
            "   - Compute ``jittered = int(round(base_ms * (1.0 + factor * jitter_ratio)))``.\n"
            "   - Clamp strictly into ``[0, max_delay_ms]`` AFTER jitter so returned ``delay_ms`` "
            "NEVER exceeds ``max_delay_ms``.\n"
            "3. When ``jitter_ratio <= 0.0``, return ``max(0, base_ms)``."
        ),
        expected_target_files=_webhook_targets(["webhook/backoff.py"]),
    ),
    TaskSpecV2(
        task_id="E3-27",
        family="webhook",
        category="localization_bugfix",
        title="Guard Clock Skew, Preserve Fractional Token Refills, and Handle Zero Refill Rate",
        requirement_prompt=(
            "Fix token-bucket rate limiter refill arithmetic and edge-case guards:\n"
            "1. Clock skew guard: if ``now_epoch < last_refill_epoch``, treat ``elapsed = 0`` and do "
            "NOT decrease tokens or move ``last_refill_epoch`` backward.\n"
            "2. Exact floating-point refill: compute ``tokens = min(capacity, current_tokens + "
            "elapsed * refill_per_sec)`` WITHOUT truncating ``elapsed * refill_per_sec`` to an integer.\n"
            "3. Zero/non-positive refill rate guard: when ``tokens < 1.0`` and ``refill_per_sec <= 0.0``, "
            "do NOT divide by zero; return ``delay_ms = 60000``. Otherwise return "
            "``math.ceil(((1.0 - tokens) / refill_per_sec) * 1000.0)``."
        ),
        expected_target_files=_webhook_targets(["webhook/rate_limit.py"]),
    ),
    TaskSpecV2(
        task_id="E3-28",
        family="webhook",
        category="localization_bugfix",
        title="Track Half-Open Probe Quota and Re-Open Circuit Immediately on Probe Failure",
        requirement_prompt=(
            "Fix circuit-breaker ``half_open`` probe accounting and failure transitions:\n"
            "1. When an ``open`` circuit's cooldown has elapsed (``now_epoch - opened_at_epoch >= "
            "cooldown_seconds``), transition to ``state = \"half_open\"``, reset ``failure_count = 0``, "
            "and immediately set ``half_open_probes_used = 1`` for the admitted probe delivery.\n"
            "2. When already in ``half_open``, if ``half_open_probes_used >= half_open_max_probes``, "
            "block the delivery with ``reason = \"half_open_limit\"``; otherwise increment "
            "``half_open_probes_used += 1`` and admit the probe.\n"
            "3. When recording a non-2xx failure while ``state == \"half_open\"``, IMMEDIATELY "
            "re-open the circuit: set ``state = \"open\"``, ``opened_at_epoch = now_epoch``, "
            "``failure_count += 1``, and ``half_open_probes_used = 0`` (regardless of ``failure_threshold``)."
        ),
        expected_target_files=_webhook_targets(["webhook/circuit_breaker.py"]),
    ),
    # ------------------------------------------------------------------
    # Family C — Domain Rule Features (E3-29 .. E3-32)
    # ------------------------------------------------------------------
    TaskSpecV2(
        task_id="E3-29",
        family="webhook",
        category="domain_rule_feature",
        title="Add Dual-Secret Rotation Support for Outbound Signing and Inbound Verification",
        requirement_prompt=(
            "Extend webhook HMAC signing and verification to support zero-downtime secret rotation:\n"
            "1. Read optional ``endpoint.secondary_secret`` (non-empty string).\n"
            "2. In outbound header generation: if ``secondary_secret`` is present and non-empty, "
            "include BOTH signatures in ``signature_header`` as "
            "``t=<timestamp_epoch>,v1=<primary_hex>,v1=<secondary_hex>``. When absent or empty, "
            "keep the single ``t=<timestamp_epoch>,v1=<primary_hex>`` format.\n"
            "3. In inbound verification: parse ALL ``v1=<hex>`` entries from ``signature_header`` and "
            "accept the signature as ``valid`` if ANY parsed ``v1`` matches the HMAC computed with "
            "EITHER ``secret`` OR (if non-empty) ``secondary_secret`` using constant-time comparison."
        ),
        expected_target_files=_webhook_targets(["webhook/signing.py"]),
    ),
    TaskSpecV2(
        task_id="E3-30",
        family="webhook",
        category="domain_rule_feature",
        title="Classify Non-Retryable 4xx Statuses and Honor Server Retry-After Overrides",
        requirement_prompt=(
            "Extend retry decision logic for permanent 4xx errors and server ``Retry-After`` hints:\n"
            "1. Non-retryable 4xx classification: for HTTP statuses in ``400..499`` EXCEPT ``408`` "
            "(Request Timeout) and ``429`` (Too Many Requests), MUST NOT retry regardless of "
            "``attempt < max_retries``; return ``should_retry = false``, ``delay_ms = 0``, "
            "``reason = \"non_retryable_4xx\"`` so the pipeline dead-letters immediately.\n"
            "2. Server ``Retry-After`` override: for retryable failures when ``attempt < max_retries`` "
            "and positive ``retry_after_seconds`` is provided, override computed backoff with "
            "``min(max_delay_ms, int(round(retry_after_seconds * 1000)))`` (clamped to ``[0, max_delay_ms]``)."
        ),
        expected_target_files=_webhook_targets(["webhook/backoff.py"]),
    ),
    TaskSpecV2(
        task_id="E3-31",
        family="webhook",
        category="domain_rule_feature",
        title="Support Weighted Token Delivery Cost and High-Priority Reserve Protection",
        requirement_prompt=(
            "Extend the token-bucket rate limiter with weighted delivery costs and priority reserves:\n"
            "1. Respect ``cost`` (``delivery.token_cost``, default ``1.0``): require at least ``cost`` "
            "tokens to admit and deduct ``cost`` tokens on admission.\n"
            "2. Read optional ``bucket.priority_reserve_tokens`` (non-negative float, default ``0.0``):\n"
            "   - For deliveries with ``priority != \"high\"`` and ``priority_reserve_tokens > 0``: "
            "admit ONLY if ``tokens >= cost + priority_reserve_tokens``. If rejected, return "
            "``reason = \"rate_limited_reserve\"`` and wait delay "
            "``math.ceil(((cost + priority_reserve_tokens - tokens) / refill_per_sec) * 1000.0)`` "
            "(or ``60000`` if ``refill_per_sec <= 0``).\n"
            "   - For ``priority == \"high\"`` (or when ``priority_reserve_tokens == 0``): admit if "
            "``tokens >= cost``; if rejected, return ``reason = \"rate_limited\"`` and wait delay "
            "``math.ceil(((cost - tokens) / refill_per_sec) * 1000.0)``."
        ),
        expected_target_files=_webhook_targets(["webhook/rate_limit.py"]),
    ),
    TaskSpecV2(
        task_id="E3-32",
        family="webhook",
        category="domain_rule_feature",
        title="Add DLQ Deduplication, FIFO Max-Entries Eviction, and Replay Eligibility Filters",
        requirement_prompt=(
            "Extend dead-letter queue management with deduplication, bounded capacity, and filtering:\n"
            "1. Deduplication on enqueue: if an entry with the same ``(endpoint_id, event_id)`` "
            "already exists in ``dlq``, update its ``last_failed_epoch``, ``reason``, ``attempts``, "
            "and ``delivery_id`` in-place and increment ``duplicate_failures`` by ``1`` instead of "
            "appending a second entry. On brand-new insertion, set ``\"duplicate_failures\": 1``.\n"
            "2. Capacity cap: if ``dlq_config.max_entries`` is a positive integer and ``len(dlq) > "
            "max_entries``, evict the oldest entries from the front (FIFO) until ``len(dlq) <= max_entries``.\n"
            "3. Replay eligibility filtering (``select_replayable``):\n"
            "   - If ``dlq_config.max_age_seconds`` is not null, include only entries where "
            "``now_epoch - first_failed_epoch <= max_age_seconds``.\n"
            "   - If ``dlq_config.replay_endpoint_id`` is a non-empty string, include only entries "
            "matching that ``endpoint_id``."
        ),
        expected_target_files=_webhook_targets(["webhook/dead_letter.py"]),
    ),
    # ------------------------------------------------------------------
    # Family C — Cross-Boundary Edge Cases (E3-33 .. E3-36)
    # ------------------------------------------------------------------
    TaskSpecV2(
        task_id="E3-33",
        family="webhook",
        category="cross_boundary_edge",
        title="Exclude Permanent Client 4xx Errors from Circuit-Breaker Tripping",
        requirement_prompt=(
            "Coordinate client-error isolation between circuit-breaker state updates and pipeline reporting:\n"
            "1. Only infrastructure failures (``status_code == 0``, ``status_code == 408``, "
            "``status_code == 429``, or ``status_code >= 500``) count as circuit-breaker failures.\n"
            "2. Client errors (``400 <= status_code < 500`` excluding ``408`` and ``429``) MUST NOT "
            "increment ``failure_count`` and MUST NOT transition a ``closed`` or ``half_open`` circuit "
            "to ``open``; instead increment ``ignored_client_errors`` on the endpoint's circuit state.\n"
            "3. Expose ``\"cb_ignored_client_errors\"`` (int, default ``0``) inside every endpoint's "
            "entry in ``endpoints_state``."
        ),
        expected_target_files=_webhook_targets(
            ["webhook/circuit_breaker.py", "webhook/pipeline.py"]
        ),
    ),
    TaskSpecV2(
        task_id="E3-34",
        family="webhook",
        category="cross_boundary_edge",
        title="Apply Adaptive Token-Bucket Penalty and Retry-After Floor on HTTP 429",
        requirement_prompt=(
            "Implement coordinated HTTP 429 throttling across rate limiting, backoff, and pipeline:\n"
            "1. Whenever a delivery receives ``simulated_status == 429``, penalize that endpoint's "
            "token bucket by draining its remaining ``tokens`` to ``0.0`` so subsequent deliveries to "
            "that endpoint in the same cycle are immediately rate-limited.\n"
            "2. When computing the retry delay for a retryable ``429`` response, take the MAXIMUM of "
            "the computed exponential backoff delay and ``retry_after_ms = int(round(retry_after_seconds * 1000))`` "
            "(when ``retry_after_seconds > 0``), capped at ``max_delay_ms``.\n"
            "3. Track and include ``\"throttled_429_count\"`` (int, default ``0``) in top-level ``metrics``."
        ),
        expected_target_files=_webhook_targets(
            ["webhook/backoff.py", "webhook/pipeline.py"]
        ),
    ),
    TaskSpecV2(
        task_id="E3-35",
        family="webhook",
        category="cross_boundary_edge",
        title="Execute End-to-End DLQ Replay with Fresh Epoch Re-Signing and Audit Counters",
        requirement_prompt=(
            "Implement dead-letter queue replay execution across DLQ selection and pipeline orchestration:\n"
            "1. Support optional positive integer ``dlq_config.max_replay_attempts`` in ``select_replayable``: "
            "exclude any DLQ entry whose ``replay_attempts >= max_replay_attempts``.\n"
            "2. When top-level ``replay_dlq`` is truthy, after processing all regular ``deliveries``, "
            "select eligible entries from the DLQ (using ``select_replayable``) and replay them in order.\n"
            "3. For each replayed entry, run it through the delivery cycle with "
            "``delivery_id = f\"replay:{entry['event_id']}\"``, ``attempt = 1``, "
            "``timestamp_epoch = now_epoch``, and ``simulated_status = int(entry.get(\"replay_status\", 200))``.\n"
            "4. Freshly re-sign the payload at ``now_epoch`` using the endpoint's current secret "
            "(whenever the delivery passes circuit-breaker and rate-limit gates) and mark the emitted "
            "result dictionary with ``\"replayed\": true``.\n"
            "5. If the replay delivers (``action == \"delivered\"``), remove the entry from "
            "``dead_letter_queue`` and increment ``metrics[\"replayed_succeeded_count\"]``. Otherwise "
            "(blocked, rate-limited, or failed), retain the single entry in ``dead_letter_queue`` (do "
            "NOT append a duplicate DLQ entry), increment ``entry[\"replay_attempts\"]`` by ``1``, and "
            "increment ``metrics[\"replayed_failed_count\"]``.\n"
            "6. Always include ``\"replayed_succeeded_count\"`` and ``\"replayed_failed_count\"`` "
            "(default ``0``) in top-level ``metrics``."
        ),
        expected_target_files=_webhook_targets(
            ["webhook/dead_letter.py", "webhook/pipeline.py"]
        ),
    ),
    TaskSpecV2(
        task_id="E3-36",
        family="webhook",
        category="cross_boundary_edge",
        title="Escalate Repeatedly Circuit-Blocked Deliveries Directly to DLQ",
        requirement_prompt=(
            "Implement circuit-open block tracking and DLQ escalation across circuit breaker and pipeline:\n"
            "1. In circuit-breaker admission checks, whenever a delivery is blocked by an ``open`` or "
            "probe-exhausted ``half_open`` circuit, increment ``cb[\"total_blocked_count\"]`` by ``1`` "
            "and expose ``\"cb_blocked_count\"`` (int, default ``0``) inside ``endpoints_state[ep_id]``.\n"
            "2. Support optional positive integer ``circuit_breaker.max_circuit_blocks`` on an endpoint "
            "and optional non-negative integer ``prior_circuit_blocks`` (default ``0``) on a delivery.\n"
            "3. Whenever a delivery is blocked by the circuit breaker, compute "
            "``total_blocks = prior_circuit_blocks + 1``.\n"
            "4. If ``max_circuit_blocks is not null`` and ``total_blocks >= max_circuit_blocks``:\n"
            "   - Enqueue the delivery into ``dead_letter_queue`` with ``reason = \"circuit_open_exhausted\"``.\n"
            "   - Emit result with ``action = \"dead_lettered\"``, ``reason = \"circuit_open_exhausted\"``, "
            "``circuit_blocks = total_blocks``, and ``next_attempt_epoch = null``.\n"
            "   - Increment ``metrics[\"dead_lettered_count\"]`` (NOT ``circuit_blocked_count``) and "
            "``metrics[\"circuit_escalated_dlq_count\"]``.\n"
            "5. Otherwise emit ``action = \"circuit_blocked\"`` with ``circuit_blocks = total_blocks`` "
            "and increment ``metrics[\"circuit_blocked_count\"]``. Always include "
            "``\"circuit_escalated_dlq_count\"`` (default ``0``) in top-level ``metrics``."
        ),
        expected_target_files=_webhook_targets(
            ["webhook/circuit_breaker.py", "webhook/pipeline.py"]
        ),
    ),
)

TASKS_V2: tuple[TaskSpecV2, ...] = _build_billing_tasks() + _FULFILLMENT_TASKS + _WEBHOOK_TASKS
TASKS_V2_BY_ID: dict[str, TaskSpecV2] = {t.task_id: t for t in TASKS_V2}


def get_task_v2(task_id: str) -> TaskSpecV2:
    """Return frozen TaskSpecV2 by ID."""
    if task_id not in TASKS_V2_BY_ID:
        raise KeyError(f"Unknown E-3v2 task_id: {task_id}")
    return TASKS_V2_BY_ID[task_id]


def repo_dir_v2(family: str, arm: str) -> Path:
    """Return the filesystem directory for one ``(family, arm)`` repository."""
    if family not in FAMILIES_V2:
        raise KeyError(f"Unknown E-3v2 family: {family}")
    if arm not in ARMS_V2:
        raise KeyError(f"Unknown E-3v2 arm: {arm}")
    return REPOS_V2_DIR / f"{family}__{arm}"


def load_repo_files_v2(family: str, arm: str) -> dict[str, str]:
    """Read all source/doc/test text files of a ``(family, arm)`` repo as relative POSIX paths."""
    root = repo_dir_v2(family, arm)
    files: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        rel = path.relative_to(root).as_posix()
        files[rel] = path.read_text(encoding="utf-8")
    return files


def build_worker_prompt_v2(task_id: str, arm: str) -> str:
    """Construct the matched E-3v2 worker prompt: identical requirement + arm's repo tree & contents."""
    task = get_task_v2(task_id)
    repo_files = load_repo_files_v2(task.family, arm)
    tree_lines = "\n".join(f"- {rel}" for rel in sorted(repo_files))
    file_blocks = [
        f"=== FILE: {rel} ===\n{repo_files[rel]}" for rel in sorted(repo_files)
    ]
    joined_files = "\n\n".join(file_blocks)
    return (
        f"# Engineering Task {task.task_id} ({task.family}): {task.title}\n\n"
        f"## Functional Requirements\n"
        f"{task.requirement_prompt}\n\n"
        f"## Constraints\n"
        f"- Preserve all existing baseline tests and the unified `cli.py` JSON stdin/stdout contract.\n"
        f"- Modify only the source files needed to satisfy the requirements (do not edit `tests/`).\n"
        f"- Return a JSON object mapping each modified relative file path to its complete updated file contents.\n\n"
        f"## Repository File Tree ({len(repo_files)} files)\n"
        f"{tree_lines}\n\n"
        f"## Repository File Contents\n\n"
        f"{joined_files}\n"
    )


def measure_map_upkeep_footprint() -> dict[str, Any]:
    """Measure exact files, lines, and bytes of canonical navigation maps per family."""
    by_family: dict[str, dict[str, Any]] = {}
    total_files = 0
    total_lines = 0
    total_bytes = 0

    for family in FAMILIES_V2:
        root = repo_dir_v2(family, "canon_typed_mapped")
        per_file: dict[str, dict[str, int]] = {}
        fam_lines = 0
        fam_bytes = 0
        for rel in MAP_FILES_V2:
            fpath = root / rel
            if not fpath.is_file():
                raise FileNotFoundError(
                    f"Missing canonical map file '{rel}' in {family}__canon_typed_mapped"
                )
            raw_bytes = fpath.read_bytes()
            text = raw_bytes.decode("utf-8")
            n_lines = len(text.splitlines())
            n_bytes = len(raw_bytes)
            per_file[rel] = {"lines": n_lines, "bytes": n_bytes}
            fam_lines += n_lines
            fam_bytes += n_bytes

        n_files = len(per_file)
        by_family[family] = {
            "files": n_files,
            "lines": fam_lines,
            "bytes": fam_bytes,
            "per_file": per_file,
        }
        total_files += n_files
        total_lines += fam_lines
        total_bytes += fam_bytes

    n_fam = len(FAMILIES_V2)
    return {
        "map_files": list(MAP_FILES_V2),
        "by_family": by_family,
        "total": {
            "files": total_files,
            "lines": total_lines,
            "bytes": total_bytes,
        },
        "mean_per_repo": {
            "files": round(total_files / n_fam, 2),
            "lines": round(total_lines / n_fam, 2),
            "bytes": round(total_bytes / n_fam, 2),
        },
    }
