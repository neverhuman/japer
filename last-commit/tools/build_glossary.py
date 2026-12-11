#!/usr/bin/env python3
"""Build the provisional or final back-matter glossary for The Last Commit.

Stdlib-only generator that:
1. Reads the verbatim definitions table under ``## Definitions`` in
   ``docs/02-spine.md`` (from a local checkout or via ``--git-ref``) and pairs
   each entry with its home chapter from ``docs/11-continuity.md``,
   ``docs/02-spine.md``, and the frozen outline.
2. Scans drafted chapter files for ``*term*{.def}`` tags (docs/04-format.md),
   either across pinned git refs via repeatable ``--scan-ref <ref:ch_csv>``
   (keeping split branches and untouched chapters isolated) or from local
   directories via repeatable ``--scan-draft-dir <path>``.
3. Emits ``draft/back-matter/01-glossary.md`` deterministically with:
   - verbatim spine definitions sorted alphabetically (case-insensitive),
   - chapter-introduced non-spine terms indexed to first-marked chapter/section
     with trace comments, citations, and footnotes stripped from excerpts,
   - proportional Markdown pipe-table separators (>= 4 dashes per cell), and
   - HTML editorial comments noting multi-marked ``{.def}`` terms and open
     reader-check follow-ups from ``records/glossary-reader-check-codex.md``.
4. Optionally emits structured Wave 6 diagnostics via ``--report-json``.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess
import sys

TOTAL_CHAPTERS = 21

PROVISIONAL_BANNER = (
    "<!-- Provisional Wave 5 draft (agy / Gemini, based on "
    "docs/12-front-back.md at 40a534e); introduces no new argument; "
    "regenerate/verify after all 21 chapters freeze. -->"
)

# Authoritative home chapters mapped from docs/11-continuity.md ("One home"),
# docs/02-spine.md, and outline/00-book-map.md (plus section briefs at 40a534e).
SPINE_HOME_CHAPTERS: dict[str, str] = {
    "agent": "Ch 1",
    "agentic engineer": "Ch 1",
    "agentic engineering": "Ch 1",
    "campaign": "Ch 15",
    "canon": "Ch 6",
    "contract": "Ch 7",
    "dynamic ip": "Ch 20",
    "entropy": "Ch 6",
    "fleet": "Ch 10",
    "forge": "Ch 12",
    "harness": "Ch 9",
    "leverage": "Ch 3",
    "oracle": "Ch 7",
    "receipt": "Ch 11",
    "regeneration drill": "Ch 20",
    "substrate": "Ch 6",
    "the last commit": "Ch 1",
    "tier": "Ch 4",
    "validated outcome": "Ch 12",
    "validation stack": "Ch 3",
    "work order": "Ch 8",
    "workplan": "Ch 8",
}

# Terminology follow-ups recorded in records/glossary-reader-check-codex.md (c35962f).
READER_CHECK_NOTES: tuple[str, ...] = (
    "Provisional wording awaiting author sign-off: lifecycle stage names, "
    "undercurrents, Figure 2-2 scale label, and Chapter 2 definitions of "
    "agentic engineering lifecycle, return path, and undercurrent.",
    "Missing tag queued for Chapter 2 edit: observation window (explained in "
    "sec 2.6.3, reused in sec 3.2.4). Keep any specific day count scoped to "
    "its named system rather than every definition.",
    "Provisional first placement to verify after full assembly: cheapest "
    "capable tier (Ch 5 sec 5.2 currently marks cheapest capable model), "
    "objective failure and escalation (Ch 8 vs. Ch 10), and requested model "
    "and served model (Ch 9 vs. Ch 10).",
    "Dynamic IP keeps the spine working definition until A-06 supplies author "
    "wording, distinct from regeneration drill.",
    "Six lifecycle stages (Intent, Planning, Execution, Verification, "
    "Integration, Learning) and five additional undercurrents (Accountability, "
    "Security, Provenance, Observability, Economics) reside under Lifecycle "
    "and Undercurrents in docs/02-spine.md and remain index terms.",
)

DEF_TAG_RE = re.compile(r"\*([^*\n]+?)\*\{\.def\}")
HEADING_RE = re.compile(
    r"^(#{1,4})\s+(.+?)\s*(?:\{#([\w:-]+)[^}]*\})?\s*$"
)
SEC_ANCHOR_RE = re.compile(r"^sec-(\d+(?:-\d+)*)$")
SECTION_FILE_RE = re.compile(r"^s(\d{2})-.*\.md$")
CHAPTER_DIR_RE = re.compile(r"^ch(\d{2})-[^/]+$")
MANUSCRIPT_FILE_RE = re.compile(r"^ch(\d{2})-[^/]+\.md$")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
CITE_RE = re.compile(r"\[[^\[\]]*?@[\w:.#$%&+?<>~/-]+[^\[\]]*?\]")
INLINE_FOOTNOTE_RE = re.compile(r"\^\[(?:[^\[\]]|\[[^\]]*\])*\]")
FOOTNOTE_REF_RE = re.compile(r"\[\^[^\]]+\]")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\([^)]*\)(?:\{[^}]*\})?")
LINK_RE = re.compile(r"\[([^\]]+)\]\((?:#[^)]*|https?://[^)]*)\)")
BRACKET_SPAN_RE = re.compile(r"\[([^\]]+)\]\{[^}]*\}")
ANCHOR_ATTR_RE = re.compile(r"\{#[^}]*\}")
BACKREF_OPEN_RE = re.compile(
    r"^(?:Borrowing that|Using that|That term|That phrase|This term|This phrase)\b"
)

ABBREV = frozenset({
    "e.g.", "i.e.", "etc.", "vs.", "Dr.", "Mr.", "Ms.", "Mrs.", "No.",
    "U.S.", "a.m.", "p.m.", "Inc.", "Jr.", "St.", "Fig.", "Figs.", "cf.",
    "al.", "p.", "pp.", "Ch.", "Chs.", "Sec.", "vol.", "Vol.", "ed.", "eds.",
    "approx.", "ca.", "n.", "nn.", "ch.", "chs.", "sec.", "fig.", "figs.",
    "no.", "nos.", "Nos.",
})
BOUNDARY_RE = re.compile(
    r"[.?!][\"”’)\]]*(?:\s*<!--.*?-->)*\s+(?=[\[\"“‘(*_]*[A-Z0-9])",
    re.S,
)


@dataclass(frozen=True)
class SpineEntry:
    term: str
    normalized: str
    home: str
    definition: str


@dataclass(frozen=True)
class DefOccurrence:
    term: str
    normalized: str
    chapter: int
    section: str
    source_file: str
    context: str


def normalize_term(raw: str) -> str:
    """Return a canonical lowercase key for matching and sorting terms."""
    text = re.sub(r"\s+", " ", raw.strip())
    text = (
        text.replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2018", "'")
        .replace("\u2019", "'")
    )
    return text.casefold()


def display_term(raw: str) -> str:
    """Collapse spacing and capitalize the leading character if lowercase."""
    text = re.sub(r"\s+", " ", raw.strip())
    if text and text[0].islower():
        return text[0].upper() + text[1:]
    return text


def run_git(repo: Path, args: list[str]) -> str:
    """Run a read-only git subcommand and return UTF-8 stdout."""
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if proc.returncode != 0:
        detail = proc.stderr.strip() or proc.stdout.strip()
        raise SystemExit(f"git {' '.join(args)} failed: {detail}")
    return proc.stdout


def detect_git_prefix(repo: Path, ref: str) -> str:
    """Return 'last-commit/' when the book lives under that subdirectory at ref."""
    out = run_git(repo, ["ls-tree", "--name-only", ref, "last-commit", "docs"])
    names = {line.strip() for line in out.splitlines() if line.strip()}
    if "last-commit" in names:
        return "last-commit/"
    if "docs" in names:
        return ""
    raise SystemExit(
        f"ref {ref!r} contains neither 'last-commit/' nor 'docs/'"
    )


def load_spine_text(root: Path, git_ref: str | None, repo: Path) -> tuple[str, str]:
    """Read docs/02-spine.md and return (content, logical_label)."""
    if git_ref:
        prefix = detect_git_prefix(repo, git_ref)
        rel_path = f"{prefix}docs/02-spine.md"
        return run_git(repo, ["show", f"{git_ref}:{rel_path}"]), f"{git_ref}:{rel_path}"
    spine_path = root / "docs" / "02-spine.md"
    if not spine_path.is_file():
        raise SystemExit(f"spine file not found: {spine_path.name}")
    return spine_path.read_text(encoding="utf-8"), "docs/02-spine.md"


def parse_spine_definitions(spine_text: str) -> list[SpineEntry]:
    """Extract verbatim Term and Definition rows from '## Definitions'."""
    lines = spine_text.splitlines()
    in_section = False
    entries: list[SpineEntry] = []
    seen: set[str] = set()

    for line in lines:
        stripped = line.strip()
        if not in_section:
            if stripped == "## Definitions":
                in_section = True
            continue
        if stripped.startswith("## ") or stripped.startswith("### "):
            break
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        inner = stripped[1:-1]
        parts = inner.split("|", 1)
        if len(parts) != 2:
            continue
        raw_term = parts[0].strip()
        raw_def = parts[1].strip()
        # Skip table header and delimiter rows.
        if raw_term.casefold() == "term" and raw_def.casefold() == "definition":
            continue
        if re.fullmatch(r"[:\-\s]+", raw_term) and re.fullmatch(r"[:\-\s]+", raw_def):
            continue
        term = re.sub(r"^\*\*(.+?)\*\*$", r"\1", raw_term).strip()
        norm = normalize_term(term)
        if norm in seen:
            raise SystemExit(f"duplicate term in docs/02-spine.md: {term!r}")
        seen.add(norm)
        home = SPINE_HOME_CHAPTERS.get(norm, "TBD")
        entries.append(
            SpineEntry(term=term, normalized=norm, home=home, definition=raw_def)
        )

    if not entries:
        raise SystemExit("no spine definitions found under '## Definitions'")
    entries.sort(key=lambda item: (item.normalized, item.term))
    return entries


def strip_front_matter(text: str) -> str:
    """Remove leading YAML front matter if present."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :]
    return text


def split_sentences(text: str) -> list[str]:
    """Split a paragraph into sentences while keeping inline comments attached."""
    joined = re.sub(r"\s*\n\s*", " ", text.strip())
    if not joined:
        return []
    out: list[str] = []
    start = 0
    for match in BOUNDARY_RE.finditer(joined):
        before = joined[start : match.start() + 1]
        tokens = before.split()
        last = tokens[-1].lstrip("([{\"'“‘*_") if tokens else ""
        if last in ABBREV or re.search(r"(?:^|\s)[A-Z]\.$", before):
            continue
        out.append(joined[start : match.end()].strip())
        start = match.end()
    tail = joined[start:].strip()
    if tail:
        out.append(tail)
    return out


def clean_excerpt(text: str) -> str:
    """Strip hidden traces, citations, footnotes, and {.def} markup for table output."""
    out = COMMENT_RE.sub("", text)
    out = CITE_RE.sub("", out)
    out = INLINE_FOOTNOTE_RE.sub("", out)
    out = FOOTNOTE_REF_RE.sub("", out)
    out = IMAGE_RE.sub(r"\1", out)
    out = LINK_RE.sub(r"\1", out)
    out = BRACKET_SPAN_RE.sub(r"\1", out)
    out = ANCHOR_ATTR_RE.sub("", out)
    out = DEF_TAG_RE.sub(r"*\1*", out)
    out = re.sub(r"\s+([.,;:?!])", r"\1", out)
    out = re.sub(r"([(\[“‘])\s+", r"\1", out)
    out = re.sub(r"\s+", " ", out).strip()
    out = out.replace("|", r"\|")
    return out


def section_from_filename(chapter: int, filename: str) -> str:
    """Infer a fallback section label from a draft atom filename."""
    match = SECTION_FILE_RE.match(filename)
    if match:
        return f"§{chapter}.{int(match.group(1))}"
    return ""


def section_from_anchor(anchor: str) -> str:
    """Format a Pandoc anchor like sec-2-1-4 as §2.1.4."""
    match = SEC_ANCHOR_RE.match(anchor)
    if match:
        return "§" + match.group(1).replace("-", ".")
    return ""


def iter_prose_units(text: str, chapter: int, filename: str) -> list[tuple[str, str]]:
    """Return (section_label, paragraph_text) units, skipping code and footnote defs."""
    body = strip_front_matter(text)
    lines = body.splitlines()
    units: list[tuple[str, str]] = []
    current_section = section_from_filename(chapter, filename)
    buf: list[str] = []
    in_fence = False
    fence_char = ""
    i = 0
    total = len(lines)

    def flush() -> None:
        if buf:
            units.append((current_section, "\n".join(buf)))
            buf.clear()

    while i < total:
        line = lines[i]
        stripped = line.strip()

        if in_fence:
            if stripped.startswith(fence_char * 3):
                in_fence = False
                fence_char = ""
            i += 1
            continue

        if stripped.startswith("```") or stripped.startswith("~~~"):
            flush()
            in_fence = True
            fence_char = stripped[0]
            i += 1
            continue

        if not stripped:
            flush()
            i += 1
            continue

        heading = HEADING_RE.match(line)
        if heading:
            flush()
            anchor_label = section_from_anchor(heading.group(3) or "")
            if anchor_label:
                current_section = anchor_label
            i += 1
            continue

        # Skip multi-line footnote definition bodies.
        if re.match(r"^\[\^[^\]]+\]:", line):
            flush()
            i += 1
            while i < total and (lines[i].startswith("    ") or lines[i].startswith("\t")):
                i += 1
            continue

        # Treat blockquote paragraphs as ordinary prose units without '>' markers.
        if line.startswith(">"):
            inner = re.sub(r"^>\s?", "", line)
            if not inner.strip():
                flush()
            else:
                buf.append(inner)
            i += 1
            continue

        # Start a fresh unit for each Markdown list item.
        item_match = re.match(r"^\s*(?:[-*+]|\d+\.)\s+(.*)$", line)
        if item_match:
            flush()
            buf.append(item_match.group(1))
            i += 1
            continue

        # Table rows stay isolated so definitions in cells do not merge rows.
        if stripped.startswith("|") and stripped.endswith("|"):
            flush()
            cells = [c.strip() for c in stripped[1:-1].split("|")]
            units.append((current_section, " ".join(c for c in cells if c)))
            i += 1
            continue

        buf.append(line)
        i += 1

    flush()
    return units


def extract_defs_from_text(
    text: str,
    chapter: int,
    source_file: str,
    filename: str,
) -> list[DefOccurrence]:
    """Find every *term*{.def} mark in a chapter markdown document."""
    found: list[DefOccurrence] = []
    for section, unit in iter_prose_units(text, chapter, filename):
        if "{.def}" not in unit:
            continue
        sents = split_sentences(unit)
        for idx, sent in enumerate(sents):
            if "{.def}" not in sent:
                continue
            cleaned = clean_excerpt(sent)
            # Pull the immediately preceding sentence when a short defining line
            # opens with an explicit back-reference (for example, "Borrowing that ...").
            if idx > 0 and len(cleaned) < 100 and BACKREF_OPEN_RE.search(cleaned):
                prev_clean = clean_excerpt(sents[idx - 1])
                if prev_clean:
                    cleaned = f"{prev_clean} {cleaned}"
            for match in DEF_TAG_RE.finditer(sent):
                raw_term = match.group(1).strip()
                if not raw_term:
                    continue
                found.append(
                    DefOccurrence(
                        term=raw_term,
                        normalized=normalize_term(raw_term),
                        chapter=chapter,
                        section=section,
                        source_file=source_file,
                        context=cleaned,
                    )
                )
    return found


def parse_scan_ref(spec: str) -> tuple[str, list[int]]:
    """Parse '<git-ref>:<ch_csv>' into (ref, sorted_unique_chapters)."""
    if ":" not in spec:
        raise SystemExit(f"invalid --scan-ref {spec!r}: expected '<ref>:<ch_csv>'")
    ref, csv_part = spec.rsplit(":", 1)
    ref = ref.strip()
    if not ref or not csv_part.strip():
        raise SystemExit(f"invalid --scan-ref {spec!r}: empty ref or chapter list")
    chapters: list[int] = []
    for token in csv_part.split(","):
        tok = token.strip()
        if not tok.isdigit() or int(tok) <= 0:
            raise SystemExit(f"invalid chapter number {tok!r} in --scan-ref {spec!r}")
        num = int(tok)
        if num not in chapters:
            chapters.append(num)
    return ref, sorted(chapters)


def collect_from_scan_refs(
    repo: Path,
    scan_refs: list[str],
) -> tuple[dict[int, list[tuple[str, str, str]]], list[str]]:
    """Load (logical_path, filename, text) tuples strictly for requested ref chapters."""
    by_chapter: dict[int, list[tuple[str, str, str]]] = {}
    normalized_specs: list[str] = []
    prefix_cache: dict[str, str] = {}
    tree_cache: dict[str, list[str]] = {}

    for spec in scan_refs:
        ref, chapters = parse_scan_ref(spec)
        normalized_specs.append(f"{ref}:{','.join(str(c) for c in chapters)}")
        if ref not in prefix_cache:
            prefix = detect_git_prefix(repo, ref)
            prefix_cache[ref] = prefix
            raw_tree = run_git(
                repo,
                [
                    "ls-tree",
                    "-r",
                    "--name-only",
                    ref,
                    "--",
                    f"{prefix}draft",
                    f"{prefix}manuscript",
                ],
            )
            tree_cache[ref] = [
                line.strip() for line in raw_tree.splitlines() if line.strip()
            ]

        prefix = prefix_cache[ref]
        paths = tree_cache[ref]
        draft_prefix = f"{prefix}draft/"
        ms_prefix = f"{prefix}manuscript/"

        for ch in chapters:
            if ch in by_chapter:
                raise SystemExit(f"chapter {ch} listed more than once across --scan-ref")
            ch_tag = f"ch{ch:02d}-"
            draft_hits = sorted(
                p
                for p in paths
                if p.startswith(draft_prefix)
                and p.endswith(".md")
                and len(p[len(draft_prefix) :].split("/")) == 3
                and p[len(draft_prefix) :].split("/")[1].startswith(ch_tag)
                and not p.rsplit("/", 1)[-1].startswith("_")
            )
            if draft_hits:
                chosen = draft_hits
            else:
                chosen = sorted(
                    p
                    for p in paths
                    if p.startswith(ms_prefix)
                    and len(p[len(ms_prefix) :].split("/")) == 1
                    and p[len(ms_prefix) :].startswith(ch_tag)
                    and p.endswith(".md")
                )
            if not chosen:
                raise SystemExit(f"chapter {ch} not found under ref {ref!r}")
            docs: list[tuple[str, str, str]] = []
            for blob_path in chosen:
                content = run_git(repo, ["show", f"{ref}:{blob_path}"])
                rel_label = f"{ref}:{blob_path}"
                docs.append((rel_label, blob_path.rsplit("/", 1)[-1], content))
            by_chapter[ch] = docs

    return by_chapter, normalized_specs


def safe_display_path(path: Path, root: Path) -> str:
    """Return a repo-relative POSIX path, or basename only if outside root."""
    resolved = path.resolve()
    root_resolved = root.resolve()
    try:
        return resolved.relative_to(root_resolved).as_posix()
    except ValueError:
        return path.name


def collect_from_local_dirs(
    root: Path,
    dirs: list[str],
    by_chapter: dict[int, list[tuple[str, str, str]]],
) -> list[str]:
    """Scan local draft, part, chapter, or manuscript directories for chapter files."""
    display_dirs: list[str] = []
    draft_found: dict[int, list[Path]] = {}
    ms_found: dict[int, list[Path]] = {}

    for raw_dir in dirs:
        candidate = Path(raw_dir)
        if not candidate.exists():
            alt = root / raw_dir
            if alt.exists():
                candidate = alt
            else:
                raise SystemExit(f"scan directory not found: {raw_dir}")
        if not candidate.is_dir():
            raise SystemExit(f"scan path is not a directory: {raw_dir}")
        display_dirs.append(safe_display_path(candidate, root))

        for md_path in sorted(candidate.rglob("*.md")):
            if md_path.name.startswith("_"):
                continue
            parent_match = CHAPTER_DIR_RE.match(md_path.parent.name)
            if parent_match:
                ch = int(parent_match.group(1))
                draft_found.setdefault(ch, []).append(md_path)
                continue
            ms_match = MANUSCRIPT_FILE_RE.match(md_path.name)
            if ms_match:
                ch = int(ms_match.group(1))
                ms_found.setdefault(ch, []).append(md_path)

    for ch in sorted(set(draft_found) | set(ms_found)):
        if ch in by_chapter:
            raise SystemExit(
                f"chapter {ch} present in both --scan-ref and --scan-draft-dir"
            )
        chosen = sorted(
            set(draft_found.get(ch) or ms_found[ch]),
            key=lambda p: (p.name, safe_display_path(p, root)),
        )
        by_chapter[ch] = [
            (
                safe_display_path(p, root),
                p.name,
                p.read_text(encoding="utf-8"),
            )
            for p in chosen
        ]

    return display_dirs


def format_chapter_ranges(chapters: list[int]) -> str:
    """Format sorted chapter numbers as 'Chapter 2', 'Chapters 2–7', or 'Chapters 1 and 8–21'."""
    if not chapters:
        return "none"
    nums = sorted(set(chapters))
    ranges: list[tuple[int, int]] = []
    start = end = nums[0]
    for num in nums[1:]:
        if num == end + 1:
            end = num
        else:
            ranges.append((start, end))
            start = end = num
    ranges.append((start, end))

    parts = [str(a) if a == b else f"{a}\u2013{b}" for a, b in ranges]
    label = "Chapter" if len(nums) == 1 else "Chapters"
    if len(parts) == 1:
        return f"{label} {parts[0]}"
    if len(parts) == 2:
        return f"{label} {parts[0]} and {parts[1]}"
    return f"{label} {', '.join(parts[:-1])}, and {parts[-1]}"


def build_rebuild_comment(
    git_ref: str | None,
    scan_ref_specs: list[str],
    local_dir_labels: list[str],
    out_label: str,
) -> str:
    """Construct a path-safe rebuild note as an HTML comment without raw home paths."""
    tokens = ["python3 tools/build_glossary.py"]
    if git_ref:
        tokens.append(f"--git-ref {git_ref}")
    for spec in scan_ref_specs:
        tokens.append(f"--scan-ref {spec}")
    for dlabel in local_dir_labels:
        tokens.append(f"--scan-draft-dir {dlabel}")
    tokens.append(f"--out {out_label}")
    repro = " ".join(tokens)
    merged = (
        "python3 tools/build_glossary.py "
        "--scan-draft-dir draft "
        "--out draft/back-matter/01-glossary.md"
    )
    return (
        f"<!-- Generated by tools/build_glossary.py. "
        f"Rebuild command: {repro} "
        f"(merged Wave 6 checkout: {merged}). -->"
    )


def format_duplicate_comment(
    dup_non_spine: dict[str, list[DefOccurrence]],
    dup_within_chapter: dict[str, list[DefOccurrence]],
    multi_chapter_spine: dict[str, list[int]],
) -> str:
    """Build a concise HTML comment flagging duplicate {.def} marks for Wave 6."""
    lines = ["<!-- Wave 6 duplicate {.def} tag report:"]
    if dup_non_spine:
        items = []
        for norm in sorted(dup_non_spine):
            locs = ", ".join(
                f"Ch {occ.chapter}" + (f" ({occ.section})" if occ.section else "")
                for occ in dup_non_spine[norm]
            )
            items.append(f"{dup_non_spine[norm][0].term} [{locs}]")
        lines.append(
            "  Duplicate non-spine {.def} marks: " + ", ".join(items) + "."
        )
    else:
        lines.append("  Duplicate non-spine {.def} marks: none detected.")

    if dup_within_chapter:
        items = []
        for norm in sorted(dup_within_chapter):
            locs = ", ".join(
                f"Ch {occ.chapter}" + (f" ({occ.section})" if occ.section else "")
                for occ in dup_within_chapter[norm]
            )
            items.append(f"{dup_within_chapter[norm][0].term} [{locs}]")
        lines.append(
            "  Within-chapter repeated {.def} marks: " + ", ".join(items) + "."
        )
    else:
        lines.append("  Within-chapter repeated {.def} marks: none detected.")

    if multi_chapter_spine:
        items = [
            f"{norm} (Ch {', '.join(str(c) for c in multi_chapter_spine[norm])})"
            for norm in sorted(multi_chapter_spine)
        ]
        lines.append(
            "  Spine terms tagged across multiple chapters "
            "(expected per docs/04-format.md, check wording against docs/02-spine.md): "
            + ", ".join(items)
            + "."
        )
    else:
        lines.append(
            "  Spine terms tagged across multiple chapters: none detected."
        )
    lines.append("-->")
    return "\n".join(lines)


def format_reader_check_comment() -> str:
    """Emit concise HTML comment capturing open glossary reader-check reminders."""
    lines = [
        "<!-- Wave 6 terminology checks "
        "(from records/glossary-reader-check-codex.md at c35962f):"
    ]
    for note in READER_CHECK_NOTES:
        lines.append(f"  - {note}")
    lines.append("-->")
    return "\n".join(lines)


def render_glossary(
    spine_entries: list[SpineEntry],
    occurrences: list[DefOccurrence],
    scanned_chapters: list[int],
    spine_label: str,
    rebuild_comment: str,
) -> tuple[str, dict]:
    """Render glossary Markdown and accompanying diagnostics dictionary."""
    spine_by_norm = {entry.normalized: entry for entry in spine_entries}

    grouped_all: dict[str, list[DefOccurrence]] = {}
    for occ in occurrences:
        grouped_all.setdefault(occ.normalized, []).append(occ)

    non_spine_first: list[DefOccurrence] = []
    dup_non_spine: dict[str, list[DefOccurrence]] = {}
    multi_chapter_spine: dict[str, list[int]] = {}
    dup_within_chapter: dict[str, list[DefOccurrence]] = {}

    for norm, occs in sorted(grouped_all.items()):
        # Check repeated {.def} inside the same chapter for any term.
        chapter_counts: dict[int, int] = {}
        for occ in occs:
            chapter_counts[occ.chapter] = chapter_counts.get(occ.chapter, 0) + 1
        repeated_chs = {ch for ch, count in chapter_counts.items() if count > 1}
        if repeated_chs:
            dup_within_chapter[norm] = [o for o in occs if o.chapter in repeated_chs]

        if norm in spine_by_norm:
            unique_chs = sorted(chapter_counts)
            if len(unique_chs) > 1:
                multi_chapter_spine[norm] = unique_chs
        else:
            non_spine_first.append(occs[0])
            if len(occs) > 1:
                dup_non_spine[norm] = occs

    non_spine_first.sort(key=lambda occ: (occ.normalized, occ.chapter, occ.term))

    scanned_set = set(scanned_chapters)
    missing_chapters = [ch for ch in range(1, TOTAL_CHAPTERS + 1) if ch not in scanned_set]
    scanned_phrase = format_chapter_ranges(scanned_chapters)
    if missing_chapters:
        missing_phrase = format_chapter_ranges(missing_chapters)
        coverage_note = (
            f"Scanned {scanned_phrase}. "
            f"Re-run once {missing_phrase} freeze."
        )
    else:
        coverage_note = f"Scanned {scanned_phrase} (all chapters included)."

    out_lines: list[str] = [
        PROVISIONAL_BANNER,
        rebuild_comment,
        "",
        "# Glossary {#glossary}",
        "",
        (
            "Core terms for *The Last Commit*. The first table reproduces the "
            "spine definitions verbatim with each term's home chapter. The "
            "second table indexes additional terms marked in drafted chapters "
            "with their first-marked location and source context."
        ),
        "",
        (
            "The six lifecycle stages (Intent, Planning, Execution, "
            "Verification, Integration, and Learning) are mapped in Chapter 2 "
            "and taught in Chapters 7 through 14. The six undercurrents "
            "(Accountability, Security, Provenance, Observability, Economics, "
            "and Entropy) appear in Chapter 2, with deeper treatment in "
            "Chapters 3, 6, 9, 10, 12, 19, 20, and 21."
        ),
        "",
        "## Spine Definitions {#glossary-spine}",
        "",
        (
            "Reproduced verbatim from `docs/02-spine.md` and sorted "
            "alphabetically. When a term recurs across chapters, this wording "
            "governs."
        ),
        "",
        "| Term | Home | Definition |",
        "| ---------------- | -------- | -------------------------------------------- |",
    ]

    for entry in spine_entries:
        definition = entry.definition.replace("|", r"\|")
        out_lines.append(f"| **{entry.term}** | {entry.home} | {definition} |")

    out_lines.extend([
        "",
        "## Chapter-Introduced Terms (Scanned from Drafted Chapters) {#glossary-chapter-terms}",
        "",
        (
            f"Non-spine terms tagged as defined in body text. {coverage_note} "
            "Hidden trace comments, citation brackets, and footnotes are "
            "stripped from the excerpt column. Definitions below reflect draft "
            "text and require a copy-edit check after full assembly."
        ),
        "",
    ])

    if non_spine_first:
        out_lines.extend([
            "| Term | First marked | Source context |",
            "| ---------------- | ------------ | -------------------------------------------- |",
        ])
        for occ in non_spine_first:
            loc = f"Ch {occ.chapter}" + (f" ({occ.section})" if occ.section else "")
            out_lines.append(f"| **{display_term(occ.term)}** | {loc} | {occ.context} |")
    else:
        out_lines.append("No non-spine defined terms were found in the scanned chapters.")

    out_lines.extend([
        "",
        format_duplicate_comment(dup_non_spine, dup_within_chapter, multi_chapter_spine),
        "",
        format_reader_check_comment(),
        "",
    ])

    spine_tagged = {occ.normalized for occ in occurrences if occ.normalized in spine_by_norm}
    report = {
        "chapter_term_count": len(non_spine_first),
        "chapter_terms_not_in_spine": [
            {
                "all_chapters": sorted({o.chapter for o in grouped_all[occ.normalized]}),
                "first_chapter": occ.chapter,
                "first_file": occ.source_file,
                "first_section": occ.section,
                "normalized": occ.normalized,
                "term": occ.term,
            }
            for occ in non_spine_first
        ],
        "duplicate_non_spine_defs": {
            norm: [
                {
                    "chapter": o.chapter,
                    "file": o.source_file,
                    "section": o.section,
                    "term": o.term,
                }
                for o in occs
            ]
            for norm, occs in sorted(dup_non_spine.items())
        },
        "duplicate_within_chapter_defs": {
            norm: [
                {
                    "chapter": o.chapter,
                    "file": o.source_file,
                    "section": o.section,
                    "term": o.term,
                }
                for o in occs
            ]
            for norm, occs in sorted(dup_within_chapter.items())
        },
        "missing_chapters": missing_chapters,
        "multi_chapter_spine_defs": {
            norm: chs for norm, chs in sorted(multi_chapter_spine.items())
        },
        "reader_check_notes": list(READER_CHECK_NOTES),
        "scanned_chapters": sorted(scanned_chapters),
        "spine_source": spine_label,
        "spine_term_count": len(spine_entries),
        "spine_terms_without_scanned_def": [
            entry.term for entry in spine_entries if entry.normalized not in spine_tagged
        ],
        "total_unique_terms": len(spine_entries) + len(non_spine_first),
        "unmapped_spine_terms": [
            entry.term for entry in spine_entries if entry.home == "TBD"
        ],
    }

    return "\n".join(out_lines), report


def parse_args(argv: list[str]) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Generate back-matter/01-glossary.md from docs/02-spine.md and chapter {.def} tags."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Path to the last-commit directory (default: parent of tools/).",
    )
    parser.add_argument(
        "--git-ref",
        default=None,
        help="Optional git ref from which to read docs/02-spine.md.",
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Optional git repository directory for --git-ref and --scan-ref (default: --root).",
    )
    parser.add_argument(
        "--scan-ref",
        action="append",
        default=[],
        metavar="REF:CH_CSV",
        help="Repeatable git ref and comma-separated chapter numbers to scan for *term*{.def}.",
    )
    parser.add_argument(
        "--scan-draft-dir",
        action="append",
        default=[],
        metavar="PATH",
        help="Repeatable local draft, part, chapter, or manuscript directory to scan.",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Output Markdown path (default: <root>/draft/back-matter/01-glossary.md; '-' for stdout).",
    )
    parser.add_argument(
        "--report-json",
        type=Path,
        default=None,
        help="Optional path to write deterministic JSON diagnostics.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    root = args.root.resolve()
    repo = args.repo.resolve() if args.repo is not None else root

    spine_text, spine_label = load_spine_text(root, args.git_ref, repo)
    spine_entries = parse_spine_definitions(spine_text)

    by_chapter, scan_ref_specs = collect_from_scan_refs(repo, args.scan_ref)
    scan_dirs = list(args.scan_draft_dir)
    if not args.scan_ref and not scan_dirs:
        default_draft = root / "draft"
        if default_draft.is_dir():
            scan_dirs.append(str(default_draft))
    local_dir_labels = collect_from_local_dirs(root, scan_dirs, by_chapter)

    scanned_chapters = sorted(by_chapter)
    occurrences: list[DefOccurrence] = []
    for ch in scanned_chapters:
        for logical_path, filename, content in by_chapter[ch]:
            occurrences.extend(extract_defs_from_text(content, ch, logical_path, filename))

    write_stdout = args.out == "-"
    if write_stdout:
        out_path = None
        out_label = "draft/back-matter/01-glossary.md"
    else:
        out_path = (
            Path(args.out)
            if args.out is not None
            else root / "draft" / "back-matter" / "01-glossary.md"
        )
        out_label = safe_display_path(out_path, root)

    rebuild_comment = build_rebuild_comment(
        args.git_ref,
        scan_ref_specs,
        local_dir_labels,
        out_label,
    )
    markdown, report = render_glossary(
        spine_entries=spine_entries,
        occurrences=occurrences,
        scanned_chapters=scanned_chapters,
        spine_label=spine_label,
        rebuild_comment=rebuild_comment,
    )

    if write_stdout:
        sys.stdout.write(markdown)
    else:
        assert out_path is not None
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(markdown, encoding="utf-8")

    if args.report_json is not None:
        args.report_json.parent.mkdir(parents=True, exist_ok=True)
        args.report_json.write_text(
            json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
