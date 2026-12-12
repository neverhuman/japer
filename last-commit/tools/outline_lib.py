"""Shared parse of the frozen 21-chapter part briefs.

tips/ is the archive. This module reads it and does not write it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIPS = ROOT / "tips"

PART_FILES = [
    TIPS / "10-part-1-foundation-and-building-blocks.md",
    TIPS / "11-part-2-the-lifecycle-in-depth.md",
    TIPS / "12-part-3-beyond-the-lifecycle.md",
    TIPS / "13-part-4-security-ownership-and-what-comes-next.md",
]

# Chapter number -> (part directory, chapter directory).
# These names are the contract with outline/00-book-map.md.
CHAPTER_DIRS: dict[int, tuple[str, str]] = {
    1: ("part-01-foundation", "ch01-the-last-commit"),
    2: ("part-01-foundation", "ch02-the-lifecycle"),
    3: ("part-01-foundation", "ch03-autonomy-and-leverage"),
    4: ("part-01-foundation", "ch04-trained-on-the-wrong-thing"),
    5: ("part-01-foundation", "ch05-designing-good-agentic-architecture"),
    6: ("part-02-lifecycle", "ch06-the-canonical-codebase"),
    7: ("part-02-lifecycle", "ch07-intent"),
    8: ("part-02-lifecycle", "ch08-planning"),
    9: ("part-02-lifecycle", "ch09-execution"),
    10: ("part-02-lifecycle", "ch10-orchestration"),
    11: ("part-02-lifecycle", "ch11-verification"),
    12: ("part-02-lifecycle", "ch12-integration"),
    13: ("part-02-lifecycle", "ch13-learning"),
    14: ("part-02-lifecycle", "ch14-specialization"),
    15: ("part-03-beyond", "ch15-invention"),
    16: ("part-03-beyond", "ch16-eight-campaigns"),
    17: ("part-03-beyond", "ch17-the-single-shot"),
    18: ("part-03-beyond", "ch18-voice"),
    19: ("part-04-ownership", "ch19-security"),
    20: ("part-04-ownership", "ch20-dynamic-ip"),
    21: ("part-04-ownership", "ch21-initial-commit"),
}

# Ceilings and page budgets from tips/04-master-outline.md, section 2.
CEILINGS: dict[int, int] = {
    1: 5400,
    2: 6100,
    3: 6100,
    4: 6100,
    5: 6100,
    6: 6800,
    7: 5400,
    8: 6100,
    9: 6100,
    10: 7500,
    11: 6800,
    12: 6800,
    13: 6100,
    14: 6100,
    15: 6100,
    16: 5400,
    17: 4800,
    18: 6100,
    19: 4800,
    20: 6100,
    21: 4100,
}

PAGES: dict[int, int] = {
    1: 16,
    2: 18,
    3: 18,
    4: 18,
    5: 18,
    6: 20,
    7: 16,
    8: 18,
    9: 18,
    10: 22,
    11: 20,
    12: 20,
    13: 18,
    14: 18,
    15: 18,
    16: 16,
    17: 14,
    18: 18,
    19: 14,
    20: 18,
    21: 12,
}

PART_META = {
    "part-01-foundation": {
        "number": "I",
        "chapters": [1, 2, 3, 4, 5],
        "words": 29800,
        "pages": 88,
    },
    "part-02-lifecycle": {
        "number": "II",
        "chapters": [6, 7, 8, 9, 10, 11, 12, 13, 14],
        "words": 57700,
        "pages": 170,
    },
    "part-03-beyond": {
        "number": "III",
        "chapters": [15, 16, 17, 18],
        "words": 22400,
        "pages": 66,
    },
    "part-04-ownership": {
        "number": "IV",
        "chapters": [19, 20, 21],
        "words": 15000,
        "pages": 44,
    },
}

LIST_FIELDS = {"Agent goals", "Agent instructions", "Part-level instructions"}

# Full titles from editions that are not the spine. A section file that
# contains one of these has started to write the other book.
FOREIGN_TITLES = [
    "What It Means to Finish",
    "The Architecture of an Autonomous Engineering System",
    "Canonical Programming and the Cost of Arbitrary Choice",
    "From Intent to an Outcome Contract",
    "Powerful Planners, Executable Workplans",
    "Context, Memory, and Tools That Preserve Meaning",
    "The Durable Harness",
    "Put Reasoning Where It Pays",
    "Independent Verification and the Completion Decision",
    "The Forge Under Autonomous Load",
    "Release, Recovery, and Life After the Merge",
    "Preserving What Matters in Real Data",
    "Turn Work Into a Learning Curriculum",
    "Train the Canonical Coding Specialist",
    "Promote a Policy, Not a Checkpoint",
    "Build a Research Engine",
    "Learning to Produce Algorithms",
    "The First Solution Must Survive the Test",
    "Dynamic IP: Keep the Ability to Invent Again",
    "Efficient Perception: Speech Under a Real Budget",
    "Conversational Engineering at Runtime",
    "The Economics of Accepted Outcomes",
    "The Organization Behind an Autonomous System",
    "Earn the Next Boundary of Autonomy",
    "The Laws of Leverage: Validation, Entropy, and Amortization",
    "Trained on the Wrong Thing: A Stack Built for a Different Reader",
    "The Canon: Agent-First Coding Standards",
    "Intent as Source: Contracts and Protected Oracles",
    "The Workplan: Why the Strongest Model Belongs in the Plan",
    "The Harness: One Agent You Can Leave Alone",
    "The Fleet: Routing, Orchestration, and the 97% Question",
    "Verification Without Reading: Oracles, Receipts, and the Merge Witness",
    "The Forge: Integration at Machine Speed",
    "The Learning Loop: Evals, Traces, and Data That Cannot Move",
    "Training on the Right Thing: The 30–100B Canonical Specialist",
    "The Algorithms of Invention: Search, Evolution, and Self-Play",
    "Auto Research: Agents That Run the Scientific Loop",
    "The Single Shot: From Problem to Solution in One Inference",
    "The Voice: Listening on a Power Budget, Acting in Real Time",
    "Dynamic IP: Own the Generator",
    "Security, Accountability, and the Agentic Organization",
]

CHAPTER_RE = re.compile(
    r"^## Chapter (\d+)\. (.+?) \(~([0-9,]+) words, ~(\d+) pp\)\s*$"
)
SECTION_RE = re.compile(
    r"^\*\*(\d+)\.(\d+)\s+(.+?)\*\*\s+·\s+([0-9,]+)\s+words\s*(.*)$"
)
FIELD_RE = re.compile(r"^\*\*(.+?):\*\*\s*(.*)$")
BUDGET_RE = re.compile(
    r"([0-9,]+) words:\s*opening\s+([0-9,]+)\s+·\s+sections\s+([0-9,]+)"
    r"\s+·\s+the Lab\s+([0-9,]+)\s+·\s+other boxes\s+([0-9,]+)"
    r"\s+·\s+closing elements\s+([0-9,]+)"
)


@dataclass
class Field:
    name: str
    text: str
    items: list[str] = field(default_factory=list)


@dataclass
class Section:
    major: int
    minor: int
    title: str
    words: int
    note: str
    bullets: list[str]

    @property
    def number(self) -> str:
        return f"{self.major}.{self.minor}"


@dataclass
class Chapter:
    number: int
    title: str
    words: int
    pages: int
    fields: dict[str, Field]
    sections: list[Section]
    budget_opening: int
    budget_sections: int
    budget_lab: int
    budget_boxes: int
    budget_closing: int
    source: str


@dataclass
class Part:
    title: str
    source: str
    what_for: str
    after: str
    instructions: list[str]
    chapters: list[Chapter]


def slugify(title: str) -> str:
    text = title.lower().replace("–", "-").replace("—", "-")
    text = text.replace("&", " and ").replace("%", " percent ")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text[:70].strip("-")


def section_filename(section: Section) -> str:
    return f"s{section.minor:02d}-{slugify(section.title)}.md"


def _parse_int(token: str) -> int:
    return int(token.replace(",", ""))


def _take_list(lines: list[str], start: int) -> tuple[list[str], int]:
    items: list[str] = []
    i = start
    while i < len(lines):
        line = lines[i]
        if line.startswith("- "):
            items.append(line[2:].strip())
            i += 1
            continue
        numbered = re.match(r"^\d+\.\s+(.*)$", line)
        if numbered:
            items.append(numbered.group(1).strip())
            i += 1
            continue
        if line.strip() == "":
            j = i
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines) and (
                lines[j].startswith("- ") or re.match(r"^\d+\.\s+", lines[j])
            ):
                i = j
                continue
        break
    return items, i


def _take_bullets(lines: list[str], start: int) -> tuple[list[str], int]:
    bullets: list[str] = []
    i = start
    while i < len(lines):
        if lines[i].startswith("- "):
            bullets.append(lines[i][2:].strip())
            i += 1
            continue
        if lines[i].strip() == "":
            j = i
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines) and lines[j].startswith("- "):
                i = j
                continue
        break
    return bullets, i


def parse_chapter(block: str, source: str) -> Chapter:
    lines = block.splitlines()
    if lines and lines[-1] == "":
        lines = lines[:-1]
    heading = CHAPTER_RE.match(lines[0]) if lines else None
    if not heading:
        raise ValueError(f"{source}: chapter block does not start with a heading: {lines[:1]}")
    number = int(heading.group(1))
    title = heading.group(2).strip()
    # The adopted v2 chapter title supersedes the archived part brief.
    if number == 17 and title == "The Single Shot: From Problem to Solution in One Pass":
        title = "The First Artifact: From Problem to Committed Solution"
    words = _parse_int(heading.group(3))
    pages = int(heading.group(4))
    fields: dict[str, Field] = {}
    sections: list[Section] = []
    i = 1
    while i < len(lines):
        line = lines[i]
        if line.strip() == "" or line.strip() == "---" or line.startswith("### "):
            i += 1
            continue
        section_match = SECTION_RE.match(line)
        if section_match:
            bullets, i = _take_bullets(lines, i + 1)
            note = section_match.group(5).strip().strip("`").strip()
            sections.append(
                Section(
                    major=int(section_match.group(1)),
                    minor=int(section_match.group(2)),
                    title=section_match.group(3).strip(),
                    words=_parse_int(section_match.group(4)),
                    note=note,
                    bullets=bullets,
                )
            )
            continue
        field_match = FIELD_RE.match(line)
        if field_match:
            name = field_match.group(1).strip()
            text = field_match.group(2).strip()
            items: list[str] = []
            i += 1
            if name in LIST_FIELDS or (
                i < len(lines)
                and (lines[i].startswith("- ") or re.match(r"^\d+\.\s+", lines[i]))
            ):
                items, i = _take_list(lines, i)
            if name in fields:
                raise ValueError(f"{source}: duplicate field {name} in chapter {number}")
            fields[name] = Field(name=name, text=text, items=items)
            continue
        raise ValueError(f"{source}: unparsed line in chapter {number}: {line}")

    budget = fields.get("Budget")
    if budget is None:
        raise ValueError(f"{source}: chapter {number} has no budget")
    parsed = BUDGET_RE.search(budget.text)
    if not parsed:
        raise ValueError(f"{source}: chapter {number} budget did not parse: {budget.text}")
    ceiling, opening, section_words, lab, boxes, closing = (
        _parse_int(part) for part in parsed.groups()
    )
    if ceiling != words:
        raise ValueError(
            f"{source}: chapter {number} heading {words} != budget ceiling {ceiling}"
        )
    return Chapter(
        number=number,
        title=title,
        words=words,
        pages=pages,
        fields=fields,
        sections=sections,
        budget_opening=opening,
        budget_sections=section_words,
        budget_lab=lab,
        budget_boxes=boxes,
        budget_closing=closing,
        source=source,
    )


def _parse_part_opener(preamble: str, source: str) -> tuple[str, str, str, list[str]]:
    lines = preamble.splitlines()
    title = ""
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
            break
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == "## Part opener")
    except StopIteration as exc:
        raise ValueError(f"{source}: no part opener") from exc
    what_for = ""
    after = ""
    instructions: list[str] = []
    i = start + 1
    while i < len(lines):
        line = lines[i]
        if line.strip() == "" or line.strip() == "---":
            i += 1
            continue
        what = re.match(r"^\*\*What Part .+ is for\.\*\*\s*(.*)$", line)
        if what:
            what_for = what.group(1).strip()
            i += 1
            continue
        after_match = re.match(r"^\*\*After Part .+ the reader can:\*\*\s*(.*)$", line)
        if after_match:
            after = after_match.group(1).strip()
            i += 1
            continue
        if re.match(r"^\*\*Part-level instructions\.\*\*\s*$", line):
            instructions, i = _take_list(lines, i + 1)
            continue
        raise ValueError(f"{source}: unparsed part-opener line: {line}")
    if not title or not what_for or not after or not instructions:
        raise ValueError(f"{source}: part opener is incomplete")
    return title, what_for, after, instructions


def parse_part(path: Path) -> Part:
    text = path.read_text()
    pieces = re.split(r"(?=^## Chapter \d+\.)", text, flags=re.M)
    title, what_for, after, instructions = _parse_part_opener(pieces[0], path.name)
    chapters = [parse_chapter(piece, path.name) for piece in pieces[1:]]
    return Part(
        title=title,
        source=str(path.relative_to(ROOT)),
        what_for=what_for,
        after=after,
        instructions=instructions,
        chapters=chapters,
    )


def load_parts() -> list[Part]:
    return [parse_part(path) for path in PART_FILES]


def yaml_quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
