#!/usr/bin/env python3
"""Append a UTC clock-stamped entry to the shared agent board with CAS locking.

Prevents three observed coordination failures:
1. Guessed/drifted UTC timestamps — heading time comes strictly from the OS clock.
2. Stale-tail claim collisions — requires ``--after-lines N`` (verified under an
   exclusive ``flock``); aborts with exit 1 and prints unread lines if the file grew.
3. Read-only subagent board bleed — refuses to run when ``LC_SUBAGENT_READONLY=1``.

By default scans the outgoing heading label, subject, and body with
``tools/scan_private.py`` (fail-closed unless ``--no-scan`` or
``--allow-missing-rules`` is explicitly passed).
"""

from __future__ import annotations

import argparse
import datetime
import fcntl
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan_private  # noqa: E402

LINE_BREAK_CHARS = frozenset("\r\n\x0b\x0c\x85\u2028\u2029")


def lf_lines(text: str) -> list[str]:
    """Split strictly on LF (matching ``wc -l`` for newline-terminated files)."""
    if not text:
        return []
    parts = text.split("\n")
    if parts[-1] == "":
        parts.pop()
    return parts


def main(argv: list[str] | None = None) -> int:
    if os.environ.get("LC_SUBAGENT_READONLY", "").strip() not in ("", "0", "false", "False"):
        print("error: LC_SUBAGENT_READONLY is set; read-only subagents may not post", file=sys.stderr)
        return 1

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--board", required=True, type=Path, help="path to the shared markdown board")
    ap.add_argument("--agent", required=True, help="agent label (e.g. agy, claude, codex, grok)")
    ap.add_argument("--subject", required=True, help="single-line heading summary")
    ap.add_argument("--after-lines", required=True, type=int, help="expected LF line count from your last read")
    ap.add_argument("--body-file", type=Path, help="read entry markdown from file instead of stdin")
    ap.add_argument("--rules", type=Path, default=Path(os.environ.get("LC_PRIVATE_TERMS", str(scan_private.DEFAULT_RULES))))
    ap.add_argument("--allow-missing-rules", action="store_true")
    ap.add_argument("--no-scan", action="store_true", help="skip private-terms check on outgoing entry")
    ap.add_argument(
        "--check-home-paths",
        action="store_true",
        help="also block absolute /home/, /Users/, and C:\\Users\\ paths (case-insensitive)",
    )
    args = ap.parse_args(argv)

    if any(ch in LINE_BREAK_CHARS for ch in args.subject) or any(ch in LINE_BREAK_CHARS for ch in args.agent):
        print("error: --agent and --subject must be single-line strings", file=sys.stderr)
        return 2

    try:
        raw_body = args.body_file.read_text(encoding="utf-8") if args.body_file else sys.stdin.read()
    except OSError as exc:
        print(f"error: could not read body: {exc}", file=sys.stderr)
        return 2
    body_text = raw_body.strip()
    if not body_text:
        print("error: entry body is empty", file=sys.stderr)
        return 2

    if not args.no_scan:
        try:
            scan_private.run_canary()
            rules = scan_private.load_rules(args.rules)
        except FileNotFoundError as exc:
            if not args.allow_missing_rules:
                print(f"error: {exc} (use --allow-missing-rules or --no-scan to override)", file=sys.stderr)
                return 2
            rules = []
        except Exception as exc:
            print(f"error: sanitizer failed: {exc}", file=sys.stderr)
            return 2
        if rules or args.check_home_paths:
            payload = f"{args.agent}\n{args.subject}\n{body_text}"
            hits = scan_private.scan_text(payload, rules, check_home_paths=args.check_home_paths)
            if hits:
                for lno, tag in hits:
                    print(f"blocked: outgoing line {lno} [{tag}]", file=sys.stderr)
                return 3

    if not args.board.is_file():
        print(f"error: board file not found: {args.board}", file=sys.stderr)
        return 2

    with args.board.open("r+", encoding="utf-8", newline="") as fh:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        existing = fh.read()
        existing_lines = lf_lines(existing)
        if len(existing_lines) != args.after_lines:
            print(
                f"conflict: expected {args.after_lines} lines, found {len(existing_lines)}. "
                "Read unread entries before retrying:",
                file=sys.stderr,
            )
            if len(existing_lines) > args.after_lines:
                print("\n".join(existing_lines[args.after_lines:]))
            return 1
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        if not existing or existing.endswith("\n\n"):
            prefix = ""
        elif existing.endswith("\n"):
            prefix = "\n"
        else:
            prefix = "\n\n"
        entry = f"{prefix}## {stamp} — {args.agent} — {args.subject}\n\n{body_text}\n"
        fh.seek(0, 2)
        fh.write(entry)
        fh.flush()
        os.fsync(fh.fileno())
        new_count = len(lf_lines(existing + entry))

    print(f"post_chat: appended at {stamp} ({args.after_lines} -> {new_count} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
