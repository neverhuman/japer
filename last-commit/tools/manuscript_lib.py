"""Shared parsing for the manuscript: outline contracts, draft atoms, assembled chapters.

The drafting atom is one section file (docs/04-format.md). Prose lives in
draft/<part>/<chapter>/, one file per outline section, plus 00-opening.md and
zz-closers.md. tools/assemble.py joins the atoms into manuscript/chNN-<slug>.md,
which is a build product. tools/verify_manuscript.py reads the assembled text.

This module reads docs/, outline/ and cards/. It never writes them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUTLINE = ROOT / "outline"
DRAFT = ROOT / "draft"
MANUSCRIPT = ROOT / "manuscript"
RECORDS = ROOT / "records"
EVIDENCE = ROOT / "evidence"
FIGURES = ROOT / "figures"
DOCS = ROOT / "docs"
CARDS = ROOT / "cards"

LEDGER_REVISION = "10 December 2026"

# Fixed box labels (docs/04-format.md, Boxes). The bold label opens the blockquote.
BOX_LABELS: dict[str, str] = {
    "The Lab (constructed).": "lab",
    "Engine Room.": "engine",
    "Thesis.": "thesis",
    "Questions to Ask.": "questions",
    "Run the Numbers.": "numbers",
    "Failure File.": "failure",
    "My Advice.": "advice",
    "From the Floor.": "floor",
    "Asset Note.": "asset",
    "Try It.": "tryit",
}
BOX_NAMES = {v: k.rstrip(".") for k, v in BOX_LABELS.items()}

CLOSERS = ["Where the Human Stays", "Open Problems", "Half-Life", "Conclusion", "Additional Resources"]
CLOSER_ANCHORS = ["human", "open", "halflife", "conclusion", "resources"]

TOKEN_RE = re.compile(
    r"\[(AUTHOR(?::[^\]\n]{0,80})?|A-\d{2}(?::[^\]\n]{0,80})?|DECISION: D-\d{2}|E-\d+[a-z]?|EXPERIMENT NOT RUN"
    r"|INTERVIEW|SCENE NEEDED|COUNSEL|VERIFY)\]"
)
COMMENT_RE = re.compile(r"<!--(.*?)-->", re.S)
CITE_RE = re.compile(r"\[[^\[\]]*?@[\w:.#$%&+?<>~/-]+[^\[\]]*?\]")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*(?:\{#([\w:-]+)([^}]*)\})?\s*$")
IMAGE_RE = re.compile(r"^!\[(?P<caption>.*?)\]\((?P<src>[^)\s]+)\)(?:\{(?P<attrs>[^}]*)\})?\s*$", re.S)


# --------------------------------------------------------------------------- outline


@dataclass
class SubsectionSpec:
    number: str
    title: str
    words: int


@dataclass
class SectionSpec:
    number: str
    title: str
    words: int
    slug: str
    path: Path
    subsections: list[SubsectionSpec]
    allowed_claims: str
    evidence: str
    home_concepts: list[str]

    @property
    def anchor(self) -> str:
        return "sec-" + self.number.replace(".", "-")


@dataclass
class ChapterSpec:
    number: int
    title: str
    part: str
    outline_dir: Path
    ceiling: int
    budgets: dict[str, int]
    sections: list[SectionSpec]
    fields: dict[str, str]
    meta: dict

    @property
    def slug(self) -> str:
        return self.outline_dir.name.split("-", 1)[1]

    @property
    def draft_dir(self) -> Path:
        return DRAFT / self.part / self.outline_dir.name

    @property
    def manuscript_path(self) -> Path:
        return MANUSCRIPT / f"ch{self.number:02d}-{self.slug}.md"

    @property
    def figure_dir(self) -> Path:
        return FIGURES / f"ch{self.number:02d}"

    @property
    def tag(self) -> str:
        return f"ch{self.number:02d}"


def split_front_matter(text: str) -> tuple[dict, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return yaml.safe_load(text[4:end]) or {}, text[end + 5 :]
    return {}, text


def md_fields(body: str, level: str = "## ") -> dict[str, str]:
    """Map each heading at `level` to the text under it."""
    out: dict[str, str] = {}
    current = None
    buf: list[str] = []
    for line in body.splitlines():
        if line.startswith(level) and not line.startswith(level + "#"):
            if current is not None:
                out[current] = "\n".join(buf).strip()
            current = line[len(level) :].strip()
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        out[current] = "\n".join(buf).strip()
    return out


def parse_section_file(path: Path) -> SectionSpec:
    meta, body = split_front_matter(path.read_text())
    title_line = next(line for line in body.splitlines() if line.startswith("# "))
    title = re.sub(r"^#\s+[\d.]+\s+", "", title_line).strip()
    subs: list[SubsectionSpec] = []
    lines = body.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^###\s+([\d.]+)\s+(.+?)\s*$", line)
        if m:
            words = 0
            for follow in lines[i + 1 : i + 8]:
                wm = re.match(r"^-\s+words:\s*(\d+)", follow)
                if wm:
                    words = int(wm.group(1))
                    break
            subs.append(SubsectionSpec(m.group(1), m.group(2), words))
    fields = md_fields(body)
    return SectionSpec(
        number=str(meta["section"]),
        title=title,
        words=int(meta.get("words", 0)),
        slug=str(meta.get("slug", "")),
        path=path,
        subsections=subs,
        allowed_claims=fields.get("Allowed claims", ""),
        evidence=fields.get("Evidence to load", ""),
        home_concepts=list(meta.get("home_concepts") or []),
    )


def find_chapter_dir(number: int) -> Path:
    hits = sorted(OUTLINE.glob(f"part-*/ch{number:02d}-*"))
    if len(hits) != 1:
        raise SystemExit(f"chapter {number}: expected one outline directory, found {hits}")
    return hits[0]


def pack_inputs(ch: "ChapterSpec") -> list[Path]:
    """Every file an evidence pack is generated from. A change to any of them makes the pack stale."""
    files = [ROOT / "experiments" / "RESULTS_SUMMARY.md", DOCS / "05-evidence-ledger.md", DOCS / "02-spine.md", DOCS / "07-experiments.md", DOCS / "10-decisions.md",
             EVIDENCE / "ledger-additions.md", EVIDENCE / "reverification.md", EVIDENCE / "cohort-tally.md"]
    files += sorted(ch.outline_dir.glob("*.md"))
    files += sorted(EVIDENCE.glob("references*.yaml"))
    return [f for f in files if f.exists()]


def inputs_digest(files: list[Path]) -> str:
    import hashlib

    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(ROOT)).encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()[:16]


PACK_STAMP_RE = re.compile(r"<!-- inputs: ([0-9a-f]{16}) -->")


def pack_is_stale(ch: "ChapterSpec") -> bool | None:
    """True if records/chNN.evidence.md was generated from different inputs; None if there is no pack."""
    pack = RECORDS / f"ch{ch.number:02d}.evidence.md"
    if not pack.exists():
        return None
    m = PACK_STAMP_RE.search(pack.read_text())
    return not m or m.group(1) != inputs_digest(pack_inputs(ch))


def load_chapter(number: int) -> ChapterSpec:
    d = find_chapter_dir(number)
    meta, body = split_front_matter((d / "00-chapter.md").read_text())
    sections = [parse_section_file(p) for p in sorted(d.glob("s[0-9][0-9]-*.md"))]
    budgets = {k[len("budget_") :]: int(v) for k, v in meta.items() if k.startswith("budget_")}
    return ChapterSpec(
        number=number,
        title=str(meta["title"]),
        part=str(meta["part"]),
        outline_dir=d,
        ceiling=int(meta["words_ceiling"]),
        budgets=budgets,
        sections=sections,
        fields=md_fields(body),
        meta=meta,
    )


def chapter_numbers() -> list[int]:
    return sorted(int(p.name[2:4]) for p in OUTLINE.glob("part-*/ch[0-9][0-9]-*"))


# --------------------------------------------------------------------------- draft atoms and assembly


def atom_paths(ch: ChapterSpec) -> list[Path]:
    d = ch.draft_dir
    if not d.exists():
        return []
    return sorted(p for p in d.glob("*.md") if not p.name.startswith("_"))


def assemble_text(ch: ChapterSpec, status: str = "drafted") -> str:
    atoms = atom_paths(ch)
    stage = ch.fields.get("Meta", "").split("·")[0].replace("stage:", "").strip()
    fm = {
        "chapter": ch.number,
        "title": ch.title,
        "part": ch.part,
        "stage": stage,
        "words_ceiling": ch.ceiling,
        "draft": "S" if "draft: S" in ch.fields.get("Meta", "") else "C",
        "status": status,
        "ledger_revision": LEDGER_REVISION,
    }
    head = "---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n\n"
    rel = ch.draft_dir.relative_to(ROOT)
    head += f"<!-- Generated by tools/assemble.py from {rel}/. Do not edit this file. Edit the atoms. -->\n\n"
    head += f"# {ch.title} {{#ch-{ch.number}}}\n\n"
    parts = []
    for p in atoms:
        t = p.read_text().strip("\n")
        parts.append(t)
    return head + "\n\n".join(parts) + "\n"


# --------------------------------------------------------------------------- manuscript parse


@dataclass
class Block:
    kind: str  # heading, para, box, table, caption, figure, code, list, comment, footnote
    text: str
    line: int
    level: int = 0
    anchor: str = ""
    box: str = ""
    section: str = ""  # anchor of the enclosing A-head ("" for the opening)
    subsection: str = ""
    attrs: str = ""


def parse_blocks(text: str) -> list[Block]:
    _, body = split_front_matter(text)
    lines = body.split("\n")
    blocks: list[Block] = []
    i = 0
    n = len(lines)
    section = ""
    subsection = ""

    def starts_block(s: str) -> bool:
        return bool(
            s.startswith(("#", ">", "|", "```", "![", "Table:", "[^"))
            or re.match(r"^\s*([-*+]|\d+\.)\s", s)
            or re.match(r"^:\s", s)
        )

    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        start = i + 1
        if line.startswith("```"):
            j = i + 1
            while j < n and not lines[j].startswith("```"):
                j += 1
            blocks.append(Block("code", "\n".join(lines[i : j + 1]), start, section=section, subsection=subsection))
            i = j + 1
            continue
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            anchor = m.group(3) or ""
            if level == 2:
                section, subsection = anchor or m.group(2), ""
            elif level == 3:
                subsection = anchor or m.group(2)
            blocks.append(
                Block("heading", m.group(2).strip(), start, level=level, anchor=anchor, section=section, subsection=subsection)
            )
            i += 1
            continue
        if line.startswith(">"):
            j = i
            buf = []
            while j < n and lines[j].startswith(">"):
                buf.append(re.sub(r"^> ?", "", lines[j]))
                j += 1
            raw = "\n".join(buf)
            kind = ""
            lm = re.match(r"^\*\*(.+?)\*\*", raw.strip())
            if lm and lm.group(1).strip() in BOX_LABELS:
                kind = BOX_LABELS[lm.group(1).strip()]
            blocks.append(Block("box", raw, start, box=kind or "quote", section=section, subsection=subsection))
            i = j
            continue
        if line.startswith("|"):
            j = i
            while j < n and lines[j].startswith("|"):
                j += 1
            blocks.append(Block("table", "\n".join(lines[i:j]), start, section=section, subsection=subsection))
            i = j
            continue
        if line.startswith("Table:") or re.match(r"^:\s", line):
            j = i
            while j < n and lines[j].strip():
                j += 1
            blocks.append(Block("caption", " ".join(lines[i:j]), start, section=section, subsection=subsection))
            i = j
            continue
        if line.startswith("!["):
            j = i
            while j < n and lines[j].strip():
                j += 1
            blocks.append(Block("figure", "\n".join(lines[i:j]), start, section=section, subsection=subsection))
            i = j
            continue
        if line.startswith("[^"):
            j = i + 1
            while j < n and (lines[j].startswith("    ") or (lines[j].strip() and not starts_block(lines[j]))):
                j += 1
            blocks.append(Block("footnote", "\n".join(lines[i:j]), start, section=section, subsection=subsection))
            i = j
            continue
        if re.match(r"^\s*([-*+]|\d+\.)\s", line):
            j = i
            while j < n and lines[j].strip() and (
                re.match(r"^\s*([-*+]|\d+\.)\s", lines[j]) or lines[j].startswith((" ", "\t"))
            ):
                j += 1
            blocks.append(Block("list", "\n".join(lines[i:j]), start, section=section, subsection=subsection))
            i = j
            continue
        stripped = line.strip()
        if stripped.startswith("<!--") and stripped.endswith("-->") and COMMENT_RE.sub("", stripped).strip() == "":
            blocks.append(Block("comment", stripped, start, section=section, subsection=subsection))
            i += 1
            continue
        if stripped.startswith("<!--") and "-->" not in stripped:
            # A comment that spans several lines: a block only if nothing but the comment is in it.
            j = i + 1
            while j < n and "-->" not in lines[j]:
                j += 1
            joined = "\n".join(lines[i : j + 1])
            if j < n and COMMENT_RE.sub("", joined).strip() == "":
                blocks.append(Block("comment", joined.strip(), start, section=section, subsection=subsection))
                i = j + 1
                continue
        j = i
        while j < n and lines[j].strip() and (j == i or not starts_block(lines[j])):
            j += 1
        blocks.append(Block("para", "\n".join(lines[i:j]), start, section=section, subsection=subsection))
        i = j
    return blocks


def list_items(text: str) -> list[str]:
    items: list[str] = []
    for line in text.split("\n"):
        m = re.match(r"^\s*(?:[-*+]|\d+\.)\s+(.*)$", line)
        if m:
            items.append(m.group(1))
        elif items:
            items[-1] += " " + line.strip()
    return items


def box_body(raw: str) -> str:
    """Box text without its fixed label."""
    return re.sub(r"^\s*\*\*(.+?)\*\*", lambda m: "" if m.group(1).strip() in BOX_LABELS else m.group(0), raw, count=1)


# --------------------------------------------------------------------------- text measures


def plain(text: str, keep_comments: bool = False) -> str:
    """Strip markup that the word count ignores: traces, notes, anchors, link targets, emphasis."""
    t = text if keep_comments else COMMENT_RE.sub(" ", text)
    t = CITE_RE.sub(" ", t)
    t = re.sub(r"\^\[[^\]]*\]", " ", t)  # inline footnotes
    t = re.sub(r"\[\^[^\]]+\]", " ", t)  # footnote references
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\((#[^)]*|https?://[^)]*)\)", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\{[^}]*\}", r"\1", t)  # bracketed spans
    t = re.sub(r"\{#[^}]*\}", " ", t)
    t = re.sub(r"\*([^*]+)\*\{\.def\}", r"\1", t)  # glossary mark *term*{.def} (docs/04-format.md)
    t = re.sub(r"[*`]", "", t)
    # Emphasis underscores go; underscores inside a word stay, so snake_case identifiers survive
    # (the Lab's tuple fields, and names joined by underscores that L11 must still see).
    t = re.sub(r"(?<![A-Za-z0-9])_+|_+(?![A-Za-z0-9])", "", t)
    return t


WORD_RE = re.compile(r"[^\s|>#]+")


def words(text: str) -> list[str]:
    return [w for w in WORD_RE.findall(plain(text)) if re.search(r"[A-Za-z0-9]", w)]


def count_words(text: str) -> int:
    return len(words(text))


# Matched against the whole last token before a full stop, never as a suffix: "final." does not end
# a sentence on "al.", and "stop." is not "p.".
ABBREV = frozenset({
    "e.g.", "i.e.", "etc.", "vs.", "Dr.", "Mr.", "Ms.", "Mrs.", "No.", "U.S.", "a.m.", "p.m.", "Inc.", "Jr.",
    "St.", "Fig.", "Figs.", "cf.", "al.", "p.", "pp.", "Ch.", "Chs.", "Sec.", "vol.", "Vol.", "ed.", "eds.",
    "approx.", "ca.", "n.", "nn.", "ch.", "chs.", "sec.", "fig.", "figs.", "no.", "nos.", "Nos.",
})
BOUNDARY_RE = re.compile(r"[.?!][\"”’)\]]*(?:\s*<!--.*?-->)*\s+(?=[\[\"“‘(*_]*[A-Z0-9])", re.S)


def sentences(text: str) -> list[str]:
    """Split prose into sentences. A trace that follows a sentence stays with it."""
    t = re.sub(r"\s*\n\s*", " ", text.strip())
    out: list[str] = []
    start = 0
    for m in BOUNDARY_RE.finditer(t):
        cut = m.end()
        before = t[start : m.start() + 1]
        last = before.split()[-1].lstrip("([{\"'“‘*_") if before.split() else ""
        if last in ABBREV or re.search(r"(?:^|\s)[A-Z]\.$", before):
            continue
        out.append(t[start:cut].strip())
        start = cut
    tail = t[start:].strip()
    if tail:
        out.append(tail)
    return [s for s in out if re.search(r"[A-Za-z0-9]", plain(s))]


def traces(sentence: str) -> list[str]:
    ids: list[str] = []
    for c in COMMENT_RE.findall(sentence):
        c = c.strip()
        if c.lower().startswith(("index:", "note:", "todo:")):
            continue
        ids.extend(x.strip(",;") for x in c.split())
    return [x for x in ids if x]
