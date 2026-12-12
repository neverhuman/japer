#!/usr/bin/env python3
"""Write the evidence pack for a chapter: every entry it may use, and nothing else.

The researcher's product in the runbook loop (docs/08-production.md, step 1):
each ledger entry the brief names, its class and mark, its printable wording
(ledger section 9), and, for dagger entries, the result of re-verification.

Sources read: the chapter file's Meta evidence list and Thesis box; each section
file's Evidence to load and Allowed claims; docs/05-evidence-ledger.md (rows,
scene bank, gap registers, blockers, section 9); docs/02-spine.md (theses, gap
ledger); docs/07-experiments.md; docs/10-decisions.md; evidence/reverification.md;
evidence/ledger-additions.md; evidence/cohort-tally.md.

    python3 tools/evidence_pack.py --chapters 2,10   # writes records/chNN.evidence.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manuscript_lib import DOCS, EVIDENCE, RECORDS, ROOT, load_chapter, md_fields  # noqa: E402
from manuscript_lib import inputs_digest, pack_inputs, pack_is_stale  # noqa: E402
from verify_manuscript import private_terms, redact  # noqa: E402

import yaml  # noqa: E402

# A ledger row's source cell names files like "deploy `docs/scorecard.md`"; the word before the
# path picks the repository when a system has several.
REPO_HINT = {"portal": "jeryu", "deploy": "jeryu-deploy", "standard": "jankurai-audit-standard"}
# Source cells that name a file by its role, not its path.
ROLE_KEYS = {"AD": {"playbook": "admiralty-playbook", "metric dictionary": "admiralty-metric-dictionary"}}
SYSTEM_REPOS = {"AD": ("admiralty",), "JY": ("jeryu", "jeryu-deploy"), "JK": ("jankurai",)}


def bibliography() -> list[dict]:
    refs: list[dict] = []
    for p in sorted(EVIDENCE.glob("references*.yaml")):
        refs += (yaml.safe_load(p.read_text()) or {}).get("references", [])
    return refs


def cite_line(id_: str, row: str, refs: list[dict], privates) -> str:
    """The citation key(s) for a repository row, matched from its source cell to the bibliography URLs."""
    m = re.match(r"R-([A-Z]{2})-", id_)
    if not m:
        return ""
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    src = cells[-1] if cells else ""
    pairs = re.findall(r"(?:(\w+)\s+)?`([^`]+)`", src)
    if not pairs:
        roles = [k for word, k in ROLE_KEYS.get(m.group(1), {}).items() if word in src.lower()]
        return "Cite as: [" + "; ".join("@" + k for k in roles) + "]" if roles else ""
    if m.group(1) not in SYSTEM_REPOS:
        return f"Cite as: no key yet (no repository is mapped for R-{m.group(1)} rows; ask the lead before citing)"
    if any(rx.search(path) for _, path in pairs for rx, _label in privates):
        return ("Cite as: none. A source file name carries a private name (L11), so a note would print it. "
                "State the fact without the path, or leave this row out.")
    keys: list[str] = []
    missing: list[str] = []
    for qual, path in pairs:
        found = False
        for r in refs:
            mm = re.match(r"https://github\.com/[^/]+/([^/]+)/blob/[0-9a-f]+/(.+)$", r.get("URL", ""))
            if not mm or mm.group(2) != path:
                continue
            repo = mm.group(1)
            if qual in REPO_HINT and repo != REPO_HINT[qual]:
                continue
            if not any(repo.startswith(s) for s in SYSTEM_REPOS[m.group(1)]):
                continue
            found = True
            if r["id"] not in keys:
                keys.append(r["id"])
        if not found:
            missing.append(path)
    line = "Cite as: [" + "; ".join("@" + k for k in keys) + "]" if keys else "Cite as: no key yet"
    if missing:
        line += f" (no key in evidence/references*.yaml for {', '.join(missing)}; ask the lead before citing it)"
    return line

ID_RE = re.compile(r"\b((?:R-[A-Z]{2}|GAP|LAB|[TEABCDSXMLG])-\d{1,3}[a-z]?|G-[A-Z]{2})\b")
RANGE_RE = re.compile(r"\b(R-[A-Z]{2}|[A-Z]+)-(\d{1,2}) to (?:R-[A-Z]{2}-|[A-Z]+-)?(\d{1,2})\b")


def expand(text: str) -> list[str]:
    ids: list[str] = []
    for m in RANGE_RE.finditer(text):
        width = len(m.group(2))
        for k in range(int(m.group(2)), int(m.group(3)) + 1):
            ids.append(f"{m.group(1)}-{k:0{width}d}")
    ids += ID_RE.findall(text)
    seen: set[str] = set()
    out = []
    for i in ids:
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


def rows_for(text: str, id_: str) -> list[str]:
    """Table rows whose first cell names the ID."""
    out = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = line.split("|")
        if len(cells) > 2 and re.search(r"(?<![\w-])" + re.escape(id_) + r"(?![\w-])", cells[1]):
            out.append(line.strip())
    return out


def block_for(text: str, heading_prefix: str) -> str:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if re.match(re.escape(heading_prefix) + r"(?![\w-])", line):
            j = i + 1
            while j < len(lines) and not lines[j].startswith(("## ", "### ")):
                j += 1
            return "\n".join(lines[i:j]).strip()
    return ""


def reverification() -> dict[str, str]:
    p = EVIDENCE / "reverification.md"
    out: dict[str, str] = {}
    if p.exists():
        for line in p.read_text().splitlines():
            m = re.match(r"^\|\s*((?:R-[A-Z]{2}|[A-Z])-\d{2}[a-z]?)\s*\|", line)
            if m:
                out[m.group(1)] = line.strip()
    return out


def pack(n: int) -> str:
    ch = load_chapter(n)
    ledger = (DOCS / "05-evidence-ledger.md").read_text()
    spine = (DOCS / "02-spine.md").read_text()
    exps = (DOCS / "07-experiments.md").read_text()
    outcomes = (ROOT / "experiments" / "RESULTS_SUMMARY.md").read_text()
    decisions = (DOCS / "10-decisions.md").read_text()
    additions = (EVIDENCE / "ledger-additions.md").read_text() if (EVIDENCE / "ledger-additions.md").exists() else ""
    rever = reverification()
    rever_path = EVIDENCE / "reverification.md"
    rever_text = rever_path.read_text() if rever_path.exists() else ""
    refs = bibliography()
    privates = private_terms()

    named = expand(ch.fields.get("Meta", "")) + expand(ch.fields.get("Thesis box", ""))
    # Every ID the chapter file names anywhere (body text can cite IDs its Meta line leaves out).
    named += expand(ch.outline_dir.joinpath("00-chapter.md").read_text())
    named += expand(ch.fields.get("Devices", "")) + expand(ch.fields.get("Open problems", ""))
    named += expand(ch.fields.get("Opening", "")) + expand(ch.fields.get("Agent instructions", ""))
    per_section: dict[str, list[str]] = {}
    for s in ch.sections:
        ids = expand(s.evidence) + expand(s.allowed_claims)
        per_section[s.number] = list(dict.fromkeys(i for i in ids if i != "NONE"))
        named += per_section[s.number]
    ids = []
    for i in named:
        if i not in ids:
            ids.append(i)
    # Rows the ledger derives from a named row ("computed from R-AD-18") travel with it.
    for line in ledger.splitlines():
        m = re.match(r"^\|\s*\**((?:R-[A-Z]{2}|[A-Z])-\d{2}[a-z]?)\b.*\|\s*computed from ([^|]+)\|", line)
        if m and m.group(1) not in ids and any(x in ids for x in expand(m.group(2))):
            ids.append(m.group(1))

    for i in list(ids):
        if not i.startswith("S-"):
            continue
        srow = rows_for(ledger, i)
        if not srow:
            continue
        cells = [c.strip() for c in srow[0].strip().strip("|").split("|")]
        for b in (expand(cells[2]) if len(cells) > 2 else []):
            if b != i and b not in ids and (b in rever or block_for(rever_text, f"### {b}")):
                ids.append(b)

    out = [
        f"# Evidence pack: Chapter {n}, {ch.title}",
        "",
        f"<!-- inputs: {inputs_digest(pack_inputs(ch))} -->",
        "",
        "Generated by `tools/evidence_pack.py`. Do not edit; fix the sources and run it again.",
        "`tools/evidence_pack.py --check` reports a pack whose inputs (ledger, re-reads, additions, spine, the chapter's",
        "outline files, the bibliography) have changed since it was written. Private names are redacted to their labels.",
        "A drafter may use these entries and no others. Print no sentence wider than its row.",
        "Dates in the ledger are day first; the manuscript writes October 18, 2026.",
        "",
        "## Per section",
        "",
    ]
    for s in ch.sections:
        allowed = s.allowed_claims.strip().replace("\n", " ")
        ev = ", ".join(per_section[s.number]) or "none (teaching, not a measured claim)"
        out.append(f"- **{s.number} {s.title}** ({s.words} words). Evidence: {ev}. Allowed: {allowed}")
    out += ["", "## Entries", ""]
    for i in ids:
        found: list[str] = []
        if i.startswith(("T-", "GAP-")):
            found = rows_for(spine, i)
        elif i.startswith("E-"):
            found = rows_for(exps, i) or [l.strip() for l in exps.splitlines() if re.search(r"\b" + re.escape(i) + r"\b", l)][:3]
        elif i.startswith("D-"):
            found = rows_for(decisions, i)
        elif i.startswith("L-"):
            found = rows_for(additions, i)
        elif i.startswith("G-"):
            blk = block_for(ledger, f"### {i}")
            if blk.startswith("### "):
                blk = blk.split("\n", 1)[1].strip() if "\n" in blk else ""
            found = [blk] if blk else []
        else:
            found = rows_for(ledger, i)
            if i.startswith("A-"):
                found += rows_for(decisions, i)
        if not found:
            # V4 adds one-line source locators outside the original tables.
            found = [line for line in additions.splitlines()
                     if line.startswith((f"- {i} — ", f"{i}. "))]
        out.append(f"### {i}")
        out.append("")
        corr = block_for(rever_text, f"### {i}")
        body = corr.split("\n", 1)[1].strip() if corr and "\n" in corr else ""
        if body:
            # The re-read comes first, so nobody copies superseded ledger wording before reaching its correction.
            out += ["**Governing wording.** The re-read at the pin below and the ledger row after it must both hold: "
                    "print nothing wider than either. Where they differ, the narrower governs; a conflict goes to the lead.",
                    "", body, ""]
            if i in rever:
                out += ["Re-verification: " + rever[i], ""]
            out += ["**Ledger row, kept for provenance.** Any wording here that the re-read above narrows or corrects is "
                    "superseded. Do not copy it.", ""]
            out.extend(found or ["NOT FOUND in the governing files. Do not use."])
        else:
            out.extend(found or ["NOT FOUND in the governing files. Do not use."])
            if i in rever:
                out += ["", "Re-verification: " + rever[i]]
            elif "†" in " ".join(found[:1]):
                out += ["", "Re-verification: none recorded. A sentence using this entry carries [VERIFY]."]
        cite = cite_line(i, found[0], refs, privates) if found else ""
        if cite:
            out += ["", cite]
        result = rows_for(outcomes, i)
        if result:
            out += ["", "Historical outcome and limitations from `experiments/RESULTS_SUMMARY.md`.", "", *result]
        if i.startswith("S-") and found:
            # A scene rests on the entries its row names; their re-read governs the scene's wording.
            cells = [c.strip() for c in found[0].strip().strip("|").split("|")]
            bases = [b for b in expand(cells[2]) if b != i] if len(cells) > 2 else []
            for b in bases:
                if block_for(rever_text, f"### {b}") or b in rever:
                    out += ["", f"This scene rests on {b}. Its re-read (under {b} in this pack) governs: tell the scene only as far as that re-read supports, and heed its cautions."]
        out.append("")
    adds = block_for(additions, f"## Chapter {n}")
    if adds:
        body = adds.split("\n", 1)[1].strip() if "\n" in adds else ""
        out += ["## Ledger additions for this chapter (evidence/ledger-additions.md)", "",
                "Lineage sources, checked; cite with the key, quote only the words given, once.", "", body, ""]
    sec9 = block_for(ledger, "## 9. Sentences a technical editor can defend today")
    sec9 = sec9.split("\n", 1)[1].strip() if "\n" in sec9 else sec9
    out += ["## Ledger section 9: sentences a technical editor can defend today", "", sec9, ""]
    tally = EVIDENCE / "cohort-tally.md"
    if n in (3, 10, 14, 21) and tally.exists():
        out += ["## The cohort tally, reproduced for this edition", "", tally.read_text().split("\n", 2)[2], ""]
    return redact("\n".join(out)).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chapters", required=True)
    ap.add_argument("--check", action="store_true", help="report stale packs without writing; exit 1 if any")
    args = ap.parse_args()
    RECORDS.mkdir(exist_ok=True)
    if args.check:
        stale = [n for n in [int(x) for x in args.chapters.split(",")] if pack_is_stale(load_chapter(n)) is not False]
        for n in stale:
            print(f"stale or missing: records/ch{n:02d}.evidence.md")
        return 1 if stale else 0
    for n in [int(x) for x in args.chapters.split(",")]:
        p = RECORDS / f"ch{n:02d}.evidence.md"
        p.write_text(pack(n))
        print(f"wrote {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
