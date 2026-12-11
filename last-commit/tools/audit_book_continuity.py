#!/usr/bin/env python3
"""Stdlib-only Wave 6 whole-book continuity auditor for *The Last Commit*.

Reads draft chapter atoms either from local draft directories (``--draft-dir``)
or directly from Git refs without checking out or writing files
(``--git-chapters ref:csv``), validates spine and outline metadata from
``--root`` or ``--spine-ref``, and reports nine continuity/print checks across
the selected chapters.

Exit codes:
  0  audit completed (or ``--strict`` passed with zero error-severity findings)
  1  ``--strict`` set and at least one error-severity finding was emitted
  2  invalid CLI usage, missing chapter/ref, or Git/I/O error
"""

from __future__ import annotations

import argparse
import bisect
import io
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

DEFAULT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_VALID_CHAPTERS = tuple(range(1, 22))
COHORT_CHAPTER = 10
COHORT_WINDOW_CHARS = 300
CHAPTER_REF_WARN_LIMIT = 5
MAX_SHARED_8GRAMS = 30
MAX_SNIPPET_CHARS = 110
MAX_STDOUT_FINDINGS_PER_CHECK = 40
KDP_CODE_SPAN_MIN = 48
KDP_BARE_URL_MIN = 55
KDP_MIN_TABLE_DASHES = 4
KDP_MAX_TABLE_ROWS = 12
NGRAM_SIZE = 8

ATOM_FILE_RE = re.compile(r"^(?:00-opening|s\d{2}-[^/]+|zz-closers)\.md$")
PART_DIR_RE = re.compile(r"^part-\d{2}-[^/]+$")
CHAPTER_DIR_RE = re.compile(r"^ch(\d{2})-(.+)$")
FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*(?:\{#([\w:-]+)[^}]*\})?\s*$")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s")
CITE_RE = re.compile(r"\[[^\[\]]*?@[\w:.#$%&+?<>~/-]+[^\[\]]*?\]")
INLINE_CODE_RE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)")
DEF_TERM_RE = re.compile(r"\*([^*\n]+?)\*\{\.def\}")
WORD_RE = re.compile(r"[^\s|>#]+")
ALPHA_WORD_RE = re.compile(r"[a-z]+")
CHAPTER_REF_RE = re.compile(r"\bChapter\s+(\d+)\b")
SECTION_REF_RE = re.compile(r"\bSection\s+(\d+)\.(\d+)(?:\.\d+)?\b")
COHORT_351_RE = re.compile(r"\b351\b")
COHORT_PARTNER_RE = re.compile(r"\b(?:216|223|96\.8|96\.9)\b")
COHORT_LABELS_RE = re.compile(r"\bjudged\s+task\s+labels\b", re.I)
ONE_MX_RE = re.compile(r"\b1Mx\b")
BARE_URL_RE = re.compile(r"https?://[^\s<>\"'\]]+")
EM_DASH = "\u2014"
BOLD_SUBLABEL_RE = re.compile(r"^\*\*[A-Z][^*]{1,40}\.\*\*")
SENTENCE_END_RE = re.compile(r"[.?!][\"'\u201d\u2019)\]]*(?:\s+|$)")

# D-24 raw vendor/model version families scanned outside citations and URLs.
MODEL_VERSION_RE = re.compile(
    r"(?<![A-Za-z0-9])(?:"
    r"gpt-[45](?:[._-]?[a-z0-9]+)*"
    r"|claude-[34](?:[._-]?[a-z0-9]+)*"
    r"|gemini-[123](?:[._-]?[a-z0-9]+)*"
    r"|grok-[234](?:[._-]?[a-z0-9]+)*"
    r"|(?:sonnet|opus|haiku|deepseek|llama)-[a-z0-9]+(?:[._-][a-z0-9]+)*"
    r"|o[13]-[a-z0-9]+(?:[._-][a-z0-9]+)*"
    r"|chatgpt"
    r")(?![A-Za-z0-9])",
    re.I,
)

OPEN_TOKEN_SPECS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("A-nn", re.compile(r"\[A-\d{2}(?::[^\]\n]{0,120})?\](?!\()")),
    ("AUTHOR", re.compile(r"\[AUTHOR(?:[^A-Za-z0-9\]][^\]\n]{0,120})?\](?!\()")),
    ("COUNSEL", re.compile(r"\[COUNSEL(?:[^A-Za-z0-9\]][^\]\n]{0,120})?\](?!\()")),
    ("EXPERIMENT NOT RUN", re.compile(r"\[EXPERIMENT NOT RUN(?:[^A-Za-z0-9\]][^\]\n]{0,120})?\](?!\()")),
    ("E-n", re.compile(r"\[E-\d+[a-z]?(?::[^\]\n]{0,120})?\](?!\()")),
    ("INTERVIEW", re.compile(r"\[INTERVIEW(?:[^A-Za-z0-9\]][^\]\n]{0,120})?\](?!\()")),
    ("SCENE NEEDED", re.compile(r"\[SCENE NEEDED(?:[^A-Za-z0-9\]][^\]\n]{0,120})?\](?!\()")),
    ("DECISION: D-nn", re.compile(r"\[DECISION:\s*D-\d{2}(?:[^\]\n]{0,120})?\](?!\()")),
    ("VERIFY", re.compile(r"\[VERIFY(?:[^A-Za-z0-9\]][^\]\n]{0,120})?\](?!\()")),
)
OPEN_TOKEN_TYPES: tuple[str, ...] = tuple(name for name, _ in OPEN_TOKEN_SPECS)


class AuditError(RuntimeError):
    """Raised on CLI syntax errors, missing Git objects, or unreadable inputs."""


@dataclass
class Atom:
    name: str
    text: str


@dataclass
class ChapterData:
    number: int
    slug: str
    source: str
    atoms: list[Atom]


@dataclass
class Block:
    atom: str
    kind: str  # heading, code, box, table, caption, figure, footnote, list, para
    text: str  # comment-stripped lines joined by '\n'
    raw_text: str  # original lines (with HTML comments) joined by '\n'
    start_line: int  # 1-based inclusive file line number
    end_line: int  # 1-based inclusive file line number
    level: int = 0
    is_thesis_box: bool = False


@dataclass
class SpineMetadata:
    source: str
    spine_text: str
    spine_terms: list[tuple[str, str]]  # (display, normalized)
    t10_thesis: str
    t10_home: int
    valid_chapters: set[int]
    chapter_titles: dict[int, str]
    chapter_ceilings: dict[int, int]
    outline_sections: dict[int, set[str]]


@dataclass
class Finding:
    check: str
    severity: str  # "error" or "warn"
    chapter: int
    location: str
    message: str
    snippet: str = ""


# --------------------------------------------------------------------------- text utilities


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def cap_snippet(text: str, limit: int = MAX_SNIPPET_CHARS) -> str:
    compact = normalize_ws(text)
    if len(compact) <= limit:
        return compact
    return compact[: max(0, limit - 3)].rstrip() + "..."


def normalize_term(raw: str) -> str:
    return normalize_ws(raw).strip(".,;:!?\"'\u201c\u201d\u2018\u2019").lower()


def strip_front_matter(text: str) -> tuple[str, int]:
    """Drop leading YAML front matter and return ``(body, first_body_line_no)``."""
    norm = text.replace("\r\n", "\n").replace("\r", "\n")
    if norm.startswith("---\n"):
        lines = norm.split("\n")
        for idx in range(1, len(lines)):
            if lines[idx] == "---":
                return "\n".join(lines[idx + 1 :]), idx + 2
    return norm, 1


def strip_html_comments_outside_fences(text: str) -> str:
    """Strip ``<!-- ... -->`` outside fenced code blocks while preserving line numbers."""
    lines = text.split("\n")
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_flags: list[bool] = []
    for line in lines:
        fm = FENCE_RE.match(line)
        if not in_fence and fm:
            in_fence = True
            fence_char = fm.group(1)[0]
            fence_len = len(fm.group(1))
            fence_flags.append(True)
            continue
        if in_fence:
            fence_flags.append(True)
            stripped = line.lstrip()
            if stripped.startswith(fence_char * fence_len) and stripped.strip(fence_char).strip() == "":
                in_fence = False
            continue
        fence_flags.append(False)

    out_lines: list[str] = []
    idx = 0
    total = len(lines)
    while idx < total:
        if fence_flags[idx]:
            out_lines.append(lines[idx])
            idx += 1
            continue
        start = idx
        while idx < total and not fence_flags[idx]:
            idx += 1
        chunk = "\n".join(lines[start:idx])
        cleaned = re.sub(
            r"<!--.*?-->",
            lambda m: "\n" * m.group(0).count("\n") if "\n" in m.group(0) else " ",
            chunk,
            flags=re.S,
        )
        out_lines.extend(cleaned.split("\n"))
    return "\n".join(out_lines)


def strip_inline_notes(text: str) -> str:
    """Remove Pandoc inline notes ``^[...]`` with balanced brackets, preserving newlines."""
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "^" and i + 1 < n and text[i + 1] == "[":
            depth = 1
            j = i + 2
            newlines = 0
            while j < n and depth > 0:
                ch = text[j]
                if ch == "\\":
                    j += 2
                    continue
                if ch == "\n":
                    newlines += 1
                elif ch == "[":
                    depth += 1
                elif ch == "]":
                    depth -= 1
                j += 1
            if depth == 0:
                out.append("\n" * newlines if newlines else " ")
                i = j
                continue
        out.append(text[i])
        i += 1
    return "".join(out)


def mask_inline_code(text: str) -> str:
    """Replace inline backtick spans with spaces of identical newline-free length."""
    return INLINE_CODE_RE.sub(lambda m: " " * len(m.group(0)), text)


def mask_urls_and_citations(text: str) -> str:
    """Drop citation brackets, markdown link/image URL targets, and bare URLs."""
    t = CITE_RE.sub(lambda m: "\n" * m.group(0).count("\n") or " ", text)
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\((?:https?://|mailto:|#)[^)]*\)", r"\1", t)
    t = BARE_URL_RE.sub(" ", t)
    return t


def plain_text(text: str) -> str:
    """Convert comment-stripped Pandoc markdown into plain words for counting/shingling."""
    t = CITE_RE.sub(" ", text)
    t = strip_inline_notes(t)
    t = re.sub(r"\[\^[^\]]+\]", " ", t)
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)(?:\{[^}]*\})?", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\((?:#[^)]*|https?://[^)]*|mailto:[^)]*)\)", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\{[^}]*\}", r"\1", t)
    t = re.sub(r"\{#[^}]*\}", " ", t)
    t = DEF_TERM_RE.sub(r"\1", t)
    t = re.sub(r"[*`]", "", t)
    t = re.sub(r"(?<![A-Za-z0-9])_+|_+(?![A-Za-z0-9])", "", t)
    return t


def count_plain_words(text: str) -> int:
    return sum(1 for tok in WORD_RE.findall(plain_text(text)) if re.search(r"[A-Za-z0-9]", tok))


def alpha_tokens(text: str) -> list[str]:
    return ALPHA_WORD_RE.findall(plain_text(text).lower())


def ngrams(tokens: list[str], size: int = NGRAM_SIZE) -> Iterable[tuple[str, ...]]:
    if len(tokens) < size:
        return
    for i in range(len(tokens) - size + 1):
        yield tuple(tokens[i : i + size])


def _starts_block(line: str) -> bool:
    return bool(
        line.startswith(("#", ">", "|", "![", "Table:", "[^"))
        or FENCE_RE.match(line)
        or LIST_ITEM_RE.match(line)
        or line.startswith(": ")
    )


def parse_atom_blocks(atom: Atom) -> tuple[list[Block], list[str], int]:
    """Parse an atom into markdown blocks keeping original 1-based file line numbers."""
    raw_body, base_line = strip_front_matter(atom.text)
    clean_body = strip_html_comments_outside_fences(raw_body)
    raw_lines = raw_body.split("\n")
    clean_lines = clean_body.split("\n")
    blocks: list[Block] = []
    i = 0
    total = len(clean_lines)

    while i < total:
        line = clean_lines[i]
        if not line.strip():
            i += 1
            continue
        start = i
        fm = FENCE_RE.match(line)
        if fm:
            fchar = fm.group(1)[0]
            flen = len(fm.group(1))
            j = i + 1
            while j < total:
                stripped = clean_lines[j].lstrip()
                if stripped.startswith(fchar * flen) and stripped.strip(fchar).strip() == "":
                    j += 1
                    break
                j += 1
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="code",
                    text="\n".join(clean_lines[start:j]),
                    raw_text="\n".join(raw_lines[start:j]),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                )
            )
            i = j
            continue

        hm = HEADING_RE.match(line)
        if hm:
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="heading",
                    text=hm.group(2).strip(),
                    raw_text=raw_lines[i],
                    start_line=base_line + i,
                    end_line=base_line + i,
                    level=len(hm.group(1)),
                )
            )
            i += 1
            continue

        if line.startswith(">"):
            j = i
            unquoted_clean: list[str] = []
            unquoted_raw: list[str] = []
            while j < total and clean_lines[j].startswith(">"):
                unquoted_clean.append(re.sub(r"^> ?", "", clean_lines[j]))
                unquoted_raw.append(re.sub(r"^> ?", "", raw_lines[j]))
                j += 1
            joined_clean = "\n".join(unquoted_clean)
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="box",
                    text=joined_clean,
                    raw_text="\n".join(unquoted_raw),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                    is_thesis_box=joined_clean.lstrip().startswith("**Thesis.**"),
                )
            )
            i = j
            continue

        if line.lstrip().startswith("|"):
            j = i
            while j < total and clean_lines[j].lstrip().startswith("|"):
                j += 1
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="table",
                    text="\n".join(clean_lines[start:j]),
                    raw_text="\n".join(raw_lines[start:j]),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                )
            )
            i = j
            continue

        if line.startswith("Table:") or line.startswith(": "):
            j = i
            while j < total and clean_lines[j].strip():
                j += 1
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="caption",
                    text="\n".join(clean_lines[start:j]),
                    raw_text="\n".join(raw_lines[start:j]),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                )
            )
            i = j
            continue

        if line.startswith("!["):
            j = i
            while j < total and clean_lines[j].strip():
                j += 1
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="figure",
                    text="\n".join(clean_lines[start:j]),
                    raw_text="\n".join(raw_lines[start:j]),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                )
            )
            i = j
            continue

        if re.match(r"^\[\^[^\]]+\]:", line):
            j = i + 1
            while j < total:
                nxt = clean_lines[j]
                if nxt.startswith(("    ", "\t")):
                    j += 1
                elif not nxt.strip():
                    if j + 1 < total and clean_lines[j + 1].startswith(("    ", "\t")):
                        j += 1
                    else:
                        break
                elif not _starts_block(nxt):
                    j += 1
                else:
                    break
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="footnote",
                    text="\n".join(clean_lines[start:j]),
                    raw_text="\n".join(raw_lines[start:j]),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                )
            )
            i = j
            continue

        if LIST_ITEM_RE.match(line):
            j = i
            while j < total and clean_lines[j].strip() and (
                LIST_ITEM_RE.match(clean_lines[j]) or clean_lines[j].startswith((" ", "\t"))
            ):
                j += 1
            blocks.append(
                Block(
                    atom=atom.name,
                    kind="list",
                    text="\n".join(clean_lines[start:j]),
                    raw_text="\n".join(raw_lines[start:j]),
                    start_line=base_line + start,
                    end_line=base_line + j - 1,
                )
            )
            i = j
            continue

        j = i + 1
        while j < total and clean_lines[j].strip() and not _starts_block(clean_lines[j]):
            j += 1
        blocks.append(
            Block(
                atom=atom.name,
                kind="para",
                text="\n".join(clean_lines[start:j]),
                raw_text="\n".join(raw_lines[start:j]),
                start_line=base_line + start,
                end_line=base_line + j - 1,
            )
        )
        i = j

    return blocks, clean_lines, base_line


# --------------------------------------------------------------------------- git and input loading


def parse_chapter_csv(spec: str) -> list[int]:
    """Parse ``2,3,4`` or ``1-21`` or ``2-5,7`` into sorted unique positive ints."""
    out: set[int] = set()
    for part in spec.split(","):
        item = part.strip()
        if not item:
            continue
        if "-" in item:
            lo_s, sep, hi_s = item.partition("-")
            if "-" in hi_s or not lo_s.strip().isdigit() or not hi_s.strip().isdigit():
                raise AuditError(f"invalid chapter range: {item!r}")
            lo, hi = int(lo_s), int(hi_s)
            if lo < 1 or hi < lo:
                raise AuditError(f"invalid chapter range: {item!r}")
            out.update(range(lo, hi + 1))
        else:
            if not item.isdigit() or int(item) < 1:
                raise AuditError(f"invalid chapter number: {item!r}")
            out.add(int(item))
    if not out:
        raise AuditError(f"empty chapter list: {spec!r}")
    return sorted(out)


def parse_git_chapters_arg(spec: str) -> tuple[str, list[int]]:
    ref, sep, csv_part = spec.rpartition(":")
    if sep != ":" or not ref.strip() or not csv_part.strip():
        raise AuditError(f"--git-chapters expects <ref:csv>, got {spec!r}")
    return ref.strip(), parse_chapter_csv(csv_part)


def detect_repo(root: Path, explicit_repo: Path | None) -> Path:
    if explicit_repo is not None:
        return explicit_repo.resolve()
    probe = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if probe.returncode == 0 and probe.stdout.strip():
        return Path(probe.stdout.strip()).resolve()
    return root.resolve().parent


def git_ls_tree(repo: Path, ref: str, subpath: str = "") -> list[str]:
    cmd = ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "-z", ref]
    if subpath:
        cmd.extend(["--", subpath])
    proc = subprocess.run(cmd, capture_output=True, check=False)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise AuditError(f"git ls-tree failed for {ref!r}: {err}")
    return [entry.decode("utf-8", errors="replace") for entry in proc.stdout.split(b"\0") if entry]


def git_read_blobs(repo: Path, ref: str, paths: list[str]) -> dict[str, str]:
    """Read multiple UTF-8 blobs from ``ref`` in a single ``cat-file --batch`` call."""
    if not paths:
        return {}
    payload = "".join(f"{ref}:{p}\n" for p in paths).encode("utf-8")
    proc = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        input=payload,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise AuditError(f"git cat-file failed for {ref!r}: {err}")
    stream = io.BytesIO(proc.stdout)
    results: dict[str, str] = {}
    for rel_path in paths:
        header = stream.readline()
        if not header:
            raise AuditError(f"unexpected EOF from git cat-file for {ref}:{rel_path}")
        parts = header.rstrip(b"\r\n").split(b" ")
        if len(parts) < 3 or parts[1] == b"missing":
            raise AuditError(f"missing git object: {ref}:{rel_path}")
        size = int(parts[2])
        raw = stream.read(size)
        stream.read(1)  # trailing LF
        results[rel_path] = raw.decode("utf-8", errors="replace")
    return results


def git_prefix_for(repo: Path, ref: str, root: Path, probe_dir: str) -> str:
    """Resolve the repository-relative prefix holding ``last-commit`` files."""
    candidates: list[str] = []
    try:
        rel = root.resolve().relative_to(repo.resolve()).as_posix()
        candidates.append("" if rel == "." else rel.strip("/"))
    except ValueError:
        pass
    for fallback in ("last-commit", ""):
        if fallback not in candidates:
            candidates.append(fallback)
    for prefix in candidates:
        sub = f"{prefix}/{probe_dir}" if prefix else probe_dir
        if git_ls_tree(repo, ref, sub):
            return prefix
    return candidates[0]


def load_chapters_from_git(
    repo: Path,
    ref: str,
    requested: list[int],
    root: Path,
    chapter_filter: set[int] | None,
) -> dict[int, ChapterData]:
    wanted = {n for n in requested if chapter_filter is None or n in chapter_filter}
    if not wanted:
        return {}
    prefix = git_prefix_for(repo, ref, root, "draft")
    draft_sub = f"{prefix}/draft" if prefix else "draft"
    all_paths = git_ls_tree(repo, ref, draft_sub)
    grouped: dict[int, tuple[str, list[tuple[str, str]]]] = {}
    strip_head = f"{draft_sub}/"
    for rel_path in all_paths:
        if not rel_path.startswith(strip_head):
            continue
        tail = rel_path[len(strip_head) :].split("/")
        if len(tail) != 3:
            continue
        part_name, ch_dir, filename = tail
        if not PART_DIR_RE.match(part_name) or not ATOM_FILE_RE.match(filename):
            continue
        cm = CHAPTER_DIR_RE.match(ch_dir)
        if not cm:
            continue
        ch_num = int(cm.group(1))
        if ch_num not in wanted:
            continue
        slug = cm.group(2)
        grouped.setdefault(ch_num, (slug, []))[1].append((filename, rel_path))

    missing = sorted(wanted - set(grouped))
    if missing:
        raise AuditError(f"git ref {ref!r} has no draft atoms for chapter(s): {', '.join(map(str, missing))}")

    blob_paths = [rel_path for _, items in grouped.values() for _, rel_path in items]
    blobs = git_read_blobs(repo, ref, blob_paths)
    out: dict[int, ChapterData] = {}
    for ch_num in sorted(grouped):
        slug, items = grouped[ch_num]
        atoms = [Atom(name=fname, text=blobs[rel_path]) for fname, rel_path in sorted(items)]
        out[ch_num] = ChapterData(number=ch_num, slug=slug, source=f"git:{ref}", atoms=atoms)
    return out


def _resolve_draft_base(path: Path) -> Path:
    resolved = path.resolve()
    if (resolved / "draft").is_dir():
        return resolved / "draft"
    if resolved.is_dir():
        return resolved
    raise AuditError(f"draft directory not found: {path}")


def load_chapters_from_dir(draft_dir: Path, chapter_filter: set[int] | None) -> dict[int, ChapterData]:
    base = _resolve_draft_base(draft_dir)
    out: dict[int, ChapterData] = {}
    for part_dir in sorted(base.iterdir()):
        if not part_dir.is_dir() or not PART_DIR_RE.match(part_dir.name):
            continue
        for ch_dir in sorted(part_dir.iterdir()):
            if not ch_dir.is_dir():
                continue
            cm = CHAPTER_DIR_RE.match(ch_dir.name)
            if not cm:
                continue
            ch_num = int(cm.group(1))
            if chapter_filter is not None and ch_num not in chapter_filter:
                continue
            files = sorted(p for p in ch_dir.iterdir() if p.is_file() and ATOM_FILE_RE.match(p.name))
            if not files:
                continue
            atoms = [Atom(name=p.name, text=p.read_text(encoding="utf-8", errors="replace")) for p in files]
            out[ch_num] = ChapterData(number=ch_num, slug=cm.group(2), source=f"dir:{base}", atoms=atoms)
    return out


def parse_spine_terms(spine_text: str) -> list[tuple[str, str]]:
    """Extract canonical terms from the ``## Definitions`` pipe table in ``02-spine.md``."""
    terms: list[tuple[str, str]] = []
    seen: set[str] = set()
    in_defs = False
    for line in spine_text.splitlines():
        if line.startswith("## "):
            if in_defs:
                break
            in_defs = line.strip().lower() == "## definitions"
            continue
        if in_defs and line.startswith("### "):
            break
        if not in_defs or not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        first = cells[0]
        if first.lower() == "term" or re.fullmatch(r"[:\-\s]+", first):
            continue
        display = re.sub(r"^\*\*(.+?)\*\*$", r"\1", first).strip()
        norm = normalize_term(display)
        if norm and norm not in seen:
            seen.add(norm)
            terms.append((display, norm))
    return terms


def parse_t10_row(spine_text: str) -> tuple[str, int]:
    """Return ``(thesis_sentence, home_chapter)`` for row ``**T-10**``."""
    for line in spine_text.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and re.sub(r"\*", "", cells[0]).strip() == "T-10":
            thesis = normalize_ws(cells[1])
            home = int(cells[4]) if cells[4].isdigit() else 3
            return thesis, home
    return "", 3


def parse_book_map(map_text: str) -> tuple[set[int], dict[int, str], dict[int, int]]:
    valid: set[int] = set()
    titles: dict[int, str] = {}
    ceilings: dict[int, int] = {}
    in_chapters = False
    for line in map_text.splitlines():
        if line.startswith("## "):
            if in_chapters:
                break
            in_chapters = line.strip().lower() == "## chapters"
            continue
        if not in_chapters or not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not cells[0].isdigit():
            continue
        ch_num = int(cells[0])
        valid.add(ch_num)
        titles[ch_num] = cells[1]
        words_raw = cells[2].replace(",", "")
        if words_raw.isdigit():
            ceilings[ch_num] = int(words_raw)
    if not valid:
        valid = set(DEFAULT_VALID_CHAPTERS)
    return valid, titles, ceilings


def parse_outline_sections_from_chapter_md(ch_num: int, text: str) -> set[str]:
    sections: set[str] = set()
    in_sections = False
    for line in text.splitlines():
        if line.startswith("## "):
            if in_sections:
                break
            in_sections = line.strip().lower() == "## sections"
            continue
        if not in_sections or not line.lstrip().startswith("|"):
            continue
        for m in re.finditer(r"\b(\d+\.\d+)\b", line):
            if int(m.group(1).split(".", 1)[0]) == ch_num:
                sections.add(m.group(1))
    return sections


def load_spine_metadata(root: Path, spine_ref: str | None, repo: Path | None) -> SpineMetadata:
    if spine_ref:
        assert repo is not None
        prefix = git_prefix_for(repo, spine_ref, root, "outline")
        spine_rel = f"{prefix}/docs/02-spine.md" if prefix else "docs/02-spine.md"
        map_rel = f"{prefix}/outline/00-book-map.md" if prefix else "outline/00-book-map.md"
        outline_sub = f"{prefix}/outline" if prefix else "outline"
        outline_paths = git_ls_tree(repo, spine_ref, outline_sub)
        strip_head = f"{outline_sub}/"

        ch_md_paths: dict[int, str] = {}
        file_sections: dict[int, set[str]] = defaultdict(set)
        for rel_path in outline_paths:
            if not rel_path.startswith(strip_head):
                continue
            tail = rel_path[len(strip_head) :].split("/")
            if len(tail) != 3:
                continue
            part_name, ch_dir, filename = tail
            if not PART_DIR_RE.match(part_name):
                continue
            cm = CHAPTER_DIR_RE.match(ch_dir)
            if not cm:
                continue
            ch_num = int(cm.group(1))
            if filename == "00-chapter.md":
                ch_md_paths[ch_num] = rel_path
            else:
                sm = re.match(r"^s(\d{2})-[^/]+\.md$", filename)
                if sm:
                    file_sections[ch_num].add(f"{ch_num}.{int(sm.group(1))}")

        to_fetch = [spine_rel, map_rel, *ch_md_paths.values()]
        blobs = git_read_blobs(repo, spine_ref, to_fetch)
        spine_text = blobs[spine_rel]
        map_text = blobs[map_rel]
        outline_sections: dict[int, set[str]] = {}
        for ch_num in sorted(set(ch_md_paths) | set(file_sections)):
            parsed = parse_outline_sections_from_chapter_md(ch_num, blobs[ch_md_paths[ch_num]]) if ch_num in ch_md_paths else set()
            outline_sections[ch_num] = parsed or file_sections.get(ch_num, set())
        source_label = f"git:{spine_ref}"
    else:
        spine_path = root / "docs" / "02-spine.md"
        map_path = root / "outline" / "00-book-map.md"
        outline_dir = root / "outline"
        spine_text = spine_path.read_text(encoding="utf-8", errors="replace") if spine_path.is_file() else ""
        map_text = map_path.read_text(encoding="utf-8", errors="replace") if map_path.is_file() else ""
        outline_sections = {}
        if outline_dir.is_dir():
            for part_dir in sorted(outline_dir.iterdir()):
                if not part_dir.is_dir() or not PART_DIR_RE.match(part_dir.name):
                    continue
                for ch_dir in sorted(part_dir.iterdir()):
                    if not ch_dir.is_dir():
                        continue
                    cm = CHAPTER_DIR_RE.match(ch_dir.name)
                    if not cm:
                        continue
                    ch_num = int(cm.group(1))
                    ch_md = ch_dir / "00-chapter.md"
                    parsed = (
                        parse_outline_sections_from_chapter_md(ch_num, ch_md.read_text(encoding="utf-8", errors="replace"))
                        if ch_md.is_file()
                        else set()
                    )
                    if not parsed:
                        for sf in ch_dir.iterdir():
                            sm = re.match(r"^s(\d{2})-[^/]+\.md$", sf.name)
                            if sf.is_file() and sm:
                                parsed.add(f"{ch_num}.{int(sm.group(1))}")
                    outline_sections[ch_num] = parsed
        source_label = f"dir:{root.resolve()}"

    spine_terms = parse_spine_terms(spine_text)
    t10_thesis, t10_home = parse_t10_row(spine_text)
    valid_chapters, titles, ceilings = parse_book_map(map_text)
    return SpineMetadata(
        source=source_label,
        spine_text=spine_text,
        spine_terms=spine_terms,
        t10_thesis=t10_thesis,
        t10_home=t10_home,
        valid_chapters=valid_chapters,
        chapter_titles=titles,
        chapter_ceilings=ceilings,
        outline_sections=outline_sections,
    )


# --------------------------------------------------------------------------- check helpers


def _line_offsets(lines: list[str]) -> list[int]:
    offsets: list[int] = []
    pos = 0
    for line in lines:
        offsets.append(pos)
        pos += len(line) + 1
    return offsets


def _offset_to_line(offsets: list[int], offset: int, base_line: int) -> int:
    idx = bisect.bisect_right(offsets, offset) - 1
    return base_line + max(0, idx)


def _is_table_separator_row(line: str) -> list[str] | None:
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    cells = [c.strip() for c in stripped[1:-1].split("|")]
    if not cells:
        return None
    for cell in cells:
        if not re.fullmatch(r":?-+:?", cell):
            return None
    return cells


def _iter_pipe_tables(lines: list[str], start_line: int) -> Iterable[tuple[int, list[str]]]:
    """Yield ``(table_start_line, raw_table_lines)`` for contiguous pipe runs."""
    i = 0
    n = len(lines)
    while i < n:
        if lines[i].lstrip().startswith("|"):
            j = i
            while j < n and lines[j].lstrip().startswith("|"):
                j += 1
            if j - i >= 2:
                yield start_line + i, lines[i:j]
            i = j
        else:
            i += 1


def _t10_thesis_sentence_span(block: Block) -> tuple[int, int] | None:
    """Return ``(start, end)`` within ``block.text`` for the opening sentence of a Thesis box."""
    if not block.is_thesis_box:
        return None
    m = re.match(r"^\s*\*\*Thesis\.\*\*\s*", block.text)
    if not m:
        return None
    body_start = m.end()
    # Stop at blank line or next labeled sub-field (e.g. **Evidence today.**).
    end_limit = len(block.text)
    lines = block.text.split("\n")
    pos = 0
    for line_idx, line in enumerate(lines):
        if line_idx > 0 and (not line.strip() or BOLD_SUBLABEL_RE.match(line.strip())):
            end_limit = pos
            break
        pos += len(line) + 1
    segment = block.text[body_start:end_limit]
    sm = SENTENCE_END_RE.search(segment)
    sent_end = body_start + sm.end() if sm else end_limit
    return (body_start, sent_end)


def _is_exempt_1mx(chapter_num: int, block: Block, match_start: int, match_end: int, spine: SpineMetadata) -> bool:
    norm_t10 = normalize_ws(spine.t10_thesis).lower()
    span = _t10_thesis_sentence_span(block)
    if span is not None and span[0] <= match_start and match_end <= span[1]:
        if chapter_num == spine.t10_home and re.search(r"\bT-10\b", block.raw_text):
            return True
        if norm_t10 and "1mx" in norm_t10 and norm_t10 in normalize_ws(plain_text(block.text[span[0] : span[1]])).lower():
            return True
    if norm_t10 and "1mx" in norm_t10:
        if norm_t10 in normalize_ws(plain_text(block.text)).lower():
            return True
    return False


# --------------------------------------------------------------------------- auditor core


def audit_chapters(chapters: dict[int, ChapterData], spine: SpineMetadata) -> dict:
    spine_term_set = {norm for _, norm in spine.spine_terms}
    spine_term_patterns = [
        (display, norm, re.compile(r"(?<![A-Za-z0-9])" + re.escape(norm).replace(r"\ ", r"\s+") + r"(?![A-Za-z0-9])", re.I))
        for display, norm in spine.spine_terms
    ]
    spine_clean = strip_html_comments_outside_fences(spine.spine_text.replace("\r\n", "\n"))
    spine_8grams = set(ngrams(alpha_tokens(spine_clean)))

    findings: list[Finding] = []
    inventory: list[dict] = []
    references_summary: list[dict] = []
    def_terms: list[dict] = []
    defs_by_norm: dict[str, list[dict]] = defaultdict(list)
    spine_prose_chapters: dict[str, set[int]] = defaultdict(set)
    gram_counts: dict[tuple[str, ...], Counter[int]] = defaultdict(Counter)
    total_tokens_by_type: Counter[str] = Counter()

    for ch_num in sorted(chapters):
        ch = chapters[ch_num]
        ch_words = 0
        ch_tokens: Counter[str] = Counter()
        ch_def_count = 0
        ch_ref_count = 0
        ch_cross_ref_count = 0
        ch_sec_ref_count = 0
        ch_referenced: set[int] = set()
        ch_plain_chunks: list[str] = []

        for atom in ch.atoms:
            blocks, _, base_line = parse_atom_blocks(atom)
            atom_cohort_lines: list[tuple[int, str]] = []

            for block in blocks:
                if block.kind == "code":
                    continue

                # Check 1: plain word count & open tokens (excluding inline/fenced code and HTML comments).
                ch_words += count_plain_words(block.text)
                ch_plain_chunks.append(plain_text(block.text))
                unmasked_lines = block.text.split("\n")
                masked_code_text = "\n".join(mask_inline_code(ln) for ln in unmasked_lines)
                for tok_type, tok_re in OPEN_TOKEN_SPECS:
                    hits = tok_re.findall(masked_code_text)
                    if hits:
                        ch_tokens[tok_type] += len(hits)
                        total_tokens_by_type[tok_type] += len(hits)

                # Check 2: global *term*{.def} collection.
                for line_offset, ln in enumerate(unmasked_lines):
                    masked_ln = mask_inline_code(ln)
                    for dm in DEF_TERM_RE.finditer(masked_ln):
                        raw_term = normalize_ws(dm.group(1))
                        norm_term = normalize_term(raw_term)
                        if not norm_term:
                            continue
                        entry = {
                            "chapter": ch_num,
                            "atom": atom.name,
                            "line": block.start_line + line_offset,
                            "term": raw_term,
                            "normalized": norm_term,
                            "is_spine": norm_term in spine_term_set,
                        }
                        def_terms.append(entry)
                        defs_by_norm[norm_term].append(entry)
                        ch_def_count += 1

                # Check 3: non-spine, non-Thesis-box alphabetic 8-grams (per block, excluding footnotes).
                if block.kind != "footnote" and not block.is_thesis_box:
                    for gram in ngrams(alpha_tokens(block.text)):
                        if gram not in spine_8grams:
                            gram_counts[gram][ch_num] += 1

                # Check 4: cross-chapter and section reference validity in running text (ignoring headings/notes).
                if block.kind not in ("heading", "footnote"):
                    ref_surface = mask_urls_and_citations(strip_inline_notes(masked_code_text))
                    ref_lines = ref_surface.split("\n")
                    for line_offset, ln in enumerate(ref_lines):
                        lno = block.start_line + line_offset
                        loc = f"ch{ch_num:02d}/{atom.name}:{lno}"
                        for cm in CHAPTER_REF_RE.finditer(ln):
                            target_ch = int(cm.group(1))
                            ch_ref_count += 1
                            ch_referenced.add(target_ch)
                            if target_ch != ch_num:
                                ch_cross_ref_count += 1
                            if target_ch not in spine.valid_chapters:
                                findings.append(
                                    Finding(
                                        check="invalid-chapter-ref",
                                        severity="error",
                                        chapter=ch_num,
                                        location=loc,
                                        message=f"Out-of-range reference 'Chapter {target_ch}'",
                                        snippet=cap_snippet(unmasked_lines[line_offset]),
                                    )
                                )
                        for sm in SECTION_REF_RE.finditer(ln):
                            target_ch = int(sm.group(1))
                            sec_id = f"{target_ch}.{int(sm.group(2))}"
                            ch_sec_ref_count += 1
                            if target_ch not in spine.valid_chapters:
                                findings.append(
                                    Finding(
                                        check="invalid-chapter-ref",
                                        severity="error",
                                        chapter=ch_num,
                                        location=loc,
                                        message=f"Out-of-range chapter in reference 'Section {sec_id}'",
                                        snippet=cap_snippet(unmasked_lines[line_offset]),
                                    )
                                )
                            else:
                                known = spine.outline_sections.get(target_ch)
                                if known is not None and sec_id not in known:
                                    findings.append(
                                        Finding(
                                            check="missing-section-ref",
                                            severity="warn",
                                            chapter=ch_num,
                                            location=loc,
                                            message=f"Reference 'Section {sec_id}' not found in Chapter {target_ch} outline",
                                            snippet=cap_snippet(unmasked_lines[line_offset]),
                                        )
                                    )

                # Accumulate non-code text lines for Check 5 (Ch 10.6 cohort isolation).
                if ch_num != COHORT_CHAPTER:
                    for line_offset, ln in enumerate(unmasked_lines):
                        atom_cohort_lines.append((block.start_line + line_offset, ln))

                # Check 6: unframed literal "1Mx" (D-26).
                block_offsets = _line_offsets(unmasked_lines)
                for mx in ONE_MX_RE.finditer(masked_code_text):
                    if _is_exempt_1mx(ch_num, block, mx.start(), mx.end(), spine):
                        continue
                    lno = _offset_to_line(block_offsets, mx.start(), block.start_line)
                    findings.append(
                        Finding(
                            check="unframed-1mx",
                            severity="error",
                            chapter=ch_num,
                            location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                            message="Literal '1Mx' outside verbatim T-10 thesis sentence (D-26)",
                            snippet=cap_snippet(unmasked_lines[lno - block.start_line]),
                        )
                    )

                # Check 7: D-24 raw vendor/model version strings excluding citations and URLs.
                d24_surface = mask_urls_and_citations(block.text)
                for line_offset, ln in enumerate(d24_surface.split("\n")):
                    for mm in MODEL_VERSION_RE.finditer(ln):
                        lno = block.start_line + line_offset
                        findings.append(
                            Finding(
                                check="raw-model-version",
                                severity="warn",
                                chapter=ch_num,
                                location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                                message=f"Raw model version token '{mm.group(0)}' in prose (D-24)",
                                snippet=cap_snippet(unmasked_lines[line_offset]),
                            )
                        )

                # Check 8a: KDP narrow-column inline code spans >= 48 chars without whitespace.
                for line_offset, ln in enumerate(unmasked_lines):
                    lno = block.start_line + line_offset
                    for ic in INLINE_CODE_RE.finditer(ln):
                        inner = ic.group(2)
                        if len(inner) >= 2 and inner.startswith(" ") and inner.endswith(" ") and inner.strip():
                            inner = inner[1:-1]
                        if len(inner) >= KDP_CODE_SPAN_MIN and not re.search(r"\s", inner):
                            findings.append(
                                Finding(
                                    check="kdp-long-code-span",
                                    severity="warn",
                                    chapter=ch_num,
                                    location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                                    message=f"Inline code span is {len(inner)} non-whitespace chars (>= {KDP_CODE_SPAN_MIN})",
                                    snippet=cap_snippet(inner),
                                )
                            )

                # Check 8b: KDP bare non-footnote URLs >= 55 chars.
                if block.kind != "footnote":
                    no_notes = strip_inline_notes(block.text)
                    for line_offset, ln in enumerate(no_notes.split("\n")):
                        lno = block.start_line + line_offset
                        cleaned = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", ln)
                        cleaned = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cleaned)
                        cleaned = mask_inline_code(cleaned)
                        for um in BARE_URL_RE.finditer(cleaned):
                            url = um.group(0).rstrip(".,;:!?")
                            while url.endswith(")") and url.count(")") > url.count("("):
                                url = url[:-1]
                            if len(url) >= KDP_BARE_URL_MIN:
                                findings.append(
                                    Finding(
                                        check="kdp-long-bare-url",
                                        severity="warn",
                                        chapter=ch_num,
                                        location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                                        message=f"Bare non-footnote URL is {len(url)} chars (>= {KDP_BARE_URL_MIN})",
                                        snippet=cap_snippet(url),
                                    )
                                )

                # Check 8c/8d: Markdown pipe tables with < 4-dash separators or > 12 data rows.
                if block.kind in ("table", "box"):
                    for tbl_start, tbl_lines in _iter_pipe_tables(unmasked_lines, block.start_line):
                        sep_idx: int | None = None
                        sep_cells: list[str] | None = None
                        for rel_i, tline in enumerate(tbl_lines):
                            parsed_sep = _is_table_separator_row(tline)
                            if parsed_sep is not None:
                                sep_idx = rel_i
                                sep_cells = parsed_sep
                                break
                        if sep_idx is None or sep_cells is None:
                            continue
                        short_cells = [c for c in sep_cells if c.count("-") < KDP_MIN_TABLE_DASHES]
                        if short_cells:
                            sep_line = tbl_start + sep_idx
                            min_dashes = min(c.count("-") for c in short_cells)
                            findings.append(
                                Finding(
                                    check="kdp-short-table-sep",
                                    severity="warn",
                                    chapter=ch_num,
                                    location=f"ch{ch_num:02d}/{atom.name}:{sep_line}",
                                    message=(
                                        f"Table separator has {min_dashes}-dash column "
                                        f"(minimum {KDP_MIN_TABLE_DASHES} dashes required)"
                                    ),
                                    snippet=cap_snippet(tbl_lines[sep_idx]),
                                )
                            )
                        data_rows = len(tbl_lines) - sep_idx - 1
                        if data_rows > KDP_MAX_TABLE_ROWS:
                            findings.append(
                                Finding(
                                    check="kdp-tall-table",
                                    severity="warn",
                                    chapter=ch_num,
                                    location=f"ch{ch_num:02d}/{atom.name}:{tbl_start}",
                                    message=f"Table has {data_rows} data rows (> {KDP_MAX_TABLE_ROWS})",
                                    snippet=cap_snippet(tbl_lines[0]),
                                )
                            )

                # Check 9: literal U+2014 em dash in body prose.
                for line_offset, ln in enumerate(unmasked_lines):
                    masked_ln = mask_inline_code(ln)
                    em_count = masked_ln.count(EM_DASH)
                    if em_count:
                        lno = block.start_line + line_offset
                        suffix = f" ({em_count} occurrences)" if em_count > 1 else ""
                        findings.append(
                            Finding(
                                check="em-dash",
                                severity="warn",
                                chapter=ch_num,
                                location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                                message=f"Literal em dash (U+2014) in body prose{suffix}",
                                snippet=cap_snippet(ln),
                            )
                        )

            # Execute Check 5 across each atom's combined non-code lines (strictly outside Ch 10).
            if ch_num != COHORT_CHAPTER and atom_cohort_lines:
                line_nums = [ln_no for ln_no, _ in atom_cohort_lines]
                raw_joined = "\n".join(text for _, text in atom_cohort_lines)
                offsets = _line_offsets([text for _, text in atom_cohort_lines])
                for m351 in COHORT_351_RE.finditer(raw_joined):
                    win_lo = max(0, m351.start() - COHORT_WINDOW_CHARS)
                    win_hi = min(len(raw_joined), m351.end() + COHORT_WINDOW_CHARS)
                    partners = list(COHORT_PARTNER_RE.finditer(raw_joined, win_lo, win_hi))
                    if partners:
                        nearest = min(partners, key=lambda pm: abs(pm.start() - m351.start()))
                        dist = min(abs(nearest.start() - m351.end()), abs(m351.start() - nearest.end()))
                        row_idx = max(0, bisect.bisect_right(offsets, m351.start()) - 1)
                        lno = line_nums[row_idx]
                        findings.append(
                            Finding(
                                check="cohort-isolation",
                                severity="error",
                                chapter=ch_num,
                                location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                                message=f"Ch 10.6 cohort leakage: '351' within {dist} chars of '{nearest.group(0)}'",
                                snippet=cap_snippet(raw_joined[max(0, m351.start() - 40) : min(len(raw_joined), m351.end() + 60)]),
                            )
                        )
                for mlbl in COHORT_LABELS_RE.finditer(raw_joined):
                    row_idx = max(0, bisect.bisect_right(offsets, mlbl.start()) - 1)
                    lno = line_nums[row_idx]
                    findings.append(
                        Finding(
                            check="cohort-isolation",
                            severity="error",
                            chapter=ch_num,
                            location=f"ch{ch_num:02d}/{atom.name}:{lno}",
                            message="Ch 10.6 cohort leakage: phrase 'judged task labels' outside Chapter 10",
                            snippet=cap_snippet(atom_cohort_lines[row_idx][1]),
                        )
                    )

            _ = base_line

        ch_plain_all = "\n".join(ch_plain_chunks)
        for _, norm_term, pat in spine_term_patterns:
            if pat.search(ch_plain_all):
                spine_prose_chapters[norm_term].add(ch_num)

        over_limit = ch_ref_count > CHAPTER_REF_WARN_LIMIT
        if over_limit:
            findings.append(
                Finding(
                    check="excess-chapter-refs",
                    severity="warn",
                    chapter=ch_num,
                    location=f"ch{ch_num:02d}",
                    message=f"{ch_ref_count} running-text 'Chapter N' references (> {CHAPTER_REF_WARN_LIMIT})",
                    snippet=f"referenced: {', '.join(f'Ch {c}' for c in sorted(ch_referenced))}",
                )
            )

        tok_dict = {k: ch_tokens.get(k, 0) for k in OPEN_TOKEN_TYPES}
        inventory.append(
            {
                "chapter": ch_num,
                "title": spine.chapter_titles.get(ch_num, ""),
                "slug": ch.slug,
                "source": ch.source,
                "word_ceiling": spine.chapter_ceilings.get(ch_num),
                "atoms": len(ch.atoms),
                "atom_files": [a.name for a in ch.atoms],
                "words": ch_words,
                "open_tokens": tok_dict,
                "open_tokens_total": sum(tok_dict.values()),
                "def_count": ch_def_count,
                "chapter_refs": ch_ref_count,
                "cross_chapter_refs": ch_cross_ref_count,
                "section_refs": ch_sec_ref_count,
                "referenced_chapters": sorted(ch_referenced),
            }
        )
        references_summary.append(
            {
                "chapter": ch_num,
                "chapter_ref_count": ch_ref_count,
                "cross_chapter_ref_count": ch_cross_ref_count,
                "section_ref_count": ch_sec_ref_count,
                "referenced_chapters": sorted(ch_referenced),
                "over_limit": over_limit,
            }
        )

    # Finalize Check 2 duplicate {*term*}{.def} across distinct chapters and spine-term check.
    duplicate_defs: list[dict] = []
    for norm_term in sorted(defs_by_norm):
        occs = defs_by_norm[norm_term]
        distinct_chs = sorted({o["chapter"] for o in occs})
        if len(distinct_chs) >= 2:
            is_spine = norm_term in spine_term_set
            duplicate_defs.append(
                {
                    "normalized": norm_term,
                    "is_spine": is_spine,
                    "chapters": distinct_chs,
                    "occurrences": occs,
                }
            )
            tag = " [spine term]" if is_spine else ""
            ch_list = ", ".join(f"ch{c:02d}" for c in distinct_chs)
            findings.append(
                Finding(
                    check="duplicate-def",
                    severity="warn",
                    chapter=distinct_chs[0],
                    location=ch_list,
                    message=f"Duplicate {{.def}} mark for '{norm_term}' across {len(distinct_chs)} chapters{tag}",
                    snippet=", ".join(f"ch{o['chapter']:02d}/{o['atom']}:{o['line']}" for o in occs[:4]),
                )
            )

    spine_terms_report: list[dict] = []
    for display, norm_term in spine.spine_terms:
        def_chs = sorted({o["chapter"] for o in defs_by_norm.get(norm_term, [])})
        prose_chs = sorted(spine_prose_chapters.get(norm_term, set()))
        spine_terms_report.append(
            {
                "term": display,
                "normalized": norm_term,
                "def_chapters": def_chs,
                "prose_chapters": prose_chs,
                "defined_in_multiple_chapters": len(def_chs) >= 2,
                "mentioned_in_multiple_chapters": len(prose_chs) >= 2,
            }
        )

    # Finalize Check 3 shared non-spine 8-grams across >= 2 distinct chapters.
    shared_items: list[dict] = []
    pair_counter: Counter[tuple[int, int]] = Counter()
    for gram, ch_counter in gram_counts.items():
        if len(ch_counter) < 2:
            continue
        chs = sorted(ch_counter)
        pairs = [(chs[a], chs[b]) for a in range(len(chs)) for b in range(a + 1, len(chs))]
        for pair in pairs:
            pair_counter[pair] += 1
        phrase = cap_snippet(" ".join(gram), limit=96)
        shared_items.append(
            {
                "phrase": phrase,
                "chapters": chs,
                "chapter_pairs": [f"ch{a:02d}-ch{b:02d}" for a, b in pairs],
                "chapter_count": len(chs),
                "total_occurrences": sum(ch_counter.values()),
                "counts_by_chapter": {str(c): ch_counter[c] for c in chs},
            }
        )
    shared_items.sort(key=lambda item: (-item["chapter_count"], -item["total_occurrences"], item["chapters"], item["phrase"]))
    top_overlaps = shared_items[:MAX_SHARED_8GRAMS]
    pair_summary = [
        {"pair": f"ch{a:02d}-ch{b:02d}", "chapters": [a, b], "shared_8grams": count}
        for (a, b), count in sorted(pair_counter.items(), key=lambda kv: (-kv[1], kv[0]))
    ]

    sev_rank = {"error": 0, "warn": 1}
    findings.sort(key=lambda f: (sev_rank.get(f.severity, 9), f.chapter, f.check, f.location, f.message))
    sev_counts = Counter(f.severity for f in findings)
    check_counts = Counter(f.check for f in findings)
    all_open_tokens = {k: total_tokens_by_type.get(k, 0) for k in OPEN_TOKEN_TYPES}

    return {
        "chapters_audited": sorted(chapters),
        "spine_source": spine.source,
        "summary": {
            "chapter_count": len(chapters),
            "total_atoms": sum(row["atoms"] for row in inventory),
            "total_words": sum(row["words"] for row in inventory),
            "open_tokens_total": sum(all_open_tokens.values()),
            "open_tokens_by_type": all_open_tokens,
            "def_marks_total": len(def_terms),
            "def_unique_terms": len(defs_by_norm),
            "duplicate_def_terms": len(duplicate_defs),
            "spine_terms_total": len(spine_terms_report),
            "spine_terms_multi_chapter_def": sum(1 for row in spine_terms_report if row["defined_in_multiple_chapters"]),
            "spine_terms_multi_chapter_prose": sum(1 for row in spine_terms_report if row["mentioned_in_multiple_chapters"]),
            "shared_8grams_total": len(shared_items),
            "shared_8grams_reported": len(top_overlaps),
            "total_chapter_refs": sum(r["chapter_ref_count"] for r in references_summary),
            "total_cross_chapter_refs": sum(r["cross_chapter_ref_count"] for r in references_summary),
            "total_section_refs": sum(r["section_ref_count"] for r in references_summary),
            "chapters_over_ref_limit": sum(1 for r in references_summary if r["over_limit"]),
            "findings_by_severity": {"error": sev_counts.get("error", 0), "warn": sev_counts.get("warn", 0)},
            "findings_by_check": dict(sorted(check_counts.items())),
        },
        "inventory": inventory,
        "def_terms": def_terms,
        "duplicate_defs": duplicate_defs,
        "spine_terms": spine_terms_report,
        "shared_8grams": {
            "total_distinct": len(shared_items),
            "top_overlaps": top_overlaps,
            "pair_summary": pair_summary,
        },
        "references": references_summary,
        "findings": [asdict(f) for f in findings],
    }


# --------------------------------------------------------------------------- rendering


def _md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def render_markdown(report: dict) -> str:
    s = report["summary"]
    lines: list[str] = [
        "# Whole-Book Continuity Audit",
        "",
        f"Audited chapters: {', '.join(str(c) for c in report['chapters_audited']) or 'none'}  ",
        f"Spine source: `{report['spine_source']}`",
        "",
        "## Summary",
        "",
        "| Metric | Value |",
        "| -------- | --------: |",
        f"| Chapters audited | {s['chapter_count']} |",
        f"| Atom files | {s['total_atoms']} |",
        f"| Plain words | {s['total_words']:,} |",
        f"| Open tokens | {s['open_tokens_total']} |",
        f"| Marked `{{.def}}` occurrences | {s['def_marks_total']} |",
        f"| Unique `{{.def}}` terms | {s['def_unique_terms']} |",
        f"| Duplicate `{{.def}}` across chapters | {s['duplicate_def_terms']} |",
        f"| Spine terms in >= 2 chapters (`{{.def}}`) | {s['spine_terms_multi_chapter_def']} / {s['spine_terms_total']} |",
        f"| Spine terms in >= 2 chapters (prose) | {s['spine_terms_multi_chapter_prose']} / {s['spine_terms_total']} |",
        f"| Shared non-spine 8-grams | {s['shared_8grams_total']} |",
        f"| Running-text `Chapter N` refs | {s['total_chapter_refs']} ({s['chapters_over_ref_limit']} ch > {CHAPTER_REF_WARN_LIMIT}) |",
        f"| Running-text `Section N.M` refs | {s['total_section_refs']} |",
        f"| Errors | {s['findings_by_severity']['error']} |",
        f"| Warnings | {s['findings_by_severity']['warn']} |",
        "",
        "## Chapter Inventory",
        "",
        "| Ch | Atoms | Words | Ceiling | Open tokens | Defs | Chapter refs | Section refs | Source |",
        "| --------: | --------: | --------: | --------: | --------: | --------: | --------: | --------: | -------- |",
    ]
    for row in report["inventory"]:
        ceil_s = f"{row['word_ceiling']:,}" if row["word_ceiling"] is not None else "n/a"
        lines.append(
            f"| {row['chapter']} | {row['atoms']} | {row['words']:,} | {ceil_s} | "
            f"{row['open_tokens_total']} | {row['def_count']} | {row['chapter_refs']} | "
            f"{row['section_refs']} | `{_md_escape(row['source'])}` |"
        )

    lines.extend(
        [
            "",
            "## Open Tokens by Type",
            "",
            "| Token type | Count |",
            "| -------- | --------: |",
        ]
    )
    for tok_type in OPEN_TOKEN_TYPES:
        lines.append(f"| `{tok_type}` | {s['open_tokens_by_type'][tok_type]} |")

    lines.extend(
        [
            "",
            "## Spine Term Coverage",
            "",
            "| Term | `{.def}` chapters | Prose chapters |",
            "| -------- | -------- | -------- |",
        ]
    )
    for row in report["spine_terms"]:
        dchs = ", ".join(str(c) for c in row["def_chapters"]) or "none"
        pchs = ", ".join(str(c) for c in row["prose_chapters"]) or "none"
        lines.append(f"| {_md_escape(row['term'])} | {dchs} | {pchs} |")

    lines.extend(
        [
            "",
            "## Global `*term*{.def}` Table",
            "",
            "| Ch | Term | Spine | Location |",
            "| --------: | -------- | -------- | -------- |",
        ]
    )
    for row in report["def_terms"]:
        loc = f"`{row['atom']}:{row['line']}`"
        lines.append(f"| {row['chapter']} | {_md_escape(row['term'])} | {'yes' if row['is_spine'] else 'no'} | {loc} |")

    lines.extend(
        [
            "",
            f"## Shared Non-Spine 8-Grams (Top {MAX_SHARED_8GRAMS} of {report['shared_8grams']['total_distinct']})",
            "",
            "| Chapter pairs | Count | Phrase |",
            "| -------- | --------: | -------- |",
        ]
    )
    for item in report["shared_8grams"]["top_overlaps"]:
        pairs = ", ".join(item["chapter_pairs"])
        lines.append(f"| {pairs} | {item['total_occurrences']} | {_md_escape(item['phrase'])} |")

    if report["shared_8grams"]["pair_summary"]:
        lines.extend(
            [
                "",
                "### Pair Overlap Counts",
                "",
                "| Pair | Distinct shared 8-grams |",
                "| -------- | --------: |",
            ]
        )
        for item in report["shared_8grams"]["pair_summary"]:
            lines.append(f"| {item['pair']} | {item['shared_8grams']} |")

    lines.extend(
        [
            "",
            "## Findings",
            "",
            "| Severity | Check | Location | Message |",
            "| -------- | -------- | -------- | -------- |",
        ]
    )
    for f in report["findings"]:
        lines.append(
            f"| {f['severity']} | `{f['check']}` | `{_md_escape(f['location'])}` | {_md_escape(f['message'])} |"
        )
    lines.append("")
    return "\n".join(lines)


def render_stdout(report: dict) -> str:
    s = report["summary"]
    out: list[str] = [
        f"continuity-audit: chapters={report['chapters_audited']} atoms={s['total_atoms']} words={s['total_words']:,}",
        f"spine: {report['spine_source']} (terms={s['spine_terms_total']}, "
        f"multi_ch_def={s['spine_terms_multi_chapter_def']}, multi_ch_prose={s['spine_terms_multi_chapter_prose']})",
        f"defs: marks={s['def_marks_total']} unique={s['def_unique_terms']} duplicate_across_chapters={s['duplicate_def_terms']}",
        f"refs: chapter_refs={s['total_chapter_refs']} (cross={s['total_cross_chapter_refs']}, "
        f"chapters_over_{CHAPTER_REF_WARN_LIMIT}={s['chapters_over_ref_limit']}) section_refs={s['total_section_refs']}",
        f"shared_8grams: distinct={s['shared_8grams_total']} showing={s['shared_8grams_reported']}",
        f"findings: errors={s['findings_by_severity']['error']} warnings={s['findings_by_severity']['warn']}",
    ]

    nonzero_tokens = {k: v for k, v in s["open_tokens_by_type"].items() if v}
    tok_summary = ", ".join(f"{k}={v}" for k, v in nonzero_tokens.items()) if nonzero_tokens else "none"
    out.append(f"open_tokens: total={s['open_tokens_total']} ({tok_summary})")

    if s["findings_by_check"]:
        by_check = ", ".join(f"{k}={v}" for k, v in s["findings_by_check"].items())
        out.append(f"findings_by_check: {by_check}")

    out.append("\nInventory:")
    for row in report["inventory"]:
        ceil_s = f"/{row['word_ceiling']:,}" if row["word_ceiling"] is not None else ""
        row_toks = ", ".join(f"{k}:{v}" for k, v in row["open_tokens"].items() if v)
        tok_part = f" [{row_toks}]" if row_toks else ""
        out.append(
            f"  ch{row['chapter']:02d}: atoms={row['atoms']} words={row['words']:,}{ceil_s} "
            f"open={row['open_tokens_total']}{tok_part} defs={row['def_count']} "
            f"ch_refs={row['chapter_refs']}(cross={row['cross_chapter_refs']}) "
            f"sec_refs={row['section_refs']} ({row['source']})"
        )

    if report["shared_8grams"]["pair_summary"]:
        top_pairs = ", ".join(
            f"{p['pair']}:{p['shared_8grams']}" for p in report["shared_8grams"]["pair_summary"][:12]
        )
        out.append(f"\nShared 8-gram pairs: {top_pairs}")
    if report["shared_8grams"]["top_overlaps"]:
        out.append(f"Top {len(report['shared_8grams']['top_overlaps'])} shared non-spine 8-grams:")
        for item in report["shared_8grams"]["top_overlaps"]:
            out.append(
                f"  [{', '.join(item['chapter_pairs'])}] x{item['total_occurrences']}: {item['phrase']}"
            )

    if report["findings"]:
        out.append("\nFindings:")
        shown_per_check: Counter[str] = Counter()
        suppressed: Counter[str] = Counter()
        for f in report["findings"]:
            chk = f["check"]
            if f["severity"] != "error" and shown_per_check[chk] >= MAX_STDOUT_FINDINGS_PER_CHECK:
                suppressed[chk] += 1
                continue
            shown_per_check[chk] += 1
            snip = f" | {f['snippet']}" if f["snippet"] else ""
            out.append(f"  [{f['severity'].upper()}] {chk} {f['location']}: {f['message']}{snip}")
        for chk, count in sorted(suppressed.items()):
            out.append(f"  ... {count} additional '{chk}' warning(s) omitted (use --json-out or --md-out)")

    return "\n".join(out)


# --------------------------------------------------------------------------- self-test


def run_self_test() -> int:
    """Verify all nine checks, Markdown formatting, --strict, and --git-chapters on synthetic fixtures."""
    repeated_phrase = "careful operators verify every released change before sleep"
    spine_phrase = "the smallest unit of delegated work one outcome"
    # Assemble synthetic version tokens dynamically so no concrete version literals sit in source.
    tok_gpt = "-".join(("gpt", "4o"))
    tok_claude = "-".join(("claude", "3.5", "sonnet"))
    tok_o3 = "-".join(("o3", "mini"))
    tok_cite = "-".join(("llama", "3"))
    tok_url = "-".join(("deepseek", "r1"))
    long_code = "a" * KDP_CODE_SPAN_MIN
    short_code = "a" * (KDP_CODE_SPAN_MIN - 1)
    spaced_code = "alpha_segment " * 5
    long_url = "https://example.org/" + "segment-" * 6 + "end"
    assert len(long_url) >= KDP_BARE_URL_MIN
    tall_rows = "\n".join(f"| r{i} | v{i} |" for i in range(1, KDP_MAX_TABLE_ROWS + 2))

    spine_md = (
        "# Spine\n\n"
        "## Definitions\n\n"
        "| Term | Definition |\n"
        "| -------- | -------- |\n"
        "| **Contract** | Intent plus a check. |\n"
        "| **Work order** | The smallest unit of delegated work: one outcome. |\n\n"
        "## Ten theses\n\n"
        "| ID | Thesis | Evidence today | Test | Home |\n"
        "| -------- | -------- | -------- | -------- | -------- |\n"
        "| **T-10** | A million-fold peak is reachable. | Model. | E-1 | 3 |\n"
    )
    book_map_md = (
        "# Book map\n\n"
        "## Chapters\n\n"
        "| Ch | Title | Words |\n"
        "| --------: | -------- | --------: |\n"
        "| 2 | Lifecycle | 6,000 |\n"
        "| 3 | Leverage | 6,000 |\n"
        "| 10 | Orchestration | 7,000 |\n"
    )
    ch02_outline = (
        "## Sections\n\n"
        "| File | Section | Words |\n"
        "| -------- | -------- | --------: |\n"
        "| [s01-intro.md](s01-intro.md) | 2.1 Intro | 500 |\n"
    )
    ch03_outline = (
        "## Sections\n\n"
        "| File | Section | Words |\n"
        "| -------- | -------- | --------: |\n"
        "| [s01-ladder.md](s01-ladder.md) | 3.1 Ladder | 500 |\n"
    )
    ch10_outline = (
        "## Sections\n\n"
        "| File | Section | Words |\n"
        "| -------- | -------- | --------: |\n"
        "| [s01-fleet.md](s01-fleet.md) | 10.1 Fleet | 500 |\n"
    )

    ch02_s01 = (
        "---\nchapter: 2\n---\n"
        "## Intro {#sec-2-1}\n\n"
        f"<!-- hidden comment [VERIFY] 1Mx {tok_gpt} -->\n"
        f"A *contract*{{.def}} binds intent. {repeated_phrase}.\n\n"
        f"{spine_phrase}.\n"
        "Open marks: [A-01] [AUTHOR: draft note] [COUNSEL] [EXPERIMENT NOT RUN] "
        "[E-2] [INTERVIEW] [SCENE NEEDED] [DECISION: D-24] [VERIFY].\n"
        "Refs: Chapter 3, Chapter 3, Chapter 3, Chapter 3, Chapter 3, Chapter 3, "
        "Chapter 99, Section 2.1, Section 3.9, Section 44.1.\n"
        f"Models: {tok_gpt} and {tok_claude} and {tok_o3} and ChatGPT; "
        f"ignored cite [@paper-{tok_cite}] and link [doc](https://example.org/{tok_url}).\n"
        f"Wrap checks: `{long_code}`, ok `{short_code}`, ok `{spaced_code}`.\n"
        f"Bare url {long_url} and linked [short]({long_url}).\n"
        f"Footnote note^[Inline note with Chapter 88 and {long_url}].\n"
        f"Body text with em dash{EM_DASH}flagged.\n\n"
        "| Col A | Col B |\n"
        "|---|---|\n"
        "| x | y |\n\n"
        "| Row | Val |\n"
        "| -------- | -------- |\n"
        f"{tall_rows}\n\n"
        f"[^fn1]: Footnote url {long_url} and Chapter 77.\n"
    )
    ch03_s01 = (
        "## Ladder {#sec-3-1}\n\n"
        "> **Thesis.** A 1Mx peak is reachable on checkable work. <!-- T-10 -->\n"
        ">\n"
        "> **Evidence today.** Outside sentence 1Mx must still trigger. <!-- T-10 -->\n\n"
        "> **Thesis.** Thesis only repeated words must never be flagged in overlap checks. <!-- T-09 -->\n\n"
        f"Another *Contract*{{.def}} duplicates chapter two. {repeated_phrase}.\n\n"
        f"{spine_phrase}.\n"
        "Prose leakage of 351 paired nearby with 216 of 223 tasks (96.9%) fails isolation.\n"
        "Standalone judged task labels phrase also fails outside chapter ten.\n"
        "Unframed 1Mx in running prose fails.\n"
    )
    ch10_s01 = (
        "## Fleet {#sec-10-1}\n\n"
        "> **Thesis.** Thesis only repeated words must never be flagged in overlap checks. <!-- T-04 -->\n\n"
        "Inside chapter ten, 216 of 223 (96.9%) alongside 128 of 351 judged task labels is allowed.\n"
    )

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        book = repo / "last-commit"
        for rel, content in (
            ("docs/02-spine.md", spine_md),
            ("outline/00-book-map.md", book_map_md),
            ("outline/part-01-foundation/ch02-lifecycle/00-chapter.md", ch02_outline),
            ("outline/part-01-foundation/ch03-leverage/00-chapter.md", ch03_outline),
            ("outline/part-02-lifecycle/ch10-orchestration/00-chapter.md", ch10_outline),
            ("draft/part-01-foundation/ch02-lifecycle/s01-intro.md", ch02_s01),
            ("draft/part-01-foundation/ch03-leverage/s01-ladder.md", ch03_s01),
            ("draft/part-02-lifecycle/ch10-orchestration/s01-fleet.md", ch10_s01),
        ):
            target = book / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

        spine = load_spine_metadata(book, None, None)
        chs = load_chapters_from_dir(book, None)
        rep = audit_chapters(chs, spine)
        by_check = rep["summary"]["findings_by_check"]

        # Verify Check 1 open token counts (all 9 token types detected once; HTML comment ignored).
        assert rep["summary"]["open_tokens_total"] == 9, rep["summary"]["open_tokens_by_type"]
        assert all(v == 1 for v in rep["summary"]["open_tokens_by_type"].values()), rep["summary"]["open_tokens_by_type"]

        # Verify Check 2 duplicate {.def} across chapters and spine coverage.
        assert rep["summary"]["def_marks_total"] == 2
        assert rep["summary"]["duplicate_def_terms"] == 1
        assert rep["summary"]["spine_terms_multi_chapter_def"] == 1
        assert by_check.get("duplicate-def") == 1

        # Verify Check 3 shared non-spine 8-grams (repeated_phrase found; spine and Thesis box excluded).
        phrases = {item["phrase"] for item in rep["shared_8grams"]["top_overlaps"]}
        assert repeated_phrase in phrases, phrases
        assert spine_phrase not in phrases, phrases
        assert not any("smallest unit of delegated work" in p for p in phrases), phrases
        assert not any("thesis only repeated words" in p for p in phrases), phrases

        # Verify Check 4 refs (footnotes and inline notes ignored; Ch 99 and Sec 44.1 errors; Sec 3.9 warn; >5 warn).
        assert by_check.get("invalid-chapter-ref") == 2, by_check
        assert by_check.get("missing-section-ref") == 1, by_check
        assert by_check.get("excess-chapter-refs") == 1, by_check

        # Verify Check 5 cohort isolation (flagged in Ch 3, exempt in Ch 10).
        cohort_hits = [f for f in rep["findings"] if f["check"] == "cohort-isolation"]
        assert len(cohort_hits) == 2 and all(f["chapter"] == 3 and f["severity"] == "error" for f in cohort_hits), cohort_hits

        # Verify Check 6 unframed 1Mx (opening T-10 thesis sentence exempt; Evidence today & prose flagged).
        mx_hits = [f for f in rep["findings"] if f["check"] == "unframed-1mx"]
        assert len(mx_hits) == 2 and all(f["severity"] == "error" for f in mx_hits), mx_hits

        # Verify Check 7 D-24 raw vendor/model version scan (4 prose tokens; cite & URL excluded).
        assert by_check.get("raw-model-version") == 4, by_check

        # Verify Check 8 KDP hazards (long code, bare non-footnote URL, 3-dash separator, >12-row table).
        assert by_check.get("kdp-long-code-span") == 1, by_check
        assert by_check.get("kdp-long-bare-url") == 1, by_check
        assert by_check.get("kdp-short-table-sep") == 1, by_check
        assert by_check.get("kdp-tall-table") == 1, by_check

        # Verify Check 9 literal em dash.
        assert by_check.get("em-dash") == 1, by_check

        # Verify generated Markdown report uses >= 4-dash separators in every table.
        md = render_markdown(rep)
        for line in md.splitlines():
            sep = _is_table_separator_row(line)
            if sep is not None:
                assert all(cell.count("-") >= KDP_MIN_TABLE_DASHES for cell in sep), f"short sep in output: {line}"

        # Verify --git-chapters, --spine-ref, --chapters filter, --json-out, --md-out, and --strict via git repo.
        def git(*args: str) -> None:
            subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)

        git("init", "-q")
        git("config", "user.email", "test@example.invalid")
        git("config", "user.name", "Test")
        git("add", ".")
        git("commit", "-q", "-m", "fixture")

        json_out = Path(tmp) / "out.json"
        md_out = Path(tmp) / "out.md"
        rc_default = main(
            [
                "--root", str(book),
                "--repo", str(repo),
                "--spine-ref", "HEAD",
                "--git-chapters", "HEAD:2,3",
                "--json-out", str(json_out),
                "--md-out", str(md_out),
            ],
            quiet=True,
        )
        assert rc_default == 0
        loaded = json.loads(json_out.read_text(encoding="utf-8"))
        assert loaded["chapters_audited"] == [2, 3]
        assert md_out.is_file()

        rc_strict_fail = main(
            ["--root", str(book), "--repo", str(repo), "--git-chapters", "HEAD:2,3", "--strict"],
            quiet=True,
        )
        assert rc_strict_fail == 1

        rc_strict_pass = main(
            ["--root", str(book), "--repo", str(repo), "--git-chapters", "HEAD:10", "--strict"],
            quiet=True,
        )
        assert rc_strict_pass == 0

        assert parse_chapter_csv("2-4,7") == [2, 3, 4, 7]

    print("self-test: PASS (all 9 checks, markdown table widths, git-chapters, and strict mode verified)")
    return 0


# --------------------------------------------------------------------------- CLI


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="Whole-book continuity auditor for The Last Commit.")
    ap.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="Path to last-commit directory")
    ap.add_argument(
        "--spine-ref",
        default=None,
        help="Optional Git ref for docs/02-spine.md, outline/00-book-map.md, and chapter outlines",
    )
    ap.add_argument("--repo", type=Path, default=None, help="Git repository root (default: auto-detected)")
    ap.add_argument(
        "--draft-dir",
        action="append",
        type=Path,
        default=[],
        help="Repeatable local book or draft directory containing part-*/chNN-* atoms",
    )
    ap.add_argument(
        "--git-chapters",
        action="append",
        default=[],
        metavar="REF:CSV",
        help="Repeatable Git source, e.g. <sha>:2 or <branch>:6,7 (reads blobs without checkout)",
    )
    ap.add_argument("--chapters", default=None, help="Optional chapter filter, e.g. 1-21 or 2,3,4,5,6,7")
    ap.add_argument("--json-out", type=Path, default=None, help="Optional JSON report output path")
    ap.add_argument("--md-out", type=Path, default=None, help="Optional Markdown summary report output path")
    ap.add_argument("--strict", action="store_true", help="Exit 1 if any error-severity finding exists")
    ap.add_argument("--self-test", action="store_true", help="Run built-in unit checks on synthetic fixtures")
    return ap


def main(argv: list[str] | None = None, *, quiet: bool = False) -> int:
    args = build_parser().parse_args(argv)
    if args.self_test:
        return run_self_test()

    try:
        root = args.root.resolve()
        chapter_filter = set(parse_chapter_csv(args.chapters)) if args.chapters else None
        needs_git = bool(args.spine_ref or args.git_chapters)
        repo = detect_repo(root, args.repo) if needs_git else None

        chapters: dict[int, ChapterData] = {}
        for ddir in args.draft_dir:
            chapters.update(load_chapters_from_dir(ddir, chapter_filter))
        for spec in args.git_chapters:
            assert repo is not None
            ref, req = parse_git_chapters_arg(spec)
            chapters.update(load_chapters_from_git(repo, ref, req, root, chapter_filter))
        if not args.draft_dir and not args.git_chapters:
            chapters.update(load_chapters_from_dir(root, chapter_filter))

        spine = load_spine_metadata(root, args.spine_ref, repo)
        report = audit_chapters(chapters, spine)

        if args.json_out is not None:
            args.json_out.parent.mkdir(parents=True, exist_ok=True)
            args.json_out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        if args.md_out is not None:
            args.md_out.parent.mkdir(parents=True, exist_ok=True)
            args.md_out.write_text(render_markdown(report), encoding="utf-8")
        if not quiet:
            print(render_stdout(report))
    except (AuditError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.strict and report["summary"]["findings_by_severity"]["error"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
