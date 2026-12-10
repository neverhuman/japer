#!/usr/bin/env python3
"""Fail unless the governing docs, cards, and section files are grounded.

A section still marked split, or still carrying the single line "TODO: enrich"
in Allowed or Forbidden claims, is a failure. A section marked
"teaching, not a measured claim" may omit a measured ID.

Evidence IDs cited from a section must appear in the ledger copy or as a
card id. Chapters 1, 16, 17, 20, and 21 may keep author tokens. This script
lists those tokens. It does not fill them, and it does not treat a listed
token as a result.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DOCS = [
    "docs/03-style.md",
    "docs/04-format.md",
    "docs/05-evidence-rules.md",
    "docs/05-evidence-ledger.md",
    "docs/06-systems.md",
    "docs/07-experiments.md",
    "docs/08-production.md",
    "docs/09-pitfalls.md",
    "docs/10-decisions.md",
    "docs/11-continuity.md",
    "docs/12-front-back.md",
]

ID_RE = re.compile(
    r"\b(?:R-[A-Z]+-\d+|A-\d+|X-\d+|S-\d+|G-[A-Z]+|C-\d+|B-\d+|M-\d+|E-\d+|T-\d+|GAP-\d+|LAB-\d+|W-\d+)\b"
)
TOKEN_RE = re.compile(
    r"\[(?:AUTHOR|COUNSEL|VERIFY|SCENE NEEDED|EXPERIMENT NOT RUN|A-\d+|E-\d+|DECISION:[^\]]+)\]"
)
FIELD_RE = re.compile(r"^## (.+)$", re.M)


def field(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line == f"## {heading}":
            start = i + 1
            break
    if start is None:
        return ""
    end = len(lines)
    for j in range(start, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return "\n".join(lines[start:end]).strip()


def front_matter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    if end < 0:
        return ""
    return text[4:end]


def main() -> int:
    problems: list[str] = []

    for rel in DOCS:
        path = ROOT / rel
        if not path.exists():
            problems.append(f"missing {rel}")
            continue
        if "tips/" not in path.read_text():
            problems.append(f"{rel} does not name a tips/ source")

    ledger = (ROOT / "docs/05-evidence-ledger.md").read_text() if (ROOT / "docs/05-evidence-ledger.md").exists() else ""
    card_ids: set[str] = set()
    cards = sorted((ROOT / "cards").glob("*.md"))
    if not cards:
        problems.append("cards/ has no files")
    for path in cards:
        text = path.read_text()
        if "Not established:" not in text:
            problems.append(f"{path.relative_to(ROOT)}: missing Not established")
        if "## Inspected gaps" not in text:
            problems.append(f"{path.relative_to(ROOT)}: missing gap field")
        match = re.search(r"^id:\s*(\S+)\s*$", text, re.M)
        if not match:
            problems.append(f"{path.relative_to(ROOT)}: missing id")
        else:
            card_ids.add(match.group(1))

    def known(ident: str) -> bool:
        if ident in card_ids:
            return True
        return re.search(rf"(?<![A-Z0-9-]){re.escape(ident)}(?![A-Z0-9-])", ledger) is not None

    homes: dict[str, str] = {}
    tokens: list[str] = []
    for path in sorted((ROOT / "outline").rglob("s*.md")):
        text = path.read_text()
        rel = path.relative_to(ROOT).as_posix()
        fm = front_matter(text)
        status = ""
        m = re.search(r"^status:\s*(\S+)\s*$", fm, re.M)
        if m:
            status = m.group(1)
        if status == "split":
            problems.append(f"{rel}: status is still split")
        allowed = field(text, "Allowed claims")
        forbidden = field(text, "Forbidden claims")
        teaching = "teaching, not a measured claim" in allowed
        if allowed == "TODO: enrich" and not teaching:
            problems.append(f"{rel}: Allowed claims still TODO")
        if forbidden == "TODO: enrich" and not teaching:
            problems.append(f"{rel}: Forbidden claims still TODO")
        evidence = field(text, "Evidence to load")
        if teaching or evidence.startswith("TODO: enrich"):
            cited: list[str] = []
        else:
            cited = ID_RE.findall(evidence + "\n" + allowed)
        for ident in cited:
            if not known(ident):
                problems.append(f"{rel}: unresolved evidence id {ident}")
        hm = re.search(r"^home_concepts:\s*\[(.*)\]\s*$", fm, re.M)
        if hm and hm.group(1).strip():
            for concept in hm.group(1).split(","):
                concept = concept.strip().strip("'\"")
                if not concept:
                    continue
                if concept in homes:
                    problems.append(f"{rel}: home {concept} also claimed by {homes[concept]}")
                else:
                    homes[concept] = rel
        for token in TOKEN_RE.findall(text):
            tokens.append(f"{rel}: {token}")

    print(f"audit: {len(cards)} cards, {len(problems)} problems, {len(tokens)} tokens listed")
    for row in tokens:
        print(f"token {row}")
    if problems:
        print(f"audit failed: {len(problems)}")
        for row in problems[:40]:
            print(row)
        if len(problems) > 40:
            print(f"... {len(problems) - 40} more")
        return 1
    print("audit ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
