"""Remove conversion-only paths and check every distributed Word XML part."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

PICTURE = "{http://schemas.openxmlformats.org/drawingml/2006/picture}"
DRAWING = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"


def portable_properties(path):
    """Keep human-readable image descriptions and only portable custom properties."""
    changes = {}
    with ZipFile(path) as original:
        for name in ("word/document.xml", "docProps/custom.xml"):
            if name not in original.namelist():
                continue
            tree = etree.fromstring(original.read(name))
            changed = False
            if name.startswith("word/"):
                for frame in tree.iter(DRAWING + "inline", DRAWING + "anchor"):
                    description = frame.find(DRAWING + "docPr").get("descr", "")
                    for picture in frame.iter(PICTURE + "cNvPr"):
                        if picture.get("descr") != description:
                            picture.set("descr", description)
                            changed = True
            else:
                for prop in list(tree):
                    if prop.get("name") in {"bibliography", "csl"}:
                        tree.remove(prop)
                        changed = True
            if changed:
                changes[name] = etree.tostring(tree, encoding="UTF-8", xml_declaration=True)
        if not changes:
            return
        portable = path.with_suffix(".portable")
        with ZipFile(portable, "w", ZIP_DEFLATED) as result:
            for member in original.infolist():
                if member.filename in changes:
                    result.writestr(member, changes[member.filename])
                else:
                    result.writestr(member, original.read(member))
    portable.replace(path)


def check_portability(paths):
    """Scan decoded XML/relationships, including drawing metadata and embedded SVG."""
    seen = set()
    values = set()
    part_count = 0
    for path in paths:
        with ZipFile(path) as archive:
            for name in archive.namelist():
                if not name.endswith((".xml", ".rels", ".svg")):
                    continue
                part_count += 1
                data = archive.read(name)
                key = sha256(data).digest()
                if key in seen:
                    continue
                seen.add(key)
                for node in etree.fromstring(data).iter():
                    values.update(node.attrib.values())
                    values.update(v for v in (node.text, node.tail) if v)
    scanner = Path(__file__).resolve().parents[3] / "tools" / "scan_private.py"
    subprocess.run([sys.executable, scanner, "--stdin", "--check-home-paths", "--summary-only"],
                   input="\n".join(values).encode(), check=True, stdout=subprocess.DEVNULL)
    return part_count
