"""Subprocess IPC bridges to the C pricing/proration core and Node.js rule scripts."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any


def ensure_c_binary(repo_root: Path) -> Path:
    """Ensure c_core/tier_calc is compiled and matches c_core/tier_calc.c."""
    src = repo_root / "c_core" / "tier_calc.c"
    binary = repo_root / "c_core" / "tier_calc"
    stamp = repo_root / "c_core" / ".tier_calc.sha256"

    digest = hashlib.sha256(src.read_bytes()).hexdigest()
    if binary.is_file() and stamp.is_file() and stamp.read_text(encoding="utf-8").strip() == digest:
        return binary

    proc = subprocess.run(
        ["gcc", "-O2", "-Wall", "-Wextra", "-std=c11", "-o", str(binary), str(src)],
        capture_output=True,
        text=True,
        cwd=repo_root,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"C compilation failed: {proc.stderr.strip()}")
    stamp.write_text(digest + "\n", encoding="utf-8")
    return binary


def run_c_pricing_and_proration(
    repo_root: Path,
    subscription: dict[str, Any],
    total_days: int,
    usage_by_metric: dict[str, int],
    pricing_catalog: dict[str, dict[str, Any]],
) -> tuple[int, list[dict[str, Any]], int]:
    """Invoke the compiled C engine for subscription proration and metered usage pricing."""
    binary = ensure_c_binary(repo_root)
    base_fee = int(subscription.get("base_fee_cents", 0))
    changes = subscription.get("changes") or []

    lines: list[str] = [f"PRORATE {int(total_days)} {base_fee} {len(changes)}"]
    for ch in changes:
        eff = int(ch["effective_day"])
        old_fee = int(ch.get("old_base_fee_cents", base_fee))
        new_fee = int(ch["new_base_fee_cents"])
        lines.append(f"CHANGE {eff} {old_fee} {new_fee}")

    for metric in sorted(usage_by_metric):
        qty = int(usage_by_metric[metric])
        if qty == 0:
            continue
        if metric not in pricing_catalog:
            raise KeyError(f"Metric '{metric}' not found in pricing catalog")
        spec = pricing_catalog[metric]
        model = str(spec["model"])
        extras = " ".join(
            f"{k}={v}"
            for k, v in sorted(spec.items())
            if k not in ("model", "tiers", "unit_price_cents")
            and isinstance(v, int)
            and not isinstance(v, bool)
        )
        if model == "flat":
            tier_lines = [f"TIER -1 {int(spec['unit_price_cents'])}"]
        else:
            tiers = spec.get("tiers") or []
            tier_lines = [
                f"TIER {-1 if t.get('up_to') is None else int(t['up_to'])} {int(t['unit_price_cents'])}"
                for t in tiers
            ]
        header = f"METRIC {metric} {model} {qty} {len(tier_lines)}"
        if extras:
            header = f"{header} {extras}"
        lines.append(header)
        lines.extend(tier_lines)

    lines.append("END")
    proc = subprocess.run(
        [str(binary)],
        input="\n".join(lines) + "\n",
        capture_output=True,
        text=True,
        cwd=repo_root,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"C engine failed: {proc.stderr.strip()}")

    subscription_cents = 0
    usage_cents = 0
    usage_items: list[dict[str, Any]] = []
    for raw_line in proc.stdout.splitlines():
        parts = raw_line.strip().split()
        if not parts:
            continue
        if parts[0] == "SUBSCRIPTION":
            subscription_cents = int(parts[1])
        elif parts[0] == "LINE":
            metric_name = parts[1]
            qty = int(parts[2])
            amt = int(parts[3])
            usage_items.append(
                {
                    "category": "usage",
                    "code": metric_name,
                    "description": f"Usage: {metric_name}",
                    "quantity": qty,
                    "amount_cents": amt,
                }
            )
        elif parts[0] == "USAGE_TOTAL":
            usage_cents = int(parts[1])

    return subscription_cents, usage_items, usage_cents


def run_node_discounts(
    repo_root: Path,
    discounts: list[dict[str, Any]],
    subscription_cents: int,
    usage_cents: int,
    customer: dict[str, Any],
) -> dict[str, Any]:
    """Invoke Node.js discount rule engine."""
    script = repo_root / "js_rules" / "discounts.js"
    req = {
        "discounts": discounts,
        "subscription_cents": subscription_cents,
        "usage_cents": usage_cents,
        "customer": customer,
    }
    proc = subprocess.run(
        ["node", str(script)],
        input=json.dumps(req),
        capture_output=True,
        text=True,
        cwd=repo_root,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Node discounts failed: {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def run_node_renderer(
    repo_root: Path,
    invoice: dict[str, Any],
    customer_name: str,
) -> str:
    """Invoke Node.js invoice text renderer."""
    script = repo_root / "js_rules" / "renderer.js"
    req = {"invoice": invoice, "customer_name": customer_name}
    proc = subprocess.run(
        ["node", str(script)],
        input=json.dumps(req),
        capture_output=True,
        text=True,
        cwd=repo_root,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Node renderer failed: {proc.stderr.strip()}")
    return str(json.loads(proc.stdout)["rendered_text"])
