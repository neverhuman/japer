#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

from fulfill_core import _run_fulfill_batch


def run_fulfillment(payload):
    return _run_fulfill_batch(payload)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default="-")
    args = ap.parse_args(argv)
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        data = json.loads(raw)
        res = _run_fulfill_batch(data)
    except Exception as exc:
        sys.stderr.write(json.dumps({"error": str(exc)}) + "\n")
        return 1
    sys.stdout.write(json.dumps(res, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
