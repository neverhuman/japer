#!/usr/bin/env python3
"""Unified CLI entrypoint for the HookRelay canonical webhook scheduler."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from webhook.models import WebhookError
from webhook.pipeline import process_delivery_cycle


def run_scheduler(payload: dict[str, Any]) -> dict[str, Any]:
    """Programmatic entrypoint matching the CLI JSON contract."""
    return process_delivery_cycle(payload)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HookRelay Webhook Scheduler CLI")
    parser.add_argument(
        "--input",
        default="-",
        help="Path to JSON webhook cycle file, or '-' for stdin",
    )
    args = parser.parse_args(argv)

    try:
        if args.input == "-":
            raw_text = sys.stdin.read()
        else:
            raw_text = Path(args.input).read_text(encoding="utf-8")
        payload = json.loads(raw_text)
        result = run_scheduler(payload)
    except (json.JSONDecodeError, OSError, WebhookError, KeyError, ValueError) as exc:
        sys.stderr.write(json.dumps({"error": str(exc)}) + "\n")
        return 1

    sys.stdout.write(json.dumps(result, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
