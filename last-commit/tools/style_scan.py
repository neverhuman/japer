#!/usr/bin/env python3
"""Flag headline phrases the ledger does not allow in running text.

Scans outline section fields (Job, Agent goals, Allowed claims, Handoff,
Teaching draft) and governing docs. A hit fails.

Exempt, because they are the prohibition or the claim ceiling and must
name the phrases they confine:

- docs/02-spine.md
- docs/03-style.md
- docs/05-evidence-ledger.md
- docs/05-evidence-rules.md
- docs/09-pitfalls.md
- tips/ (the archive)
- a section's Forbidden claims block

Filler words are checked in section fields only, including a Teaching
draft. Operational docs use those words in ordinary English. Forbidden
claims blocks stay exempt.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXEMPT_DOCS = {
    "docs/02-spine.md",
    "docs/03-style.md",
    "docs/05-evidence-ledger.md",
    "docs/05-evidence-rules.md",
    "docs/09-pitfalls.md",
}

BARE = [
    (re.compile(r"97\s*%"), "97%"),
    (re.compile(r"half the power", re.I), "half the power"),
    (re.compile(r"100%\s*parity", re.I), "100% parity"),
    (re.compile(r"100%\s*Rust", re.I), "100% Rust"),
    (re.compile(r"world'?s most", re.I), "world's most"),
    (re.compile(r"best real-data", re.I), "best real-data"),
]

HYPE = [
    (re.compile(r"\brevolutionary\b", re.I), "revolutionary"),
    (re.compile(r"\bgame-changing\b", re.I), "game-changing"),
    (re.compile(r"\bunprecedented\b", re.I), "unprecedented"),
    (re.compile(r"\bworld-class\b", re.I), "world-class"),
    (re.compile(r"\bcutting-edge\b", re.I), "cutting-edge"),
    (re.compile(r"\bmagic\b", re.I), "magic"),
    (re.compile(r"\bsuperhuman\b", re.I), "superhuman"),
    (re.compile(r"\b10x\b", re.I), "10x"),
    (re.compile(r"10×"), "10×"),
]

FILLER = [
    (re.compile(r"\bvery\b", re.I), "very"),
    (re.compile(r"\breally\b", re.I), "really"),
    (re.compile(r"\bquite\b", re.I), "quite"),
    (re.compile(r"\bsimply\b", re.I), "simply"),
    (re.compile(r"\bjust\b", re.I), "just"),
    (re.compile(r"\bbasically\b", re.I), "basically"),
    (re.compile(r"\bessentially\b", re.I), "essentially"),
    (re.compile(r"\bactually\b", re.I), "actually"),
    (re.compile(r"\bclearly\b", re.I), "clearly"),
    (re.compile(r"\bobviously\b", re.I), "obviously"),
    (re.compile(r"\bof course\b", re.I), "of course"),
    (re.compile(r"it is important to note", re.I), "it is important to note"),
    (re.compile(r"it is worth noting", re.I), "it is worth noting"),
    (re.compile(r"needless to say", re.I), "needless to say"),
]

SECTION_FIELDS = (
    "## Job",
    "## Agent goals",
    "## Allowed claims",
    "## Handoff",
    "## Teaching draft",
)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def section_fields(text: str) -> list[tuple[str, int, str]]:
    """Return (field name, line number of the heading, body) for scanned fields."""
    lines = text.splitlines()
    heads: list[tuple[int, str]] = []
    for i, line in enumerate(lines):
        if line.startswith("## "):
            heads.append((i, line))
    found: list[tuple[str, int, str]] = []
    for idx, (start, heading) in enumerate(heads):
        if heading not in SECTION_FIELDS:
            continue
        end = heads[idx + 1][0] if idx + 1 < len(heads) else len(lines)
        body = "\n".join(lines[start + 1 : end])
        found.append((heading, start + 2, body))
    return found


def hits(text: str, patterns: list[tuple[re.Pattern[str], str]]) -> list[tuple[int, str, str]]:
    out: list[tuple[int, str, str]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern, name in patterns:
            if pattern.search(line):
                out.append((lineno, name, line.strip()))
    return out


def main() -> int:
    problems: list[str] = []

    for path in sorted((ROOT / "outline").rglob("s*.md")):
        text = path.read_text()
        for heading, start_line, body in section_fields(text):
            for rel_line, name, sample in hits(body, BARE + HYPE + FILLER):
                problems.append(
                    f"{rel(path)}:{start_line + rel_line - 1}: {name} in {heading}: {sample}"
                )

    docs = ROOT / "docs"
    for path in sorted(docs.glob("*.md")):
        name = rel(path)
        if name in EXEMPT_DOCS:
            continue
        for lineno, label, sample in hits(path.read_text(), BARE + HYPE):
            problems.append(f"{name}:{lineno}: {label}: {sample}")

    if problems:
        print(f"style scan failed: {len(problems)}")
        for row in problems:
            print(row)
        return 1
    print("style scan ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
