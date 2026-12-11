"""Preserve editable-document figures in both SVG and PNG encodings."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree


def render_fallbacks(figures, staging):
    def raster(image):
        digest = sha256(image.read_bytes()).hexdigest()
        target = staging / (digest + ".png")
        subprocess.run(["rsvg-convert", "--width", "1530", "--output", target, image],
                       check=True, capture_output=True)
        return digest, target
    with ThreadPoolExecutor(max_workers=3) as pool:
        return dict(pool.map(raster, figures))


def embed_fallbacks(docx, pngs):
    # Pandoc 3.1 embeds a vector but leaves the base DrawingML blip empty.
    # Supply both encodings so editors without the SVG extension still show the art.
    rels_name = "word/_rels/document.xml.rels"
    body_name = "word/document.xml"
    types_name = "[Content_Types].xml"
    drawing = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    embed = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"
    svg_blip = "{http://schemas.microsoft.com/office/drawing/2016/SVG/main}svgBlip"
    adjusted = docx.with_suffix(".with-images")
    with ZipFile(docx) as original:
        body = etree.fromstring(original.read(body_name))
        pictures = list(body.iter(drawing + "blip"))
        if not pictures:
            return
        rels = etree.fromstring(original.read(rels_name))
        types = etree.fromstring(original.read(types_name))
        images = {rel.get("Id"): rel for rel in rels}
        parts = {part.get("PartName"): part for part in types}
        replaced = {}
        for blip in pictures:
            vector = blip.find(".//" + svg_blip)
            if vector is None:
                raise ValueError(f"{docx.name}: missing vector image relationship")
            key = vector.get(embed)
            rel = images[key]
            stem = "media/" + key
            old = "word/" + rel.get("Target")
            if stem + ".png" not in replaced:
                svg = original.read(old)
                digest = sha256(svg).hexdigest()
                replaced[stem + ".svg"] = svg
                replaced[stem + ".png"] = pngs[digest].read_bytes()
                parts["/" + old].set("PartName", "/word/" + stem + ".svg")
                rel.set("Target", stem + ".svg")
                etree.SubElement(rels, rel.tag, Id=key + "Fallback",
                                 Type=rel.get("Type"), Target=stem + ".png")
                etree.SubElement(types, parts["/" + old].tag,
                                 PartName="/word/" + stem + ".png", ContentType="image/png")
            blip.set(embed, key + "Fallback")
        xml = {body_name: body, types_name: types, rels_name: rels}
        with ZipFile(adjusted, "w", ZIP_DEFLATED) as result:
            for item in original.infolist():
                if item.filename not in xml and not item.filename.startswith("word/media/"):
                    result.writestr(item, original.read(item))
            for name, tree in xml.items():
                result.writestr(name, etree.tostring(tree, encoding="UTF-8", xml_declaration=True))
            for name, data in replaced.items():
                result.writestr("word/" + name, data)
    adjusted.replace(docx)
