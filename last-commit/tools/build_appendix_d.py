#!/usr/bin/env python3
"""Generate Appendix D (The Gap Ledger and the Ranked Blockers).

Reads the spine gap table (``docs/02-spine.md``), the optional ruled printable
gap lines (``records/gap-lines.md``), Section 8 of the evidence ledger
(``docs/05-evidence-ledger.md``), and optional blocker cards
(``cards/blocker-b-*.md``). Supports reading either directly from a checkout
directory via ``--root`` or from a Git revision via ``--git-ref`` without
writing intermediate files to disk.

Example usage:
    python3 tools/build_appendix_d.py
    python3 tools/build_appendix_d.py --git-ref 40a534e \\
        --out draft/appendices/appendix-d-gap-ledger-and-blockers.md
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import shlex
import subprocess
import sys

DEFAULT_PRESS_DATE = "December 11, 2026 (provisional; regenerate on press date)"
CANONICAL_REL_OUT = "draft/appendices/appendix-d-gap-ledger-and-blockers.md"
GIT_SUBDIR = "last-commit"

SPINE_REL = "docs/02-spine.md"
GAP_LINES_REL = "records/gap-lines.md"
LEDGER_REL = "docs/05-evidence-ledger.md"

EMPTY_EVIDENCE = "(none recorded)"
EMPTY_BLOCKER = "(unassigned)"

GAP_TABLE_HEADERS = ["ID", "Gap", "Stage", "Evidence", "Blocker", "Ch."]
# Dash counts stay >= 4 (avoiding triple-hyphen sequences) and set Pandoc
# column width ratios sized for the 5.10 in KDP text block.
GAP_TABLE_WIDTHS = [9, 35, 9, 14, 11, 8]

BLOCKER_TABLE_HEADERS = [
    "Blocker",
    "Blocked and evidence",
    "Fix and owner",
    "Closes when",
    "Stops promotion",
]
BLOCKER_TABLE_WIDTHS = [16, 23, 24, 22, 15]

TIER_DESCRIPTIONS: list[tuple[str, str]] = [
    ("P0", "blocks wider operating authority"),
    ("P1", "blocks a product or scientific claim"),
    ("P2", "qualifies a proposed pilot"),
    ("Editorial", "covers author and managing-editor inputs"),
]

SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")
GAP_ID_RE = re.compile(r"^GAP-\d+$")
BLOCKER_HEAD_RE = re.compile(
    r"^(?:\*\*)?(B-\d+)\s*·\s*([^·]+?)\s*·\s*(.+?)(?:\*\*)?$"
)
BLOCKER_REF_RE = re.compile(r"\bB-\d+\b")
LEDGER_EDITION_RE = re.compile(
    r"^Final edition\s*·\s*([^·]+?)\s*·\s*"
    r"(repository facts read [^;]+);\s*"
    r"(market and model-book sources read [^;]+)"
)
FALLBACK_EDITION_RE = re.compile(
    r"final edition,\s*(\d{1,2}\s+[A-Z][a-z]+\s+\d{4})\.",
    re.I,
)
CARD_RANK_RE = re.compile(r"\bRank:\s*([A-Za-z0-9_-]+)\.")
CARD_DATE_RE = re.compile(r",\s*(\d{1,2}\s+[A-Z][a-z]+\s+\d{4})\.")
TRIPLE_HYPHEN_RE = re.compile(r"(?<!-)---(?!-)")


@dataclass(frozen=True)
class SpineGap:
    gap_id: str
    spine_text: str
    stage: str
    evidence: str
    blocker: str
    home_chapters: str


@dataclass(frozen=True)
class RuledGapLine:
    gap_id: str
    line_to_print: str
    form: str
    closure: str


@dataclass(frozen=True)
class MergedGap:
    gap_id: str
    display_text: str
    stage: str
    evidence: str
    blocker: str
    home_chapters: str
    wording_source: str  # "ruled", "spine-standing", or "spine-fallback"


@dataclass(frozen=True)
class BlockerRow:
    blocker_id: str
    rank: str
    title: str
    blocked_and_evidence: str
    fix_and_owner: str
    closes_when: str
    stops_promotion: str


@dataclass(frozen=True)
class BlockerCardMeta:
    blocker_id: str
    rank: str | None
    source_date: str | None
    closure_unmet: bool


class RepoReader:
    """Read UTF-8 text files either from a checkout directory or a Git ref."""

    def __init__(self, root: Path, git_ref: str | None, repo: Path | None) -> None:
        self.root = root.resolve()
        self.git_ref = git_ref
        self.repo = repo.resolve() if repo is not None else self.root.parent

    def _git_spec(self, rel_path: str) -> str:
        clean = rel_path.lstrip("/")
        return f"{self.git_ref}:{GIT_SUBDIR}/{clean}"

    def exists(self, rel_path: str) -> bool:
        if self.git_ref is None:
            return (self.root / rel_path).is_file()
        proc = subprocess.run(
            ["git", "-C", str(self.repo), "cat-file", "-e", self._git_spec(rel_path)],
            capture_output=True,
            check=False,
        )
        return proc.returncode == 0

    def read_text(self, rel_path: str) -> str:
        if self.git_ref is None:
            path = self.root / rel_path
            if not path.is_file():
                raise FileNotFoundError(f"Required source file not found: {rel_path}")
            raw = path.read_bytes()
        else:
            spec = self._git_spec(rel_path)
            proc = subprocess.run(
                ["git", "-C", str(self.repo), "show", spec],
                capture_output=True,
                check=False,
            )
            if proc.returncode != 0:
                stderr = proc.stderr.decode("utf-8", errors="replace").strip()
                raise FileNotFoundError(f"Unable to read {spec}: {stderr}")
            raw = proc.stdout
        return raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")

    def read_optional(self, rel_path: str) -> str | None:
        if not self.exists(rel_path):
            return None
        return self.read_text(rel_path)


def normalize_scaffolding(text: str) -> str:
    """Replace em-dash forms inside generated prose scaffolding."""
    out = text.replace("\u2014", ", ")
    out = TRIPLE_HYPHEN_RE.sub(", ", out)
    out = out.replace(" -- ", ", ")
    out = re.sub(r"\s+,", ",", out)
    out = re.sub(r",{2,}", ",", out)
    return re.sub(r"[ \t]{2,}", " ", out).strip()


def sanitize_table_cell(text: str) -> str:
    """Keep ledger wording intact on one line with safe Markdown pipes."""
    collapsed = " ".join(text.splitlines()).strip()
    collapsed = collapsed.replace("\u2014", ", ")
    collapsed = TRIPLE_HYPHEN_RE.sub(", ", collapsed)
    collapsed = collapsed.replace(" -- ", ", ")
    collapsed = re.sub(r"(?<!\\)\|", r"\\|", collapsed)
    return collapsed


def split_pipe_row(line: str, context: str) -> list[str]:
    """Split a Markdown pipe-table line while honoring escapes and code spans."""
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        raise ValueError(f"{context}: expected pipe-delimited row: {stripped!r}")
    inner = stripped[1:-1]
    cells: list[str] = []
    buf: list[str] = []
    in_code = False
    i = 0
    while i < len(inner):
        ch = inner[i]
        if ch == "\\" and i + 1 < len(inner) and inner[i + 1] == "|":
            buf.append("\\|")
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
            buf.append(ch)
            i += 1
            continue
        if ch == "|" and not in_code:
            cells.append("".join(buf).strip())
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(SEPARATOR_CELL_RE.match(cell.strip()) for cell in cells)


def extract_section(text: str, heading_pattern: str, source_name: str) -> str:
    """Return the body lines under the first level-2 heading matching pattern."""
    lines = text.splitlines()
    rx = re.compile(heading_pattern)
    start: int | None = None
    for idx, line in enumerate(lines):
        if rx.match(line):
            start = idx + 1
            break
    if start is None:
        raise ValueError(f"{source_name}: missing heading matching {heading_pattern!r}")
    end = len(lines)
    for idx in range(start, len(lines)):
        if lines[idx].startswith("## "):
            end = idx
            break
    return "\n".join(lines[start:end])


def extract_table(
    section_text: str,
    expected_prefix: list[str],
    expected_cols: int,
    source_name: str,
) -> list[list[str]]:
    """Find the first pipe table whose header begins with expected_prefix."""
    lines = section_text.splitlines()
    for idx, line in enumerate(lines):
        if not line.strip().startswith("|"):
            continue
        header = split_pipe_row(line, f"{source_name}:{idx + 1}")
        if len(header) != expected_cols:
            continue
        if header[: len(expected_prefix)] != expected_prefix:
            continue
        if idx + 1 >= len(lines):
            raise ValueError(f"{source_name}:{idx + 1}: table missing separator row")
        sep = split_pipe_row(lines[idx + 1], f"{source_name}:{idx + 2}")
        if len(sep) != expected_cols or not is_separator_row(sep):
            raise ValueError(f"{source_name}:{idx + 2}: invalid table separator row")
        rows: list[list[str]] = []
        row_idx = idx + 2
        while row_idx < len(lines) and lines[row_idx].strip().startswith("|"):
            cells = split_pipe_row(lines[row_idx], f"{source_name}:{row_idx + 1}")
            if len(cells) != expected_cols:
                raise ValueError(
                    f"{source_name}:{row_idx + 1}: expected {expected_cols} columns, "
                    f"found {len(cells)}"
                )
            rows.append(cells)
            row_idx += 1
        return rows
    raise ValueError(
        f"{source_name}: could not locate table starting with {expected_prefix!r}"
    )


def parse_spine_gaps(spine_text: str) -> list[SpineGap]:
    section = extract_section(spine_text, r"^## Gap Ledger\s*$", SPINE_REL)
    raw_rows = extract_table(section, ["ID", "Gap", "Stage"], 6, SPINE_REL)
    gaps: list[SpineGap] = []
    seen: set[str] = set()
    for gap_id, gap_text, stage, evidence, blocker, chapters in raw_rows:
        if not GAP_ID_RE.match(gap_id):
            raise ValueError(f"{SPINE_REL}: unexpected gap ID {gap_id!r}")
        if gap_id in seen:
            raise ValueError(f"{SPINE_REL}: duplicate gap ID {gap_id!r}")
        seen.add(gap_id)
        gaps.append(
            SpineGap(
                gap_id=gap_id,
                spine_text=gap_text,
                stage=stage,
                evidence=evidence,
                blocker=blocker,
                home_chapters=chapters,
            )
        )
    if not gaps:
        raise ValueError(f"{SPINE_REL}: Gap Ledger table contains zero rows")
    return gaps


def parse_ruled_gap_lines(gap_lines_text: str) -> dict[str, RuledGapLine]:
    raw_rows = extract_table(
        gap_lines_text, ["Gap", "Line to print", "Form"], 4, GAP_LINES_REL
    )
    ruled: dict[str, RuledGapLine] = {}
    for gap_id, line_to_print, form, closure in raw_rows:
        if not GAP_ID_RE.match(gap_id):
            raise ValueError(f"{GAP_LINES_REL}: unexpected gap ID {gap_id!r}")
        if gap_id in ruled:
            raise ValueError(f"{GAP_LINES_REL}: duplicate gap ID {gap_id!r}")
        ruled[gap_id] = RuledGapLine(
            gap_id=gap_id,
            line_to_print=line_to_print,
            form=form,
            closure=closure,
        )
    return ruled


def merge_gaps(
    spine_gaps: list[SpineGap],
    ruled_lines: dict[str, RuledGapLine] | None,
) -> list[MergedGap]:
    merged: list[MergedGap] = []
    for gap in spine_gaps:
        ruled = ruled_lines.get(gap.gap_id) if ruled_lines is not None else None
        if ruled is None:
            display_text = gap.spine_text
            source_kind = "spine-fallback"
        elif ruled.line_to_print.strip().lower() == "as the spine":
            display_text = gap.spine_text
            source_kind = "spine-standing"
        else:
            display_text = ruled.line_to_print
            source_kind = "ruled"
        merged.append(
            MergedGap(
                gap_id=gap.gap_id,
                display_text=display_text,
                stage=gap.stage,
                evidence=gap.evidence if gap.evidence else EMPTY_EVIDENCE,
                blocker=gap.blocker if gap.blocker else EMPTY_BLOCKER,
                home_chapters=gap.home_chapters,
                wording_source=source_kind,
            )
        )
    return merged


def parse_ledger_edition(ledger_text: str) -> str | None:
    for line in ledger_text.splitlines()[:40]:
        match = LEDGER_EDITION_RE.match(line.strip())
        if match:
            edition_date, repo_read, market_read = (g.strip() for g in match.groups())
            return f"ledger final edition {edition_date}, {repo_read}, {market_read}"
    for line in ledger_text.splitlines()[:20]:
        match = FALLBACK_EDITION_RE.search(line)
        if match:
            return f"ledger final edition {match.group(1).strip()}"
    return None


def parse_blockers(ledger_text: str) -> list[BlockerRow]:
    section = extract_section(ledger_text, r"^## 8\.\s+", LEDGER_REL)
    raw_rows = extract_table(section, ["Rank"], 5, LEDGER_REL)
    blockers: list[BlockerRow] = []
    seen: set[str] = set()
    for rank_cell, blocked, fix, closes, stops in raw_rows:
        match = BLOCKER_HEAD_RE.match(rank_cell.strip())
        if not match:
            raise ValueError(
                f"{LEDGER_REL}: could not parse blocker header cell {rank_cell!r}"
            )
        blocker_id, rank, title = (g.strip() for g in match.groups())
        if blocker_id in seen:
            raise ValueError(f"{LEDGER_REL}: duplicate blocker ID {blocker_id!r}")
        seen.add(blocker_id)
        blockers.append(
            BlockerRow(
                blocker_id=blocker_id,
                rank=rank,
                title=title,
                blocked_and_evidence=blocked,
                fix_and_owner=fix,
                closes_when=closes,
                stops_promotion=stops,
            )
        )
    if not blockers:
        raise ValueError(f"{LEDGER_REL}: Section 8 blocker table contains zero rows")
    return blockers


def parse_blocker_card(text: str, rel_path: str) -> BlockerCardMeta:
    if not text.startswith("---\n"):
        raise ValueError(f"{rel_path}: missing YAML front matter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError(f"{rel_path}: unterminated YAML front matter")
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        fields[key.strip()] = val.strip()
    card_id = fields.get("id", "")
    if not card_id:
        raise ValueError(f"{rel_path}: front matter missing id")
    source_line = fields.get("source", "")
    rank_match = CARD_RANK_RE.search(source_line)
    date_match = CARD_DATE_RE.search(source_line)
    closure_unmet = any(
        line.startswith("Not established:") and "It has not." in line
        for line in text[end + 5 :].splitlines()
    )
    return BlockerCardMeta(
        blocker_id=card_id,
        rank=rank_match.group(1) if rank_match else None,
        source_date=date_match.group(1) if date_match else None,
        closure_unmet=closure_unmet,
    )


def load_blocker_cards(
    reader: RepoReader, blockers: list[BlockerRow]
) -> dict[str, BlockerCardMeta]:
    cards: dict[str, BlockerCardMeta] = {}
    for blocker in blockers:
        rel_path = f"cards/blocker-{blocker.blocker_id.lower()}.md"
        text = reader.read_optional(rel_path)
        if text is None:
            continue
        meta = parse_blocker_card(text, rel_path)
        if meta.blocker_id != blocker.blocker_id:
            raise ValueError(
                f"{rel_path}: card id {meta.blocker_id!r} does not match "
                f"{blocker.blocker_id!r}"
            )
        if meta.rank is not None and meta.rank != blocker.rank:
            raise ValueError(
                f"{rel_path}: card rank {meta.rank!r} conflicts with ledger "
                f"rank {blocker.rank!r}"
            )
        cards[blocker.blocker_id] = meta
    return cards


def plural(count: int, singular: str, plural_form: str | None = None) -> str:
    word = singular if count == 1 else (plural_form or f"{singular}s")
    return f"{count} {word}"


def format_table(headers: list[str], widths: list[int], rows: list[list[str]]) -> list[str]:
    if len(headers) != len(widths):
        raise ValueError("Table header count must match separator width count")
    if any(width < 4 for width in widths):
        raise ValueError("Markdown table separator cells must have at least 4 dashes")
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("-" * width for width in widths) + " |",
    ]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError(f"Expected {len(headers)} cells, found {len(row)}")
        safe = [sanitize_table_cell(cell) for cell in row]
        lines.append("| " + " | ".join(safe) + " |")
    return lines


def build_header_comment(git_ref: str | None, press_date: str) -> str:
    cmd = ["python3", "tools/build_appendix_d.py"]
    if git_ref:
        cmd.extend(["--git-ref", shlex.quote(git_ref)])
    if press_date != DEFAULT_PRESS_DATE:
        cmd.extend(["--press-date", shlex.quote(press_date)])
    cmd.extend(["--out", CANONICAL_REL_OUT])
    safe_cmd = " ".join(cmd).replace("-->", "-- >")
    return (
        "<!-- Provisional Wave 5 draft (agy / Gemini, based on "
        "docs/12-front-back.md at 40a534e); introduces no new argument; "
        "regenerate/verify after all 21 chapters freeze. "
        f"Rebuild: {safe_cmd} -->"
    )


def render_markdown(
    gaps: list[MergedGap],
    blockers: list[BlockerRow],
    cards: dict[str, BlockerCardMeta],
    gap_lines_present: bool,
    ledger_edition: str | None,
    git_ref: str | None,
    press_date: str,
) -> str:
    total_gaps = len(gaps)
    total_blockers = len(blockers)

    if gap_lines_present:
        source_phrase = (
            "the spine gap table, the ruled printable gap lines, "
            "and Section 8 of the evidence ledger"
        )
    else:
        source_phrase = (
            "the spine gap table (fallback wording, because "
            f"`{GAP_LINES_REL}` was absent at build time) "
            "and Section 8 of the evidence ledger"
        )
    edition_suffix = f" ({ledger_edition})" if ledger_edition else ""
    intro = normalize_scaffolding(
        f"This appendix compiles the book's {total_gaps} open gaps and "
        f"{total_blockers} ranked blockers from {source_phrase}{edition_suffix}. "
        "A gap closes on evidence, never on announcement."
    )
    # Keep the caller-supplied press_date verbatim inside the closure line.
    clean_press_date = press_date.replace("\u2014", ", ")
    closure_line = (
        f"Closed during this pass: none ({total_gaps} of {total_gaps} gaps "
        f"remain open as of {clean_press_date})."
    )

    gap_rows = [
        [g.gap_id, g.display_text, g.stage, g.evidence, g.blocker, g.home_chapters]
        for g in gaps
    ]

    blank_evidence_ids = [g.gap_id for g in gaps if g.evidence == EMPTY_EVIDENCE]
    blank_blocker_ids = [g.gap_id for g in gaps if g.blocker == EMPTY_BLOCKER]
    standing_ids = [g.gap_id for g in gaps if g.wording_source == "spine-standing"]
    fallback_ids = [g.gap_id for g in gaps if g.wording_source == "spine-fallback"]

    blank_parts: list[str] = []
    if blank_evidence_ids:
        blank_parts.append(
            f"{EMPTY_EVIDENCE} for evidence "
            f"({plural(len(blank_evidence_ids), 'gap')}: {', '.join(blank_evidence_ids)})"
        )
    if blank_blocker_ids:
        blank_parts.append(
            f"{EMPTY_BLOCKER} for blocker "
            f"({plural(len(blank_blocker_ids), 'gap')}: {', '.join(blank_blocker_ids)})"
        )
    blank_sentence = (
        f" Blank spine cells read {' and '.join(blank_parts)}." if blank_parts else ""
    )

    if not gap_lines_present:
        wording_sentence = (
            f" Fallback notice: `{GAP_LINES_REL}` was not present, so all "
            f"{total_gaps} rows print verbatim spine wording."
        )
    else:
        notes: list[str] = []
        if standing_ids:
            notes.append(
                f"{plural(len(standing_ids), 'row')} stand verbatim from the spine: "
                f"{', '.join(standing_ids)}"
            )
        if fallback_ids:
            notes.append(
                f"{plural(len(fallback_ids), 'row')} fell back to spine wording: "
                f"{', '.join(fallback_ids)}"
            )
        detail = f" ({', '.join(notes)})" if notes else ""
        wording_sentence = f" Gap text uses the ruled printable scoped lines{detail}."

    gap_legend = normalize_scaffolding(
        "Legend: Stages are INT (Intent), PLN (Planning), EXE (Execution), "
        "VER (Verification), ITG (Integration), LRN (Learning), and SUB "
        "(Substrate), plus cross-cutting scopes (all, firm, attention). "
        "Ch. lists home chapters."
        f"{blank_sentence}{wording_sentence}"
    )

    tier_counts: dict[str, int] = {}
    for b in blockers:
        tier_counts[b.rank] = tier_counts.get(b.rank, 0) + 1
    tier_parts: list[str] = []
    seen_tiers: set[str] = set()
    for tier, desc in TIER_DESCRIPTIONS:
        if tier in tier_counts:
            tier_parts.append(f"**{tier}** {desc} ({tier_counts[tier]})")
            seen_tiers.add(tier)
    for tier in sorted(t for t in tier_counts if t not in seen_tiers):
        tier_parts.append(f"**{tier}** ({tier_counts[tier]})")
    if len(tier_parts) > 1:
        tier_summary = ", ".join(tier_parts[:-1]) + f", and {tier_parts[-1]}."
    elif tier_parts:
        tier_summary = f"{tier_parts[0]}."
    else:
        tier_summary = ""

    card_sentence = ""
    if len(cards) == total_blockers and all(c.closure_unmet for c in cards.values()):
        dates = sorted({c.source_date for c in cards.values() if c.source_date})
        date_note = f" (source date {', '.join(dates)})" if dates else ""
        card_sentence = (
            f" All {total_blockers} blocker cards{date_note} record that "
            "their closure test has not been met."
        )
    blocker_intro = normalize_scaffolding(
        "Order follows the path from an order to a reversible production outcome. "
        f"{tier_summary}{card_sentence}"
    )

    blocker_rows = [
        [
            f"**{b.blocker_id} · {b.rank} · {b.title}**",
            b.blocked_and_evidence,
            b.fix_and_owner,
            b.closes_when,
            b.stops_promotion,
        ]
        for b in blockers
    ]

    linked_blockers: set[str] = set()
    for g in gaps:
        linked_blockers.update(BLOCKER_REF_RE.findall(g.blocker))
    unlinked = [b.blocker_id for b in blockers if b.blocker_id not in linked_blockers]
    unlinked_sentence = (
        f"{plural(len(unlinked), 'ranked blocker')} carry no link from the "
        f"spine gap table above ({', '.join(unlinked)}). "
        if len(unlinked) != 1
        else f"1 ranked blocker carries no link from the spine gap table above ({unlinked[0]}). "
    )
    if not unlinked:
        unlinked_sentence = "Every ranked blocker is linked from at least one gap row above. "
    blocker_legend = normalize_scaffolding(
        f"Legend: {unlinked_sentence}"
        "Bracketed verification and counsel markers inside the evidence column "
        "remain open until press checks complete."
    )

    out_lines: list[str] = [
        build_header_comment(git_ref=git_ref, press_date=press_date),
        "",
        "# Appendix D: The Gap Ledger and the Ranked Blockers",
        "",
        intro,
        "",
        closure_line,
        "",
        f"## The {total_gaps} open gaps",
        "",
        *format_table(GAP_TABLE_HEADERS, GAP_TABLE_WIDTHS, gap_rows),
        "",
        gap_legend,
        "",
        f"## The {total_blockers} ranked blockers",
        "",
        blocker_intro,
        "",
        *format_table(BLOCKER_TABLE_HEADERS, BLOCKER_TABLE_WIDTHS, blocker_rows),
        "",
        blocker_legend,
        "",
    ]
    return "\n".join(out_lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Generate Appendix D (gap ledger and ranked blockers) Markdown."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Path to the last-commit book directory (default: parent of tools/).",
    )
    parser.add_argument(
        "--git-ref",
        default=None,
        help="Optional Git revision to read last-commit/ files from via git show.",
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Optional Git repository directory (default: parent of --root).",
    )
    parser.add_argument(
        "--press-date",
        default=DEFAULT_PRESS_DATE,
        help="Press date label inserted into the gap closure statement.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output Markdown path (default: <root>/draft/appendices/appendix-d-gap-ledger-and-blockers.md).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    out_path = args.out if args.out is not None else root / CANONICAL_REL_OUT

    reader = RepoReader(root=root, git_ref=args.git_ref, repo=args.repo)
    spine_text = reader.read_text(SPINE_REL)
    ledger_text = reader.read_text(LEDGER_REL)
    gap_lines_text = reader.read_optional(GAP_LINES_REL)

    spine_gaps = parse_spine_gaps(spine_text)
    ruled_lines = (
        parse_ruled_gap_lines(gap_lines_text) if gap_lines_text is not None else None
    )
    merged_gaps = merge_gaps(spine_gaps, ruled_lines)

    blockers = parse_blockers(ledger_text)
    cards = load_blocker_cards(reader, blockers)
    ledger_edition = parse_ledger_edition(ledger_text)

    rendered = render_markdown(
        gaps=merged_gaps,
        blockers=blockers,
        cards=cards,
        gap_lines_present=ruled_lines is not None,
        ledger_edition=ledger_edition,
        git_ref=args.git_ref,
        press_date=args.press_date,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(rendered)

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2)
