"""Split the four part briefs into part, chapter, and section files.

Verbatim. No new teaching. Re-run is safe: it overwrites the outline tree
it owns and does not touch tips/ or docs/.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from outline_lib import (  # noqa: E402
    CHAPTER_DIRS,
    CEILINGS,
    PAGES,
    PART_META,
    ROOT,
    Chapter,
    Field,
    Part,
    Section,
    load_parts,
    section_filename,
    yaml_quote,
)

OUTLINE = ROOT / "outline"
LEADING_FIELDS = [
    "Meta",
    "Promise",
    "The month test",
    "Story beat",
    "Thesis box",
    "Agent goals",
    "Agent instructions",
    "Opening",
    "Signature exhibit",
    "Exhibits",
    "The Lab",
]
CLOSING_FIELDS = [
    "Devices",
    "Try it",
    "Human review",
    "Where the human stays",
    "Open problems",
    "Half-life",
    "Handoff",
]


def _field_body(field: Field) -> str:
    lines = []
    if field.text:
        lines.append(field.text)
    for item in field.items:
        lines.append(f"- {item}")
    return "\n".join(lines).rstrip() + "\n"


def _render_part(part: Part, directory: str) -> str:
    meta = PART_META[directory]
    chapter_rows = []
    for chapter in part.chapters:
        _, chapter_dir = CHAPTER_DIRS[chapter.number]
        chapter_rows.append(
            f"- [{chapter.number}. {chapter.title}]({chapter_dir}/00-chapter.md)"
        )
    instructions = "\n".join(f"- {item}" for item in part.instructions)
    return f"""---
part: {meta["number"]}
directory: {directory}
chapters: [{", ".join(str(n) for n in meta["chapters"])}]
words: {meta["words"]}
pages: {meta["pages"]}
source: {yaml_quote(part.source)}
status: split
---

# {part.title}

Split verbatim from `{part.source}`. This file is the part contract. It does not add teaching.

## What this part is for

{part.what_for}

## After this part the reader can

{part.after}

## Part-level instructions

{instructions}

## Chapters

{chr(10).join(chapter_rows)}
"""


def _render_chapter(part: Part, chapter: Chapter) -> str:
    part_dir, _chapter_dir = CHAPTER_DIRS[chapter.number]
    rows = []
    for section in chapter.sections:
        filename = section_filename(section)
        rows.append(
            f"| [{filename}]({filename}) | {section.number} {section.title} | {section.words} |"
        )
    blocks = [
        "---",
        f"chapter: {chapter.number}",
        f"title: {yaml_quote(chapter.title)}",
        f"part: {yaml_quote(part_dir)}",
        f"words_ceiling: {chapter.words}",
        f"pages: {chapter.pages}",
        f"budget_opening: {chapter.budget_opening}",
        f"budget_sections: {chapter.budget_sections}",
        f"budget_lab: {chapter.budget_lab}",
        f"budget_boxes: {chapter.budget_boxes}",
        f"budget_closing: {chapter.budget_closing}",
        "status: split",
        f"source: {yaml_quote(chapter.source)}",
        "---",
        "",
        f"# Chapter {chapter.number}. {chapter.title}",
        "",
        f"Split verbatim from `{chapter.source}`. Enrichment fills the section files. It does not rewrite this contract.",
        "",
    ]
    for name in LEADING_FIELDS:
        field = chapter.fields.get(name)
        if field is None:
            continue
        blocks.append(f"## {name}")
        blocks.append("")
        if name in ("Agent goals", "Agent instructions"):
            if field.text:
                blocks.append(field.text)
                blocks.append("")
            for index, item in enumerate(field.items, start=1):
                if name == "Agent goals":
                    blocks.append(f"{index}. {item}")
                else:
                    blocks.append(f"- {item}")
        else:
            blocks.append(_field_body(field).rstrip())
        blocks.append("")
    note = chapter.fields["Budget"].text
    remainder = note.split(".", 1)[1].strip() if "." in note else ""
    blocks.append("## Budget")
    blocks.append("")
    blocks.append(
        f"Ceiling {chapter.words} words: opening {chapter.budget_opening} · "
        f"sections {chapter.budget_sections} · the Lab {chapter.budget_lab} · "
        f"other boxes {chapter.budget_boxes} · closing elements {chapter.budget_closing}."
    )
    if remainder:
        blocks.append("")
        blocks.append(remainder)
    blocks.append("")
    blocks.append("## Sections")
    blocks.append("")
    blocks.append("| File | Section | Words |")
    blocks.append("|---|---|---:|")
    blocks.extend(rows)
    blocks.append("")
    for name in CLOSING_FIELDS:
        field = chapter.fields.get(name)
        if field is None:
            continue
        blocks.append(f"## {name}")
        blocks.append("")
        blocks.append(_field_body(field).rstrip())
        blocks.append("")
    return "\n".join(blocks)


def _render_section(chapter: Chapter, section: Section) -> str:
    filename_slug = section_filename(section).removeprefix(f"s{section.minor:02d}-").removesuffix(".md")
    beats = "; ".join(section.bullets)
    subsection_blocks = []
    for index, bullet in enumerate(section.bullets, start=1):
        subsection_blocks.append(
            f"### {section.number}.{index} {bullet}\n\n"
            f"- words: unallocated\n"
            f"- teach: {bullet}\n"
            f"- example: TODO: enrich\n"
            f"- must-not: TODO: enrich\n"
        )
    note_line = f"note: {yaml_quote(section.note)}\n" if section.note else ""
    subsections = "\n".join(subsection_blocks).rstrip()
    return f"""---
chapter: {chapter.number}
section: {yaml_quote(section.number)}
slug: {filename_slug}
words: {section.words}
status: split
home_concepts: []
evidence: []
{note_line}source: {yaml_quote(chapter.source)}
---

# {section.number} {section.title}

## Job

Teach these beats, in order, and nothing beyond them: {beats}.

## Agent goals

1. Cover every subsection below, in the brief's order.
2. Stay at or under {section.words} words.
3. Do not add a claim, a scene, or an example the brief does not contain. Leave every `TODO: enrich` field for the enrichment pass.

## Subsections

{subsections}

## Allowed claims

TODO: enrich

## Forbidden claims

TODO: enrich

## Evidence to load

TODO: enrich. The chapter file lists the evidence this chapter may draw on. This section does not inherit it until enrichment names the IDs.

## Lab

NONE

The Lab station is on the chapter file until enrichment assigns a sentence of it to this section.

## Depends on

TODO: enrich

## Handoff

TODO: enrich

## Done when

- [ ] The draft is at or under {section.words} words.
- [ ] Every subsection block is covered in order.
- [ ] Allowed and Forbidden claims are filled from the ledger, or this section is marked `teaching, not a measured claim`.
- [ ] No concept is retaught if another section owns it.
- [ ] The handoff says what the next section may assume.
"""


def write_tree(parts: list[Part]) -> None:
    seen: set[int] = set()
    for part in parts:
        directories = {CHAPTER_DIRS[chapter.number][0] for chapter in part.chapters}
        if len(directories) != 1:
            raise SystemExit(f"{part.title} spans more than one part directory: {directories}")
        directory = directories.pop()
        part_path = OUTLINE / directory
        part_path.mkdir(parents=True, exist_ok=True)
        (part_path / "00-part.md").write_text(_render_part(part, directory))
        for chapter in part.chapters:
            if chapter.number in seen:
                raise SystemExit(f"duplicate chapter {chapter.number}")
            seen.add(chapter.number)
            if chapter.words != CEILINGS[chapter.number] or chapter.pages != PAGES[chapter.number]:
                raise SystemExit(
                    f"chapter {chapter.number} heading {chapter.words}/{chapter.pages} "
                    f"!= outline {CEILINGS[chapter.number]}/{PAGES[chapter.number]}"
                )
            chapter_dir = part_path / CHAPTER_DIRS[chapter.number][1]
            chapter_dir.mkdir(parents=True, exist_ok=True)
            (chapter_dir / "00-chapter.md").write_text(_render_chapter(part, chapter))
            filenames = [section_filename(section) for section in chapter.sections]
            if len(filenames) != len(set(filenames)):
                raise SystemExit(f"chapter {chapter.number} has colliding section filenames")
            for section in chapter.sections:
                if section.major != chapter.number:
                    raise SystemExit(
                        f"section {section.number} sits inside chapter {chapter.number}"
                    )
                (chapter_dir / section_filename(section)).write_text(
                    _render_section(chapter, section)
                )
    missing = set(CHAPTER_DIRS) - seen
    if missing:
        raise SystemExit(f"missing chapters: {sorted(missing)}")


def main() -> None:
    parts = load_parts()
    write_tree(parts)
    count = sum(len(part.chapters) for part in parts)
    sections = sum(len(chapter.sections) for part in parts for chapter in part.chapters)
    print(f"wrote {len(parts)} parts, {count} chapters, {sections} sections")


if __name__ == "__main__":
    main()
