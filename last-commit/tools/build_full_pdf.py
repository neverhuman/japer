#!/usr/bin/env python3
"""Stitch standalone 7x10 Front Cover + Reader Interior + Back Cover into a flagship Full-Edition PDF.

Usage:
    python3 tools/build_full_pdf.py \
        --front cover/front-7x10.pdf \
        --interior build/the-last-commit-reader-screen.pdf \
        --back cover/back-7x10.pdf \
        --output build/The-Last-Commit-Full-Edition.pdf
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


def pdf_pages(path: Path) -> int:
    out = subprocess.check_output(["pdfinfo", str(path)], text=True)
    m = re.search(r"^Pages:\s+(\d+)", out, re.M)
    if not m:
        raise RuntimeError(f"Could not read page count from {path}")
    return int(m.group(1))


def unembedded_fonts(path: Path) -> list[str]:
    out = subprocess.check_output(["pdffonts", str(path)], text=True)
    lines = out.splitlines()[2:]
    return [ln for ln in lines if " no " in ln[55:75]]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--front", type=Path, required=True)
    ap.add_argument("--interior", type=Path, required=True)
    ap.add_argument("--back", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    if not shutil.which("pdfunite"):
        raise SystemExit("pdfunite is required")
    for p in (args.front, args.interior, args.back):
        if not p.exists():
            raise SystemExit(f"missing input PDF: {p}")

    expected = pdf_pages(args.front) + pdf_pages(args.interior) + pdf_pages(args.back)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["pdfunite", str(args.front), str(args.interior), str(args.back), str(args.output)],
        check=True,
    )
    actual = pdf_pages(args.output)
    if actual != expected:
        raise SystemExit(f"page count mismatch: got {actual}, expected {expected}")
    bad_fonts = unembedded_fonts(args.output)
    if bad_fonts:
        raise SystemExit(f"unembedded fonts found ({len(bad_fonts)}): {bad_fonts[:3]}")

    size_mb = args.output.stat().st_size / (1024 * 1024)
    print(f"build_full_pdf: {args.output} ({actual} pages, {size_mb:.2f} MB, 0 unembedded fonts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
