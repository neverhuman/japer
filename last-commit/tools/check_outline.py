"""Check the outline tree against the frozen part briefs.

Fails on a dropped section, a drifted word budget, a broken link, or a
section file that has started to carry another edition's chapter title.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from outline_lib import (  # noqa: E402
    CHAPTER_DIRS,
    CEILINGS,
    FOREIGN_TITLES,
    PAGES,
    PART_META,
    ROOT,
    load_parts,
    section_filename,
)

OUTLINE = ROOT / "outline"
MAP = OUTLINE / "00-book-map.md"


def _front_matter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing front matter")
    end = text.index("\n---\n", 4)
    raw = text[4:end]
    fields: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    return fields


def _body(text: str) -> str:
    end = text.index("\n---\n", 4)
    return text[end + 5 :]


def main() -> int:
    errors: list[str] = []
    parts = load_parts()
    chapters = [chapter for part in parts for chapter in part.chapters]
    if len(chapters) != 21:
        errors.append(f"parser found {len(chapters)} chapters, expected 21")
    section_count = sum(len(chapter.sections) for chapter in chapters)
    if section_count != 241:
        errors.append(f"parser found {section_count} sections, expected 241")

    map_text = MAP.read_text() if MAP.exists() else ""
    if not map_text:
        errors.append("outline/00-book-map.md is missing")

    part_dirs = sorted({CHAPTER_DIRS[n][0] for n in CHAPTER_DIRS})
    if part_dirs != sorted(PART_META):
        errors.append("part directory map does not match PART_META")
    for directory in part_dirs:
        path = OUTLINE / directory / "00-part.md"
        if not path.exists():
            errors.append(f"missing {path.relative_to(ROOT)}")
        elif f"]({directory}/00-part.md)" not in map_text and f"({directory}/00-part.md)" not in map_text:
            errors.append(f"book map does not link {directory}/00-part.md")

    disk_sections = list(OUTLINE.glob("part-*/ch*/s*.md"))
    if len(disk_sections) != 241:
        errors.append(f"disk has {len(disk_sections)} section files, expected 241")

    for chapter in chapters:
        part_dir, chapter_dir = CHAPTER_DIRS[chapter.number]
        folder = OUTLINE / part_dir / chapter_dir
        chapter_path = folder / "00-chapter.md"
        rel = f"{part_dir}/{chapter_dir}/00-chapter.md"
        if not chapter_path.exists():
            errors.append(f"missing {rel}")
            continue
        if f"({rel})" not in map_text:
            errors.append(f"book map does not link {rel}")
        text = chapter_path.read_text()
        meta = _front_matter(text)
        if meta.get("title") != chapter.title:
            errors.append(f"ch {chapter.number} title drifted: {meta.get('title')!r}")
        if int(meta.get("words_ceiling", "0")) != CEILINGS[chapter.number]:
            errors.append(f"ch {chapter.number} ceiling drifted")
        if int(meta.get("pages", "0")) != PAGES[chapter.number]:
            errors.append(f"ch {chapter.number} pages drifted")
        opening = int(meta["budget_opening"])
        sections_budget = int(meta["budget_sections"])
        lab = int(meta["budget_lab"])
        boxes = int(meta["budget_boxes"])
        closing = int(meta["budget_closing"])
        if opening + sections_budget + lab + boxes + closing != chapter.words:
            errors.append(
                f"ch {chapter.number} budget parts "
                f"{opening + sections_budget + lab + boxes + closing} != {chapter.words}"
            )
        minors = [section.minor for section in chapter.sections]
        if minors != list(range(1, len(minors) + 1)):
            errors.append(f"ch {chapter.number} section numbers are not contiguous: {minors}")
        word_sum = 0
        for section in chapter.sections:
            filename = section_filename(section)
            section_path = folder / filename
            if not section_path.exists():
                errors.append(f"missing {part_dir}/{chapter_dir}/{filename}")
                continue
            if f"]({filename})" not in text:
                errors.append(f"ch {chapter.number} does not link {filename}")
            section_text = section_path.read_text()
            section_meta = _front_matter(section_text)
            if section_meta.get("section") != section.number:
                errors.append(
                    f"{filename} section id {section_meta.get('section')!r} != {section.number}"
                )
            if int(section_meta.get("words", "0")) != section.words:
                errors.append(f"{filename} words drifted from the brief")
            if section_meta.get("status") not in {"split", "enriched"}:
                errors.append(f"{filename} status is not split or enriched")
            word_sum += section.words
            body = _body(section_text)
            for foreign in FOREIGN_TITLES:
                if foreign in body:
                    errors.append(f"{filename} contains foreign title: {foreign}")
            for bullet in section.bullets:
                if bullet not in body:
                    errors.append(f"{filename} dropped bullet: {bullet}")
        if word_sum != sections_budget:
            errors.append(
                f"ch {chapter.number} section words {word_sum} != budget {sections_budget}"
            )

    if errors:
        print(f"{len(errors)} check(s) failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        f"ok: 4 parts, 21 chapters, 241 sections, "
        f"ceilings sum to {sum(CEILINGS.values())}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
