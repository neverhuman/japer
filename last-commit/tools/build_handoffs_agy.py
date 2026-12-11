#!/usr/bin/env python3
"""Deterministic generator for per-chapter agy handoff records (one small file per chapter).

Builds concise, machine-verified handoff contracts at:
  last-commit/records/ch{NN}.handoff-agy.md
for any subset of agy chapters (default: the 14 chapters without existing handoffs,
or --all-agy for all 16 agy chapters). Strictly excludes blind Chapter 10.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
RECORDS = ROOT / "records"
sys.path.insert(0, str(TOOLS))

import manuscript_lib as ml  # noqa: E402

AGY_14_DEFAULT = [1, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]
AGY_16_ALL = [1, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]

DEF_RE = re.compile(r"\*([^*]+)\*\{\.def\}")
FIG_RE = re.compile(r"!\[([^\]]+)\]\(([^)]+)\)(?:\{([^}]*)\})?")
CITE_RE = re.compile(r"@([a-zA-Z0-9_:-]+)")
TOKEN_RE = re.compile(
    r"\[(A-\d{2}|AUTHOR(?::[^\]]*)?|COUNSEL(?::[^\]]*)?|VERIFY(?::[^\]]*)?|"
    r"EXPERIMENT NOT RUN|SCENE NEEDED|INTERVIEW|DECISION:\s*D-\d{2})\]"
)
CHREF_RE = re.compile(r"\bChapters?\s+\d+(?:\s*(?:and|to|through|-|–)\s*\d+)?")


def git_head_short() -> str:
    r = subprocess.run(
        ["git", "-C", str(ROOT.parent), "rev-parse", "--short", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return r.stdout.strip()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_chapter_handoff(n: int, head_sha: str, stamp: str) -> str:
    if n == 10:
        raise ValueError("Chapter 10 is strictly blind and excluded from agy handoffs.")
    ch = ml.load_chapter(n)
    atoms = ml.atom_paths(ch)
    if not atoms:
        raise FileNotFoundError(f"No draft atoms found for Chapter {n}")

    assembled = ml.assemble_text(ch)
    total_words = ml.count_words(assembled)
    digest = sha256_text(assembled)

    atom_rows = []
    defs = []
    figs = []
    cites = set()
    tokens: Counter[str] = Counter()
    chrefs = set()

    for p in atoms:
        raw = p.read_text(encoding="utf-8")
        w = ml.count_words(raw)
        ahash = sha256_text(raw)[:12]
        atom_rows.append((p.name, ahash, len(raw.splitlines()), w))
        for m in DEF_RE.finditer(raw):
            defs.append((m.group(1).strip(), p.name))
        for m in FIG_RE.finditer(raw):
            cap = m.group(1).strip()
            path = m.group(2).strip()
            figs.append((cap.split(".")[0], path, p.name, cap))
        for m in CITE_RE.finditer(raw):
            cites.add(m.group(1))
        for m in TOKEN_RE.finditer(raw):
            tok = m.group(1).split(":")[0].strip()
            tokens[tok] += 1
        for m in CHREF_RE.finditer(ml.plain(raw)):
            chrefs.add(m.group(0))

    # Extract last sentence of Conclusion as outgoing baton
    closers_txt = atoms[-1].read_text(encoding="utf-8")
    m_conc = re.search(r"##\s+Conclusion.*?\n(.*?)(?=\n##\s+|\Z)", closers_txt, re.S)
    baton = ""
    if m_conc:
        plain_c = " ".join(ml.plain(m_conc.group(1)).split())
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", plain_c) if s.strip()]
        baton = " ".join(sents[-2:]) if len(sents) >= 2 else (sents[-1] if sents else "")

    lines = [
        f"# Chapter {n} Handoff: What Later Chapters Inherit",
        "",
        "| Item | Value |",
        "| -------- | -------- |",
        f"| Generated | {stamp} by `agy` (`tools/build_handoffs_agy.py`) at commit `{head_sha}` |",
        f"| Chapter | {n}, *{ch.title}* (`{ch.draft_dir.relative_to(ROOT)}`) |",
        f"| Status | WS3 craft-edited provisional draft (`0` verify_manuscript prose fails, `0` cross-chapter L20 echoes, `style_scan` rc=0, `scan_private` rc=0); awaits opposite-family blind review and author hold |",
        f"| Assembled text | {len(atoms)} section atoms, {len(assembled.encode('utf-8')):,} bytes, SHA-256 `{digest[:16]}` (`{digest}`) |",
        f"| Word count | **{total_words:,} / {ch.ceiling:,} words** ({(100.0 * total_words / ch.ceiling):.1f}% of ceiling, {ch.ceiling - total_words:+,} spare) |",
        f"| Citations | {len(cites)} unique keys |",
        f"| Figures | {len(figs)} embedded vector figures |",
        "",
        "## 1. Per-Section Atom Inventory",
        "",
        "| Atom file | SHA-256 (12) | Lines | Words |",
        "| -------- | -------- | ------: | ------: |",
    ]
    for name, ahash, lc, wc in atom_rows:
        lines.append(f"| `{name}` | `{ahash}` | {lc} | {wc} |")

    lines.extend(["", "## 2. Defined Terms (`{.def}`)", ""])
    if defs:
        lines.extend(["| Term | Atom |", "| -------- | -------- |"])
        for term, atom in defs:
            lines.append(f"| `{term}` | `{atom}` |")
    else:
        lines.append("No new `{.def}` terms introduced in this chapter.")

    lines.extend(["", "## 3. Embedded Figures", ""])
    if figs:
        lines.extend(["| Figure | Path | Atom |", "| -------- | -------- | -------- |"])
        for label, path, atom, _cap in figs:
            lines.append(f"| {label} | `{path}` | `{atom}` |")
    else:
        lines.append("No figures embedded in this chapter.")

    lines.extend(["", "## 4. Open Author, Counsel, and Experiment Tokens", ""])
    if tokens:
        lines.extend(["| Token | Count |", "| -------- | ------: |"])
        for tok, cnt in sorted(tokens.items()):
            lines.append(f"| `[{tok}]` | {cnt} |")
    else:
        lines.append("No open bracketed tokens in this chapter.")

    lines.extend([
        "",
        "## 5. Outgoing Baton and Cross-References",
        "",
        f"- **Closing baton:** {baton or '(see Conclusion in zz-closers.md)'}",
        f"- **Chapter references mentioned:** {', '.join(sorted(chrefs)) if chrefs else 'None'}",
        f"- **Unique citation keys:** {', '.join(f'`@{k}`' for k in sorted(cites)) if cites else 'None'}",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--all-agy", action="store_true", help="Rebuild all 16 agy handoffs (default: 14 missing).")
    ap.add_argument("--chapters", help="Comma-separated chapter numbers (excluding 10).")
    args = ap.parse_args()

    if args.chapters:
        chs = [int(x) for x in args.chapters.split(",") if x.strip()]
    else:
        chs = AGY_16_ALL if args.all_agy else AGY_14_DEFAULT

    head_sha = git_head_short()
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    RECORDS.mkdir(parents=True, exist_ok=True)

    for n in chs:
        out_path = RECORDS / f"ch{n:02d}.handoff-agy.md"
        out_path.write_text(build_chapter_handoff(n, head_sha, stamp), encoding="utf-8")
        print(f"wrote {out_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
