"""Resolve and check bookmark links in the master and detached sections."""
from collections import defaultdict
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def check_links(master, folder):
    """Keep same-file jumps and direct cross-section jumps to their sibling DOCX."""
    docs = [master, *sorted(folder.glob("*.docx"))]
    anchors = {}
    owners = defaultdict(list)
    for path in docs:
        with ZipFile(path) as archive:
            root = etree.fromstring(archive.read("word/document.xml"))
        anchors[path] = {x.get(W + "name") for x in root.iter(W + "bookmarkStart")}
        if path != master:
            for name in anchors[path]:
                owners[name].append(path.name)
    rid = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    package_rels = "{http://schemas.openxmlformats.org/package/2006/relationships}"
    kind = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink"
    internal, cross = 0, 0
    for path in docs:
        changes = {}
        with ZipFile(path) as archive:
            for part in ["document.xml", "footnotes.xml", "endnotes.xml"]:
                name = "word/" + part
                if name not in archive.namelist():
                    continue
                root = etree.fromstring(archive.read(name))
                relname = "word/_rels/" + part + ".rels"
                rels = (etree.fromstring(archive.read(relname)) if relname in archive.namelist()
                        else etree.Element(package_rels + "Relationships", nsmap={None: package_rels[1:-1]}))
                by_id = {x.get("Id"): x for x in rels}
                for link in root.iter(W + "hyperlink"):
                    target = link.get(W + "anchor")
                    if target and target not in anchors[path]:
                        if path == master or len(owners[target]) != 1:
                            raise ValueError(f"{path.name}: unresolved bookmark {target}")
                        address = owners[target][0] + "#" + target
                        key = f"rIdChapterJump{len(by_id) + 1}"
                        by_id[key] = etree.SubElement(rels, package_rels + "Relationship",
                                                     Id=key, Type=kind, Target=address, TargetMode="External")
                        link.set(rid, key)
                        del link.attrib[W + "anchor"]
                        changes[name], changes[relname] = root, rels
                    elif target:
                        internal += 1
                    key = link.get(rid)
                    if key:
                        dest = by_id[key].get("Target")
                        if dest.startswith(("http:", "https:", "mailto:")):
                            continue
                        filename, separator, bookmark = dest.partition("#")
                        sibling = path.parent / filename
                        if not separator or bookmark not in anchors.get(sibling, set()):
                            raise ValueError(f"{path.name}: unresolved relative hyperlink {dest}")
                        cross += 1
            if changes:
                patched = path.with_suffix(".with-links")
                with ZipFile(patched, "w", ZIP_DEFLATED) as result:
                    for item in archive.infolist():
                        if item.filename not in changes:
                            result.writestr(item, archive.read(item))
                    for name, tree in changes.items():
                        result.writestr(name, etree.tostring(tree, encoding="UTF-8", xml_declaration=True))
        if changes:
            patched.replace(path)
    return internal, cross
