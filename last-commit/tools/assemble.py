#!/usr/bin/env python3
"""Join a chapter's draft atoms into manuscript/chNN-<slug>.md.

The atoms are the drafting unit (docs/04-format.md): draft/<part>/<chapter>/
holds 00-opening.md, one sNN-<slug>.md per outline section, and zz-closers.md.
The assembled file is a build product with the format's front matter. Do not
edit it by hand; edit the atoms and run this again.

    python3 tools/assemble.py --chapters 2,10
    python3 tools/assemble.py --check      # exit 1 if a manuscript file is stale
"""

from __future__ import annotations

import argparse
import sys

from manuscript_lib import MANUSCRIPT, ROOT, atom_paths, assemble_text, chapter_numbers, load_chapter


def parse_chapters(value: str | None) -> list[int]:
    if not value:
        return [n for n in chapter_numbers() if atom_paths(load_chapter(n))]
    return [int(x) for x in value.split(",") if x.strip()]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chapters", help="comma-separated chapter numbers; default: every chapter with atoms")
    ap.add_argument("--status", default="drafted", help="front-matter status to record")
    ap.add_argument("--check", action="store_true", help="report stale manuscript files without writing")
    args = ap.parse_args()
    MANUSCRIPT.mkdir(exist_ok=True)
    stale = 0
    for n in parse_chapters(args.chapters):
        ch = load_chapter(n)
        atoms = atom_paths(ch)
        if not atoms:
            print(f"ch{n:02d}: no atoms in {ch.draft_dir.relative_to(ROOT)}")
            continue
        status = args.status
        if ch.manuscript_path.exists():
            # Keep a recorded status unless one is given.
            for line in ch.manuscript_path.read_text().splitlines()[:12]:
                if line.startswith("status:") and args.status == "drafted":
                    status = line.split(":", 1)[1].strip()
        text = assemble_text(ch, status=status)
        if args.check:
            if not ch.manuscript_path.exists() or ch.manuscript_path.read_text() != text:
                print(f"stale: {ch.manuscript_path.relative_to(ROOT)}")
                stale += 1
            continue
        ch.manuscript_path.write_text(text)
        print(f"ch{n:02d}: {len(atoms)} atoms -> {ch.manuscript_path.relative_to(ROOT)}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
