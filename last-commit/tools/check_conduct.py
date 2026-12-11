#!/usr/bin/env python3
"""Fail closed on sentences and omissions that have already shipped once.

The phrase list is the regression set. Add a phrase in the same commit
that removes it. docs/15-agent-conduct.md and docs/16-vibe-writing.md may
name the phrases. This file is not scanned: the needles live here.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from enrich_sections import MEASURED  # noqa: E402

# needle, denial allowed. A denial is "not say" or "do not" on the same line.
# A bare "does not" about some other clause does not count.
PHRASES: list[tuple[str, bool]] = [
    ("never started", True),
    ("fleet did not change", False),
    ("the definition did", False),
    ("before any token", False),
    ("none of those 223 was first judged", False),
    ("bible, section 4.6", False),
    ("wider than the sentence above", False),
    ("seven days later", False),
    ("every later chapter", False),
    ("reopens an earlier decision", False),
    ("copy the tuple from the bible", False),
    ("unchanged below the rule", False),
]

ARCHIVE = ("397 valid groups", "46 unjudged groups", "449-row proposal")
JSONL = "model_usage_2026-10-18.jsonl"
RATE = "216 of 223 is 96.9%"

PHRASE_EXEMPT = {
    "docs/15-agent-conduct.md",
    "docs/16-vibe-writing.md",
}
SKIP = {"tools/check_conduct.py"}
RATE_OK = {
    "docs/02-spine.md",
    "docs/05-evidence-ledger.md",
    "docs/05-evidence-rules.md",
    "tools/enrich_sections.py",
    "CHANGELOG.md",
}
ARCHIVE_OK = {"docs/05-evidence-rules.md"}


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def phrase_hit(line: str) -> str | None:
    low = line.lower()
    denial = "not say" in low or "do not" in low
    for needle, denial_ok in PHRASES:
        if needle not in low:
            continue
        if denial_ok and denial:
            continue
        return needle
    return None


def rate_allowed(path: str) -> bool:
    return path in RATE_OK or path.endswith("s06-the-97-percent-question.md")


def heading_body(text: str, heading: str) -> str | None:
    lines = text.splitlines()
    heads = [i for i, line in enumerate(lines) if line.startswith("## ")]
    for idx, start in enumerate(heads):
        if lines[start] != heading:
            continue
        end = heads[idx + 1] if idx + 1 < len(heads) else len(lines)
        return "\n".join(lines[start + 1 : end])
    return None


def front_matter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    return fields


def closer_problems(chapter: int, body: str | None, required: set[str]) -> list[str]:
    if body is None:
        return [f"chapter {chapter} has no Open problems closer"]
    if chapter == 3 and "whole gap ledger" in body.lower():
        return []
    return [f"chapter {chapter} closer omits {gid}" for gid in sorted(required) if gid not in body]


def draft_problem(words: int, ceiling: int) -> str | None:
    if words > ceiling:
        return f"teaching draft is {words} words and the ceiling is {ceiling}"
    return None


def gap_homes(spine: str) -> dict[int, set[str]]:
    start = spine.index("## Gap Ledger")
    rest = spine[start:]
    end = rest.find("\n## ", 3)
    table = rest if end < 0 else rest[:end]
    by_chapter: dict[int, set[str]] = {}
    for line in table.splitlines():
        if not line.startswith("| GAP-"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        gid, homes = cells[0], cells[-1]
        for part in homes.split(","):
            part = part.strip()
            if part:
                by_chapter.setdefault(int(part), set()).add(gid)
    return by_chapter


def iter_scanned() -> list[Path]:
    found: list[Path] = []
    for path in (ROOT / "AGENTS.md", ROOT / "CHANGELOG.md"):
        if path.exists():
            found.append(path)
    for folder in ("docs", "outline", "tools", "cards"):
        for path in sorted((ROOT / folder).rglob("*")):
            if not path.is_file() or path.suffix not in {".md", ".py"}:
                continue
            if "__pycache__" in path.parts:
                continue
            found.append(path)
    return found


def scan() -> list[str]:
    problems: list[str] = []
    homes = gap_homes((ROOT / "docs" / "02-spine.md").read_text())
    seen_10_6 = 0

    for path in iter_scanned():
        name = rel(path)
        if name in SKIP:
            continue
        text = path.read_text()
        if name not in PHRASE_EXEMPT:
            for lineno, line in enumerate(text.splitlines(), start=1):
                hit = phrase_hit(line)
                if hit:
                    problems.append(f"{name}:{lineno}: retired phrase {hit!r}")
        if not rate_allowed(name) and RATE in text:
            problems.append(f"{name}: print-once cohort sentence outside its allowlist")
        if name not in ARCHIVE_OK:
            for needle in ARCHIVE:
                if needle in text:
                    problems.append(f"{name}: unadopted archive count {needle!r}")
        if JSONL in text:
            problems.append(f"{name}: jsonl path in place of the cited CSV")

        if name.startswith("outline/") and name.endswith(".md"):
            fields = front_matter(text)
            if "chapter" in fields and heading_body(text, "## Teaching draft") is not None:
                if fields["chapter"] in {"2", "10"}:
                    problems.append(f"{name}: teaching draft in chapter {fields['chapter']}")
            if path.name == "00-chapter.md" and "chapter" in fields:
                chapter = int(fields["chapter"])
                problems.extend(
                    f"{name}: {row}"
                    for row in closer_problems(chapter, heading_body(text, "## Open problems"), homes.get(chapter, set()))
                )
            if path.name.startswith("s") and heading_body(text, "## Teaching draft") is not None:
                if "words" not in fields:
                    problems.append(f"{name}: teaching draft without a words ceiling")
                else:
                    count = len(heading_body(text, "## Teaching draft").split())  # type: ignore[union-attr]
                    row = draft_problem(count, int(fields["words"]))
                    if row:
                        problems.append(f"{name}: {row}")
            if fields.get("section") == "10.6":
                seen_10_6 += 1
                body = heading_body(text, "## Allowed claims")
                got = "" if body is None else " ".join(body.split())
                want = " ".join(MEASURED["10.6"][0].split())
                if got != want:
                    problems.append(
                        f"{name}: Allowed claims differ from the enrich template ({len(got)} chars, template {len(want)})"
                    )

    if seen_10_6 != 1:
        problems.append(f"expected one section 10.6 file, found {seen_10_6}")
    return problems


def self_test() -> list[str]:
    problems: list[str] = []
    if phrase_hit("the other tasks never started") != "never started":
        problems.append("a bare 'never started' was accepted")
    if phrase_hit("The file does not say they never started") is not None:
        problems.append("a denial was rejected")
    if phrase_hit("do not restore never started") is not None:
        problems.append("a do-not denial was rejected")
    if phrase_hit("The export does not keep rows that never started") is None:
        problems.append("a nearby 'does not' licensed the phrase")
    if phrase_hit("Every later chapter is located on the figure.") != "every later chapter":
        problems.append("the figure slogan was accepted")
    if phrase_hit("This file is that source, unchanged below the rule.") != "unchanged below the rule":
        problems.append("the stale ledger header was accepted")
    if closer_problems(8, "No ids here.", {"GAP-01"}) == []:
        problems.append("a missing gap home was accepted")
    if closer_problems(3, "The whole Gap Ledger.", {"GAP-03", "GAP-17"}) != []:
        problems.append("chapter 3's whole-ledger line was rejected")
    if closer_problems(8, "GAP-01 remains.", {"GAP-01"}) != []:
        problems.append("a present gap home was rejected")
    if draft_problem(3, 2) is None:
        problems.append("an over-ceiling draft was accepted")
    if draft_problem(2, 2) is not None:
        problems.append("a draft at its ceiling was rejected")
    if rate_allowed("outline/ch10/other.md"):
        problems.append("the cohort sentence was allowlisted outside section 10.6")
    if not rate_allowed("docs/02-spine.md"):
        problems.append("the spine lost the print-once sentence")
    if not rate_allowed("outline/part-02-lifecycle/ch10-orchestration/s06-the-97-percent-question.md"):
        problems.append("section 10.6 lost the print-once sentence")
    return problems


def main() -> int:
    if "--self-test" in sys.argv:
        problems = self_test()
        if problems:
            print(f"conduct self-test failed: {len(problems)}")
            for row in problems:
                print(row)
            return 1
        print("conduct self-test ok")
        return 0
    problems = scan()
    if problems:
        print(f"conduct failed: {len(problems)}")
        for row in problems:
            print(row)
        return 1
    print("conduct ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
