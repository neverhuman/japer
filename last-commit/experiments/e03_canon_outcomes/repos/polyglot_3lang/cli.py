#!/usr/bin/env python3
"""Unified CLI entrypoint for the MeterFlow polyglot billing engine."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from py_orch.pipeline import process_billing_request


def run_billing(payload: dict[str, Any]) -> dict[str, Any]:
    """Programmatic entrypoint matching the CLI JSON contract."""
    return process_billing_request(payload)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="MeterFlow Polyglot Billing CLI")
    parser.add_argument("--input", default="-", help="JSON request file or '-' for stdin")
    args = parser.parse_args(argv)

    try:
        raw_text = (
            sys.stdin.read()
            if args.input == "-"
            else Path(args.input).read_text(encoding="utf-8")
        )
        payload = json.loads(raw_text)
        result = run_billing(payload)
    except Exception as exc:
        sys.stderr.write(json.dumps({"error": str(exc)}) + "\n")
        return 1

    sys.stdout.write(json.dumps(result, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
