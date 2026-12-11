"""Verify the author edition against its frozen anchors, printed pages and reader links."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from xml.etree import ElementTree as ET

import yaml
from navigation import CARDS, FORMS

BOOK = Path(__file__).resolve().parents[3]
OUT = BOOK / "build/author-edition"
BASE = BOOK / "build/author-review"
sys.path.insert(0, str(BOOK / "tools"))
from check_rendered import text_tokens
from manuscript_lib import COMMENT_RE

FIG = re.compile(r'^!\[(Figure ([0-9]+-[0-9]+)\..*?)\]\((\.\./figures/[^)]+)\)\{#fig-\2 alt="([^"\n]+)"\}$', re.M)
VIEWS = {
    "3-2": "Attention gain at fixed yield",
    "5-4": "Full protocol; see Appendix C for pilot results",
    "8-6": "Pilot: 60 submissions, 12 parent orders",
    "16-4": "E-7 scored 48 artifacts on 12 families",
    "17-3": "Subsequent E-7 pilot: 48 artifacts on 12 families",
    "17-4": "Four arms supplied 48 selected artifacts",
}


def run(*args):
    return subprocess.check_output(args, text=True)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s).lower() if c.isalnum())


def source_checks():
    source = (OUT / "author-edition.md").read_text()
    base = (BASE / "author-review.md").read_text()
    figs = FIG.findall(source)
    require(len(figs) == 103 and [f[1] for f in figs] == [f[1] for f in FIG.findall(base)], "Numbered figure set")
    frozen = {n: (BASE / f"ch{n:02}.md").read_text().strip() for n in (2, 10)}
    for n, chapter in frozen.items():
        require(source.count(chapter) == 1, f"Frozen source {n}")
    for caption, number, file, alt in figs:
        if number in VIEWS:
            path = OUT / file.removeprefix("../")
            editable = ET.parse(path.with_suffix(".src.svg"))
            labels = " ".join("".join(node.itertext()) for node in editable.iter() if node.tag.endswith("}text"))
            require(VIEWS[number] in labels, f"Revised figure {number}")
            require(bool(alt.strip()), f"Missing accessible description {number}")
    cited = set(re.findall(r"(?<!\w)@([\w.-]+)", source))
    refs = {r["id"] for r in yaml.safe_load((BASE / "union-bibliography.yaml").read_text())["references"]}
    require(cited <= refs, "Unresolved source citation")
    require(not (OUT / "pandoc.log").read_text().strip(), "Pandoc diagnostics")
    tex = (OUT / "author-edition.tex").read_text()
    for anchor, terms in FORMS.values():
        start = tex.index(r"\label{" + anchor + "}")
        for term in terms.split("; "):
            require(r"\index{" + term + "}" in tex[start:start + 450], f"Form index entry {anchor}")
    return source, figs, frozen, {"figures": len(figs), "citation_keys": len(cited),
                                  "frozen_source": sorted(frozen), "sha256": sha256(source.encode()).hexdigest()}


def verify_pdf(pdf, log, source, figs, frozen, digital):
    pages = run("pdftotext", "-layout", pdf, "-").rstrip("\f").split("\f")
    starts = {}
    for p, text in enumerate(pages):
        match = re.match(r"\s*CHAPTER\s+(\d+)\s*\n", text)
        if match:
            starts[int(match[1])] = p
    require(sorted(starts) == list(range(1, 22)), "Chapter order in " + pdf.name)
    for n, chapter in frozen.items():
        expect = text_tokens(COMMENT_RE.sub(" ", chapter))
        rendered = "\n".join(pages[starts[n]:starts[n + 1]])
        require(text_tokens(rendered, pdf_expected=expect) == expect, f"Frozen markers in chapter {n}")
    expected = text_tokens(COMMENT_RE.sub(" ", source))
    require(text_tokens("\n".join(pages), pdf_expected=expected) == expected, "Whole-book review markers")
    diagnostics = log.read_text(errors="replace")
    require(not re.search(r"Missing character:|(?:Reference|Citation) [^\n]+ undefined|There were undefined references|Overfull \\[hv]box", diagnostics), "Typesetting error in " + log.name)
    aux = log.with_suffix(".aux").read_text()
    folios = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{[^}]*\}\{(\d+)\}", aux))
    physical = lambda key: int(folios[key]) + starts[1]
    forms = {}
    idx = log.with_suffix(".idx").read_text()
    ind = log.with_suffix(".ind").read_text()
    for title, (anchor, terms) in FORMS.items():
        p = physical(anchor)
        folio = folios[anchor]
        require(norm(title) in norm(pages[p - 1]), f"Form title on page {p}: {anchor}")
        for term in terms.split("; "):
            require(re.search(r"\\indexentry\{" + re.escape(term) + r"(?:\|[^}]*)?\}\{" + folio + r"\}", idx), f"Form index folio {term} -> {folio}")
            entry = re.search(r"(?ms)^\s*\\item " + re.escape(term) + r", (.*?)(?=\n\s*\\(?:item|indexspace|end))", ind)
            require(entry and re.search(r"(?<!\d)" + folio + r"(?!\d)", entry[1]), f"Index entry {term} on {folio}")
        forms[anchor] = {"physical": p, "folio": int(folio)}
    tc = re.search(r"\\contentsline \{chapter\}\{Index\}\{(\d+)\}", log.with_suffix(".toc").read_text())
    first_index = int(tc[1]) + starts[1]
    raw_index = run("pdftotext", "-raw", "-f", str(first_index), pdf, "-")
    for title, (anchor, terms) in FORMS.items():
        for term in terms.split("; "):
            printed = re.search(r"(?m)^" + re.escape(term) + r", ([0-9, –-]+(?:\n[0-9][0-9, –-]*)*)", raw_index)
            require(printed and folios[anchor] in re.findall(r"\d+", printed[1]), f"Printed index locator for {term}")
    index_heads = []
    for p in range(first_index + 1, len(pages) + 1):
        lines = [line.strip() for line in pages[p - 1].splitlines() if line.strip()]
        if len(lines) > 2:
            require(bool(re.fullmatch(r"(?:Index\s+\d+|\d+\s+Index)", lines[0], re.I)), f"Wrong index running head p{p}: {lines[0]}")
            index_heads.append(p)
    require(index_heads, "Index continuation headers")
    cards = {anchor: physical(anchor) for title, anchor in CARDS.values()}
    card_pages = {}
    for card, (title, anchor) in CARDS.items():
        key = next(k for k in folios if k.startswith(card.lower() + "-e-"))
        p = physical(key)
        # A long title can push the line following the heading onto the next page.
        require(norm("Recorded result: " + title) in norm(pages[p-1] + pages[p]), f"Printed result locator {card}")
        card_pages[anchor] = p
    if digital:
        for anchor, p in card_pages.items():
            actual = run("mutool", "show", pdf, f"pages/{p}/Annots/*/A/D", f"pages/{p+1}/Annots/*/A/D")
            require(f"({anchor})" in actual, f"Result link missing on its protocol card: {anchor}")
        dest = run("pdfinfo", "-dests", pdf)
        links = run("mutool", "show", pdf, "pages/*/Annots/*/A/D")
        for anchor in [a for _, a in CARDS.values()] + ["scorecard-form", "cohort-form", "contract-form"]:
            require(re.search(r'(?m)^\s*' + str(physical(anchor)) + r'\s+.*"' + anchor + '"$', dest), f"Missing or wrong destination {anchor}")
            require(f"({anchor})" in links, f"Missing clickable link {anchor}")

    measurements = []
    views = {}
    size = re.search(r"Page size:\s*([\d.]+) x ([\d.]+) pts", run("pdfinfo", pdf))
    pw, ph = map(float, size.groups())
    for name, (caption, number, file, alt) in enumerate(figs, 1):
        p = physical("fig-" + number)
        text = pages[p - 1]
        require(norm(COMMENT_RE.sub(" ", caption)) in norm(text), f"Printed figure caption {number} p{p}")
        if number in VIEWS:
            require(norm(VIEWS[number]) in norm(text), f"Visible revised figure {number} p{p}")
            views[number] = p
        # TeX emits one uniform scaling and one page translation per included PDF.
        contents = run("mutool", "show", "-b", pdf, f"pages/{p}/Contents")
        pat = r"1 0 0 1 ([-.\d]+) ([-.\d]+) cm\s+q\s+([.\d]+) 0 0 ([.\d]+) 0 0 cm\s+q\s+1 0 0 1 0 0 cm\s+/Im" + str(name) + r" Do"
        m = re.search(pat, contents)
        require(m, f"Cannot locate placed figure {number} on physical p{p}")
        x, y, sx, sy = map(float, m.groups())
        rect = ET.parse((OUT / file.removeprefix("../")).with_suffix(".src.svg")).getroot().get("viewBox")
        _, _, w, h = map(float, rect.split())
        require(x >= 0 and y >= 0 and x + w * sx <= pw and y + h * sy <= ph, f"Figure overruns page {p}")
        measurements.append(min(x, y, pw-x-w*sx, ph-y-h*sy))
    return {"sha256": sha256(pdf.read_bytes()).hexdigest(), "pages": len(pages), "captions": len(figs),
            "revised_views_physical": views, "forms": forms, "results_physical": cards,
            "index_start_physical": first_index, "index_running_heads": len(index_heads),
            "minimum_figure_to_trim_pt": round(min(measurements), 2), "review_markers": sum(expected.values())}


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--source-only", action="store_true")
    cli.add_argument("--reading-only", action="store_true")
    args = cli.parse_args()
    source, figs, frozen, result = source_checks()
    if not args.source_only:
        result["reading"] = verify_pdf(OUT / "author-edition.pdf", OUT / "author-edition.log", source, figs, frozen, True)
        if not args.reading_only:
            kdp = OUT / "author-edition-kdp"
            result["paperback"] = verify_pdf(kdp / "paperback-interior-proof.pdf", kdp / "paperback-proof.log", source, figs, frozen, False)
    print(json.dumps(result, indent=2))
