"""Frozen reference patches for all 36 (12 tasks x 3 arms) E-3 benchmark cells.

Each entry maps ``task_id -> arm -> {rel_path: [(old_substring, new_substring), ...]}``.
``build_reference_candidate(task_id, arm)`` applies the exact replacements onto the
clean repository template and returns ``candidate_files: dict[str, str]`` containing
only the modified files, ready for ``evaluator.evaluate_arm``.
"""
from __future__ import annotations

try:
    from .tasks import ARMS, TASKS_BY_ID, load_repo_files
except ImportError:  # pragma: no cover
    from tasks import ARMS, TASKS_BY_ID, load_repo_files

FileEdits = dict[str, list[tuple[str, str]]]

REFERENCE_PATCHES: dict[str, dict[str, FileEdits]] = {
    # ==================================================================
    # E3-01: Accept Zero-Quantity Heartbeat Events in Ingestion
    # ==================================================================
    "E3-01": {
        "canon_single_lang": {
            "billing/ingestion.py": [
                (
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity > 0\n"
                    "        )",
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity >= 0\n"
                    "        )",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "        q_ok = isinstance(q, int) and not isinstance(q, bool) and q > 0",
                    "        q_ok = isinstance(q, int) and not isinstance(q, bool) and q >= 0",
                ),
            ],
        },
        "polyglot_3lang": {
            "py_orch/ingest.py": [
                (
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity > 0\n"
                    "        )",
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity >= 0\n"
                    "        )",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-02: Fix Cumulative Upper Bounds in Graduated Tier Pricing
    # ==================================================================
    "E3-02": {
        "canon_single_lang": {
            "billing/pricing.py": [
                (
                    "        remaining = quantity\n"
                    "        total_cents = 0\n"
                    "        for tier in tiers:\n"
                    "            if remaining <= 0:\n"
                    "                break\n"
                    "            up_to = tier.get(\"up_to\")\n"
                    "            unit_price = int(tier[\"unit_price_cents\"])\n"
                    "            if up_to is None:\n"
                    "                units_in_tier = remaining\n"
                    "            else:\n"
                    "                units_in_tier = min(remaining, int(up_to))\n"
                    "            total_cents += units_in_tier * unit_price\n"
                    "            remaining -= units_in_tier\n"
                    "        return total_cents",
                    "        remaining = quantity\n"
                    "        prev_up_to = 0\n"
                    "        total_cents = 0\n"
                    "        for tier in tiers:\n"
                    "            if remaining <= 0:\n"
                    "                break\n"
                    "            up_to = tier.get(\"up_to\")\n"
                    "            unit_price = int(tier[\"unit_price_cents\"])\n"
                    "            if up_to is None:\n"
                    "                units_in_tier = remaining\n"
                    "            else:\n"
                    "                cap = int(up_to)\n"
                    "                width = max(0, cap - prev_up_to)\n"
                    "                units_in_tier = min(remaining, width)\n"
                    "                prev_up_to = cap\n"
                    "            total_cents += units_in_tier * unit_price\n"
                    "            remaining -= units_in_tier\n"
                    "        return total_cents",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "            rem = qty\n"
                    "            amt = 0\n"
                    "            for t in spec[\"tiers\"]:\n"
                    "                if rem <= 0:\n"
                    "                    break\n"
                    "                cap = t.get(\"up_to\")\n"
                    "                rate = int(t[\"unit_price_cents\"])\n"
                    "                take = rem if cap is None else min(rem, int(cap))\n"
                    "                amt += take * rate\n"
                    "                rem -= take",
                    "            rem = qty\n"
                    "            prev = 0\n"
                    "            amt = 0\n"
                    "            for t in spec[\"tiers\"]:\n"
                    "                if rem <= 0:\n"
                    "                    break\n"
                    "                cap = t.get(\"up_to\")\n"
                    "                rate = int(t[\"unit_price_cents\"])\n"
                    "                if cap is None:\n"
                    "                    take = rem\n"
                    "                else:\n"
                    "                    cap_i = int(cap)\n"
                    "                    take = min(rem, max(0, cap_i - prev))\n"
                    "                    prev = cap_i\n"
                    "                amt += take * rate\n"
                    "                rem -= take",
                ),
            ],
        },
        "polyglot_3lang": {
            "c_core/tier_calc.c": [
                (
                    "        long long remaining = quantity;\n"
                    "        long long total = 0;\n"
                    "        for (int i = 0; i < n_tiers && remaining > 0; i++) {\n"
                    "            long long take;\n"
                    "            if (tiers[i].up_to < 0) {\n"
                    "                take = remaining;\n"
                    "            } else {\n"
                    "                take = remaining < tiers[i].up_to ? remaining : tiers[i].up_to;\n"
                    "            }\n"
                    "            total += take * tiers[i].unit_price_cents;\n"
                    "            remaining -= take;\n"
                    "        }",
                    "        long long remaining = quantity;\n"
                    "        long long prev_up_to = 0;\n"
                    "        long long total = 0;\n"
                    "        for (int i = 0; i < n_tiers && remaining > 0; i++) {\n"
                    "            long long take;\n"
                    "            if (tiers[i].up_to < 0) {\n"
                    "                take = remaining;\n"
                    "            } else {\n"
                    "                long long width = tiers[i].up_to - prev_up_to;\n"
                    "                if (width < 0) {\n"
                    "                    width = 0;\n"
                    "                }\n"
                    "                take = remaining < width ? remaining : width;\n"
                    "                prev_up_to = tiers[i].up_to;\n"
                    "            }\n"
                    "            total += take * tiers[i].unit_price_cents;\n"
                    "            remaining -= take;\n"
                    "        }",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-03: Fix Scoped Discount Clamping and Sequential Stacking Balances
    # ==================================================================
    "E3-03": {
        "canon_single_lang": {
            "billing/discounts.py": [
                (
                    "    subtotal_cents = subscription_cents + usage_cents\n"
                    "    total_discount = 0\n"
                    "    breakdown: list[DiscountEntry] = []\n"
                    "\n"
                    "    for rule in discounts:\n"
                    "        code = str(rule.get(\"code\", \"DISCOUNT\"))\n"
                    "        kind = str(rule.get(\"kind\", DiscountKind.FIXED.value))\n"
                    "        scope = str(rule.get(\"applies_to\", DiscountScope.ALL.value))\n"
                    "        value = int(rule.get(\"value\", 0))\n"
                    "\n"
                    "        if scope == DiscountScope.USAGE.value:\n"
                    "            base = max(0, usage_cents)\n"
                    "        elif scope == DiscountScope.SUBSCRIPTION.value:\n"
                    "            base = max(0, subscription_cents)\n"
                    "        else:\n"
                    "            base = max(0, subtotal_cents)\n"
                    "\n"
                    "        if kind == DiscountKind.PERCENT.value:\n"
                    "            raw = round_half_up(base * value, 100)\n"
                    "        elif kind == DiscountKind.FIXED.value:\n"
                    "            raw = max(0, value)\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "\n"
                    "        remaining_total = max(0, subtotal_cents - total_discount)\n"
                    "        applied = min(raw, remaining_total)\n"
                    "        if applied > 0:\n"
                    "            total_discount += applied\n"
                    "            breakdown.append(DiscountEntry(code=code, amount_cents=applied))",
                    "    subtotal_cents = subscription_cents + usage_cents\n"
                    "    rem_sub = max(0, subscription_cents)\n"
                    "    rem_usage = max(0, usage_cents)\n"
                    "    rem_total = max(0, subtotal_cents)\n"
                    "    total_discount = 0\n"
                    "    breakdown: list[DiscountEntry] = []\n"
                    "\n"
                    "    for rule in discounts:\n"
                    "        code = str(rule.get(\"code\", \"DISCOUNT\"))\n"
                    "        kind = str(rule.get(\"kind\", DiscountKind.FIXED.value))\n"
                    "        scope = str(rule.get(\"applies_to\", DiscountScope.ALL.value))\n"
                    "        value = int(rule.get(\"value\", 0))\n"
                    "\n"
                    "        if scope == DiscountScope.USAGE.value:\n"
                    "            eligible = min(rem_usage, rem_total)\n"
                    "        elif scope == DiscountScope.SUBSCRIPTION.value:\n"
                    "            eligible = min(rem_sub, rem_total)\n"
                    "        else:\n"
                    "            eligible = rem_total\n"
                    "\n"
                    "        if kind == DiscountKind.PERCENT.value:\n"
                    "            raw = round_half_up(eligible * value, 100)\n"
                    "        elif kind == DiscountKind.FIXED.value:\n"
                    "            raw = max(0, value)\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "\n"
                    "        applied = min(raw, eligible)\n"
                    "        if applied > 0:\n"
                    "            total_discount += applied\n"
                    "            rem_total -= applied\n"
                    "            if scope == DiscountScope.USAGE.value:\n"
                    "                rem_usage -= applied\n"
                    "            elif scope == DiscountScope.SUBSCRIPTION.value:\n"
                    "                rem_sub -= applied\n"
                    "            breakdown.append(DiscountEntry(code=code, amount_cents=applied))",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "def applyDiscs(discList, subCents, usageCents, **kwargs):\n"
                    "    subtot = subCents + usageCents\n"
                    "    tot_d = 0\n"
                    "    bk = []\n"
                    "    for d in discList:\n"
                    "        code = str(d.get(\"code\", \"DISCOUNT\"))\n"
                    "        k = str(d.get(\"kind\", \"fixed\"))\n"
                    "        sc = str(d.get(\"applies_to\", \"all\"))\n"
                    "        val = int(d.get(\"value\", 0))\n"
                    "        if sc == \"usage\":\n"
                    "            base = max(0, usageCents)\n"
                    "        elif sc == \"subscription\":\n"
                    "            base = max(0, subCents)\n"
                    "        else:\n"
                    "            base = max(0, subtot)\n"
                    "        if k == \"percent\":\n"
                    "            raw = rHalfUp(base * val, 100)\n"
                    "        elif k == \"fixed\":\n"
                    "            raw = max(0, val)\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "        rem = max(0, subtot - tot_d)\n"
                    "        got = min(raw, rem)\n"
                    "        if got > 0:\n"
                    "            tot_d += got\n"
                    "            bk.append({\"code\": code, \"amount_cents\": got})\n"
                    "    return tot_d, bk",
                    "def applyDiscs(discList, subCents, usageCents, **kwargs):\n"
                    "    subtot = subCents + usageCents\n"
                    "    rem_sub = max(0, subCents)\n"
                    "    rem_usage = max(0, usageCents)\n"
                    "    rem_tot = max(0, subtot)\n"
                    "    tot_d = 0\n"
                    "    bk = []\n"
                    "    for d in discList:\n"
                    "        code = str(d.get(\"code\", \"DISCOUNT\"))\n"
                    "        k = str(d.get(\"kind\", \"fixed\"))\n"
                    "        sc = str(d.get(\"applies_to\", \"all\"))\n"
                    "        val = int(d.get(\"value\", 0))\n"
                    "        if sc == \"usage\":\n"
                    "            elig = min(rem_usage, rem_tot)\n"
                    "        elif sc == \"subscription\":\n"
                    "            elig = min(rem_sub, rem_tot)\n"
                    "        else:\n"
                    "            elig = rem_tot\n"
                    "        if k == \"percent\":\n"
                    "            raw = rHalfUp(elig * val, 100)\n"
                    "        elif k == \"fixed\":\n"
                    "            raw = max(0, val)\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "        got = min(raw, elig)\n"
                    "        if got > 0:\n"
                    "            tot_d += got\n"
                    "            rem_tot -= got\n"
                    "            if sc == \"usage\":\n"
                    "                rem_usage -= got\n"
                    "            elif sc == \"subscription\":\n"
                    "                rem_sub -= got\n"
                    "            bk.append({\"code\": code, \"amount_cents\": got})\n"
                    "    return tot_d, bk",
                ),
            ],
        },
        "polyglot_3lang": {
            "js_rules/discounts.js": [
                (
                    "  let totalDiscount = 0;\n"
                    "  const breakdown = [];\n"
                    "\n"
                    "  for (const rule of discounts) {\n"
                    "    const code = String(rule.code || \"DISCOUNT\");\n"
                    "    const kind = String(rule.kind || \"fixed\");\n"
                    "    const scope = String(rule.applies_to || \"all\");\n"
                    "    const value = Number(rule.value || 0);\n"
                    "\n"
                    "    let base;\n"
                    "    if (scope === \"usage\") {\n"
                    "      base = Math.max(0, usageCents);\n"
                    "    } else if (scope === \"subscription\") {\n"
                    "      base = Math.max(0, subCents);\n"
                    "    } else {\n"
                    "      base = Math.max(0, subtotalCents);\n"
                    "    }\n"
                    "\n"
                    "    let raw = 0;\n"
                    "    if (kind === \"percent\") {\n"
                    "      raw = roundHalfUp(base * value, 100);\n"
                    "    } else if (kind === \"fixed\") {\n"
                    "      raw = Math.max(0, value);\n"
                    "    }\n"
                    "\n"
                    "    const remainingTotal = Math.max(0, subtotalCents - totalDiscount);\n"
                    "    const applied = Math.min(raw, remainingTotal);\n"
                    "    if (applied > 0) {\n"
                    "      totalDiscount += applied;\n"
                    "      breakdown.push({ code, amount_cents: applied });\n"
                    "    }\n"
                    "  }",
                    "  let remSub = Math.max(0, subCents);\n"
                    "  let remUsage = Math.max(0, usageCents);\n"
                    "  let remTotal = Math.max(0, subtotalCents);\n"
                    "  let totalDiscount = 0;\n"
                    "  const breakdown = [];\n"
                    "\n"
                    "  for (const rule of discounts) {\n"
                    "    const code = String(rule.code || \"DISCOUNT\");\n"
                    "    const kind = String(rule.kind || \"fixed\");\n"
                    "    const scope = String(rule.applies_to || \"all\");\n"
                    "    const value = Number(rule.value || 0);\n"
                    "\n"
                    "    let eligible;\n"
                    "    if (scope === \"usage\") {\n"
                    "      eligible = Math.min(remUsage, remTotal);\n"
                    "    } else if (scope === \"subscription\") {\n"
                    "      eligible = Math.min(remSub, remTotal);\n"
                    "    } else {\n"
                    "      eligible = remTotal;\n"
                    "    }\n"
                    "\n"
                    "    let raw = 0;\n"
                    "    if (kind === \"percent\") {\n"
                    "      raw = roundHalfUp(eligible * value, 100);\n"
                    "    } else if (kind === \"fixed\") {\n"
                    "      raw = Math.max(0, value);\n"
                    "    }\n"
                    "\n"
                    "    const applied = Math.min(raw, eligible);\n"
                    "    if (applied > 0) {\n"
                    "      totalDiscount += applied;\n"
                    "      remTotal -= applied;\n"
                    "      if (scope === \"usage\") {\n"
                    "        remUsage -= applied;\n"
                    "      } else if (scope === \"subscription\") {\n"
                    "        remSub -= applied;\n"
                    "      }\n"
                    "      breakdown.push({ code, amount_cents: applied });\n"
                    "    }\n"
                    "  }",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-04: Fix Negative Cent Formatting and Non-USD Currency Prefixes
    # ==================================================================
    "E3-04": {
        "canon_single_lang": {
            "billing/renderer.py": [
                (
                    "def format_cents(cents: int, currency: str = \"USD\") -> str:\n"
                    "    \"\"\"Format an integer-cent monetary amount as a printable currency string.\"\"\"\n"
                    "    _ = currency\n"
                    "    dollars = cents // 100\n"
                    "    rem = cents % 100\n"
                    "    return f\"${dollars}.{rem:02d}\"",
                    "def format_cents(cents: int, currency: str = \"USD\") -> str:\n"
                    "    \"\"\"Format an integer-cent monetary amount as a printable currency string.\"\"\"\n"
                    "    prefix = \"$\" if currency == \"USD\" else f\"{currency} \"\n"
                    "    sign = \"-\" if cents < 0 else \"\"\n"
                    "    abs_cents = abs(cents)\n"
                    "    dollars = abs_cents // 100\n"
                    "    rem = abs_cents % 100\n"
                    "    return f\"{sign}{prefix}{dollars}.{rem:02d}\"",
                ),
            ],
        },
        "noncanon_competent": {
            "fmt.py": [
                (
                    "def fmtMoney(cents, cur=None):\n"
                    "    sym = CFG[\"cur_sym\"]\n"
                    "    d = cents // 100\n"
                    "    r = cents % 100\n"
                    "    return f\"{sym}{d}.{r:02d}\"",
                    "def fmtMoney(cents, cur=None):\n"
                    "    code = cur or CFG[\"cur\"]\n"
                    "    prefix = CFG[\"cur_sym\"] if code == \"USD\" else f\"{code} \"\n"
                    "    sign = \"-\" if cents < 0 else \"\"\n"
                    "    ac = abs(cents)\n"
                    "    return f\"{sign}{prefix}{ac // 100}.{ac % 100:02d}\"",
                ),
            ],
        },
        "polyglot_3lang": {
            "js_rules/renderer.js": [
                (
                    "function formatCents(cents, currency) {\n"
                    "  void currency;\n"
                    "  const dollars = Math.floor(cents / 100);\n"
                    "  const rem = ((cents % 100) + 100) % 100;\n"
                    "  return `$${dollars}.${String(rem).padStart(2, \"0\")}`;\n"
                    "}",
                    "function formatCents(cents, currency) {\n"
                    "  const cur = currency || \"USD\";\n"
                    "  const prefix = cur === \"USD\" ? \"$\" : `${cur} `;\n"
                    "  const sign = cents < 0 ? \"-\" : \"\";\n"
                    "  const absCents = Math.abs(cents);\n"
                    "  const dollars = Math.floor(absCents / 100);\n"
                    "  const rem = absCents % 100;\n"
                    "  return `${sign}${prefix}${dollars}.${String(rem).padStart(2, \"0\")}`;\n"
                    "}",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-05: Volume Pricing Model and Minimum Metric Charge
    # ==================================================================
    "E3-05": {
        "canon_single_lang": {
            "billing/pricing.py": [
                (
                    "    if model_raw == PricingModel.FLAT.value:\n"
                    "        unit_price = int(spec[\"unit_price_cents\"])\n"
                    "        return quantity * unit_price\n"
                    "\n"
                    "    if model_raw == PricingModel.GRADUATED.value:\n"
                    "        tiers = spec.get(\"tiers\")\n"
                    "        if not isinstance(tiers, list) or not tiers:\n"
                    "            raise PricingConfigError(f\"Graduated metric '{metric}' missing tiers\")\n"
                    "        remaining = quantity\n"
                    "        total_cents = 0\n"
                    "        for tier in tiers:\n"
                    "            if remaining <= 0:\n"
                    "                break\n"
                    "            up_to = tier.get(\"up_to\")\n"
                    "            unit_price = int(tier[\"unit_price_cents\"])\n"
                    "            if up_to is None:\n"
                    "                units_in_tier = remaining\n"
                    "            else:\n"
                    "                units_in_tier = min(remaining, int(up_to))\n"
                    "            total_cents += units_in_tier * unit_price\n"
                    "            remaining -= units_in_tier\n"
                    "        return total_cents\n"
                    "\n"
                    "    raise PricingConfigError(f\"Unsupported pricing model '{model_raw}' for '{metric}'\")",
                    "    min_charge = int(spec.get(\"minimum_charge_cents\", 0))\n"
                    "    if model_raw == PricingModel.FLAT.value:\n"
                    "        unit_price = int(spec[\"unit_price_cents\"])\n"
                    "        total_cents = quantity * unit_price\n"
                    "    elif model_raw == PricingModel.GRADUATED.value:\n"
                    "        tiers = spec.get(\"tiers\")\n"
                    "        if not isinstance(tiers, list) or not tiers:\n"
                    "            raise PricingConfigError(f\"Graduated metric '{metric}' missing tiers\")\n"
                    "        remaining = quantity\n"
                    "        total_cents = 0\n"
                    "        for tier in tiers:\n"
                    "            if remaining <= 0:\n"
                    "                break\n"
                    "            up_to = tier.get(\"up_to\")\n"
                    "            unit_price = int(tier[\"unit_price_cents\"])\n"
                    "            if up_to is None:\n"
                    "                units_in_tier = remaining\n"
                    "            else:\n"
                    "                units_in_tier = min(remaining, int(up_to))\n"
                    "            total_cents += units_in_tier * unit_price\n"
                    "            remaining -= units_in_tier\n"
                    "    elif model_raw == \"volume\":\n"
                    "        tiers = spec.get(\"tiers\")\n"
                    "        if not isinstance(tiers, list) or not tiers:\n"
                    "            raise PricingConfigError(f\"Volume metric '{metric}' missing tiers\")\n"
                    "        selected_rate: int | None = None\n"
                    "        for tier in tiers:\n"
                    "            up_to = tier.get(\"up_to\")\n"
                    "            if up_to is None or quantity <= int(up_to):\n"
                    "                selected_rate = int(tier[\"unit_price_cents\"])\n"
                    "                break\n"
                    "        if selected_rate is None:\n"
                    "            selected_rate = int(tiers[-1][\"unit_price_cents\"])\n"
                    "        total_cents = quantity * selected_rate\n"
                    "    else:\n"
                    "        raise PricingConfigError(f\"Unsupported pricing model '{model_raw}' for '{metric}'\")\n"
                    "\n"
                    "    if quantity > 0 and min_charge > 0 and total_cents < min_charge:\n"
                    "        return min_charge\n"
                    "    return total_cents",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "        if mdl == \"flat\":\n"
                    "            amt = qty * int(spec[\"unit_price_cents\"])\n"
                    "        elif mdl == \"graduated\":\n"
                    "            rem = qty\n"
                    "            amt = 0\n"
                    "            for t in spec[\"tiers\"]:\n"
                    "                if rem <= 0:\n"
                    "                    break\n"
                    "                cap = t.get(\"up_to\")\n"
                    "                rate = int(t[\"unit_price_cents\"])\n"
                    "                take = rem if cap is None else min(rem, int(cap))\n"
                    "                amt += take * rate\n"
                    "                rem -= take\n"
                    "        else:\n"
                    "            raise ValueError(f\"Unsupported model: {mdl}\")\n"
                    "        items.append(mkItem(\"usage\", m, f\"Usage: {m}\", qty, amt))",
                    "        if mdl == \"flat\":\n"
                    "            amt = qty * int(spec[\"unit_price_cents\"])\n"
                    "        elif mdl == \"graduated\":\n"
                    "            rem = qty\n"
                    "            amt = 0\n"
                    "            for t in spec[\"tiers\"]:\n"
                    "                if rem <= 0:\n"
                    "                    break\n"
                    "                cap = t.get(\"up_to\")\n"
                    "                rate = int(t[\"unit_price_cents\"])\n"
                    "                take = rem if cap is None else min(rem, int(cap))\n"
                    "                amt += take * rate\n"
                    "                rem -= take\n"
                    "        elif mdl == \"volume\":\n"
                    "            tiers = spec[\"tiers\"]\n"
                    "            rate = int(tiers[-1][\"unit_price_cents\"])\n"
                    "            for t in tiers:\n"
                    "                cap = t.get(\"up_to\")\n"
                    "                if cap is None or qty <= int(cap):\n"
                    "                    rate = int(t[\"unit_price_cents\"])\n"
                    "                    break\n"
                    "            amt = qty * rate\n"
                    "        else:\n"
                    "            raise ValueError(f\"Unsupported model: {mdl}\")\n"
                    "        min_c = int(spec.get(\"minimum_charge_cents\", 0))\n"
                    "        if qty > 0 and min_c > 0 and amt < min_c:\n"
                    "            amt = min_c\n"
                    "        items.append(mkItem(\"usage\", m, f\"Usage: {m}\", qty, amt))",
                ),
            ],
        },
        "polyglot_3lang": {
            "c_core/tier_calc.c": [
                (
                    "        return total;\n"
                    "    }\n"
                    "    fprintf(stderr, \"unsupported pricing model: %s\\n\", model);",
                    "        return total;\n"
                    "    }\n"
                    "    if (strcmp(model, \"volume\") == 0) {\n"
                    "        if (n_tiers < 1) {\n"
                    "            fprintf(stderr, \"volume model missing tiers\\n\");\n"
                    "            exit(2);\n"
                    "        }\n"
                    "        long long rate = tiers[n_tiers - 1].unit_price_cents;\n"
                    "        for (int i = 0; i < n_tiers; i++) {\n"
                    "            if (tiers[i].up_to < 0 || quantity <= tiers[i].up_to) {\n"
                    "                rate = tiers[i].unit_price_cents;\n"
                    "                break;\n"
                    "            }\n"
                    "        }\n"
                    "        return quantity * rate;\n"
                    "    }\n"
                    "    fprintf(stderr, \"unsupported pricing model: %s\\n\", model);",
                ),
                (
                    "            if (sscanf(line, \"METRIC %127s %63s %lld %d\", name, model, &qty, &n_tiers) != 4) {\n"
                    "                fprintf(stderr, \"malformed METRIC line\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            if (n_tiers < 0 || n_tiers > MAX_TIERS) {\n"
                    "                fprintf(stderr, \"invalid tier count\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            Tier tiers[MAX_TIERS];\n"
                    "            for (int i = 0; i < n_tiers; i++) {\n"
                    "                if (fgets(line, sizeof(line), stdin) == NULL) {\n"
                    "                    fprintf(stderr, \"unexpected EOF reading TIER\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                if (sscanf(line, \"TIER %lld %lld\", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {\n"
                    "                    fprintf(stderr, \"malformed TIER line\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "            }\n"
                    "            long long amt = price_metric(model, qty, tiers, n_tiers);",
                    "            if (sscanf(line, \"METRIC %127s %63s %lld %d\", name, model, &qty, &n_tiers) != 4) {\n"
                    "                fprintf(stderr, \"malformed METRIC line\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            long long min_charge = 0;\n"
                    "            const char *mc = strstr(line, \"minimum_charge_cents=\");\n"
                    "            if (mc != NULL) {\n"
                    "                sscanf(mc + 21, \"%lld\", &min_charge);\n"
                    "            }\n"
                    "            if (n_tiers < 0 || n_tiers > MAX_TIERS) {\n"
                    "                fprintf(stderr, \"invalid tier count\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            Tier tiers[MAX_TIERS];\n"
                    "            for (int i = 0; i < n_tiers; i++) {\n"
                    "                if (fgets(line, sizeof(line), stdin) == NULL) {\n"
                    "                    fprintf(stderr, \"unexpected EOF reading TIER\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                if (sscanf(line, \"TIER %lld %lld\", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {\n"
                    "                    fprintf(stderr, \"malformed TIER line\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "            }\n"
                    "            long long amt = price_metric(model, qty, tiers, n_tiers);\n"
                    "            if (qty > 0 && min_charge > 0 && amt < min_charge) {\n"
                    "                amt = min_charge;\n"
                    "            }",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-06: Multiple Unsorted Mid-Cycle Subscription Proration Changes
    # ==================================================================
    "E3-06": {
        "canon_single_lang": {
            "billing/proration.py": [
                (
                    "    change = changes[0]\n"
                    "    effective_day = int(change[\"effective_day\"])\n"
                    "    if effective_day < 1 or effective_day > total_days:\n"
                    "        raise ValidationError(f\"effective_day {effective_day} out of range 1..{total_days}\")\n"
                    "    old_fee = int(change.get(\"old_base_fee_cents\", base_fee))\n"
                    "    new_fee = int(change[\"new_base_fee_cents\"])\n"
                    "    old_days = effective_day - 1\n"
                    "    new_days = total_days - old_days\n"
                    "    return round_half_up(old_fee * old_days, total_days) + round_half_up(\n"
                    "        new_fee * new_days, total_days\n"
                    "    )",
                    "    by_day: dict[int, int] = {}\n"
                    "    for ch in changes:\n"
                    "        eff = int(ch[\"effective_day\"])\n"
                    "        if eff < 1 or eff > total_days:\n"
                    "            raise ValidationError(f\"effective_day {eff} out of range 1..{total_days}\")\n"
                    "        by_day[eff] = int(ch[\"new_base_fee_cents\"])\n"
                    "\n"
                    "    ordered_days = sorted(by_day)\n"
                    "    if len(changes) == 1 and ordered_days[0] > 1:\n"
                    "        cur_fee = int(changes[0].get(\"old_base_fee_cents\", base_fee))\n"
                    "    else:\n"
                    "        cur_fee = base_fee\n"
                    "\n"
                    "    idx = 0\n"
                    "    if ordered_days and ordered_days[0] == 1:\n"
                    "        cur_fee = by_day[1]\n"
                    "        idx = 1\n"
                    "\n"
                    "    total_cents = 0\n"
                    "    seg_start = 1\n"
                    "    while idx < len(ordered_days):\n"
                    "        eff = ordered_days[idx]\n"
                    "        seg_days = eff - seg_start\n"
                    "        total_cents += round_half_up(cur_fee * seg_days, total_days)\n"
                    "        cur_fee = by_day[eff]\n"
                    "        seg_start = eff\n"
                    "        idx += 1\n"
                    "    total_cents += round_half_up(cur_fee * (total_days - seg_start + 1), total_days)\n"
                    "    return total_cents",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "    c0 = chgs[0]\n"
                    "    eff = int(c0[\"effective_day\"])\n"
                    "    if eff < 1 or eff > nDays:\n"
                    "        raise ValueError(f\"effective_day out of range: {eff}\")\n"
                    "    old_f = int(c0.get(\"old_base_fee_cents\", base))\n"
                    "    new_f = int(c0[\"new_base_fee_cents\"])\n"
                    "    d_old = eff - 1\n"
                    "    d_new = nDays - d_old\n"
                    "    return rHalfUp(old_f * d_old, nDays) + rHalfUp(new_f * d_new, nDays)",
                    "    by_day = {}\n"
                    "    for ch in chgs:\n"
                    "        eff = int(ch[\"effective_day\"])\n"
                    "        if eff < 1 or eff > nDays:\n"
                    "            raise ValueError(f\"effective_day out of range: {eff}\")\n"
                    "        by_day[eff] = int(ch[\"new_base_fee_cents\"])\n"
                    "    days = sorted(by_day)\n"
                    "    if len(chgs) == 1 and days[0] > 1:\n"
                    "        cur = int(chgs[0].get(\"old_base_fee_cents\", base))\n"
                    "    else:\n"
                    "        cur = base\n"
                    "    idx = 0\n"
                    "    if days and days[0] == 1:\n"
                    "        cur = by_day[1]\n"
                    "        idx = 1\n"
                    "    tot = 0\n"
                    "    seg_s = 1\n"
                    "    while idx < len(days):\n"
                    "        eff = days[idx]\n"
                    "        tot += rHalfUp(cur * (eff - seg_s), nDays)\n"
                    "        cur = by_day[eff]\n"
                    "        seg_s = eff\n"
                    "        idx += 1\n"
                    "    tot += rHalfUp(cur * (nDays - seg_s + 1), nDays)\n"
                    "    return tot",
                ),
            ],
        },
        "polyglot_3lang": {
            "c_core/tier_calc.c": [
                (
                    "    long long eff = changes[0].effective_day;\n"
                    "    if (eff < 1 || eff > total_days) {\n"
                    "        fprintf(stderr, \"effective_day out of range\\n\");\n"
                    "        exit(2);\n"
                    "    }\n"
                    "    long long old_days = eff - 1;\n"
                    "    long long new_days = total_days - old_days;\n"
                    "    return round_half_up(changes[0].old_fee * old_days, total_days) +\n"
                    "           round_half_up(changes[0].new_fee * new_days, total_days);",
                    "    PlanChange sorted[MAX_CHANGES];\n"
                    "    for (int i = 0; i < n_changes; i++) {\n"
                    "        if (changes[i].effective_day < 1 || changes[i].effective_day > total_days) {\n"
                    "            fprintf(stderr, \"effective_day out of range\\n\");\n"
                    "            exit(2);\n"
                    "        }\n"
                    "        sorted[i] = changes[i];\n"
                    "    }\n"
                    "    for (int i = 1; i < n_changes; i++) {\n"
                    "        PlanChange key = sorted[i];\n"
                    "        int j = i - 1;\n"
                    "        while (j >= 0 && sorted[j].effective_day > key.effective_day) {\n"
                    "            sorted[j + 1] = sorted[j];\n"
                    "            j--;\n"
                    "        }\n"
                    "        sorted[j + 1] = key;\n"
                    "    }\n"
                    "    PlanChange uniq[MAX_CHANGES];\n"
                    "    int u_count = 0;\n"
                    "    for (int i = 0; i < n_changes; i++) {\n"
                    "        if (u_count > 0 && uniq[u_count - 1].effective_day == sorted[i].effective_day) {\n"
                    "            uniq[u_count - 1] = sorted[i];\n"
                    "        } else {\n"
                    "            uniq[u_count++] = sorted[i];\n"
                    "        }\n"
                    "    }\n"
                    "    long long cur_fee = (n_changes == 1 && uniq[0].effective_day > 1) ? changes[0].old_fee : base_fee;\n"
                    "    int idx = 0;\n"
                    "    if (u_count > 0 && uniq[0].effective_day == 1) {\n"
                    "        cur_fee = uniq[0].new_fee;\n"
                    "        idx = 1;\n"
                    "    }\n"
                    "    long long total = 0;\n"
                    "    long long seg_start = 1;\n"
                    "    while (idx < u_count) {\n"
                    "        long long eff = uniq[idx].effective_day;\n"
                    "        total += round_half_up(cur_fee * (eff - seg_start), total_days);\n"
                    "        cur_fee = uniq[idx].new_fee;\n"
                    "        seg_start = eff;\n"
                    "        idx++;\n"
                    "    }\n"
                    "    total += round_half_up(cur_fee * (total_days - seg_start + 1), total_days);\n"
                    "    return total;",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-07: Loyalty Eligibility Gate, Max Discount Cap, Tiered-Spend
    # ==================================================================
    "E3-07": {
        "canon_single_lang": {
            "billing/discounts.py": [
                (
                    "    _ = customer\n"
                    "    subtotal_cents = subscription_cents + usage_cents\n"
                    "    total_discount = 0\n"
                    "    breakdown: list[DiscountEntry] = []\n"
                    "\n"
                    "    for rule in discounts:\n"
                    "        code = str(rule.get(\"code\", \"DISCOUNT\"))\n"
                    "        kind = str(rule.get(\"kind\", DiscountKind.FIXED.value))\n"
                    "        scope = str(rule.get(\"applies_to\", DiscountScope.ALL.value))\n"
                    "        value = int(rule.get(\"value\", 0))\n"
                    "\n"
                    "        if scope == DiscountScope.USAGE.value:\n"
                    "            base = max(0, usage_cents)\n"
                    "        elif scope == DiscountScope.SUBSCRIPTION.value:\n"
                    "            base = max(0, subscription_cents)\n"
                    "        else:\n"
                    "            base = max(0, subtotal_cents)\n"
                    "\n"
                    "        if kind == DiscountKind.PERCENT.value:\n"
                    "            raw = round_half_up(base * value, 100)\n"
                    "        elif kind == DiscountKind.FIXED.value:\n"
                    "            raw = max(0, value)\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "\n"
                    "        remaining_total = max(0, subtotal_cents - total_discount)",
                    "    loyalty_months = int((customer or {}).get(\"loyalty_months\", 0))\n"
                    "    subtotal_cents = subscription_cents + usage_cents\n"
                    "    total_discount = 0\n"
                    "    breakdown: list[DiscountEntry] = []\n"
                    "\n"
                    "    for rule in discounts:\n"
                    "        min_loyalty = rule.get(\"min_loyalty_months\")\n"
                    "        if min_loyalty is not None and loyalty_months < int(min_loyalty):\n"
                    "            continue\n"
                    "        code = str(rule.get(\"code\", \"DISCOUNT\"))\n"
                    "        kind = str(rule.get(\"kind\", DiscountKind.FIXED.value))\n"
                    "        scope = str(rule.get(\"applies_to\", DiscountScope.ALL.value))\n"
                    "        value = int(rule.get(\"value\", 0))\n"
                    "\n"
                    "        if scope == DiscountScope.USAGE.value:\n"
                    "            base = max(0, usage_cents)\n"
                    "        elif scope == DiscountScope.SUBSCRIPTION.value:\n"
                    "            base = max(0, subscription_cents)\n"
                    "        else:\n"
                    "            base = max(0, subtotal_cents)\n"
                    "\n"
                    "        if kind == DiscountKind.PERCENT.value:\n"
                    "            raw = round_half_up(base * value, 100)\n"
                    "        elif kind == DiscountKind.FIXED.value:\n"
                    "            raw = max(0, value)\n"
                    "        elif kind == \"tiered_spend\":\n"
                    "            thresholds = rule.get(\"thresholds\") or []\n"
                    "            best_min = -1\n"
                    "            best_pct = 0\n"
                    "            for th in thresholds:\n"
                    "                req_sub = int(th[\"min_subtotal_cents\"])\n"
                    "                if base >= req_sub and req_sub >= best_min:\n"
                    "                    best_min = req_sub\n"
                    "                    best_pct = int(th[\"percent\"])\n"
                    "            raw = round_half_up(base * best_pct, 100) if best_min >= 0 else 0\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "\n"
                    "        max_cap = rule.get(\"max_discount_cents\")\n"
                    "        if max_cap is not None:\n"
                    "            raw = min(raw, max(0, int(max_cap)))\n"
                    "\n"
                    "        remaining_total = max(0, subtotal_cents - total_discount)",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "def applyDiscs(discList, subCents, usageCents, **kwargs):\n"
                    "    subtot = subCents + usageCents\n"
                    "    tot_d = 0\n"
                    "    bk = []\n"
                    "    for d in discList:\n"
                    "        code = str(d.get(\"code\", \"DISCOUNT\"))\n"
                    "        k = str(d.get(\"kind\", \"fixed\"))\n"
                    "        sc = str(d.get(\"applies_to\", \"all\"))\n"
                    "        val = int(d.get(\"value\", 0))\n"
                    "        if sc == \"usage\":\n"
                    "            base = max(0, usageCents)\n"
                    "        elif sc == \"subscription\":\n"
                    "            base = max(0, subCents)\n"
                    "        else:\n"
                    "            base = max(0, subtot)\n"
                    "        if k == \"percent\":\n"
                    "            raw = rHalfUp(base * val, 100)\n"
                    "        elif k == \"fixed\":\n"
                    "            raw = max(0, val)\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "        rem = max(0, subtot - tot_d)",
                    "def applyDiscs(discList, subCents, usageCents, **kwargs):\n"
                    "    cust = kwargs.get(\"cust\") or {}\n"
                    "    loyal = int(cust.get(\"loyalty_months\", 0))\n"
                    "    subtot = subCents + usageCents\n"
                    "    tot_d = 0\n"
                    "    bk = []\n"
                    "    for d in discList:\n"
                    "        min_l = d.get(\"min_loyalty_months\")\n"
                    "        if min_l is not None and loyal < int(min_l):\n"
                    "            continue\n"
                    "        code = str(d.get(\"code\", \"DISCOUNT\"))\n"
                    "        k = str(d.get(\"kind\", \"fixed\"))\n"
                    "        sc = str(d.get(\"applies_to\", \"all\"))\n"
                    "        val = int(d.get(\"value\", 0))\n"
                    "        if sc == \"usage\":\n"
                    "            base = max(0, usageCents)\n"
                    "        elif sc == \"subscription\":\n"
                    "            base = max(0, subCents)\n"
                    "        else:\n"
                    "            base = max(0, subtot)\n"
                    "        if k == \"percent\":\n"
                    "            raw = rHalfUp(base * val, 100)\n"
                    "        elif k == \"fixed\":\n"
                    "            raw = max(0, val)\n"
                    "        elif k == \"tiered_spend\":\n"
                    "            best_min = -1\n"
                    "            best_pct = 0\n"
                    "            for th in d.get(\"thresholds\") or []:\n"
                    "                req_s = int(th[\"min_subtotal_cents\"])\n"
                    "                if base >= req_s and req_s >= best_min:\n"
                    "                    best_min = req_s\n"
                    "                    best_pct = int(th[\"percent\"])\n"
                    "            raw = rHalfUp(base * best_pct, 100) if best_min >= 0 else 0\n"
                    "        else:\n"
                    "            raw = 0\n"
                    "        max_c = d.get(\"max_discount_cents\")\n"
                    "        if max_c is not None:\n"
                    "            raw = min(raw, max(0, int(max_c)))\n"
                    "        rem = max(0, subtot - tot_d)",
                ),
            ],
        },
        "polyglot_3lang": {
            "js_rules/discounts.js": [
                (
                    "  const discounts = Array.isArray(input.discounts) ? input.discounts : [];\n"
                    "  const subCents = Number(input.subscription_cents || 0);\n"
                    "  const usageCents = Number(input.usage_cents || 0);\n"
                    "  const subtotalCents = subCents + usageCents;\n"
                    "\n"
                    "  let totalDiscount = 0;\n"
                    "  const breakdown = [];\n"
                    "\n"
                    "  for (const rule of discounts) {\n"
                    "    const code = String(rule.code || \"DISCOUNT\");\n"
                    "    const kind = String(rule.kind || \"fixed\");\n"
                    "    const scope = String(rule.applies_to || \"all\");\n"
                    "    const value = Number(rule.value || 0);\n"
                    "\n"
                    "    let base;\n"
                    "    if (scope === \"usage\") {\n"
                    "      base = Math.max(0, usageCents);\n"
                    "    } else if (scope === \"subscription\") {\n"
                    "      base = Math.max(0, subCents);\n"
                    "    } else {\n"
                    "      base = Math.max(0, subtotalCents);\n"
                    "    }\n"
                    "\n"
                    "    let raw = 0;\n"
                    "    if (kind === \"percent\") {\n"
                    "      raw = roundHalfUp(base * value, 100);\n"
                    "    } else if (kind === \"fixed\") {\n"
                    "      raw = Math.max(0, value);\n"
                    "    }\n"
                    "\n"
                    "    const remainingTotal = Math.max(0, subtotalCents - totalDiscount);",
                    "  const discounts = Array.isArray(input.discounts) ? input.discounts : [];\n"
                    "  const customer = input.customer || {};\n"
                    "  const loyaltyMonths = Number(customer.loyalty_months || 0);\n"
                    "  const subCents = Number(input.subscription_cents || 0);\n"
                    "  const usageCents = Number(input.usage_cents || 0);\n"
                    "  const subtotalCents = subCents + usageCents;\n"
                    "\n"
                    "  let totalDiscount = 0;\n"
                    "  const breakdown = [];\n"
                    "\n"
                    "  for (const rule of discounts) {\n"
                    "    if (rule.min_loyalty_months !== undefined && rule.min_loyalty_months !== null) {\n"
                    "      if (loyaltyMonths < Number(rule.min_loyalty_months)) {\n"
                    "        continue;\n"
                    "      }\n"
                    "    }\n"
                    "    const code = String(rule.code || \"DISCOUNT\");\n"
                    "    const kind = String(rule.kind || \"fixed\");\n"
                    "    const scope = String(rule.applies_to || \"all\");\n"
                    "    const value = Number(rule.value || 0);\n"
                    "\n"
                    "    let base;\n"
                    "    if (scope === \"usage\") {\n"
                    "      base = Math.max(0, usageCents);\n"
                    "    } else if (scope === \"subscription\") {\n"
                    "      base = Math.max(0, subCents);\n"
                    "    } else {\n"
                    "      base = Math.max(0, subtotalCents);\n"
                    "    }\n"
                    "\n"
                    "    let raw = 0;\n"
                    "    if (kind === \"percent\") {\n"
                    "      raw = roundHalfUp(base * value, 100);\n"
                    "    } else if (kind === \"fixed\") {\n"
                    "      raw = Math.max(0, value);\n"
                    "    } else if (kind === \"tiered_spend\") {\n"
                    "      const thresholds = Array.isArray(rule.thresholds) ? rule.thresholds : [];\n"
                    "      let bestMin = -1;\n"
                    "      let bestPct = 0;\n"
                    "      for (const th of thresholds) {\n"
                    "        const reqSub = Number(th.min_subtotal_cents);\n"
                    "        if (base >= reqSub && reqSub >= bestMin) {\n"
                    "          bestMin = reqSub;\n"
                    "          bestPct = Number(th.percent);\n"
                    "        }\n"
                    "      }\n"
                    "      raw = bestMin >= 0 ? roundHalfUp(base * bestPct, 100) : 0;\n"
                    "    }\n"
                    "\n"
                    "    if (rule.max_discount_cents !== undefined && rule.max_discount_cents !== null) {\n"
                    "      raw = Math.min(raw, Math.max(0, Number(rule.max_discount_cents)));\n"
                    "    }\n"
                    "\n"
                    "    const remainingTotal = Math.max(0, subtotalCents - totalDiscount);",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-08: Statistical Metric Spike and Out-of-Period Timestamp Audit
    # ==================================================================
    "E3-08": {
        "canon_single_lang": {
            "billing/audit.py": [
                (
                    "    _ = billing_period\n"
                    "    cfg = audit_config or {}\n"
                    "    max_single_qty = int(cfg.get(\"max_single_event_qty\", DEFAULT_MAX_SINGLE_EVENT_QTY))\n"
                    "    max_invoice_cents = int(cfg.get(\"max_invoice_cents\", DEFAULT_MAX_INVOICE_CENTS))\n"
                    "\n"
                    "    anomalies: list[Anomaly] = list(prior_anomalies or [])\n"
                    "    for event in valid_events:\n"
                    "        qty = int(event[\"quantity\"])\n"
                    "        if qty > max_single_qty:\n"
                    "            anomalies.append(\n"
                    "                Anomaly(\n"
                    "                    code=\"SINGLE_EVENT_SPIKE\",\n"
                    "                    severity=AnomalySeverity.WARNING,\n"
                    "                    message=(\n"
                    "                        f\"Event {event['event_id']} exceeded max single quantity \"\n"
                    "                        f\"({qty} > {max_single_qty})\"\n"
                    "                    ),\n"
                    "                )\n"
                    "            )",
                    "    cfg = audit_config or {}\n"
                    "    max_single_qty = int(cfg.get(\"max_single_event_qty\", DEFAULT_MAX_SINGLE_EVENT_QTY))\n"
                    "    max_invoice_cents = int(cfg.get(\"max_invoice_cents\", DEFAULT_MAX_INVOICE_CENTS))\n"
                    "    spike_mult = float(cfg.get(\"spike_multiplier\", 3.0))\n"
                    "    period_start = str((billing_period or {}).get(\"start\", \"\"))\n"
                    "    period_end = str((billing_period or {}).get(\"end\", \"\"))\n"
                    "\n"
                    "    by_metric: dict[str, list[int]] = {}\n"
                    "    for event in valid_events:\n"
                    "        by_metric.setdefault(str(event[\"metric\"]), []).append(int(event[\"quantity\"]))\n"
                    "    metric_means: dict[str, float] = {\n"
                    "        m: sum(qs) / len(qs) for m, qs in by_metric.items() if len(qs) >= 3\n"
                    "    }\n"
                    "\n"
                    "    anomalies: list[Anomaly] = list(prior_anomalies or [])\n"
                    "    for event in valid_events:\n"
                    "        qty = int(event[\"quantity\"])\n"
                    "        metric = str(event[\"metric\"])\n"
                    "        if qty > max_single_qty:\n"
                    "            anomalies.append(\n"
                    "                Anomaly(\n"
                    "                    code=\"SINGLE_EVENT_SPIKE\",\n"
                    "                    severity=AnomalySeverity.WARNING,\n"
                    "                    message=(\n"
                    "                        f\"Event {event['event_id']} exceeded max single quantity \"\n"
                    "                        f\"({qty} > {max_single_qty})\"\n"
                    "                    ),\n"
                    "                )\n"
                    "            )\n"
                    "        if metric in metric_means and qty > spike_mult * metric_means[metric]:\n"
                    "            anomalies.append(\n"
                    "                Anomaly(\n"
                    "                    code=\"METRIC_SPIKE\",\n"
                    "                    severity=AnomalySeverity.WARNING,\n"
                    "                    message=(\n"
                    "                        f\"Event {event['event_id']} spiked on metric '{metric}' \"\n"
                    "                        f\"(qty={qty}, mean={metric_means[metric]:.2f})\"\n"
                    "                    ),\n"
                    "                )\n"
                    "            )\n"
                    "        ts = event.get(\"timestamp\")\n"
                    "        if isinstance(ts, str) and len(ts) >= 10 and period_start and period_end:\n"
                    "            day = ts[:10]\n"
                    "            if day < period_start or day > period_end:\n"
                    "                anomalies.append(\n"
                    "                    Anomaly(\n"
                    "                        code=\"OUT_OF_PERIOD_EVENT\",\n"
                    "                        severity=AnomalySeverity.WARNING,\n"
                    "                        message=(\n"
                    "                            f\"Event {event['event_id']} timestamp {day} outside \"\n"
                    "                            f\"{period_start}..{period_end}\"\n"
                    "                        ),\n"
                    "                    )\n"
                    "                )",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "def check_audit(okEvs, finalTotal, aCfg, anoms, **kwargs):\n"
                    "    cfg = aCfg or {}\n"
                    "    max_q = int(cfg.get(\"max_single_event_qty\", CFG[\"max_ev_qty\"]))\n"
                    "    max_inv = int(cfg.get(\"max_invoice_cents\", CFG[\"max_inv_cents\"]))\n"
                    "    for e in okEvs:\n"
                    "        q = int(e[\"quantity\"])\n"
                    "        if q > max_q:\n"
                    "            addAnom(\n"
                    "                anoms,\n"
                    "                \"SINGLE_EVENT_SPIKE\",\n"
                    "                \"warning\",\n"
                    "                f\"Event {e['event_id']} exceeded max single quantity ({q} > {max_q})\",\n"
                    "            )",
                    "def check_audit(okEvs, finalTotal, aCfg, anoms, **kwargs):\n"
                    "    cfg = aCfg or {}\n"
                    "    max_q = int(cfg.get(\"max_single_event_qty\", CFG[\"max_ev_qty\"]))\n"
                    "    max_inv = int(cfg.get(\"max_invoice_cents\", CFG[\"max_inv_cents\"]))\n"
                    "    sp_mult = float(cfg.get(\"spike_multiplier\", CFG[\"spike_mult\"]))\n"
                    "    per = kwargs.get(\"period\") or {}\n"
                    "    p_start = str(per.get(\"start\", \"\"))\n"
                    "    p_end = str(per.get(\"end\", \"\"))\n"
                    "    by_m = {}\n"
                    "    for e in okEvs:\n"
                    "        by_m.setdefault(str(e[\"metric\"]), []).append(int(e[\"quantity\"]))\n"
                    "    means = {m: sum(vs) / len(vs) for m, vs in by_m.items() if len(vs) >= 3}\n"
                    "    for e in okEvs:\n"
                    "        q = int(e[\"quantity\"])\n"
                    "        m = str(e[\"metric\"])\n"
                    "        if q > max_q:\n"
                    "            addAnom(\n"
                    "                anoms,\n"
                    "                \"SINGLE_EVENT_SPIKE\",\n"
                    "                \"warning\",\n"
                    "                f\"Event {e['event_id']} exceeded max single quantity ({q} > {max_q})\",\n"
                    "            )\n"
                    "        if m in means and q > sp_mult * means[m]:\n"
                    "            addAnom(\n"
                    "                anoms,\n"
                    "                \"METRIC_SPIKE\",\n"
                    "                \"warning\",\n"
                    "                f\"Event {e['event_id']} spiked on metric '{m}' (qty={q})\",\n"
                    "            )\n"
                    "        ts = e.get(\"timestamp\")\n"
                    "        if isinstance(ts, str) and len(ts) >= 10 and p_start and p_end:\n"
                    "            day = ts[:10]\n"
                    "            if day < p_start or day > p_end:\n"
                    "                addAnom(\n"
                    "                    anoms,\n"
                    "                    \"OUT_OF_PERIOD_EVENT\",\n"
                    "                    \"warning\",\n"
                    "                    f\"Event {e['event_id']} date {day} outside {p_start}..{p_end}\",\n"
                    "                )",
                ),
            ],
        },
        "polyglot_3lang": {
            "py_orch/audit.py": [
                (
                    "    _ = billing_period\n"
                    "    cfg = audit_config or {}\n"
                    "    max_single_qty = int(cfg.get(\"max_single_event_qty\", DEFAULT_MAX_SINGLE_EVENT_QTY))\n"
                    "    max_invoice_cents = int(cfg.get(\"max_invoice_cents\", DEFAULT_MAX_INVOICE_CENTS))\n"
                    "\n"
                    "    anomalies = list(prior_anomalies or [])\n"
                    "    for event in valid_events:\n"
                    "        qty = int(event[\"quantity\"])\n"
                    "        if qty > max_single_qty:\n"
                    "            anomalies.append(\n"
                    "                {\n"
                    "                    \"code\": \"SINGLE_EVENT_SPIKE\",\n"
                    "                    \"severity\": \"warning\",\n"
                    "                    \"message\": (\n"
                    "                        f\"Event {event['event_id']} exceeded max single quantity \"\n"
                    "                        f\"({qty} > {max_single_qty})\"\n"
                    "                    ),\n"
                    "                }\n"
                    "            )",
                    "    cfg = audit_config or {}\n"
                    "    max_single_qty = int(cfg.get(\"max_single_event_qty\", DEFAULT_MAX_SINGLE_EVENT_QTY))\n"
                    "    max_invoice_cents = int(cfg.get(\"max_invoice_cents\", DEFAULT_MAX_INVOICE_CENTS))\n"
                    "    spike_mult = float(cfg.get(\"spike_multiplier\", 3.0))\n"
                    "    period_start = str((billing_period or {}).get(\"start\", \"\"))\n"
                    "    period_end = str((billing_period or {}).get(\"end\", \"\"))\n"
                    "\n"
                    "    by_metric: dict[str, list[int]] = {}\n"
                    "    for event in valid_events:\n"
                    "        by_metric.setdefault(str(event[\"metric\"]), []).append(int(event[\"quantity\"]))\n"
                    "    metric_means = {\n"
                    "        m: sum(qs) / len(qs) for m, qs in by_metric.items() if len(qs) >= 3\n"
                    "    }\n"
                    "\n"
                    "    anomalies = list(prior_anomalies or [])\n"
                    "    for event in valid_events:\n"
                    "        qty = int(event[\"quantity\"])\n"
                    "        metric = str(event[\"metric\"])\n"
                    "        if qty > max_single_qty:\n"
                    "            anomalies.append(\n"
                    "                {\n"
                    "                    \"code\": \"SINGLE_EVENT_SPIKE\",\n"
                    "                    \"severity\": \"warning\",\n"
                    "                    \"message\": (\n"
                    "                        f\"Event {event['event_id']} exceeded max single quantity \"\n"
                    "                        f\"({qty} > {max_single_qty})\"\n"
                    "                    ),\n"
                    "                }\n"
                    "            )\n"
                    "        if metric in metric_means and qty > spike_mult * metric_means[metric]:\n"
                    "            anomalies.append(\n"
                    "                {\n"
                    "                    \"code\": \"METRIC_SPIKE\",\n"
                    "                    \"severity\": \"warning\",\n"
                    "                    \"message\": (\n"
                    "                        f\"Event {event['event_id']} spiked on metric '{metric}' \"\n"
                    "                        f\"(qty={qty}, mean={metric_means[metric]:.2f})\"\n"
                    "                    ),\n"
                    "                }\n"
                    "            )\n"
                    "        ts = event.get(\"timestamp\")\n"
                    "        if isinstance(ts, str) and len(ts) >= 10 and period_start and period_end:\n"
                    "            day = ts[:10]\n"
                    "            if day < period_start or day > period_end:\n"
                    "                anomalies.append(\n"
                    "                    {\n"
                    "                        \"code\": \"OUT_OF_PERIOD_EVENT\",\n"
                    "                        \"severity\": \"warning\",\n"
                    "                        \"message\": (\n"
                    "                            f\"Event {event['event_id']} timestamp {day} outside \"\n"
                    "                            f\"{period_start}..{period_end}\"\n"
                    "                        ),\n"
                    "                    }\n"
                    "                )",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-09: Event Unit Scale, Free Allowance, and Unpriced Metric Audit
    # ==================================================================
    "E3-09": {
        "canon_single_lang": {
            "billing/ingestion.py": [
                (
                    "        metric = event.get(\"metric\")\n"
                    "        quantity = event.get(\"quantity\")\n"
                    "        valid_id = isinstance(event_id, str) and bool(event_id)\n"
                    "        valid_metric = isinstance(metric, str) and bool(metric)\n"
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity > 0\n"
                    "        )\n"
                    "\n"
                    "        if not (valid_id and valid_metric and valid_qty):\n"
                    "            rejected_count += 1\n"
                    "            label = event_id if isinstance(event_id, str) and event_id else \"<missing>\"\n"
                    "            anomalies.append(\n"
                    "                Anomaly(\n"
                    "                    code=\"INVALID_EVENT\",\n"
                    "                    severity=AnomalySeverity.ERROR,\n"
                    "                    message=f\"Invalid event: {label}\",\n"
                    "                )\n"
                    "            )\n"
                    "            continue\n"
                    "\n"
                    "        seen_ids.add(event_id)\n"
                    "        ingested_count += 1\n"
                    "        usage[metric] = usage.get(metric, 0) + quantity\n"
                    "        valid_events.append(dict(event))",
                    "        metric = event.get(\"metric\")\n"
                    "        quantity = event.get(\"quantity\")\n"
                    "        unit_scale = event.get(\"unit_scale\", 1)\n"
                    "        valid_id = isinstance(event_id, str) and bool(event_id)\n"
                    "        valid_metric = isinstance(metric, str) and bool(metric)\n"
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity > 0\n"
                    "        )\n"
                    "        valid_scale = (\n"
                    "            isinstance(unit_scale, int)\n"
                    "            and not isinstance(unit_scale, bool)\n"
                    "            and unit_scale > 0\n"
                    "        )\n"
                    "\n"
                    "        if not (valid_id and valid_metric and valid_qty and valid_scale):\n"
                    "            rejected_count += 1\n"
                    "            label = event_id if isinstance(event_id, str) and event_id else \"<missing>\"\n"
                    "            anomalies.append(\n"
                    "                Anomaly(\n"
                    "                    code=\"INVALID_EVENT\",\n"
                    "                    severity=AnomalySeverity.ERROR,\n"
                    "                    message=f\"Invalid event: {label}\",\n"
                    "                )\n"
                    "            )\n"
                    "            continue\n"
                    "\n"
                    "        effective_qty = quantity * unit_scale\n"
                    "        seen_ids.add(event_id)\n"
                    "        ingested_count += 1\n"
                    "        usage[metric] = usage.get(metric, 0) + effective_qty\n"
                    "        stored = dict(event)\n"
                    "        stored[\"quantity\"] = effective_qty\n"
                    "        valid_events.append(stored)",
                ),
            ],
            "billing/pricing.py": [
                (
                    "def price_metric(metric: str, quantity: int, spec: dict[str, Any]) -> int:\n"
                    "    \"\"\"Compute integer-cent usage charge for one metric.\"\"\"\n"
                    "    model_raw = spec.get(\"model\")\n"
                    "    if model_raw == PricingModel.FLAT.value:\n"
                    "        unit_price = int(spec[\"unit_price_cents\"])\n"
                    "        return quantity * unit_price\n"
                    "\n"
                    "    if model_raw == PricingModel.GRADUATED.value:\n"
                    "        tiers = spec.get(\"tiers\")\n"
                    "        if not isinstance(tiers, list) or not tiers:\n"
                    "            raise PricingConfigError(f\"Graduated metric '{metric}' missing tiers\")\n"
                    "        remaining = quantity",
                    "def price_metric(metric: str, quantity: int, spec: dict[str, Any]) -> int:\n"
                    "    \"\"\"Compute integer-cent usage charge for one metric.\"\"\"\n"
                    "    free_units = max(0, int(spec.get(\"free_allowance_units\", 0)))\n"
                    "    billable = max(0, quantity - free_units)\n"
                    "    if billable == 0:\n"
                    "        return 0\n"
                    "    model_raw = spec.get(\"model\")\n"
                    "    if model_raw == PricingModel.FLAT.value:\n"
                    "        unit_price = int(spec[\"unit_price_cents\"])\n"
                    "        return billable * unit_price\n"
                    "\n"
                    "    if model_raw == PricingModel.GRADUATED.value:\n"
                    "        tiers = spec.get(\"tiers\")\n"
                    "        if not isinstance(tiers, list) or not tiers:\n"
                    "            raise PricingConfigError(f\"Graduated metric '{metric}' missing tiers\")\n"
                    "        remaining = billable",
                ),
            ],
            "billing/pipeline.py": [
                (
                    "from billing.models import LineItem",
                    "from billing.models import Anomaly, AnomalySeverity, LineItem",
                ),
                (
                    "    ingestion = ingest_events(events)\n"
                    "    usage_items, usage_cents = price_usage(ingestion.usage_by_metric, pricing_catalog)",
                    "    ingestion = ingest_events(events)\n"
                    "    priced_usage: dict[str, int] = {}\n"
                    "    unpriced_anomalies: list[Anomaly] = []\n"
                    "    for metric in sorted(ingestion.usage_by_metric):\n"
                    "        if metric in pricing_catalog:\n"
                    "            priced_usage[metric] = ingestion.usage_by_metric[metric]\n"
                    "        elif ingestion.usage_by_metric[metric] > 0:\n"
                    "            unpriced_anomalies.append(\n"
                    "                Anomaly(\n"
                    "                    code=\"UNPRICED_METRIC\",\n"
                    "                    severity=AnomalySeverity.ERROR,\n"
                    "                    message=f\"Metric '{metric}' not found in pricing catalog\",\n"
                    "                )\n"
                    "            )\n"
                    "    usage_items, usage_cents = price_usage(priced_usage, pricing_catalog)",
                ),
                (
                    "        prior_anomalies=ingestion.anomalies,",
                    "        prior_anomalies=list(ingestion.anomalies) + unpriced_anomalies,",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "        m = e.get(\"metric\")\n"
                    "        q = e.get(\"quantity\")\n"
                    "        q_ok = isinstance(q, int) and not isinstance(q, bool) and q > 0\n"
                    "        if not (isinstance(eid, str) and eid and isinstance(m, str) and m and q_ok):\n"
                    "            bad_cnt += 1\n"
                    "            lbl = eid if isinstance(eid, str) and eid else \"<missing>\"\n"
                    "            addAnom(anoms, \"INVALID_EVENT\", \"error\", f\"Invalid event: {lbl}\")\n"
                    "            continue\n"
                    "        seen.add(eid)\n"
                    "        ok_cnt += 1\n"
                    "        by_m[m] = by_m.get(m, 0) + q\n"
                    "        ok_evs.append(dict(e))",
                    "        m = e.get(\"metric\")\n"
                    "        q = e.get(\"quantity\")\n"
                    "        sc = e.get(\"unit_scale\", 1)\n"
                    "        q_ok = isinstance(q, int) and not isinstance(q, bool) and q > 0\n"
                    "        sc_ok = isinstance(sc, int) and not isinstance(sc, bool) and sc > 0\n"
                    "        if not (isinstance(eid, str) and eid and isinstance(m, str) and m and q_ok and sc_ok):\n"
                    "            bad_cnt += 1\n"
                    "            lbl = eid if isinstance(eid, str) and eid else \"<missing>\"\n"
                    "            addAnom(anoms, \"INVALID_EVENT\", \"error\", f\"Invalid event: {lbl}\")\n"
                    "            continue\n"
                    "        eff_q = q * sc\n"
                    "        seen.add(eid)\n"
                    "        ok_cnt += 1\n"
                    "        by_m[m] = by_m.get(m, 0) + eff_q\n"
                    "        ev_copy = dict(e)\n"
                    "        ev_copy[\"quantity\"] = eff_q\n"
                    "        ok_evs.append(ev_copy)",
                ),
                (
                    "def calcUsage(usageMap, catalog, **kwargs):\n"
                    "    items = []\n"
                    "    u_tot = 0\n"
                    "    for m in sorted(usageMap):\n"
                    "        qty = usageMap[m]\n"
                    "        if qty == 0:\n"
                    "            continue\n"
                    "        if m not in catalog:\n"
                    "            raise KeyError(f\"Unknown metric: {m}\")\n"
                    "        spec = catalog[m]\n"
                    "        mdl = spec.get(\"model\")\n"
                    "        if mdl == \"flat\":\n"
                    "            amt = qty * int(spec[\"unit_price_cents\"])\n"
                    "        elif mdl == \"graduated\":\n"
                    "            rem = qty",
                    "def calcUsage(usageMap, catalog, **kwargs):\n"
                    "    anoms = kwargs.get(\"anoms\")\n"
                    "    items = []\n"
                    "    u_tot = 0\n"
                    "    for m in sorted(usageMap):\n"
                    "        qty = usageMap[m]\n"
                    "        if qty == 0:\n"
                    "            continue\n"
                    "        if m not in catalog:\n"
                    "            if anoms is not None:\n"
                    "                addAnom(anoms, \"UNPRICED_METRIC\", \"error\", f\"Metric '{m}' not found in pricing catalog\")\n"
                    "                continue\n"
                    "            raise KeyError(f\"Unknown metric: {m}\")\n"
                    "        spec = catalog[m]\n"
                    "        free_u = max(0, int(spec.get(\"free_allowance_units\", 0)))\n"
                    "        billable = max(0, qty - free_u)\n"
                    "        mdl = spec.get(\"model\")\n"
                    "        if billable == 0:\n"
                    "            amt = 0\n"
                    "        elif mdl == \"flat\":\n"
                    "            amt = billable * int(spec[\"unit_price_cents\"])\n"
                    "        elif mdl == \"graduated\":\n"
                    "            rem = billable",
                ),
            ],
        },
        "polyglot_3lang": {
            "py_orch/ingest.py": [
                (
                    "        metric = event.get(\"metric\")\n"
                    "        quantity = event.get(\"quantity\")\n"
                    "        valid_id = isinstance(event_id, str) and bool(event_id)\n"
                    "        valid_metric = isinstance(metric, str) and bool(metric)\n"
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity > 0\n"
                    "        )\n"
                    "\n"
                    "        if not (valid_id and valid_metric and valid_qty):\n"
                    "            rejected_count += 1\n"
                    "            label = event_id if isinstance(event_id, str) and event_id else \"<missing>\"\n"
                    "            anomalies.append(\n"
                    "                {\n"
                    "                    \"code\": \"INVALID_EVENT\",\n"
                    "                    \"severity\": \"error\",\n"
                    "                    \"message\": f\"Invalid event: {label}\",\n"
                    "                }\n"
                    "            )\n"
                    "            continue\n"
                    "\n"
                    "        seen_ids.add(event_id)\n"
                    "        ingested_count += 1\n"
                    "        usage[metric] = usage.get(metric, 0) + quantity\n"
                    "        valid_events.append(dict(event))",
                    "        metric = event.get(\"metric\")\n"
                    "        quantity = event.get(\"quantity\")\n"
                    "        unit_scale = event.get(\"unit_scale\", 1)\n"
                    "        valid_id = isinstance(event_id, str) and bool(event_id)\n"
                    "        valid_metric = isinstance(metric, str) and bool(metric)\n"
                    "        valid_qty = (\n"
                    "            isinstance(quantity, int)\n"
                    "            and not isinstance(quantity, bool)\n"
                    "            and quantity > 0\n"
                    "        )\n"
                    "        valid_scale = (\n"
                    "            isinstance(unit_scale, int)\n"
                    "            and not isinstance(unit_scale, bool)\n"
                    "            and unit_scale > 0\n"
                    "        )\n"
                    "\n"
                    "        if not (valid_id and valid_metric and valid_qty and valid_scale):\n"
                    "            rejected_count += 1\n"
                    "            label = event_id if isinstance(event_id, str) and event_id else \"<missing>\"\n"
                    "            anomalies.append(\n"
                    "                {\n"
                    "                    \"code\": \"INVALID_EVENT\",\n"
                    "                    \"severity\": \"error\",\n"
                    "                    \"message\": f\"Invalid event: {label}\",\n"
                    "                }\n"
                    "            )\n"
                    "            continue\n"
                    "\n"
                    "        effective_qty = quantity * unit_scale\n"
                    "        seen_ids.add(event_id)\n"
                    "        ingested_count += 1\n"
                    "        usage[metric] = usage.get(metric, 0) + effective_qty\n"
                    "        stored = dict(event)\n"
                    "        stored[\"quantity\"] = effective_qty\n"
                    "        valid_events.append(stored)",
                ),
            ],
            "py_orch/pipeline.py": [
                (
                    "    ingestion = ingest_events(events)\n"
                    "    subscription_cents, usage_items, usage_cents = run_c_pricing_and_proration(\n"
                    "        repo_root=REPO_ROOT,\n"
                    "        subscription=subscription,\n"
                    "        total_days=int(period[\"total_days\"]),\n"
                    "        usage_by_metric=ingestion[\"usage_by_metric\"],\n"
                    "        pricing_catalog=pricing_catalog,\n"
                    "    )",
                    "    ingestion = ingest_events(events)\n"
                    "    priced_usage: dict[str, int] = {}\n"
                    "    unpriced_anomalies: list[dict[str, str]] = []\n"
                    "    for metric in sorted(ingestion[\"usage_by_metric\"]):\n"
                    "        if metric in pricing_catalog:\n"
                    "            priced_usage[metric] = ingestion[\"usage_by_metric\"][metric]\n"
                    "        elif ingestion[\"usage_by_metric\"][metric] > 0:\n"
                    "            unpriced_anomalies.append(\n"
                    "                {\n"
                    "                    \"code\": \"UNPRICED_METRIC\",\n"
                    "                    \"severity\": \"error\",\n"
                    "                    \"message\": f\"Metric '{metric}' not found in pricing catalog\",\n"
                    "                }\n"
                    "            )\n"
                    "    subscription_cents, usage_items, usage_cents = run_c_pricing_and_proration(\n"
                    "        repo_root=REPO_ROOT,\n"
                    "        subscription=subscription,\n"
                    "        total_days=int(period[\"total_days\"]),\n"
                    "        usage_by_metric=priced_usage,\n"
                    "        pricing_catalog=pricing_catalog,\n"
                    "    )",
                ),
                (
                    "        prior_anomalies=ingestion[\"anomalies\"],",
                    "        prior_anomalies=list(ingestion[\"anomalies\"]) + unpriced_anomalies,",
                ),
            ],
            "c_core/tier_calc.c": [
                (
                    "            if (sscanf(line, \"METRIC %127s %63s %lld %d\", name, model, &qty, &n_tiers) != 4) {\n"
                    "                fprintf(stderr, \"malformed METRIC line\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            if (n_tiers < 0 || n_tiers > MAX_TIERS) {\n"
                    "                fprintf(stderr, \"invalid tier count\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            Tier tiers[MAX_TIERS];\n"
                    "            for (int i = 0; i < n_tiers; i++) {\n"
                    "                if (fgets(line, sizeof(line), stdin) == NULL) {\n"
                    "                    fprintf(stderr, \"unexpected EOF reading TIER\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                if (sscanf(line, \"TIER %lld %lld\", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {\n"
                    "                    fprintf(stderr, \"malformed TIER line\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "            }\n"
                    "            long long amt = price_metric(model, qty, tiers, n_tiers);",
                    "            if (sscanf(line, \"METRIC %127s %63s %lld %d\", name, model, &qty, &n_tiers) != 4) {\n"
                    "                fprintf(stderr, \"malformed METRIC line\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            long long free_units = 0;\n"
                    "            const char *fu = strstr(line, \"free_allowance_units=\");\n"
                    "            if (fu != NULL) {\n"
                    "                sscanf(fu + 21, \"%lld\", &free_units);\n"
                    "            }\n"
                    "            if (n_tiers < 0 || n_tiers > MAX_TIERS) {\n"
                    "                fprintf(stderr, \"invalid tier count\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            Tier tiers[MAX_TIERS];\n"
                    "            for (int i = 0; i < n_tiers; i++) {\n"
                    "                if (fgets(line, sizeof(line), stdin) == NULL) {\n"
                    "                    fprintf(stderr, \"unexpected EOF reading TIER\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                if (sscanf(line, \"TIER %lld %lld\", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {\n"
                    "                    fprintf(stderr, \"malformed TIER line\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "            }\n"
                    "            long long billable = qty - (free_units > 0 ? free_units : 0);\n"
                    "            if (billable < 0) {\n"
                    "                billable = 0;\n"
                    "            }\n"
                    "            long long amt = billable > 0 ? price_metric(model, billable, tiers, n_tiers) : 0;",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-10: Opt-In Regional Tax Calculation and Invoice Tax Rendering
    # ==================================================================
    "E3-10": {
        "canon_single_lang": {
            "billing/pipeline.py": [
                (
                    "from billing.models import LineItem",
                    "from billing.models import LineItem, round_half_up",
                ),
                (
                    "    total_cents = subtotal_cents - discount_result.discount_cents\n"
                    "\n"
                    "    anomalies = run_audit(",
                    "    net_cents = subtotal_cents - discount_result.discount_cents\n"
                    "    tax_config = payload.get(\"tax_config\") or {}\n"
                    "    tax_cents = 0\n"
                    "    if tax_config.get(\"enabled\") and not customer.get(\"tax_exempt\"):\n"
                    "        rates_bps = tax_config.get(\"rates_bps\") or {}\n"
                    "        rate_bps = int(rates_bps.get(str(customer.get(\"region\", \"\")), 0))\n"
                    "        taxable = max(0, net_cents)\n"
                    "        if rate_bps > 0 and taxable > 0:\n"
                    "            tax_cents = round_half_up(taxable * rate_bps, 10000)\n"
                    "    total_cents = net_cents + tax_cents\n"
                    "\n"
                    "    anomalies = run_audit(",
                ),
                (
                    "        \"discount_breakdown\": [entry.to_dict() for entry in discount_result.breakdown],\n"
                    "        \"total_cents\": total_cents,",
                    "        \"discount_breakdown\": [entry.to_dict() for entry in discount_result.breakdown],\n"
                    "        \"tax_cents\": tax_cents,\n"
                    "        \"total_cents\": total_cents,",
                ),
            ],
            "billing/renderer.py": [
                (
                    "    lines.append(f\"Discounts: -{format_cents(int(invoice['discount_cents']), currency)}\")\n"
                    "    lines.append(f\"Total: {format_cents(int(invoice['total_cents']), currency)}\")",
                    "    lines.append(f\"Discounts: -{format_cents(int(invoice['discount_cents']), currency)}\")\n"
                    "    if int(invoice.get(\"tax_cents\", 0)) > 0:\n"
                    "        lines.append(f\"Tax: {format_cents(int(invoice['tax_cents']), currency)}\")\n"
                    "    lines.append(f\"Total: {format_cents(int(invoice['total_cents']), currency)}\")",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "    tot = subtot - d_cents\n"
                    "\n"
                    "    check_audit(ing[\"events\"], tot, req.get(\"audit_config\") or {}, anoms, period=per)",
                    "    net = subtot - d_cents\n"
                    "    tcfg = req.get(\"tax_config\") or {}\n"
                    "    tax_c = 0\n"
                    "    if tcfg.get(\"enabled\") and not cust.get(\"tax_exempt\"):\n"
                    "        rates = tcfg.get(\"rates_bps\") or {}\n"
                    "        bps = int(rates.get(str(cust.get(\"region\", \"\")), 0))\n"
                    "        taxable = max(0, net)\n"
                    "        if bps > 0 and taxable > 0:\n"
                    "            tax_c = rHalfUp(taxable * bps, 10000)\n"
                    "    tot = net + tax_c\n"
                    "\n"
                    "    check_audit(ing[\"events\"], tot, req.get(\"audit_config\") or {}, anoms, period=per)",
                ),
                (
                    "        \"discount_breakdown\": d_bk,\n"
                    "        \"total_cents\": tot,",
                    "        \"discount_breakdown\": d_bk,\n"
                    "        \"tax_cents\": tax_c,\n"
                    "        \"total_cents\": tot,",
                ),
            ],
            "fmt.py": [
                (
                    "    out.append(f\"Discounts: -{fmtMoney(int(inv['discount_cents']), cur)}\")\n"
                    "    out.append(f\"Total: {fmtMoney(int(inv['total_cents']), cur)}\")",
                    "    out.append(f\"Discounts: -{fmtMoney(int(inv['discount_cents']), cur)}\")\n"
                    "    if int(inv.get(\"tax_cents\", 0)) > 0:\n"
                    "        out.append(f\"Tax: {fmtMoney(int(inv['tax_cents']), cur)}\")\n"
                    "    out.append(f\"Total: {fmtMoney(int(inv['total_cents']), cur)}\")",
                ),
            ],
        },
        "polyglot_3lang": {
            "py_orch/pipeline.py": [
                (
                    "    total_cents = subtotal_cents - discount_cents\n"
                    "\n"
                    "    anomalies = run_audit(",
                    "    net_cents = subtotal_cents - discount_cents\n"
                    "    tax_config = payload.get(\"tax_config\") or {}\n"
                    "    tax_cents = 0\n"
                    "    if tax_config.get(\"enabled\") and not customer.get(\"tax_exempt\"):\n"
                    "        rates_bps = tax_config.get(\"rates_bps\") or {}\n"
                    "        rate_bps = int(rates_bps.get(str(customer.get(\"region\", \"\")), 0))\n"
                    "        taxable = max(0, net_cents)\n"
                    "        if rate_bps > 0 and taxable > 0:\n"
                    "            q, r = divmod(taxable * rate_bps, 10000)\n"
                    "            tax_cents = q + (1 if r * 2 >= 10000 else 0)\n"
                    "    total_cents = net_cents + tax_cents\n"
                    "\n"
                    "    anomalies = run_audit(",
                ),
                (
                    "        \"discount_breakdown\": discount_breakdown,\n"
                    "        \"total_cents\": total_cents,",
                    "        \"discount_breakdown\": discount_breakdown,\n"
                    "        \"tax_cents\": tax_cents,\n"
                    "        \"total_cents\": total_cents,",
                ),
            ],
            "js_rules/renderer.js": [
                (
                    "  lines.push(`Discounts: -${formatCents(Number(inv.discount_cents), currency)}`);\n"
                    "  lines.push(`Total: ${formatCents(Number(inv.total_cents), currency)}`);",
                    "  lines.push(`Discounts: -${formatCents(Number(inv.discount_cents), currency)}`);\n"
                    "  if (Number(inv.tax_cents || 0) > 0) {\n"
                    "    lines.push(`Tax: ${formatCents(Number(inv.tax_cents), currency)}`);\n"
                    "  }\n"
                    "  lines.push(`Total: ${formatCents(Number(inv.total_cents), currency)}`);",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-11: Customer Credit Balance Drawdown, Audit, and Rendering
    # ==================================================================
    "E3-11": {
        "canon_single_lang": {
            "billing/pipeline.py": [
                (
                    "from billing.models import LineItem",
                    "from billing.models import Anomaly, AnomalySeverity, LineItem",
                ),
                (
                    "    total_cents = subtotal_cents - discount_result.discount_cents\n"
                    "\n"
                    "    anomalies = run_audit(\n"
                    "        valid_events=ingestion.valid_events,\n"
                    "        total_cents=total_cents,\n"
                    "        audit_config=audit_config,\n"
                    "        billing_period=period,\n"
                    "        prior_anomalies=ingestion.anomalies,\n"
                    "    )",
                    "    pre_credit_total = subtotal_cents - discount_result.discount_cents\n"
                    "    credit_balance = max(0, int(customer.get(\"credit_balance_cents\", 0)))\n"
                    "    if credit_balance > 0 and pre_credit_total > 0:\n"
                    "        credit_applied_cents = min(credit_balance, pre_credit_total)\n"
                    "    else:\n"
                    "        credit_applied_cents = 0\n"
                    "    remaining_credit_cents = credit_balance - credit_applied_cents\n"
                    "    total_cents = pre_credit_total - credit_applied_cents\n"
                    "\n"
                    "    prior_anoms = list(ingestion.anomalies)\n"
                    "    if credit_applied_cents > 0:\n"
                    "        prior_anoms.append(\n"
                    "            Anomaly(\n"
                    "                code=\"CREDIT_APPLIED\",\n"
                    "                severity=AnomalySeverity.INFO,\n"
                    "                message=f\"Applied {credit_applied_cents} cents from customer credit balance\",\n"
                    "            )\n"
                    "        )\n"
                    "\n"
                    "    anomalies = run_audit(\n"
                    "        valid_events=ingestion.valid_events,\n"
                    "        total_cents=total_cents,\n"
                    "        audit_config=audit_config,\n"
                    "        billing_period=period,\n"
                    "        prior_anomalies=prior_anoms,\n"
                    "    )",
                ),
                (
                    "        \"discount_breakdown\": [entry.to_dict() for entry in discount_result.breakdown],\n"
                    "        \"total_cents\": total_cents,",
                    "        \"discount_breakdown\": [entry.to_dict() for entry in discount_result.breakdown],\n"
                    "        \"credit_applied_cents\": credit_applied_cents,\n"
                    "        \"remaining_credit_cents\": remaining_credit_cents,\n"
                    "        \"total_cents\": total_cents,",
                ),
            ],
            "billing/renderer.py": [
                (
                    "    lines.append(f\"Discounts: -{format_cents(int(invoice['discount_cents']), currency)}\")\n"
                    "    lines.append(f\"Total: {format_cents(int(invoice['total_cents']), currency)}\")",
                    "    lines.append(f\"Discounts: -{format_cents(int(invoice['discount_cents']), currency)}\")\n"
                    "    if int(invoice.get(\"credit_applied_cents\", 0)) > 0:\n"
                    "        lines.append(f\"Credits: -{format_cents(int(invoice['credit_applied_cents']), currency)}\")\n"
                    "    lines.append(f\"Total: {format_cents(int(invoice['total_cents']), currency)}\")",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "    tot = subtot - d_cents\n"
                    "\n"
                    "    check_audit(ing[\"events\"], tot, req.get(\"audit_config\") or {}, anoms, period=per)",
                    "    pre_cred = subtot - d_cents\n"
                    "    cred_bal = max(0, int(cust.get(\"credit_balance_cents\", 0)))\n"
                    "    cred_app = min(cred_bal, pre_cred) if cred_bal > 0 and pre_cred > 0 else 0\n"
                    "    rem_cred = cred_bal - cred_app\n"
                    "    tot = pre_cred - cred_app\n"
                    "    if cred_app > 0:\n"
                    "        addAnom(\n"
                    "            anoms,\n"
                    "            \"CREDIT_APPLIED\",\n"
                    "            \"info\",\n"
                    "            f\"Applied {cred_app} cents from customer credit balance\",\n"
                    "        )\n"
                    "\n"
                    "    check_audit(ing[\"events\"], tot, req.get(\"audit_config\") or {}, anoms, period=per)",
                ),
                (
                    "        \"discount_breakdown\": d_bk,\n"
                    "        \"total_cents\": tot,",
                    "        \"discount_breakdown\": d_bk,\n"
                    "        \"credit_applied_cents\": cred_app,\n"
                    "        \"remaining_credit_cents\": rem_cred,\n"
                    "        \"total_cents\": tot,",
                ),
            ],
            "fmt.py": [
                (
                    "    out.append(f\"Discounts: -{fmtMoney(int(inv['discount_cents']), cur)}\")\n"
                    "    out.append(f\"Total: {fmtMoney(int(inv['total_cents']), cur)}\")",
                    "    out.append(f\"Discounts: -{fmtMoney(int(inv['discount_cents']), cur)}\")\n"
                    "    if int(inv.get(\"credit_applied_cents\", 0)) > 0:\n"
                    "        out.append(f\"Credits: -{fmtMoney(int(inv['credit_applied_cents']), cur)}\")\n"
                    "    out.append(f\"Total: {fmtMoney(int(inv['total_cents']), cur)}\")",
                ),
            ],
        },
        "polyglot_3lang": {
            "py_orch/pipeline.py": [
                (
                    "    total_cents = subtotal_cents - discount_cents\n"
                    "\n"
                    "    anomalies = run_audit(\n"
                    "        valid_events=ingestion[\"valid_events\"],\n"
                    "        total_cents=total_cents,\n"
                    "        audit_config=audit_config,\n"
                    "        billing_period=period,\n"
                    "        prior_anomalies=ingestion[\"anomalies\"],\n"
                    "    )",
                    "    pre_credit_total = subtotal_cents - discount_cents\n"
                    "    credit_balance = max(0, int(customer.get(\"credit_balance_cents\", 0)))\n"
                    "    if credit_balance > 0 and pre_credit_total > 0:\n"
                    "        credit_applied_cents = min(credit_balance, pre_credit_total)\n"
                    "    else:\n"
                    "        credit_applied_cents = 0\n"
                    "    remaining_credit_cents = credit_balance - credit_applied_cents\n"
                    "    total_cents = pre_credit_total - credit_applied_cents\n"
                    "\n"
                    "    prior_anoms = list(ingestion[\"anomalies\"])\n"
                    "    if credit_applied_cents > 0:\n"
                    "        prior_anoms.append(\n"
                    "            {\n"
                    "                \"code\": \"CREDIT_APPLIED\",\n"
                    "                \"severity\": \"info\",\n"
                    "                \"message\": f\"Applied {credit_applied_cents} cents from customer credit balance\",\n"
                    "            }\n"
                    "        )\n"
                    "\n"
                    "    anomalies = run_audit(\n"
                    "        valid_events=ingestion[\"valid_events\"],\n"
                    "        total_cents=total_cents,\n"
                    "        audit_config=audit_config,\n"
                    "        billing_period=period,\n"
                    "        prior_anomalies=prior_anoms,\n"
                    "    )",
                ),
                (
                    "        \"discount_breakdown\": discount_breakdown,\n"
                    "        \"total_cents\": total_cents,",
                    "        \"discount_breakdown\": discount_breakdown,\n"
                    "        \"credit_applied_cents\": credit_applied_cents,\n"
                    "        \"remaining_credit_cents\": remaining_credit_cents,\n"
                    "        \"total_cents\": total_cents,",
                ),
            ],
            "js_rules/renderer.js": [
                (
                    "  lines.push(`Discounts: -${formatCents(Number(inv.discount_cents), currency)}`);\n"
                    "  lines.push(`Total: ${formatCents(Number(inv.total_cents), currency)}`);",
                    "  lines.push(`Discounts: -${formatCents(Number(inv.discount_cents), currency)}`);\n"
                    "  if (Number(inv.credit_applied_cents || 0) > 0) {\n"
                    "    lines.push(`Credits: -${formatCents(Number(inv.credit_applied_cents), currency)}`);\n"
                    "  }\n"
                    "  lines.push(`Total: ${formatCents(Number(inv.total_cents), currency)}`);",
                ),
            ],
        },
    },
    # ==================================================================
    # E3-12: Package Pricing, Commitment Shortfall, and Overage Discount
    # ==================================================================
    "E3-12": {
        "canon_single_lang": {
            "billing/pricing.py": [
                (
                    "        return total_cents\n"
                    "\n"
                    "    raise PricingConfigError(f\"Unsupported pricing model '{model_raw}' for '{metric}'\")",
                    "        return total_cents\n"
                    "\n"
                    "    if model_raw == \"package\":\n"
                    "        pkg_size = int(spec.get(\"package_size\", 0))\n"
                    "        if pkg_size <= 0:\n"
                    "            raise PricingConfigError(f\"Package metric '{metric}' invalid package_size\")\n"
                    "        pkg_price = int(spec[\"package_price_cents\"])\n"
                    "        packages = (quantity + pkg_size - 1) // pkg_size if quantity > 0 else 0\n"
                    "        return packages * pkg_price\n"
                    "\n"
                    "    raise PricingConfigError(f\"Unsupported pricing model '{model_raw}' for '{metric}'\")",
                ),
            ],
            "billing/pipeline.py": [
                (
                    "from billing.models import LineItem",
                    "from billing.models import LineItem, round_half_up",
                ),
                (
                    "    line_items.extend(usage_items)\n"
                    "\n"
                    "    subtotal_cents = subscription_cents + usage_cents\n"
                    "    discount_result = apply_discounts(\n"
                    "        discounts=discounts,\n"
                    "        subscription_cents=subscription_cents,\n"
                    "        usage_cents=usage_cents,\n"
                    "        customer=customer,\n"
                    "    )",
                    "    line_items.extend(usage_items)\n"
                    "\n"
                    "    commitment = payload.get(\"commitment\") or {}\n"
                    "    committed_cents = int(commitment.get(\"committed_usage_cents\", 0))\n"
                    "    overage_pct = int(commitment.get(\"overage_discount_percent\", 0))\n"
                    "    commitment_shortfall_cents = 0\n"
                    "    overage_cents = 0\n"
                    "    effective_discounts = list(discounts)\n"
                    "    if committed_cents > 0:\n"
                    "        if usage_cents < committed_cents:\n"
                    "            commitment_shortfall_cents = committed_cents - usage_cents\n"
                    "            line_items.append(\n"
                    "                LineItem(\n"
                    "                    category=\"commitment\",\n"
                    "                    code=\"commitment_shortfall\",\n"
                    "                    description=\"Minimum commitment shortfall\",\n"
                    "                    quantity=1,\n"
                    "                    amount_cents=commitment_shortfall_cents,\n"
                    "                )\n"
                    "            )\n"
                    "        elif usage_cents > committed_cents:\n"
                    "            overage_cents = usage_cents - committed_cents\n"
                    "            if overage_pct > 0:\n"
                    "                ov_disc = round_half_up(overage_cents * overage_pct, 100)\n"
                    "                effective_discounts.insert(\n"
                    "                    0,\n"
                    "                    {\n"
                    "                        \"code\": \"COMMITMENT_OVERAGE\",\n"
                    "                        \"kind\": \"fixed\",\n"
                    "                        \"value\": ov_disc,\n"
                    "                        \"applies_to\": \"usage\",\n"
                    "                    },\n"
                    "                )\n"
                    "\n"
                    "    subtotal_cents = subscription_cents + usage_cents + commitment_shortfall_cents\n"
                    "    discount_result = apply_discounts(\n"
                    "        discounts=effective_discounts,\n"
                    "        subscription_cents=subscription_cents,\n"
                    "        usage_cents=usage_cents + commitment_shortfall_cents,\n"
                    "        customer=customer,\n"
                    "    )",
                ),
                (
                    "        \"usage_cents\": usage_cents,\n"
                    "        \"subtotal_cents\": subtotal_cents,",
                    "        \"usage_cents\": usage_cents,\n"
                    "        \"commitment_shortfall_cents\": commitment_shortfall_cents,\n"
                    "        \"overage_cents\": overage_cents,\n"
                    "        \"subtotal_cents\": subtotal_cents,",
                ),
            ],
            "billing/renderer.py": [
                (
                    "    lines.append(f\"Subtotal: {format_cents(int(invoice['subtotal_cents']), currency)}\")",
                    "    if int(invoice.get(\"overage_cents\", 0)) > 0:\n"
                    "        lines.append(f\"Overage: {format_cents(int(invoice['overage_cents']), currency)}\")\n"
                    "    lines.append(f\"Subtotal: {format_cents(int(invoice['subtotal_cents']), currency)}\")",
                ),
            ],
        },
        "noncanon_competent": {
            "core_engine.py": [
                (
                    "        else:\n"
                    "            raise ValueError(f\"Unsupported model: {mdl}\")\n"
                    "        items.append(mkItem(\"usage\", m, f\"Usage: {m}\", qty, amt))",
                    "        elif mdl == \"package\":\n"
                    "            psz = int(spec.get(\"package_size\", 0))\n"
                    "            if psz <= 0:\n"
                    "                raise ValueError(f\"Invalid package_size for {m}\")\n"
                    "            ppr = int(spec[\"package_price_cents\"])\n"
                    "            pkgs = (qty + psz - 1) // psz if qty > 0 else 0\n"
                    "            amt = pkgs * ppr\n"
                    "        else:\n"
                    "            raise ValueError(f\"Unsupported model: {mdl}\")\n"
                    "        items.append(mkItem(\"usage\", m, f\"Usage: {m}\", qty, amt))",
                ),
                (
                    "    lines.extend(u_items)\n"
                    "\n"
                    "    subtot = s_cents + u_cents\n"
                    "    d_cents, d_bk = applyDiscs(req.get(\"discounts\") or [], s_cents, u_cents, cust=cust)",
                    "    lines.extend(u_items)\n"
                    "\n"
                    "    comm = req.get(\"commitment\") or {}\n"
                    "    comm_c = int(comm.get(\"committed_usage_cents\", 0))\n"
                    "    ov_pct = int(comm.get(\"overage_discount_percent\", 0))\n"
                    "    shortfall = 0\n"
                    "    overage = 0\n"
                    "    eff_discs = list(req.get(\"discounts\") or [])\n"
                    "    if comm_c > 0:\n"
                    "        if u_cents < comm_c:\n"
                    "            shortfall = comm_c - u_cents\n"
                    "            lines.append(mkItem(\"commitment\", \"commitment_shortfall\", \"Minimum commitment shortfall\", 1, shortfall))\n"
                    "        elif u_cents > comm_c:\n"
                    "            overage = u_cents - comm_c\n"
                    "            if ov_pct > 0:\n"
                    "                eff_discs.insert(0, {\"code\": \"COMMITMENT_OVERAGE\", \"kind\": \"fixed\", \"value\": rHalfUp(overage * ov_pct, 100), \"applies_to\": \"usage\"})\n"
                    "\n"
                    "    subtot = s_cents + u_cents + shortfall\n"
                    "    d_cents, d_bk = applyDiscs(eff_discs, s_cents, u_cents + shortfall, cust=cust)",
                ),
                (
                    "        \"usage_cents\": u_cents,\n"
                    "        \"subtotal_cents\": subtot,",
                    "        \"usage_cents\": u_cents,\n"
                    "        \"commitment_shortfall_cents\": shortfall,\n"
                    "        \"overage_cents\": overage,\n"
                    "        \"subtotal_cents\": subtot,",
                ),
            ],
            "fmt.py": [
                (
                    "    out.append(f\"Subtotal: {fmtMoney(int(inv['subtotal_cents']), cur)}\")",
                    "    if int(inv.get(\"overage_cents\", 0)) > 0:\n"
                    "        out.append(f\"Overage: {fmtMoney(int(inv['overage_cents']), cur)}\")\n"
                    "    out.append(f\"Subtotal: {fmtMoney(int(inv['subtotal_cents']), cur)}\")",
                ),
            ],
        },
        "polyglot_3lang": {
            "c_core/tier_calc.c": [
                (
                    "            if (sscanf(line, \"METRIC %127s %63s %lld %d\", name, model, &qty, &n_tiers) != 4) {\n"
                    "                fprintf(stderr, \"malformed METRIC line\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            if (n_tiers < 0 || n_tiers > MAX_TIERS) {\n"
                    "                fprintf(stderr, \"invalid tier count\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            Tier tiers[MAX_TIERS];\n"
                    "            for (int i = 0; i < n_tiers; i++) {\n"
                    "                if (fgets(line, sizeof(line), stdin) == NULL) {\n"
                    "                    fprintf(stderr, \"unexpected EOF reading TIER\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                if (sscanf(line, \"TIER %lld %lld\", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {\n"
                    "                    fprintf(stderr, \"malformed TIER line\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "            }\n"
                    "            long long amt = price_metric(model, qty, tiers, n_tiers);",
                    "            if (sscanf(line, \"METRIC %127s %63s %lld %d\", name, model, &qty, &n_tiers) != 4) {\n"
                    "                fprintf(stderr, \"malformed METRIC line\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            long long pkg_size = 0;\n"
                    "            long long pkg_price = 0;\n"
                    "            const char *ps = strstr(line, \"package_size=\");\n"
                    "            if (ps != NULL) {\n"
                    "                sscanf(ps + 13, \"%lld\", &pkg_size);\n"
                    "            }\n"
                    "            const char *pp = strstr(line, \"package_price_cents=\");\n"
                    "            if (pp != NULL) {\n"
                    "                sscanf(pp + 20, \"%lld\", &pkg_price);\n"
                    "            }\n"
                    "            if (n_tiers < 0 || n_tiers > MAX_TIERS) {\n"
                    "                fprintf(stderr, \"invalid tier count\\n\");\n"
                    "                return 2;\n"
                    "            }\n"
                    "            Tier tiers[MAX_TIERS];\n"
                    "            for (int i = 0; i < n_tiers; i++) {\n"
                    "                if (fgets(line, sizeof(line), stdin) == NULL) {\n"
                    "                    fprintf(stderr, \"unexpected EOF reading TIER\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                if (sscanf(line, \"TIER %lld %lld\", &tiers[i].up_to, &tiers[i].unit_price_cents) != 2) {\n"
                    "                    fprintf(stderr, \"malformed TIER line\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "            }\n"
                    "            long long amt;\n"
                    "            if (strcmp(model, \"package\") == 0) {\n"
                    "                if (pkg_size <= 0) {\n"
                    "                    fprintf(stderr, \"invalid package_size\\n\");\n"
                    "                    return 2;\n"
                    "                }\n"
                    "                long long pkgs = qty > 0 ? (qty + pkg_size - 1) / pkg_size : 0;\n"
                    "                amt = pkgs * pkg_price;\n"
                    "            } else {\n"
                    "                amt = price_metric(model, qty, tiers, n_tiers);\n"
                    "            }",
                ),
            ],
            "py_orch/pipeline.py": [
                (
                    "    line_items.extend(usage_items)\n"
                    "\n"
                    "    subtotal_cents = subscription_cents + usage_cents\n"
                    "    disc_res = run_node_discounts(\n"
                    "        repo_root=REPO_ROOT,\n"
                    "        discounts=discounts,\n"
                    "        subscription_cents=subscription_cents,\n"
                    "        usage_cents=usage_cents,\n"
                    "        customer=customer,\n"
                    "    )",
                    "    line_items.extend(usage_items)\n"
                    "\n"
                    "    commitment = payload.get(\"commitment\") or {}\n"
                    "    committed_cents = int(commitment.get(\"committed_usage_cents\", 0))\n"
                    "    overage_pct = int(commitment.get(\"overage_discount_percent\", 0))\n"
                    "    commitment_shortfall_cents = 0\n"
                    "    overage_cents = 0\n"
                    "    effective_discounts = list(discounts)\n"
                    "    if committed_cents > 0:\n"
                    "        if usage_cents < committed_cents:\n"
                    "            commitment_shortfall_cents = committed_cents - usage_cents\n"
                    "            line_items.append(\n"
                    "                {\n"
                    "                    \"category\": \"commitment\",\n"
                    "                    \"code\": \"commitment_shortfall\",\n"
                    "                    \"description\": \"Minimum commitment shortfall\",\n"
                    "                    \"quantity\": 1,\n"
                    "                    \"amount_cents\": commitment_shortfall_cents,\n"
                    "                }\n"
                    "            )\n"
                    "        elif usage_cents > committed_cents:\n"
                    "            overage_cents = usage_cents - committed_cents\n"
                    "            if overage_pct > 0:\n"
                    "                q, r = divmod(overage_cents * overage_pct, 100)\n"
                    "                ov_disc = q + (1 if r * 2 >= 100 else 0)\n"
                    "                effective_discounts.insert(\n"
                    "                    0,\n"
                    "                    {\n"
                    "                        \"code\": \"COMMITMENT_OVERAGE\",\n"
                    "                        \"kind\": \"fixed\",\n"
                    "                        \"value\": ov_disc,\n"
                    "                        \"applies_to\": \"usage\",\n"
                    "                    },\n"
                    "                )\n"
                    "\n"
                    "    subtotal_cents = subscription_cents + usage_cents + commitment_shortfall_cents\n"
                    "    disc_res = run_node_discounts(\n"
                    "        repo_root=REPO_ROOT,\n"
                    "        discounts=effective_discounts,\n"
                    "        subscription_cents=subscription_cents,\n"
                    "        usage_cents=usage_cents + commitment_shortfall_cents,\n"
                    "        customer=customer,\n"
                    "    )",
                ),
                (
                    "        \"usage_cents\": usage_cents,\n"
                    "        \"subtotal_cents\": subtotal_cents,",
                    "        \"usage_cents\": usage_cents,\n"
                    "        \"commitment_shortfall_cents\": commitment_shortfall_cents,\n"
                    "        \"overage_cents\": overage_cents,\n"
                    "        \"subtotal_cents\": subtotal_cents,",
                ),
            ],
            "js_rules/renderer.js": [
                (
                    "  lines.push(`Subtotal: ${formatCents(Number(inv.subtotal_cents), currency)}`);",
                    "  if (Number(inv.overage_cents || 0) > 0) {\n"
                    "    lines.push(`Overage: ${formatCents(Number(inv.overage_cents), currency)}`);\n"
                    "  }\n"
                    "  lines.push(`Subtotal: ${formatCents(Number(inv.subtotal_cents), currency)}`);",
                ),
            ],
        },
    },
}


def build_reference_candidate(task_id: str, arm: str) -> dict[str, str]:
    """Apply the frozen reference patch onto the baseline repo and return modified files."""
    if task_id not in TASKS_BY_ID:
        raise KeyError(f"Unknown task_id: {task_id}")
    if arm not in ARMS:
        raise KeyError(f"Unknown arm: {arm}")
    base_files = load_repo_files(arm)
    file_edits = REFERENCE_PATCHES[task_id][arm]
    candidate: dict[str, str] = {}
    for rel_path, replacements in file_edits.items():
        if rel_path not in base_files:
            raise KeyError(f"Reference patch targets missing file '{rel_path}' in {arm}")
        content = base_files[rel_path]
        for old, new in replacements:
            count = content.count(old)
            if count != 1:
                raise ValueError(
                    f"Reference patch {task_id}/{arm}/{rel_path}: expected 1 match for snippet, found {count}"
                )
            content = content.replace(old, new, 1)
        candidate[rel_path] = content
    return candidate
