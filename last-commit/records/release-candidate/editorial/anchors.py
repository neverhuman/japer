"""Check the two frozen chapters at their consuming edition, without opening author worktrees."""
import base64
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

import yaml
from bs4 import BeautifulSoup
from check_rendered import text_tokens
from manuscript_lib import COMMENT_RE


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def figure_text(text, source, snapshot):
    # Values identify one published exhibit, so read them from the approved text
    # at the frozen pin. Only pass/fail and the input digest appear in the receipt.
    anchors = ("judged task labels", "sampling error only", "Do not present as independently verified acceptance",
               snapshot.group(1), snapshot.group(2), "different instant")
    normalized = " ".join(text.split()).lower().replace("‑", "-")
    for phrase in anchors:
        if phrase.lower() not in normalized:
            raise ValueError(f"Figure 10-2 lost a required feature in {source}")


def check(edition, stem, paperback, book):
    expected = {n: text_tokens(COMMENT_RE.sub(" ", (edition / f"ch{n:02}.md").read_text())) for n in (2, 10)}
    figure_spec = "last-commit/figures/ch10/fig-10-2-count-behind-the-headline.spec.md"
    spec = subprocess.check_output(["git", "show", f"d86a510:{figure_spec}"], cwd=book, text=True)
    snapshot = re.search(r"(\d{2}:\d{2}:\d{2} UTC), read (\d+\.\d+)", spec)
    if not snapshot:
        raise ValueError("Missing dashboard snapshot in the approved figure specification")
    formats = {}
    for suffix in (".html", ".artifact.html"):
        path = edition / (stem + suffix)
        html = BeautifulSoup(path.read_text(), "lxml")
        for n in expected:
            chapter = html.select_one(f"#ch-{n}")
            if text_tokens(chapter.get_text()) != expected[n]:
                raise ValueError(f"Chapter {n} token identity differs in {suffix}")
        img = html.select_one("#fig-10-2 img")
        figure_text(img["alt"], suffix + " alt", snapshot)
        data = base64.b64decode(img["src"].split(",", 1)[1])
        tree = ElementTree.fromstring(data)
        description = tree.find("{http://www.w3.org/2000/svg}desc")
        figure_text("".join(description.itertext()), suffix + " SVG description", snapshot)
        formats[path.name] = digest(path)
    for path in (paperback, edition / (stem + ".pdf")):
        extracted = subprocess.check_output(["pdftotext", "-layout", str(path), "-"]).decode()
        pages = extracted.split("\f")
        starts = {}
        for i, page in enumerate(pages):
            heading = re.match(r"\s*CHAPTER\s+(\d+)\s*\n", page)
            if heading:
                starts[int(heading[1])] = i
        for n, wanted in expected.items():
            chapter = "\n".join(pages[starts[n]:starts[n + 1]])
            if text_tokens(chapter, pdf_expected=wanted) != wanted:
                raise ValueError(f"Chapter {n} token identity differs in {path.name}")
            if n == 10:
                figure_page = [p for p in pages[starts[n]:starts[n+1]] if "Warning label (the metric" in p]
                if len(figure_page) != 1:
                    raise ValueError(f"Missing or ambiguous Figure 10-2 in {path.name}")
                figure_text(figure_page[0], path.name, snapshot)
        formats[path.name] = digest(path)
    pinned = subprocess.check_output(["git","show","5566422:last-commit/evidence/references-repos-agy.yaml"], cwd=book)
    target = {row["id"] for row in yaml.safe_load(pinned)["references"]}
    all_entries = yaml.safe_load((edition / "union-bibliography.yaml").read_text())["references"]
    rows = [row for row in all_entries if row["id"] in target]
    if len(target) != 29 or Counter(row["id"] for row in rows) != Counter({k:1 for k in target}):
        raise ValueError("Repository bibliography keys changed or duplicated")
    for row in rows:
        if not row.get("x-repository-url") or any("http" in str(v) for k,v in row.items() if k != "x-repository-url"):
            raise ValueError("Repository URL missing or present in a printable field")
    return {"tokens_per_chapter":{n:sum(c.values()) for n,c in expected.items()}, "formats_checked":formats,
            "figure_10_2":"footer, warning, task-label unit, interval caveat and accessible descriptions passed",
            "repository_bibliography_keys_checked":len(target),
            "frozen_chapter_sha256":{n:digest(edition / f"ch{n:02}.md") for n in expected}}
