"""Prepare the provisional front and back matter for both print and HTML proofs."""
import re
from pathlib import Path

from manuscript_lib import COMMENT_RE


APPENDICES = (
    "appendix-a-counting-the-whole-job.md",
    "appendix-b-templates.md",
    "appendix-c-experiment-protocols.md",
    "appendix-d-gap-ledger-and-blockers.md",
    "appendix-e-lab-dossier.md",
    "appendix-f-catalogs-and-fault-suite.md",
)


INDEX_KEEP_RE = re.compile(r"<!--(?!\s*index:).*?-->", re.S)


def unnumbered_part(source: str) -> str:
    """Matter headings share the contents page but do not advance chapter numbering."""
    def mark(match):
        heading = match[0]
        if ".unnumbered" in heading:
            return heading
        if heading.endswith("}"):
            return heading[:-1] + " .unnumbered}"
        return heading + " {.unnumbered}"

    return re.sub(r"(?m)^#{1,6} [^\n]+$", mark, INDEX_KEEP_RE.sub("", source)).strip()


def part_opener(root: Path, part_num: int) -> str | None:
    """Return a clean Part I-IV opener page marked {#part-N} if present."""
    path = root / "draft" / "part-titles" / f"part-0{part_num}-title.md"
    if not path.exists():
        return None
    text = INDEX_KEEP_RE.sub("", path.read_text()).strip()
    text = re.sub(r"(?m)^(# [^\n]+?)(?:\s*\{[^}]*\})?$", rf"\1 {{#part-{part_num} .unnumbered}}", text, count=1)
    return text


def reader_matter(root: Path) -> tuple[list[str], list[str]]:
    draft = root / "draft"
    preface = (draft / "front-matter/02-preface.md").read_text()
    after = []
    for name in APPENDICES:
        part = (draft / "appendices" / name).read_text()
        after.append(unnumbered_part(part))
    back = draft / "back-matter"
    after.append(unnumbered_part((back / "01-glossary.md").read_text()))
    shell = (back / "02-back-matter-shell.md").read_text()
    tail = shell[shell.index("# About the Author"):] if "# About the Author" in shell else shell[shell.index("# Colophon"):]
    after.append(unnumbered_part(tail) + "\n\n" + r"\printindex")
    return [unnumbered_part(preface)], after
