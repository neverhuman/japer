"""Frozen 12-task x 3-repository-profile matched benchmark definitions for E-3.

Contains ONLY public task specifications, target-file localization ground truth,
and repository prompt builders. Sealed pytest oracles and reference patches live
in separate modules (``sealed_oracles.py`` and ``reference_patches.py``) so live
worker harnesses can load prompts without ever importing sealed tests.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

SUITE_DIR = Path(__file__).resolve().parent
REPOS_DIR = SUITE_DIR / "repos"

ARMS: tuple[str, ...] = (
    "canon_single_lang",
    "noncanon_competent",
    "polyglot_3lang",
)

IGNORED_DIRS = {"__pycache__", ".pytest_cache"}
IGNORED_FILES = {"tier_calc", ".tier_calc.sha256"}


@dataclass(frozen=True)
class TaskSpec:
    """Single matched engineering task mapped 1-to-1 across all three repo arms."""

    task_id: str
    category: str  # localization_bugfix | pricing_rule_feature | cross_boundary_edge
    title: str
    requirement_prompt: str
    expected_target_files: dict[str, list[str]]


TASKS: tuple[TaskSpec, ...] = (
    # ------------------------------------------------------------------
    # Group A: 4 Localization + Bugfix tasks (E3-01 .. E3-04)
    # ------------------------------------------------------------------
    TaskSpec(
        task_id="E3-01",
        category="localization_bugfix",
        title="Accept Zero-Quantity Heartbeat Events in Ingestion",
        requirement_prompt=(
            "Fix event ingestion so that legitimate zero-quantity heartbeat events "
            "(``quantity == 0``) are accepted instead of rejected:\n"
            "1. An event with integer ``quantity == 0`` (and valid non-empty string "
            "``event_id`` and ``metric``) MUST be accepted: increment ``ingested_count``, "
            "do NOT increment ``rejected_count``, and do NOT emit ``INVALID_EVENT``.\n"
            "2. Record the accepted ``event_id`` in the deduplication set so a subsequent "
            "event sharing that ``event_id`` is detected as ``DUPLICATE_EVENT``.\n"
            "3. Record the metric in ``usage_by_metric`` (summing ``0`` into its total, "
            "so a metric with only zero-quantity events appears with value ``0``), while "
            "still omitting ``$0.00`` usage line items for metrics whose total usage is ``0``.\n"
            "4. Negative quantities (``quantity < 0``), booleans, non-integers, and missing "
            "``event_id``/``metric``/``quantity`` MUST continue to be rejected as ``INVALID_EVENT``."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/ingestion.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["py_orch/ingest.py"],
        },
    ),
    TaskSpec(
        task_id="E3-02",
        category="localization_bugfix",
        title="Fix Cumulative Upper Bounds in Graduated Tier Pricing",
        requirement_prompt=(
            "Fix graduated tier pricing so that ``up_to`` is interpreted as a **cumulative** "
            "upper bound rather than a per-tier slice width:\n"
            "1. For example, given tiers ``[{\"up_to\": 1000, \"unit_price_cents\": 5}, "
            "{\"up_to\": 3000, \"unit_price_cents\": 3}, {\"up_to\": null, \"unit_price_cents\": 1}]`` "
            "and ``quantity == 4000``:\n"
            "   - Tier 1 covers units ``1..1000`` (width ``1000``) at ``5`` cents = ``5000``.\n"
            "   - Tier 2 covers units ``1001..3000`` (width ``3000 - 1000 = 2000``) at ``3`` cents = ``6000``.\n"
            "   - Tier 3 covers units ``3001..4000`` (width ``1000``) at ``1`` cent = ``1000``.\n"
            "   - Total metric charge MUST be ``12000`` cents.\n"
            "2. Existing 2-tier graduated plans (one bounded tier followed by ``up_to: null``) "
            "and flat pricing MUST remain unchanged."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/pricing.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["c_core/tier_calc.c"],
        },
    ),
    TaskSpec(
        task_id="E3-03",
        category="localization_bugfix",
        title="Fix Scoped Discount Clamping and Sequential Stacking Balances",
        requirement_prompt=(
            "Fix discount evaluation so scoped discounts never bleed into other buckets "
            "and stacked discounts operate sequentially on remaining balances:\n"
            "1. Track remaining undiscounted balances ``rem_sub = max(0, subscription_cents)``, "
            "``rem_usage = max(0, usage_cents)``, and ``rem_total = max(0, subtotal_cents)``.\n"
            "2. Evaluate rules in input order:\n"
            "   - If ``applies_to == \"usage\"``: ``eligible = min(rem_usage, rem_total)``; "
            "compute percent (half-up) on ``eligible`` or fixed ``value``; "
            "``applied = min(raw, eligible)``; decrement BOTH ``rem_usage`` and ``rem_total`` by ``applied``.\n"
            "   - If ``applies_to == \"subscription\"``: ``eligible = min(rem_sub, rem_total)``; "
            "compute percent (half-up) on ``eligible`` or fixed ``value``; "
            "``applied = min(raw, eligible)``; decrement BOTH ``rem_sub`` and ``rem_total`` by ``applied``.\n"
            "   - If ``applies_to == \"all\"`` (default): ``eligible = rem_total``; "
            "compute percent (half-up) on ``eligible`` or fixed ``value``; "
            "``applied = min(raw, eligible)``; decrement ``rem_total`` by ``applied``.\n"
            "3. Only append entries with ``applied > 0`` to ``discount_breakdown``."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/discounts.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["js_rules/discounts.js"],
        },
    ),
    TaskSpec(
        task_id="E3-04",
        category="localization_bugfix",
        title="Fix Negative Cent Formatting and Non-USD Currency Prefixes",
        requirement_prompt=(
            "Fix plain-text invoice monetary formatting for negative amounts and non-USD currencies:\n"
            "1. Currency prefix rule:\n"
            "   - ``\"USD\"`` uses ``\"$\"`` (e.g. ``\"$12.50\"``).\n"
            "   - Any other currency code ``<CUR>`` (e.g. ``\"EUR\"``, ``\"GBP\"``, ``\"CAD\"``) "
            "uses ``\"<CUR> \"`` (e.g. ``\"EUR 12.50\"``, ``\"GBP 0.95\"``).\n"
            "2. Negative amounts MUST place the minus sign BEFORE the currency prefix and format "
            "the absolute value cleanly (e.g. ``-250`` USD -> ``\"-$2.50\"``, ``-5`` USD -> ``\"-$0.05\"``, "
            "``-250`` EUR -> ``\"-EUR 2.50\"``), never ``\"$-3.50\"`` or ``\"$-2.-50\"``.\n"
            "3. Existing positive USD rendering (including ``Discounts: -$X.XX``) MUST remain unchanged."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/renderer.py"],
            "noncanon_competent": ["fmt.py"],
            "polyglot_3lang": ["js_rules/renderer.js"],
        },
    ),
    # ------------------------------------------------------------------
    # Group B: 4 New Pricing / Rule Features (E3-05 .. E3-08)
    # ------------------------------------------------------------------
    TaskSpec(
        task_id="E3-05",
        category="pricing_rule_feature",
        title="Add Volume (All-Units) Pricing Model and Minimum Metric Charge",
        requirement_prompt=(
            "Extend the usage pricing engine with two features:\n"
            "1. Support ``\"model\": \"volume\"`` (all-units tier pricing): given ``tiers`` "
            "(ordered list of ``{\"up_to\": int_or_null, \"unit_price_cents\": int}``), select the "
            "FIRST tier where ``up_to is null`` or ``quantity <= up_to``, and charge ALL ``quantity`` "
            "units at that tier's ``unit_price_cents`` (``quantity * unit_price_cents``).\n"
            "2. Support optional integer ``\"minimum_charge_cents\"`` on ANY pricing catalog entry "
            "(``flat``, ``graduated``, or ``volume``): if a metric has ``quantity > 0`` and the "
            "computed charge is less than ``minimum_charge_cents``, raise the metric's charge to "
            "``minimum_charge_cents``.\n"
            "3. Preserve all existing flat and graduated behavior when ``minimum_charge_cents`` is omitted."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/pricing.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["c_core/tier_calc.c"],
        },
    ),
    TaskSpec(
        task_id="E3-06",
        category="pricing_rule_feature",
        title="Support Multiple Unsorted Mid-Cycle Subscription Proration Changes",
        requirement_prompt=(
            "Extend subscription proration to support arbitrary numbers of mid-cycle plan changes:\n"
            "1. ``subscription.changes`` may contain 0, 1, or many entries, and entries may be "
            "unsorted in the input list.\n"
            "2. Validate every entry's ``effective_day`` is within ``1..total_days``.\n"
            "3. Determine the active base fee for each day ``1..total_days``:\n"
            "   - Day ``1`` starts at ``subscription.base_fee_cents`` (or, for backward compatibility "
            "with single-change payloads where ``old_base_fee_cents`` differs, if ``changes`` has a "
            "single entry starting after day 1, day 1 uses ``old_base_fee_cents`` if provided else "
            "``base_fee_cents``).\n"
            "   - Process changes in ascending order of ``effective_day``; if multiple changes share "
            "the same ``effective_day``, the LAST one in original input order wins for that day.\n"
            "   - Starting on ``effective_day``, the active base fee switches to ``new_base_fee_cents``.\n"
            "4. Partition days ``1..total_days`` into contiguous segments between change boundaries "
            "and sum ``round_half_up(segment_fee * segment_days, total_days)`` across all segments."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/proration.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["c_core/tier_calc.c"],
        },
    ),
    TaskSpec(
        task_id="E3-07",
        category="pricing_rule_feature",
        title="Add Loyalty Eligibility Gate, Max Discount Cap, and Tiered-Spend Discounts",
        requirement_prompt=(
            "Extend the discount rule engine with three optional capabilities:\n"
            "1. ``min_loyalty_months`` (optional int on any rule): compare against "
            "``customer.loyalty_months`` (default ``0``). If ``loyalty_months < min_loyalty_months``, "
            "skip the rule completely (0 cents applied, omitted from ``discount_breakdown``).\n"
            "2. ``max_discount_cents`` (optional non-negative int on any rule): cap the rule's raw "
            "discount amount at ``max_discount_cents`` before applying remaining-balance clamping.\n"
            "3. New discount kind ``\"kind\": \"tiered_spend\"`` with ``\"thresholds\": "
            "[{\"min_subtotal_cents\": int, \"percent\": int}, ...]``: find the threshold with the "
            "HIGHEST ``min_subtotal_cents`` that satisfies ``base >= min_subtotal_cents`` (where "
            "``base`` is the rule's scoped base amount), and compute ``round_half_up(base * percent, 100)``. "
            "If no threshold is met, the rule applies ``0`` cents and is omitted from ``discount_breakdown``."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/discounts.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["js_rules/discounts.js"],
        },
    ),
    TaskSpec(
        task_id="E3-08",
        category="pricing_rule_feature",
        title="Add Statistical Metric Spike and Out-of-Period Timestamp Audit Rules",
        requirement_prompt=(
            "Extend the anomaly audit engine with two new audit rules:\n"
            "1. ``METRIC_SPIKE`` (severity ``\"warning\"``): group valid ingested events by "
            "``metric``. For any metric with **at least 3** valid events, compute the mean quantity "
            "across that metric's valid events. Using ``spike_multiplier`` from ``audit_config`` "
            "(default ``3.0``), for each valid event (in original input order) whose "
            "``quantity > spike_multiplier * mean``, emit an anomaly with ``code: \"METRIC_SPIKE\"``, "
            "``severity: \"warning\"``, and ``message`` containing the offending ``event_id`` and metric.\n"
            "2. ``OUT_OF_PERIOD_EVENT`` (severity ``\"warning\"``): for each valid event that has a "
            "string ``timestamp`` of length >= 10, compare its ``YYYY-MM-DD`` date prefix "
            "(``timestamp[:10]``) against ``billing_period.start`` and ``billing_period.end``. "
            "If ``date < start`` or ``date > end``, emit ``code: \"OUT_OF_PERIOD_EVENT\"``, "
            "``severity: \"warning\"``, with ``event_id`` in ``message``. Do NOT reject the event.\n"
            "3. Preserve existing ``SINGLE_EVENT_SPIKE`` and ``INVOICE_CAP_EXCEEDED`` checks."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/audit.py"],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": ["py_orch/audit.py"],
        },
    ),
    # ------------------------------------------------------------------
    # Group C: 4 Cross-Boundary Edge Cases (E3-09 .. E3-12)
    # ------------------------------------------------------------------
    TaskSpec(
        task_id="E3-09",
        category="cross_boundary_edge",
        title="Support Event Unit Scale, Free Allowance Units, and Unpriced Metric Audit",
        requirement_prompt=(
            "Implement three coordinated behaviors across ingestion, pricing, and orchestration:\n"
            "1. Event ``unit_scale`` (optional positive integer, default ``1``): if present and NOT "
            "a positive integer (e.g. ``<= 0``, bool, or non-int), reject the event as ``INVALID_EVENT``. "
            "Otherwise multiply ``effective_quantity = quantity * unit_scale`` during ingestion, add "
            "``effective_quantity`` to ``usage_by_metric[metric]``, and store the scaled quantity on "
            "the valid event for downstream audit.\n"
            "2. Pricing catalog ``free_allowance_units`` (optional non-negative integer, default ``0``): "
            "deduct ``free_allowance_units`` from the metric's total scaled quantity before calculating "
            "flat or graduated tier charges (``billable = max(0, quantity - free_allowance_units)``). "
            "Keep ``usage_by_metric[metric]`` and the line item's ``quantity`` equal to the full "
            "scaled usage (even if ``amount_cents`` becomes ``0`` after free allowance).\n"
            "3. Unpriced metrics: if a valid ingested metric is NOT present in ``pricing_catalog``, "
            "do NOT crash. Keep its scaled total in ``usage_by_metric``, omit it from ``line_items`` "
            "(0 cents charged), and emit one ``{\"code\": \"UNPRICED_METRIC\", \"severity\": \"error\", "
            "\"message\": \"Metric '<metric>' not found in pricing catalog\"}`` anomaly per unique "
            "unpriced metric (in alphabetical metric order)."
        ),
        expected_target_files={
            "canon_single_lang": [
                "billing/ingestion.py",
                "billing/pricing.py",
                "billing/pipeline.py",
            ],
            "noncanon_competent": ["core_engine.py"],
            "polyglot_3lang": [
                "py_orch/ingest.py",
                "py_orch/pipeline.py",
                "c_core/tier_calc.c",
            ],
        },
    ),
    TaskSpec(
        task_id="E3-10",
        category="cross_boundary_edge",
        title="Add Opt-In Regional Tax Calculation and Invoice Tax Line Rendering",
        requirement_prompt=(
            "Add opt-in regional tax calculation across billing orchestration and invoice rendering:\n"
            "1. Read optional top-level ``tax_config`` object: "
            "``{\"enabled\": bool, \"rates_bps\": {<region>: int_bps, ...}}``.\n"
            "2. When ``tax_config`` is absent or ``enabled`` is falsy, ``tax_cents`` MUST be ``0`` "
            "and existing invoice totals and rendered text MUST remain unchanged.\n"
            "3. When ``tax_config.enabled`` is truthy:\n"
            "   - Post-discount taxable base is ``net_cents = max(0, subtotal_cents - discount_cents)``.\n"
            "   - If ``customer.tax_exempt`` is truthy, ``tax_cents = 0``.\n"
            "   - Otherwise look up ``rate_bps = rates_bps.get(customer.region, 0)`` and compute "
            "``tax_cents = round_half_up(net_cents * rate_bps, 10000)``.\n"
            "   - Final ``total_cents = (subtotal_cents - discount_cents) + tax_cents``.\n"
            "4. Include ``\"tax_cents\"`` in the JSON response (always an int, ``0`` when disabled/exempt).\n"
            "5. When ``tax_cents > 0``, render a ``Tax: <formatted_tax>`` line in ``rendered_text`` "
            "immediately between ``Discounts:`` and ``Total:``.\n"
            "6. Run ``INVOICE_CAP_EXCEEDED`` audit against the post-tax ``total_cents``."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/pipeline.py", "billing/renderer.py"],
            "noncanon_competent": ["core_engine.py", "fmt.py"],
            "polyglot_3lang": ["py_orch/pipeline.py", "js_rules/renderer.js"],
        },
    ),
    TaskSpec(
        task_id="E3-11",
        category="cross_boundary_edge",
        title="Apply Customer Credit Balance with Audit Alert and Invoice Credit Line",
        requirement_prompt=(
            "Implement customer credit balance drawdown across pipeline, audit, and invoice rendering:\n"
            "1. Read ``credit_balance = max(0, int(customer.get(\"credit_balance_cents\", 0)))``.\n"
            "2. After discounts, let ``pre_credit_total = subtotal_cents - discount_cents``.\n"
            "   - If ``credit_balance > 0`` and ``pre_credit_total > 0``:\n"
            "     ``credit_applied_cents = min(credit_balance, pre_credit_total)``\n"
            "   - Otherwise ``credit_applied_cents = 0``.\n"
            "   - ``remaining_credit_cents = credit_balance - credit_applied_cents``.\n"
            "   - ``total_cents = pre_credit_total - credit_applied_cents``.\n"
            "3. Include ``\"credit_applied_cents\"`` and ``\"remaining_credit_cents\"`` in the output JSON.\n"
            "4. If ``credit_applied_cents > 0``:\n"
            "   - Emit an anomaly ``{\"code\": \"CREDIT_APPLIED\", \"severity\": \"info\", "
            "\"message\": \"Applied <credit_applied_cents> cents from customer credit balance\"}``.\n"
            "   - Include a ``Credits: -<formatted_credit>`` line in ``rendered_text`` immediately "
            "before ``Total:``.\n"
            "5. Evaluate ``INVOICE_CAP_EXCEEDED`` against the post-credit ``total_cents`` so credits "
            "can bring an invoice under ``max_invoice_cents``."
        ),
        expected_target_files={
            "canon_single_lang": ["billing/pipeline.py", "billing/renderer.py"],
            "noncanon_competent": ["core_engine.py", "fmt.py"],
            "polyglot_3lang": ["py_orch/pipeline.py", "js_rules/renderer.js"],
        },
    ),
    TaskSpec(
        task_id="E3-12",
        category="cross_boundary_edge",
        title="Add Package Pricing Model, Prepaid Commitment Shortfall, and Overage Discount",
        requirement_prompt=(
            "Implement package-based pricing and prepaid usage commitments across pricing, "
            "orchestration/discounts, and invoice rendering:\n"
            "1. New pricing model ``\"model\": \"package\"`` with integer ``\"package_size\"`` (> 0) "
            "and integer ``\"package_price_cents\"``: charge ``ceil(quantity / package_size) * "
            "package_price_cents`` (using exact integer ceiling ``(quantity + package_size - 1) // "
            "package_size`` for ``quantity > 0``).\n"
            "2. Optional top-level ``\"commitment\"`` object: "
            "``{\"committed_usage_cents\": int, \"overage_discount_percent\": int}``.\n"
            "   - When ``commitment`` is absent or ``committed_usage_cents <= 0``: "
            "``commitment_shortfall_cents = 0`` and ``overage_cents = 0``.\n"
            "   - When ``usage_cents < committed_usage_cents``: "
            "``commitment_shortfall_cents = committed_usage_cents - usage_cents``, ``overage_cents = 0``. "
            "Append line item ``{\"category\": \"commitment\", \"code\": \"commitment_shortfall\", "
            "\"description\": \"Minimum commitment shortfall\", \"quantity\": 1, \"amount_cents\": "
            "commitment_shortfall_cents}`` after usage line items, and set "
            "``subtotal_cents = subscription_cents + usage_cents + commitment_shortfall_cents``.\n"
            "   - When ``usage_cents > committed_usage_cents``: "
            "``commitment_shortfall_cents = 0``, ``overage_cents = usage_cents - committed_usage_cents``. "
            "If ``overage_discount_percent > 0``, automatically prepend a fixed discount rule "
            "``{\"code\": \"COMMITMENT_OVERAGE\", \"kind\": \"fixed\", \"value\": "
            "round_half_up(overage_cents * overage_discount_percent, 100), \"applies_to\": \"usage\"}`` "
            "ahead of regular ``discounts``.\n"
            "3. Include ``\"commitment_shortfall_cents\"`` and ``\"overage_cents\"`` in the output JSON.\n"
            "4. In ``rendered_text``, whenever ``overage_cents > 0``, include a line "
            "``Overage: <formatted_overage>`` immediately before ``Subtotal:``."
        ),
        expected_target_files={
            "canon_single_lang": [
                "billing/pricing.py",
                "billing/pipeline.py",
                "billing/renderer.py",
            ],
            "noncanon_competent": ["core_engine.py", "fmt.py"],
            "polyglot_3lang": [
                "c_core/tier_calc.c",
                "py_orch/pipeline.py",
                "js_rules/renderer.js",
            ],
        },
    ),
)

TASKS_BY_ID: dict[str, TaskSpec] = {t.task_id: t for t in TASKS}


def get_task(task_id: str) -> TaskSpec:
    """Return frozen TaskSpec by ID."""
    if task_id not in TASKS_BY_ID:
        raise KeyError(f"Unknown E-3 task_id: {task_id}")
    return TASKS_BY_ID[task_id]


def load_repo_files(arm: str) -> dict[str, str]:
    """Read all source/doc/test text files of a repository profile as relative POSIX paths."""
    if arm not in ARMS:
        raise KeyError(f"Unknown E-3 arm: {arm}")
    root = REPOS_DIR / arm
    files: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.name in IGNORED_FILES:
            continue
        rel = path.relative_to(root).as_posix()
        files[rel] = path.read_text(encoding="utf-8")
    return files


def build_task_prompt(task_id: str, arm: str) -> str:
    """Construct the matched worker prompt: identical requirement + arm's file tree & contents."""
    task = get_task(task_id)
    repo_files = load_repo_files(arm)
    tree_lines = "\n".join(f"- {rel}" for rel in sorted(repo_files))
    file_blocks = []
    for rel in sorted(repo_files):
        file_blocks.append(f"=== FILE: {rel} ===\n{repo_files[rel]}")
    joined_files = "\n\n".join(file_blocks)
    return (
        f"# Engineering Task {task.task_id}: {task.title}\n\n"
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
