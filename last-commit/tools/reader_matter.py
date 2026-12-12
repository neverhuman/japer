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
)


def unnumbered_part(source: str) -> str:
    """Matter headings share the contents page but do not advance chapter numbering."""
    def mark(match):
        heading = match[0]
        if ".unnumbered" in heading:
            return heading
        if heading.endswith("}"):
            return heading[:-1] + " .unnumbered}"
        return heading + " {.unnumbered}"

    return re.sub(r"(?m)^#{1,6} [^\n]+$", mark, COMMENT_RE.sub("", source)).strip()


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
