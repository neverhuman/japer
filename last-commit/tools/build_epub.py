#!/usr/bin/env python3
"""Build and structurally validate an Amazon KDP / Apple Books EPUB3 eBook.

Usage:
    python3 tools/build_epub.py \
        --markdown build/the-last-commit-reader.md \
        --cover cover/ebook-front-1600x2560.png \
        --output build/The-Last-Commit.epub
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "build-src"
CSL = SRC / "csl" / "chicago-notes-bibliography-access-dates.csl"
CSS = SRC / "epub.css"
BIBS = sorted((ROOT / "evidence").glob("references*.yaml"))


def build_epub(md: Path, cover: Path, output: Path, mode: str = "reader", root: Path = ROOT) -> list[str]:
    src = root / "build-src"
    csl = src / "csl" / "chicago-notes-bibliography-access-dates.csl"
    css = src / "epub.css"
    bibs = sorted((root / "evidence").glob("references*.yaml"))

    # Strip raw LaTeX \printindex so it never prints literally in EPUB3
    clean_md = output.with_suffix(".epub.md")
    clean_md.write_text(md.read_text(encoding="utf-8").replace("\n\\printindex", ""), encoding="utf-8")

    cmd = [
        "pandoc",
        "--from=markdown+smart",
        "--to=epub3",
        "--citeproc",
        "--csl", str(csl),
        "--metadata", "title=The Last Commit",
        "--metadata", "subtitle=Agentic Engineering from the First Agent to the Autonomous Fleet",
        "--metadata", "author=Jepson Taylor",
        "--metadata", "lang=en-US",
        "--metadata", f"lc-root={root}",
        "--metadata", f"lc-mode={mode}",
        "--metadata", "suppress-bibliography=true",
        "--lua-filter", str(src / "filters" / "book.lua"),
        "--resource-path", f"{root / 'manuscript'}:{root}",
        "--epub-cover-image", str(cover),
        "--css", str(css),
        "--toc",
        "--toc-depth=2",
        "--split-level=1",
        "-o", str(output),
        str(clean_md),
    ]
    for bib in bibs:
        cmd += ["--bibliography", str(bib)]

    r = subprocess.run(cmd, text=True, capture_output=True)
    clean_md.unlink(missing_ok=True)
    if r.returncode != 0:
        print(r.stderr)
        raise SystemExit("pandoc (epub3) failed")
    return [w for w in r.stderr.splitlines() if w.strip()]


def validate_epub(output: Path, mode: str = "reader") -> dict:
    with zipfile.ZipFile(output, "r") as zf:
        infos = zf.infolist()
        if not infos or infos[0].filename != "mimetype":
            raise SystemExit("EPUB3 invalid: first ZIP entry must be 'mimetype'")
        if infos[0].compress_type != zipfile.ZIP_STORED:
            raise SystemExit("EPUB3 invalid: 'mimetype' must be stored uncompressed")
        if zf.read("mimetype").decode("ascii").strip() != "application/epub+zip":
            raise SystemExit("EPUB3 invalid: wrong mimetype content")

        names = set(zf.namelist())
        xhtml_count = svg_count = inline_svg_count = img_count = 0
        all_text: list[str] = []
        for name in sorted(names):
            if name.endswith((".xhtml", ".opf", ".ncx", ".xml")):
                raw = zf.read(name)
                try:
                    root_el = ET.fromstring(raw)
                except ET.ParseError as exc:
                    raise SystemExit(f"EPUB3 XML parse error in {name}: {exc}") from exc
                if name.endswith(".xhtml"):
                    xhtml_count += 1
                    inline_svg_count += sum(
                        1 for el in root_el.iter() if el.tag.endswith("}svg") or el.tag == "svg"
                    )
                    all_text.append("".join(root_el.itertext()))
            elif name.endswith((".svg", ".svgz")):
                svg_count += 1
            elif name.endswith((".png", ".jpg", ".jpeg")):
                img_count += 1

        if img_count < 1:
            raise SystemExit("EPUB3 invalid: cover image missing")

        joined = "\n".join(all_text)
        leaks = {}
        if mode == "reader":
            for label, pat in (
                ("DECISION", r"\[DECISION:"),
                ("A-nn", r"\[A-\d{2}\]"),
                ("VERIFY", r"\[VERIFY\]"),
                ("COUNSEL", r"\[COUNSEL\]"),
                ("SCENE NEEDED", r"\[SCENE NEEDED"),
                ("INTERVIEW", r"\[INTERVIEW"),
                ("Luna", r"\bLuna\b"),
            ):
                hits = re.findall(pat, joined, re.I)
                if hits:
                    leaks[label] = len(hits)

        return {
            "epub": str(output),
            "bytes": output.stat().st_size,
            "xhtml_files": xhtml_count,
            "svg_figures": svg_count,
            "inline_svg_figures": inline_svg_count,
            "raster_images": img_count,
            "reader_leaks": leaks,
            "text_chars": len(joined),
        }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--markdown", type=Path, required=True)
    ap.add_argument("--cover", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--mode", choices=("reader", "review"), default="reader")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args()

    warnings = build_epub(args.markdown, args.cover, args.output, mode=args.mode, root=args.root)
    report = validate_epub(args.output, mode=args.mode)
    report["pandoc_warnings"] = warnings
    for k, v in report.items():
        print(f"{k}: {v}")
    if warnings or report["reader_leaks"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
