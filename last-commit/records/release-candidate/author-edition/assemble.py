"""Apply the exact chapter edits to the verified author proof and its art."""

import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

import art_status
import navigation

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2]
BASE = BOOK / "build/author-review"
OUT = BOOK / "build/author-edition"
BASE_SHA = "5e2e049c02680ced2f686ded57a14463f68ecc64614499d4bdf9f28ac765847e"
FIGURE = re.compile(r'^!\[(.*)\]\((\.\./figures/[^)]+\.svg)\)\{#fig-([0-9]+-[0-9]+) alt="(.*)"\}$', re.M)


def axis(svg):
    old = "Leverage, T ÷ A (orders per baseline hour of attention)"
    if svg.count(old) != 1:
        raise ValueError("Unrecognized Figure 3-2 axis")
    svg = svg.replace(old, "Attention gain at fixed yield, T ÷ A (multiple of baseline)")
    return svg.replace(
        "The vertical axis shows leverage,",
        "The vertical axis gives a dimensionless multiple of baseline attention at fixed yield,",
    )


def assemble():
    md = (BASE / "author-review.md").read_bytes()
    if hashlib.sha256(md).hexdigest() != BASE_SHA:
        raise ValueError("Restore the verified author proof before generating this edition")
    text = md.decode()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "manuscript").mkdir(exist_ok=True)
    shutil.copytree(BASE / "figures", OUT / "figures", dirs_exist_ok=True)
    changes = {}
    for path in sorted((HERE / "edits").glob("ch??.json")):
        if path.stem in {"ch02", "ch10"}:
            raise ValueError("Frozen chapter")
        original = (BASE / (path.stem + ".md")).read_text().strip()
        updated = original
        edits = json.loads(path.read_text())
        for row in edits:
            if updated.count(row["old"]) != 1:
                raise ValueError(f"Ambiguous edit in {path.stem}")
            updated = updated.replace(row["old"], row["new"])
        if text.count(original) != 1:
            raise ValueError(path.stem)
        text = text.replace(original, updated)
        changes[path.stem] = len(edits)

    for section in ("preface", "appendices"):
        for edit in json.loads((HERE / "edits" / f"{section}.json").read_text()):
            if text.count(edit["old"]) != 1:
                raise ValueError(f"Ambiguous edit in {section}")
            text = text.replace(edit["old"], edit["new"])

    seen = set()

    def exhibit(match):
        caption, ref, number, alt = match.groups()
        if number not in art_status.LABELS and number != "3-2":
            return match[0]
        if number in seen:
            raise ValueError(number)
        seen.add(number)
        path = OUT / ref.removeprefix("../")
        src = path.with_suffix(".src.svg")
        if number == "3-2":
            data = axis(src.read_text()).encode()
        else:
            data = art_status.revise(number, src.read_bytes())
            alt = art_status.description(number, alt)
            caption = art_status.caption(number, caption)
        src.write_bytes(data)
        path.write_bytes(data)
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", path.with_suffix(".pdf"), path], check=True)
        return f'![{caption}]({ref}){{#fig-{number} alt="{alt}"}}'

    text = FIGURE.sub(exhibit, text)
    if seen != set(art_status.LABELS) | {"3-2"}:
        raise ValueError(f"Revised figure set {seen}")
    text = navigation.revise(text)
    for n in (2, 10):
        if text.count((BASE / f"ch{n:02}.md").read_text().strip()) != 1:
            raise ValueError(f"Changed frozen Chapter {n}")
    result = OUT / "author-edition.md"
    result.write_text(text)
    print(f"{sum(changes.values())} chapter edits, {len(seen)} revised figures", flush=True)
    return result
