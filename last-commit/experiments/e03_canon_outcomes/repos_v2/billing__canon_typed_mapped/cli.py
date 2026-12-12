#!/usr/bin/env python3
"""Unified CLI entrypoint for the MeterFlow canonical billing engine."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from billing.errors import BillingError
from billing.pipeline import process_billing_request


def run_billing(payload: dict[str, Any]) -> dict[str, Any]:
    """Programmatic entrypoint matching the CLI JSON contract."""
    return process_billing_request(payload)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="MeterFlow Billing Engine CLI")
    parser.add_argument(
        "--input",
        default="-",
        help="Path to JSON billing request file, or '-' for stdin",
    )
    args = parser.parse_args(argv)

    try:
        if args.input == "-":
            raw_text = sys.stdin.read()
        else:
            raw_text = Path(args.input).read_text(encoding="utf-8")
        payload = json.loads(raw_text)
        result = run_billing(payload)
    except (json.JSONDecodeError, OSError, BillingError, KeyError, ValueError) as exc:
        sys.stderr.write(json.dumps({"error": str(exc)}) + "\n")
        return 1

    sys.stdout.write(json.dumps(result, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
