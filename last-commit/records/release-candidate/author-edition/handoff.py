"""Publish a self-contained author packet after the current manuscript passes the gates."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from assemble import BASE, BOOK, HERE, OUT
from check_chapters import extract_chapters, review


def digest(file):
    with file.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def privacy(text):
    subprocess.run(
        [sys.executable, BOOK / "tools/scan_private.py", "--stdin", "--check-home-paths", "--summary-only"],
        input=text,
        check=True,
        stdout=subprocess.DEVNULL,
    )


def publish():
    master = OUT / "The Last Commit.docx"
    interior = OUT / "author-edition-kdp/paperback-interior-proof.pdf"
    editorial = OUT / "editorial"
    report = json.loads((editorial / "chapter-report.json").read_text())
    source = OUT / "author-edition.md"
    if report["manuscript_sha256"] != digest(source) or report["new_hard_failures"]:
        raise ValueError("The editorial checks do not clear this working source")
    word = json.loads((OUT / "word-report.json").read_text())
    if word["source_sha256"] != digest(source) or word["master_sha256"] != digest(master):
        raise ValueError("The Word files are from a different author edition")
    verified = json.loads(subprocess.check_output([sys.executable, HERE / "verification.py"]))
    extract_chapters(source.read_text(), OUT)
    page_map = review.page_index(OUT, editorial)
    if page_map["marker_difference"]:
        raise ValueError("The printed decision marks differ from the manuscript")
    spec = importlib.util.spec_from_file_location("cover", HERE.parent / "production-audit/cover/render.py")
    cover = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cover)
    cover.render(OUT, page_map["pdf_pages"])
    letter = OUT / "Jepson - Editorial follow-up.docx"
    subprocess.run(["pandoc", HERE / "AUTHOR-LETTER.md", "-o", letter], check=True)
    receipt = {
        "source_sha256": digest(source),
        "base_source_sha256": digest(BASE / "author-review.md"),
        "chapter_edits": sum(len(json.loads(p.read_text())) for p in (HERE / "edits").glob("*.json")),
        "revised_figures": ["3-2", "5-4", "8-6", "16-4", "17-3", "17-4"],
        "paperback": page_map,
        "chapter_checks": report["checks"],
        "word": word,
        "format_checks": verified,
    }
    intro = f"""# The Last Commit · Author working edition

Dear Jepson,

Extract the ZIP into a folder for your own revision. Open **Jepson - Editorial follow-up.docx** first. It records where your seven answers shaped the manuscript and which factual or permission decisions still need attention. Open **Reading.pdf** for clickable result and template links, or **Paperback.pdf** to see the figures and facing pages at the book’s intended size. Edit **The Last Commit.docx** with Track Changes on. The folder **Chapter files** gives you the same starting text in smaller documents if you prefer to work one chapter at a time. Pick one Word route as your working master so your changes stay together.

The paperback is {page_map["pdf_pages"]} physical PDF pages. It opens on the customer’s missed export deadline. The Word and paperback editions use the same chapter text, figures and notes. Page numbers and layout differ in Word. Refer to a chapter, section, figure or table number when commenting. The Word edition uses its heading navigation and contents. The typeset paperback also has a subject index.

**Cover direction.pdf** is the proposed wrap, calculated for {page_map['pdf_pages'] + page_map['pdf_pages'] % 2} bound pages on white paper after rounding to a complete leaf. Please mark up the title, subtitle, byline, back copy and design. The first page of the book and the cover both use the constructed export case. The final paper, barcode, publisher template and physical print decisions are still open.

The **Editorial** folder is for follow-up. The decision-page table uses physical page numbers from Paperback.pdf. Chapter handoffs name the required human readers. Evidence worksheets separate proposed source adoptions by chapter. Bracketed author, verification and counsel notes invite a decision. A first-person account, named attribution or permission can only come from the person who can stand behind it.

The book’s {sum(report["checks"].values())} chapter checks recorded {report["checks"]["pass"]} passes, {report["checks"]["warn"]} warnings and {report["checks"]["fail"]} failures. The detailed findings are supplied so the remaining owners can resolve them. This packet is for author review before production approval.
"""
    start = OUT / "Start here.md"
    start.write_text(intro)
    files = {
        "Start here.md": start,
        "Jepson - Editorial follow-up.docx": letter,
        "Paperback.pdf": interior,
        "Reading.pdf": OUT / "author-edition.pdf",
        "The Last Commit.docx": master,
        "Cover direction.pdf": OUT / "cover-direction.pdf",
    }
    for p in sorted((OUT / "chapter-files").glob("*.docx")):
        files["Chapter files/" + p.name] = p
    for name in ("chapter-handoffs", "decision-pages", "finding-owners", "chapter-checks", "changed-checks"):
        files[f"Editorial/{name}.tsv"] = editorial / f"{name}.tsv"
    for p in sorted((BASE / "editorial/ledger-handoff").glob("ch??.tsv")):
        files["Editorial/Evidence/" + p.name] = p
    for path in files.values():
        if path.suffix == ".pdf":
            privacy(subprocess.check_output(["pdftotext", "-layout", path, "-"]))
            privacy(subprocess.check_output(["mutool", "show", path, "grep"]))
        elif path.suffix == ".docx":
            from xml.etree import ElementTree

            with ZipFile(path) as doc:
                parts = []
                for name in doc.namelist():
                    if name.endswith((".xml", ".rels", ".svg")):
                        root = ElementTree.fromstring(doc.read(name))
                        parts.extend(root.itertext())
                        parts.extend(value for node in root.iter() for value in node.attrib.values())
                privacy("\n".join(parts).encode())
        else:
            privacy(path.read_bytes())
    receipt["files"] = {name: digest(path) for name, path in files.items()}
    receipt_path = OUT / "edition-receipt.json"
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
    files["Editorial/edition-receipt.json"] = receipt_path
    final = OUT / "The Last Commit - Author Edition.zip"
    with TemporaryDirectory(dir=OUT) as stage:
        target = Path(stage) / final.name
        with ZipFile(target, "w", ZIP_DEFLATED, compresslevel=4) as packet:
            for name, path in files.items():
                packet.write(path, name)
        with ZipFile(target) as packet:
            if packet.testzip() or len(packet.namelist()) != len(files):
                raise ValueError("Incomplete author packet")
            for name, expected in receipt["files"].items():
                with packet.open(name) as entry:
                    if hashlib.file_digest(entry, "sha256").hexdigest() != expected:
                        raise ValueError(name)
        target.replace(final)
    print(f"{len(files)} files verified in {final.name}")
    return final


if __name__ == "__main__":
    publish()
