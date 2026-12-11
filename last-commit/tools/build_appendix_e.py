#!/usr/bin/env python3
"""Compile Appendix E (The Lab Dossier) for *The Last Commit*.

Reads the constructed Lab specification and twenty-one station cards either
from a local ``last-commit/`` directory (default: parent of ``tools/``) or
directly from a Git revision via ``git show``. Output is deterministic UTF-8
with LF line endings, >= 4-dash Markdown table separators, escaped stray pipe
characters inside table cells, zero em dashes, and zero semicolons in the
document body.

Usage:
    python3 tools/build_appendix_e.py
    python3 tools/build_appendix_e.py --git-ref 40a534e --repo <git-dir> --out <path>
"""

from __future__ import annotations

import argparse
import ast
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
import sys

DEFAULT_REL_OUT = Path("draft/appendices/appendix-e-lab-dossier.md")
SPINE_PATH = "docs/02-spine.md"
LAB_CARD_PATH = "cards/lab-w17.md"
BOOK_MAP_PATH = "outline/00-book-map.md"
CH01_PATH = "outline/part-01-foundation/ch01-the-last-commit/00-chapter.md"
CH07_PATH = "outline/part-02-lifecycle/ch07-intent/00-chapter.md"
TIMELINES_FIG_PATH = "tools/figures/ch02_timelines.py"

DISCLAIMER = (
    "> **The Lab (constructed).** Contract W-17 and its twenty-one stations are a "
    "constructed running example. Nothing in this dossier is observed data from a "
    "live fleet, and nothing here proves a performance or reliability claim."
)

REQUIRED_LAB_CARD_TOKENS = (
    "W-17",
    "05:58",
    "06:00",
    "06:07",
    "09:40",
    "09:58",
    "10:00",
    "10:07",
    "America/New_York",
    "read-only",
)

TYPOGRAPHY_MAP = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
    }
)


@dataclass(frozen=True)
class SpineLab:
    setting: str
    opening: str
    request_sentences: tuple[str, str, str]
    order_id: str
    opening_utc: str
    once_rule: str
    clocks: str
    queue: str
    sink: str
    legacy_csv: str
    observation: str
    two_timelines: str
    rules: str
    set_pieces: tuple[str, str, str]


@dataclass(frozen=True)
class Station:
    chapter: int
    card_id: str
    what_happens: str
    artifact: str


@dataclass(frozen=True)
class Timelines:
    build_label: str
    use_label: str
    upper_marks: tuple[str, ...]
    lower_marks: tuple[str, ...]
    upper_verdict: str
    upper_judges: str
    lower_verdict: str
    lower_judges: str
    digest_label: str


DEFAULT_TIMELINES = Timelines(
    build_label="building the service",
    use_label="using the service",
    upper_marks=("contract", "workplan", "change", "receipt", "merge", "release"),
    lower_marks=(
        "starts running",
        "requests served",
        "observation record",
        "incident",
        "operator's action",
    ),
    upper_verdict="receipt",
    upper_judges="judges a revision",
    lower_verdict="observation record",
    lower_judges="judges a release in use",
    digest_label="digest of the running release",
)


class SourceReader:
    """Read repository text files from a filesystem root or a Git revision."""

    def __init__(self, root: Path, git_ref: str | None, repo: Path | None) -> None:
        self.root = root.resolve()
        self.git_ref = git_ref
        self.repo: Path | None = None
        self.prefix = ""
        if git_ref is not None:
            self.repo = (repo if repo is not None else self.root).resolve()
            self.prefix = self._detect_git_prefix()

    def _git_exists(self, obj_spec: str) -> bool:
        assert self.repo is not None
        proc = subprocess.run(
            ["git", "-C", str(self.repo), "cat-file", "-e", obj_spec],
            capture_output=True,
            check=False,
        )
        return proc.returncode == 0

    def _detect_git_prefix(self) -> str:
        assert self.git_ref is not None and self.repo is not None
        candidates = ["last-commit/", ""]
        try:
            rel = self.root.relative_to(self.repo).as_posix()
        except ValueError:
            rel = ""
        if rel and rel != ".":
            cand = rel.rstrip("/") + "/"
            if cand not in candidates:
                candidates.append(cand)
        for prefix in candidates:
            if self._git_exists(f"{self.git_ref}:{prefix}{LAB_CARD_PATH}"):
                return prefix
        raise FileNotFoundError(
            f"Could not locate {LAB_CARD_PATH} at git ref {self.git_ref!r}."
        )

    def exists(self, rel_path: str) -> bool:
        if self.git_ref is None:
            return (self.root / rel_path).is_file()
        return self._git_exists(f"{self.git_ref}:{self.prefix}{rel_path}")

    def read_text(self, rel_path: str) -> str:
        if self.git_ref is None:
            raw = (self.root / rel_path).read_bytes()
            return raw.decode("utf-8").replace("\r\n", "\n")
        assert self.repo is not None
        spec = f"{self.git_ref}:{self.prefix}{rel_path}"
        proc = subprocess.run(
            ["git", "-C", str(self.repo), "show", spec],
            capture_output=True,
            check=False,
        )
        if proc.returncode != 0:
            detail = proc.stderr.decode("utf-8", errors="replace").strip()
            raise FileNotFoundError(f"git show {spec!r} failed: {detail}")
        return proc.stdout.decode("utf-8").replace("\r\n", "\n")


def normalize_ascii_quotes(text: str) -> str:
    return text.translate(TYPOGRAPHY_MAP)


def strip_semicolons(text: str) -> str:
    cleaned = re.sub(r";\s+", ", ", text)
    return cleaned.replace(";", "")


def escape_table_cell(text: str) -> str:
    single_line = re.sub(r"\s+", " ", normalize_ascii_quotes(text)).strip()
    no_semi = strip_semicolons(single_line)
    return re.sub(r"(?<!\\)\|", r"\\|", no_semi)


def render_table(
    headers: list[str],
    rows: list[list[str]],
    alignments: list[str] | None = None,
) -> list[str]:
    """Render a pipe table whose every separator cell uses at least 4 dashes."""
    if alignments is None:
        alignments = ["left"] * len(headers)
    if len(alignments) != len(headers):
        raise ValueError("Table alignment count must match header count.")
    sep_cells: list[str] = []
    for align in alignments:
        if align == "right":
            sep_cells.append("-----:")
        elif align == "center":
            sep_cells.append(":------:")
        else:
            sep_cells.append("--------")
    lines = [
        "| " + " | ".join(escape_table_cell(h) for h in headers) + " |",
        "| " + " | ".join(sep_cells) + " |",
    ]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError(f"Expected {len(headers)} cells, got {len(row)}: {row!r}")
        lines.append("| " + " | ".join(escape_table_cell(c) for c in row) + " |")
    return lines


def extract_section(markdown: str, title: str, level: int = 2) -> str:
    prefix = "#" * level + " "
    lines = markdown.splitlines()
    start_idx: int | None = None
    in_fence = False
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if stripped == prefix + title:
            start_idx = idx + 1
            break
    if start_idx is None:
        raise ValueError(f"Missing heading '{prefix}{title}'.")
    out: list[str] = []
    in_fence = False
    heading_re = re.compile(rf"^#{{1,{level}}}\s+")
    for line in lines[start_idx:]:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        elif not in_fence and heading_re.match(stripped):
            break
        out.append(line)
    return "\n".join(out)


def split_pipe_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith(r"\|"):
        stripped = stripped[:-1]
    parts = re.split(r"(?<!\\)\|", stripped)
    return [part.replace(r"\|", "|").strip() for part in parts]


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c.strip()) for c in cells)


def parse_first_table(section_text: str) -> list[list[str]]:
    table_lines: list[str] = []
    for line in section_text.splitlines():
        if line.strip().startswith("|"):
            table_lines.append(line)
        elif table_lines:
            break
    if len(table_lines) < 3:
        raise ValueError("Expected a Markdown table with header, separator, and rows.")
    rows: list[list[str]] = []
    for raw in table_lines[1:]:
        cells = split_pipe_row(raw)
        if is_separator_row(cells):
            continue
        rows.append(cells)
    return rows


def extract_labeled_paragraph(section_text: str, label: str) -> str:
    marker = f"**{label}.**"
    pattern = re.compile(rf"^{re.escape(marker)}\s*(.+)$", re.MULTILINE)
    match = pattern.search(section_text)
    if not match:
        raise ValueError(f"Missing labeled paragraph {marker!r}.")
    return normalize_ascii_quotes(match.group(1).strip())


def parse_spine_lab(spine_text: str) -> SpineLab:
    lab_sec = extract_section(spine_text, "The Lab", level=2)
    setting = extract_labeled_paragraph(lab_sec, "The setting")
    opening = extract_labeled_paragraph(lab_sec, "The opening")
    request_line = extract_labeled_paragraph(lab_sec, "The request")
    rules = extract_labeled_paragraph(lab_sec, "Rules")

    quote_match = re.search(r'"([^"]+)"', request_line)
    if not quote_match:
        raise ValueError("Could not find quoted operator request in docs/02-spine.md.")
    sentences = tuple(s.strip() for s in re.findall(r"[^.!?]+[.!?]", quote_match.group(1)))
    if len(sentences) != 3:
        raise ValueError(f"Expected 3 operator request sentences, found {len(sentences)}.")

    lines = lab_sec.splitlines()
    facts_start: int | None = None
    for idx, line in enumerate(lines):
        if line.strip().startswith("**The fixed facts.**"):
            facts_start = idx + 1
            break
    if facts_start is None:
        raise ValueError("Missing '**The fixed facts.**' block in docs/02-spine.md.")

    bullets: list[str] = []
    for line in lines[facts_start:]:
        stripped = line.strip()
        if not stripped:
            if bullets:
                break
            continue
        if stripped.startswith("- "):
            bullets.append(normalize_ascii_quotes(stripped[2:].strip()))
        elif bullets:
            break

    key_prefixes = (
        ("order_id", "The order is "),
        ("opening_utc", "In UTC "),
        ("once_rule", '"Once" means '),
        ("clocks", "Event times are stored in UTC"),
        ("queue", "The queue is read-only"),
        ("sink", "When the notification sink cannot confirm"),
        ("legacy_csv", "The bytes of the legacy CSV export"),
        ("observation", "The observation window after release"),
        ("two_timelines", "There are two timelines:"),
    )
    matched: dict[str, str] = {}
    for bullet in bullets:
        assigned = False
        for key, prefix in key_prefixes:
            if bullet.startswith(prefix):
                if key in matched:
                    raise ValueError(f"Duplicate fixed-fact bullet for {key!r}.")
                matched[key] = bullet
                assigned = True
                break
        if not assigned:
            raise ValueError(f"Unrecognized fixed-fact bullet in spine: {bullet!r}")
    missing = [key for key, _ in key_prefixes if key not in matched]
    if missing:
        raise ValueError(f"Missing fixed-fact bullets in spine: {missing}")

    pieces_sec = extract_section(lab_sec, "Three set pieces", level=3)
    pieces: list[str] = []
    for line in pieces_sec.splitlines():
        m = re.match(r"^\d+\.\s+(.+)$", line.strip())
        if m:
            pieces.append(normalize_ascii_quotes(m.group(1).strip()))
    if len(pieces) != 3:
        raise ValueError(f"Expected 3 spine set pieces, found {len(pieces)}.")

    return SpineLab(
        setting=setting,
        opening=opening,
        request_sentences=sentences,
        order_id=matched["order_id"],
        opening_utc=matched["opening_utc"],
        once_rule=matched["once_rule"],
        clocks=matched["clocks"],
        queue=matched["queue"],
        sink=matched["sink"],
        legacy_csv=matched["legacy_csv"],
        observation=matched["observation"],
        two_timelines=matched["two_timelines"],
        rules=rules,
        set_pieces=(pieces[0], pieces[1], pieces[2]),
    )


def parse_stage_map(spine_text: str) -> dict[int, str]:
    lifecycle_sec = extract_section(spine_text, "Lifecycle", level=2)
    stage_map: dict[int, str] = {}
    for row in parse_first_table(lifecycle_sec):
        stage_name = row[0].replace("**", "").strip()
        for ch_str in re.findall(r"\d+", row[4]):
            stage_map[int(ch_str)] = stage_name
    sub_match = re.search(r"\*\*The substrate\.\*\*[^\n]*Chapter\s+(\d+)\s+teaches it", lifecycle_sec)
    if sub_match:
        stage_map[int(sub_match.group(1))] = "Substrate"
    return stage_map


def parse_front_matter_field(text: str, key: str) -> str:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("Missing YAML front matter delimiter block.")
    field_match = re.search(rf"^{re.escape(key)}:\s*(.+)$", match.group(1), re.MULTILINE)
    if not field_match:
        raise ValueError(f"Missing front-matter field {key!r}.")
    return field_match.group(1).strip()


def verify_supporting_sources(reader: SourceReader) -> None:
    card_text = reader.read_text(LAB_CARD_PATH)
    card_id = parse_front_matter_field(card_text, "id")
    claim_class = parse_front_matter_field(card_text, "claim_class")
    if card_id != "W-17" or claim_class != "Lab":
        raise ValueError(f"Unexpected {LAB_CARD_PATH} metadata: id={card_id!r}, claim_class={claim_class!r}")
    for token in REQUIRED_LAB_CARD_TOKENS:
        if token not in card_text:
            raise ValueError(f"Expected token {token!r} missing from {LAB_CARD_PATH}.")
    ch01_text = reader.read_text(CH01_PATH)
    if "a prediction, a notification, a limit on authority" not in ch01_text:
        raise ValueError(f"Expected three-obligation summary missing from {CH01_PATH}.")
    ch07_text = reader.read_text(CH07_PATH)
    if "one notification sink" not in ch07_text:
        raise ValueError(f"Expected 'one notification sink' missing from {CH07_PATH}.")


def parse_book_map(book_map_text: str) -> tuple[dict[int, str], tuple[int, ...]]:
    chapters_sec = extract_section(book_map_text, "Chapters", level=2)
    titles: dict[int, str] = {}
    for row in parse_first_table(chapters_sec):
        ch = int(row[0])
        titles[ch] = normalize_ascii_quotes(row[1].strip())
    expected = set(range(1, 22))
    if set(titles) != expected:
        raise ValueError(f"Book map chapters mismatch: got {sorted(titles)}")

    lab_sec = extract_section(book_map_text, "Where each order goes in the Lab", level=2)
    lab_chapters = {int(row[0]) for row in parse_first_table(lab_sec)}
    if lab_chapters != expected:
        raise ValueError(f"Book map Lab rows mismatch: got {sorted(lab_chapters)}")

    sp_match = re.search(r"Chapters\s+([0-9,\sand]+?)\s+carry the set pieces", lab_sec)
    if not sp_match:
        raise ValueError("Missing set-piece chapter note in outline/00-book-map.md.")
    set_piece_chapters = tuple(int(n) for n in re.findall(r"\d+", sp_match.group(1)))
    return titles, set_piece_chapters


def parse_station_cards(reader: SourceReader) -> list[Station]:
    stations: list[Station] = []
    ledger_re = re.compile(
        r"^What the ledger says it is:\s*(.+?)\s+Artifact:\s*(.+?)\s*$",
        re.MULTILINE,
    )
    for ch in range(1, 22):
        rel_path = f"cards/lab-station-{ch:02d}.md"
        text = reader.read_text(rel_path)
        card_id = parse_front_matter_field(text, "id")
        chapters_val = parse_front_matter_field(text, "chapters")
        expected_id = f"LAB-{ch:02d}"
        if card_id != expected_id or chapters_val != f"[{ch}]":
            raise ValueError(
                f"{rel_path}: unexpected metadata id={card_id!r}, chapters={chapters_val!r}"
            )
        match = ledger_re.search(text)
        if not match:
            raise ValueError(f"{rel_path}: could not parse station summary and artifact.")
        what_happens = normalize_ascii_quotes(match.group(1).strip())
        artifact = normalize_ascii_quotes(match.group(2).strip()).rstrip(".")
        stations.append(
            Station(
                chapter=ch,
                card_id=card_id,
                what_happens=what_happens,
                artifact=artifact,
            )
        )
    return stations


def parse_two_timelines(reader: SourceReader) -> Timelines:
    if not reader.exists(TIMELINES_FIG_PATH):
        return DEFAULT_TIMELINES
    tree = ast.parse(reader.read_text(TIMELINES_FIG_PATH), filename=TIMELINES_FIG_PATH)
    wanted = {
        "BUILD_LABEL",
        "USE_LABEL",
        "UPPER",
        "LOWER",
        "UPPER_VERDICT",
        "UPPER_JUDGES",
        "LOWER_VERDICT",
        "LOWER_JUDGES",
        "DIGEST",
    }
    values: dict[str, object] = {}
    for node in tree.body:
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.target.id in wanted and node.value is not None:
                values[node.target.id] = ast.literal_eval(node.value)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id in wanted:
                values[target.id] = ast.literal_eval(node.value)
            elif isinstance(target, ast.Tuple) and all(isinstance(e, ast.Name) for e in target.elts):
                names = [e.id for e in target.elts if isinstance(e, ast.Name)]
                if any(name in wanted for name in names):
                    evaluated = ast.literal_eval(node.value)
                    for name, val in zip(names, evaluated, strict=True):
                        if name in wanted:
                            values[name] = val
    if not wanted.issubset(values):
        missing = sorted(wanted - set(values))
        raise ValueError(f"{TIMELINES_FIG_PATH}: missing constants {missing}")

    def join_marks(raw: object) -> tuple[str, ...]:
        assert isinstance(raw, list)
        return tuple(normalize_ascii_quotes(" ".join(str(part) for part in item)) for item in raw)

    upper = join_marks(values["UPPER"])
    lower = join_marks(values["LOWER"])
    upper_idx = int(values["UPPER_VERDICT"])  # type: ignore[arg-type]
    lower_idx = int(values["LOWER_VERDICT"])  # type: ignore[arg-type]
    return Timelines(
        build_label=normalize_ascii_quotes(str(values["BUILD_LABEL"])),
        use_label=normalize_ascii_quotes(str(values["USE_LABEL"])),
        upper_marks=upper,
        lower_marks=lower,
        upper_verdict=upper[upper_idx],
        upper_judges=normalize_ascii_quotes(str(values["UPPER_JUDGES"])),
        lower_verdict=lower[lower_idx],
        lower_judges=normalize_ascii_quotes(str(values["LOWER_JUDGES"])),
        digest_label=normalize_ascii_quotes(str(values["DIGEST"])),
    )


def format_stage_chapter(chapter: int, full_title: str, stage_map: dict[int, str]) -> str:
    short_title = full_title.split(":", 1)[0].strip()
    stage = stage_map.get(chapter)
    if stage and stage.lower() != short_title.lower():
        return f"{stage} / {short_title}"
    return short_title


def format_utc_line(raw_utc: str) -> str:
    prefix = "In UTC the opening incident runs: "
    body = raw_utc[len(prefix) :] if raw_utc.startswith(prefix) else raw_utc
    body = strip_semicolons(body).strip()
    return body[0].upper() + body[1:] if body else body


def format_reader_rules(raw_rules: str) -> str:
    drop = {
        "A Lab box is at most 250 words.",
        "The station list is in `outline/00-book-map.md`.",
    }
    kept = [s.strip() for s in re.split(r"(?<=[.!?])\s+", raw_rules.strip()) if s.strip() not in drop]
    return " ".join(kept)


def format_chapter_list(chapters: tuple[int, ...]) -> str:
    items = [str(c) for c in chapters]
    if len(items) == 1:
        return f"Chapter {items[0]}"
    if len(items) == 2:
        return f"Chapters {items[0]} and {items[1]}"
    return "Chapters " + ", ".join(items[:-1]) + f", and {items[-1]}"


def build_header_comment(git_ref: str | None) -> str:
    if git_ref:
        return (
            f"<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md "
            f"at {git_ref}); introduces no new argument; regenerate/verify after all 21 "
            f"chapters freeze. Rebuild: python3 tools/build_appendix_e.py --git-ref {git_ref} -->"
        )
    return (
        "<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md); "
        "introduces no new argument; regenerate/verify after all 21 chapters freeze. "
        "Rebuild: python3 tools/build_appendix_e.py -->"
    )


def render_appendix(
    spine_lab: SpineLab,
    stage_map: dict[int, str],
    titles: dict[int, str],
    set_piece_chapters: tuple[int, ...],
    stations: list[Station],
    timelines: Timelines,
    git_ref: str | None,
) -> str:
    s1, s2, s3 = spine_lab.request_sentences
    lines: list[str] = [
        build_header_comment(git_ref),
        "",
        "# Appendix E: The Lab Dossier {#app-e}",
        "",
        DISCLAIMER,
        "",
        (
            "This appendix gathers the operator's request, the fixed facts, the two timelines, "
            "and all twenty-one station artifacts for order W-17 in one place. It is a reference "
            "compiled from the book's Lab specification and introduces no new argument."
        ),
        "",
        "## E.1 The Operator's Request {#app-e-1}",
        "",
        f"{spine_lab.setting} {spine_lab.opening}",
        "",
        "In Chapter 1, the operator states the request in three sentences:",
        "",
        f'1. "{s1}"',
        f'2. "{s2}"',
        f'3. "{s3}"',
        "",
        (
            "Station 1 annotates those three sentences into three testable obligations: "
            "a prediction, a notification, and a limit on authority. Later chapters expand "
            "the contract and checks without rewriting the operator's words."
        ),
        "",
        "## E.2 Fixed Facts and Boundaries {#app-e-2}",
        "",
        (
            "Every chapter inherits the same clocks, tuple rule, write boundary, and observation "
            "window for order W-17. The table below preserves all fixed facts and standing limits "
            "from the Lab specification."
        ),
        "",
    ]

    facts_rows = [
        ["Order", spine_lab.order_id],
        ["Setting", spine_lab.setting],
        ["Opening (local)", spine_lab.opening],
        ["Opening (UTC)", format_utc_line(spine_lab.opening_utc)],
        ['Meaning of "once"', spine_lab.once_rule],
        ["Clocks and zones", spine_lab.clocks],
        ["Queue and writes", spine_lab.queue],
        ["Notification sink", f"One notification sink. {spine_lab.sink}"],
        ["Legacy CSV bytes", spine_lab.legacy_csv],
        ["Observation window", spine_lab.observation],
        ["Two timelines", spine_lab.two_timelines],
    ]
    lines.extend(render_table(["Fact", "Fixed value or boundary"], facts_rows))
    lines.extend(
        [
            "",
            (
                f"No later chapter changes these fixed facts. "
                f"{format_reader_rules(spine_lab.rules)} "
                "The Lab is not closed by evidence, because it is not evidence."
            ),
            "",
            "## E.3 The Two Timelines {#app-e-3}",
            "",
            (
                "Order W-17 spans two separate histories that have no shared time scale and "
                "carry different verdicts. Figure 2-4 in Chapter 2 draws these two timelines "
                "generically with a single vertical connector for the "
                f"{timelines.digest_label}. Figure 7-2 in Chapter 7 places constructed "
                "Contract W-17 on one page with each line tied to its check and named holder, "
                "keeping the build-time authority grant separate from runtime delivery events."
            ),
            "",
        ]
    )

    timeline_rows = [
        [
            f"Upper line: {timelines.build_label}",
            ", ".join(timelines.upper_marks),
            timelines.upper_verdict,
            f"{timelines.upper_judges.capitalize()} (engineering history of W-17)",
        ],
        [
            "Single connector",
            f"Vertical link from {timelines.upper_marks[-1]} to {timelines.lower_marks[0]}",
            "None",
            f"The {timelines.digest_label} (only join between the two lines)",
        ],
        [
            f'Lower line: running the service (Figure 2-4 label: "{timelines.use_label}")',
            ", ".join(timelines.lower_marks),
            timelines.lower_verdict,
            f"{timelines.lower_judges.capitalize()} (operator's running service)",
        ],
    ]
    lines.extend(
        render_table(
            ["Timeline", "Marks (in order)", "Verdict mark", "What it judges"],
            timeline_rows,
        )
    )
    lines.extend(
        [
            "",
            (
                "A revision passes or fails on the upper line through its receipt. A deployed "
                "release passes or fails on the lower line through its fourteen-night "
                "observation record. No spoken request on the lower line widens a credential "
                "grant or deploys a revision from the upper line."
            ),
            "",
            "## E.4 Twenty-One Station Artifacts (Chapters 1 to 21) {#app-e-4}",
            "",
            (
                "Each chapter visits order W-17 once, starting where the prior station stopped "
                "and closing on its named artifact. All counts inside the stations (including "
                "the seven workplan leaves, the fourteen nightly cycles, and the fourteen eval "
                "cases) are constructed and illustrative."
            ),
            "",
        ]
    )

    station_rows = [
        [
            str(st.chapter),
            format_stage_chapter(st.chapter, titles[st.chapter], stage_map),
            st.what_happens,
            st.artifact,
        ]
        for st in stations
    ]
    lines.extend(
        render_table(
            ["Ch", "Stage / Chapter", "What happens to W-17", "Primary artifact"],
            station_rows,
            alignments=["right", "left", "left", "left"],
        )
    )
    lines.extend(
        [
            "",
            "## E.5 Station Notes and Set-Piece Markers {#app-e-5}",
            "",
            (
                f"{format_chapter_list(set_piece_chapters)} carry the spine's three set pieces, "
                "each built strictly from the fixed facts in Section E.2:"
            ),
            "",
            f"1. {spine_lab.set_pieces[0]}",
            f"2. {spine_lab.set_pieces[1]}",
            f"3. {spine_lab.set_pieces[2]}",
            "",
            (
                "**Provisional status and regeneration.** This Wave 5 dossier is generated "
                "deterministically from `docs/02-spine.md`, `cards/lab-w17.md`, "
                "`cards/lab-station-01.md` through `cards/lab-station-21.md`, and "
                "`outline/00-book-map.md`. After Wave 6 freezes all twenty-one "
                "`chNN.handoff.md` files and updates `records/lab-state.md`, regenerate and "
                "verify this appendix against the frozen chapter records so every artifact "
                "label, station summary, and exhibit reference matches the print interior."
            ),
            "",
        ]
    )
    return "\n".join(lines)


def validate_output(markdown: str, station_count: int) -> None:
    if station_count != 21:
        raise ValueError(f"Expected 21 stations, got {station_count}.")
    lines = markdown.splitlines()
    if not lines or not (lines[0].startswith("<!-- Provisional Wave 5 draft ") and lines[0].endswith("-->")):
        raise ValueError("Line 1 must carry the provisional Wave 5 HTML comment.")
    body = "\n".join(lines[1:])
    if "\u2014" in markdown:
        raise ValueError("Generated output contains an em dash.")
    if re.search(r"(?<!-)---(?!-)", markdown):
        raise ValueError("Generated output contains a triple hyphen.")
    if " -- " in markdown:
        raise ValueError("Generated output contains a spaced double hyphen.")
    if ";" in body:
        raise ValueError("Generated body contains a semicolon.")
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = split_pipe_row(stripped)
        if is_separator_row(cells):
            for cell in cells:
                if cell.count("-") < 4:
                    raise ValueError(
                        f"Line {lineno}: table separator cell has fewer than 4 dashes: {cell!r}"
                    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    default_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Build Appendix E (The Lab Dossier) deterministically from repo sources."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Path to the last-commit/ directory (default: parent of tools/).",
    )
    parser.add_argument(
        "--git-ref",
        type=str,
        default=None,
        help="Optional Git revision to read sources from via git show.",
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Optional Git repository directory used with --git-ref (default: --root).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output Markdown file path (default: <root>/draft/appendices/appendix-e-lab-dossier.md).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    out_path = args.out if args.out is not None else root / DEFAULT_REL_OUT

    reader = SourceReader(root=root, git_ref=args.git_ref, repo=args.repo)
    verify_supporting_sources(reader)
    spine_text = reader.read_text(SPINE_PATH)
    spine_lab = parse_spine_lab(spine_text)
    stage_map = parse_stage_map(spine_text)
    titles, set_piece_chapters = parse_book_map(reader.read_text(BOOK_MAP_PATH))
    stations = parse_station_cards(reader)
    timelines = parse_two_timelines(reader)

    rendered = render_appendix(
        spine_lab=spine_lab,
        stage_map=stage_map,
        titles=titles,
        set_piece_chapters=set_piece_chapters,
        stations=stations,
        timelines=timelines,
        git_ref=args.git_ref,
    )
    validate_output(rendered, len(stations))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(rendered.encode("utf-8"))
    print(f"Wrote {out_path} ({len(stations)} stations, {len(rendered.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
