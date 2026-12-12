"""Produce the reading PDF and the 7 by 10 paperback from the same author source."""

import json
import subprocess
from assemble import BASE, BOOK, OUT


def run(args, log):
    with (OUT / log).open("w") as stream:
        subprocess.run(args, cwd=OUT, stdout=stream, stderr=subprocess.STDOUT, check=True)


def build():
    meta = json.loads((BASE / "metadata.yaml").read_text())
    meta.update(draftline="Author working edition · review copy", barline="Author working edition")
    metadata = OUT / "metadata.yaml"
    metadata.write_text(json.dumps(meta))
    template = BASE / "edition-overlays/build-src"
    args = [
        "pandoc",
        "--from=markdown+smart",
        "--citeproc",
        "--csl",
        BOOK / "build-src/csl/chicago-notes-bibliography-access-dates.csl",
        "--metadata",
        f"lc-root={OUT}",
        "--metadata",
        "suppress-bibliography=true",
        "--lua-filter",
        template / "filters/book.lua",
        "--resource-path",
        f"{OUT}/manuscript:{OUT}",
        "--metadata-file",
        metadata,
        "--bibliography",
        BASE / "union-bibliography.yaml",
        "--top-level-division=chapter",
        "--template",
        template / "book.latex",
        "-o",
        "author-edition.tex",
        "author-edition.md",
    ]
    run(args, "pandoc.log")
    if (OUT / "pandoc.log").stat().st_size:
        raise ValueError("Unexpected Pandoc diagnostics")
    tex = OUT / "author-edition.tex"
    text = tex.read_text()
    if text.count(r"\printindex") != 1:
        raise ValueError("Missing index")
    # Keep review labels legible where a column or page break could split one.
    for first, following, marker in (
        (15, 16, r"\lctoken{EXPERIMENT NOT RUN}"),
        (20, 21, r"\lctoken{VERIFY}"),
    ):
        start = rf"\label{{ch-{first}}}"
        end = rf"\label{{ch-{following}}}"
        before, chapter = text.split(start, 1)
        chapter, after = chapter.split(end, 1)
        chapter = chapter.replace(marker, r"\mbox{" + marker + "}")
        text = before + start + chapter + end + after
    tex.write_text(text.replace(r"\printindex", r"\cleardoublepage\markboth{Index}{Index}\printindex"))
    run(
        ["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", "author-edition.tex"],
        "typesetting.log",
    )
    run(
        [
            "make",
            "-C",
            BOOK,
            "--old-file=pdf",
            "NAME=author-edition/author-edition",
            "CHAPTERS=" + ",".join(map(str, range(1, 22))),
            "paperback",
        ],
        "paperback.log",
    )
