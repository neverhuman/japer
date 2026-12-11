"""Check editable structure, notes, figure descriptions, fields and navigation."""
from collections import Counter
from hashlib import sha256
import json
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from word_fields import nodes
from word_links import W, check_links
from word_portability import check_portability

WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"


def verify(docx, blocks):
    elements = list(nodes(blocks))
    expected = Counter(node["t"] for node in elements)
    alts = Counter(node["c"][1][0]["c"] for node in elements if node["t"] == "Image")
    with ZipFile(docx) as package:
        bad = package.testzip()
        if bad:
            raise ValueError(f"{docx.name}: invalid archive member {bad}")
        body = ET.fromstring(package.read("word/document.xml"))
        for part in ["word/document.xml", "word/footnotes.xml"]:
            if part in package.namelist():
                visible = "".join(ET.fromstring(package.read(part)).itertext())
                if re.search(r"\{[.#][a-zA-Z][^}]{0,80}\}|<!--|\\printindex", visible):
                    raise ValueError(f"{docx.name}: visible manuscript markup in {part}")
        actual = Counter(node.get("descr") for node in body.iter(WP + "docPr"))
        if actual != alts:
            raise ValueError(f"{docx.name}: illustration descriptions differ from manuscript")
        if len(list(body.iter(W + "tbl"))) != expected["Table"]:
            raise ValueError(f"{docx.name}: mismatch in editable table count")
        styles = list(body.iter(W + "pStyle"))
        if sum(x.get(W + "val") == "Heading1" for x in styles) != sum(
            x["t"] == "Header" and x["c"][0] == 1 for x in elements
        ):
            raise ValueError(f"{docx.name}: missing top-level heading")
        refs = {x.get(W + "id") for x in body.iter(W + "footnoteReference")}
        if expected["Cite"] or expected["Note"]:
            if not refs or len(refs) < expected["Note"]:
                raise ValueError(f"{docx.name}: missing footnotes")
            footnotes = ET.fromstring(package.read("word/footnotes.xml"))
            defined = {x.get(W + "id") for x in footnotes if x.find(".//" + W + "t") is not None}
            if not refs <= defined:
                raise ValueError(f"{docx.name}: footnote reference lacks note text")
        return len(refs)


def write_report(out, source_digest, footnotes, section_files):
    """Check the finished master and publish a source-bound handoff receipt."""
    master = out / "The Last Commit.docx"
    if sha256((out / "author-edition.md").read_bytes()).hexdigest() != source_digest:
        raise ValueError("the manuscript changed during the Word export")
    internal, cross = check_links(master, out / "chapter-files")
    docs = [master, *sorted((out / "chapter-files").glob("*.docx"))]
    xml_parts = check_portability(docs)
    with ZipFile(master) as archive:
        body = ET.fromstring(archive.read("word/document.xml"))
        pictures = list(body.iter(WP + "docPr"))
        media = [name for name in archive.namelist() if name.startswith("word/media/")]
        svg_count = sum(name.endswith(".svg") for name in media)
        png_count = sum(name.endswith(".png") for name in media)
        if svg_count != png_count or svg_count != len(pictures):
            raise ValueError("master vector and fallback counts differ from figure placements")
        fields = [x.get(W + "instr", "").strip() for x in body.iter(W + "fldSimple")]
        entries = sum(f.startswith("XE ") for f in fields)
        if "INDEX" not in fields or not entries:
            raise ValueError("missing editable Word index or index entries")
        report = {
            "source_sha256": source_digest,
            "master_sha256": sha256(master.read_bytes()).hexdigest(),
            "master_footnotes": footnotes,
            "portable_word_files": len(docs),
            "xml_parts_checked": xml_parts,
            "verified_local_links": internal,
            "verified_sibling_links": cross,
            "section_files": section_files,
            "editable_tables": len(list(body.iter(W + "tbl"))),
            "described_figures": len(pictures),
            "vector_figures": svg_count,
            "png_fallbacks": png_count,
            "index_entries": entries,
        }
    if len(list((out / "chapter-files").glob("*.docx"))) != section_files:
        raise ValueError("unexpected section file count in output")
    path = out / "word-report.json"
    pending = path.with_suffix(".new")
    pending.write_text(json.dumps(report, indent=2) + "\n")
    pending.replace(path)
    return report
