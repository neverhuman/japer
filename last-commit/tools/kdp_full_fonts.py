#!/usr/bin/env python3
"""Fully embed the fonts in a LuaLaTeX/Cairo print PDF.

Requires FontTools, Fontconfig, MuPDF and Poppler, and the original fonts installed
with their original PostScript names. Abort on unknown encodings or a changed page.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

from fontTools.cffLib import CFFFontSet, FDArrayIndex, FDSelect, FontDict
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont


def unicode_map_refs(objects: dict[int, str], descriptor: int) -> set[int]:
    """Find parents by PDF object references; independent subsets may share a font name."""
    descendants = {number for number, body in objects.items()
                   if re.search(rf"/FontDescriptor {descriptor} 0 R(?=[/> ])", body)}
    refs = set()
    for body in objects.values():
        if "/Subtype/Type0/" not in body:
            continue
        child = re.search(r"/DescendantFonts\[ *(\d+) 0 R *\]", body)
        cmap = re.search(r"/ToUnicode (\d+) 0 R", body)
        if child and cmap and int(child[1]) in descendants:
            refs.add(int(cmap[1]))
    return refs


def cairo_cids(source: Path, objects: dict[int, str], descriptor: int, stream: int,
               subset_name: str, original: Path) -> tuple[tuple[int, int], ...]:
    """Recover a Cairo CID-to-glyph assignment from its Unicode map and outlines."""
    def stream_bytes(ref: int) -> bytes:
        return subprocess.check_output(["mutool", "show", "-b", source, str(ref)])

    embedded = CFFFontSet()
    embedded.decompile(io.BytesIO(stream_bytes(stream)), None)
    if embedded.fontNames == [subset_name]:
        return ()  # LuaTeX retains the original glyph indices.
    font_name = subset_name.split("+", 1)[1]
    if embedded.fontNames != [font_name]:
        raise ValueError(f"Unknown CID font producer or name mismatch for {font_name}")
    maps = {stream_bytes(ref) for ref in unicode_map_refs(objects, descriptor)}
    if len(maps) != 1:
        raise ValueError(f"Cannot identify the Unicode map for {subset_name}")
    cmap = maps.pop().decode("ascii")
    # Cairo emits explicit bfchar entries for these sparse figure symbols.
    # Unrecognized mapping formats must not silently select a different glyph.
    characters = {}
    for block in re.findall(r"beginbfchar(.*?)endbfchar", cmap, re.S):
        for code, text in re.findall(r"<([0-9a-fA-F]+)>\s*<([0-9a-fA-F]+)>", block):
            characters[int(code, 16)] = bytes.fromhex(text).decode("utf-16-be")
    subset = embedded[font_name]
    assignments = {}
    with TTFont(original) as font:
        outlines = font["CFF "].cff[font_name].CharStrings
        for glyph in subset.charset[1:]:
            cid = int(glyph.removeprefix("cid"))
            text = characters.get(cid, "")
            key = font.getBestCmap().get(ord(text)) if len(text) == 1 else None
            if key is None:
                raise ValueError(f"Unsupported Unicode mapping for {font_name} CID {cid}")
            before, after = RecordingPen(), RecordingPen()
            subset.CharStrings[glyph].draw(before)
            outlines[key].draw(after)
            if before.value != after.value:
                # Cairo's Unicode map describes text extraction. Contextual shaping
                # can select a different outline for that same character.
                matches = []
                for alternate in font.getGlyphOrder():
                    pen = RecordingPen()
                    outlines[alternate].draw(pen)
                    if pen.value == before.value:
                        matches.append(alternate)
                if len(matches) != 1:
                    raise ValueError(f"Cannot uniquely identify the outline for {font_name} CID {cid}")
                key = matches[0]
            gid = font.getGlyphID(key)
            if gid in assignments or not 0 < cid < len(font.getGlyphOrder()):
                raise ValueError(f"Cannot preserve the outline for {font_name} CID {cid}")
            assignments[gid] = cid
    # Keep all other glyphs. Reassign only those whose original ID was taken.
    claimed = set(assignments.values())
    displaced = sorted(claimed - assignments.keys())
    free = sorted(assignments.keys() - claimed)
    assignments.update(zip(displaced, free))
    return tuple(sorted(assignments.items()))


def winansi_differences(subset_data: bytes, original: Path) -> dict[int, str]:
    """Keep Cairo's WinAnsi code positions when the full CFF uses other glyph names."""
    cff = CFFFontSet()
    cff.decompile(io.BytesIO(subset_data), None)
    subset = cff[cff.fontNames[0]]
    if not isinstance(subset.Encoding, list):
        return {}
    differences = {}
    with TTFont(original) as font:
        outlines = font["CFF "].cff[font["name"].getDebugName(6)].CharStrings
        cmap = font.getBestCmap()
        for code, alias in enumerate(subset.Encoding):
            if alias in outlines:
                continue
            # The code belongs to the PDF font's explicit WinAnsi encoding. Verify
            # the recovered glyph against the embedded subset before relying on it.
            char = bytes([code]).decode("cp1252", errors="replace")
            name = cmap.get(ord(char))
            if name is None:
                raise ValueError(f"No original glyph for WinAnsi code {code}")
            before, after = RecordingPen(), RecordingPen()
            subset.CharStrings[alias].draw(before)
            outlines[name].draw(after)
            if before.value != after.value:
                raise ValueError(f"Cannot preserve outline for WinAnsi code {code}")
            differences[code] = name
    return differences


def full_program(path: Path, name: str, kind: str,
                 assignments: tuple[tuple[int, int], ...] = ()) -> bytes:
    with TTFont(path) as font:
        if font["name"].getDebugName(6) != name or font["OS/2"].fsType != 0:
            raise ValueError(f"Font identity or embedding permissions differ for {name}")
        if kind == "truetype":
            if "glyf" not in font:
                raise ValueError(f"Expected TrueType outlines for {name}")
            return path.read_bytes()
        if "CFF " not in font:
            raise ValueError(f"Expected CFF outlines for {name}")
        if kind == "simple":
            return font.reader["CFF "]

        # LuaTeX's Identity-H CID values address the original glyph order. The
        # original OTF's name-keyed CFF must first be made CID-keyed for the PDF.
        cff = font["CFF "].cff
        top = cff[cff.fontNames[0]]
        if hasattr(top, "ROS"):
            raise ValueError(f"Expected a name-keyed original CFF for {name}")
        old = top.charset
        ids = dict(assignments)
        names = [".notdef"] + [f"cid{ids.get(i, i):05}" for i in range(1, len(old))]
        array = FDArrayIndex()
        array.strings, array.GlobalSubrs = cff.strings, cff.GlobalSubrs
        descriptor = FontDict(strings=cff.strings, GlobalSubrs=cff.GlobalSubrs)
        descriptor.Private, descriptor.FontName = top.Private, name
        array.append(descriptor)
        select = FDSelect(format=3)
        select.gidArray = [0] * len(names)
        strings = top.CharStrings
        strings.charStrings = {new: strings.charStrings[prior] for new, prior in zip(names, old)}
        strings.charStringsIndex.fdArray, strings.charStringsIndex.fdSelect = array, select
        top.charset, top.FDArray, top.FDSelect = names, array, select
        top.ROS, top.CIDCount = ("Adobe", "Identity", 0), len(names)
        del top.Private
        top.rawDict.pop("Private", None)
        top.rawDict.pop("Encoding", None)
        if hasattr(top, "Encoding"):
            del top.Encoding
        font.setGlyphOrder(names)
        output = io.BytesIO()
        cff.compile(output, font)
        return output.getvalue()


def page_digest(path: Path) -> bytes:
    # Hash a stream of concatenated 300-dpi PPM images, including dimensions
    # and page boundaries. Memory stays bounded regardless of manuscript length.
    digest = hashlib.sha256()
    with subprocess.Popen(["pdftoppm", "-r", "300", path], stdout=subprocess.PIPE) as process:
        assert process.stdout is not None
        for block in iter(lambda: process.stdout.read(1024 * 1024), b""):
            digest.update(block)
        if process.wait() != 0:
            raise ValueError("Could not render PDF for full-font comparison")
    return digest.digest()


def font_objects(pdf: Path) -> dict[int, str]:
    # 'show grep' returns one normalized object dictionary on each numbered line.
    objects = subprocess.check_output(["mutool", "show", pdf, "grep"], text=True)
    return {int(m[1]): m[2] for m in re.finditer(r"^(\d+) \d+ obj (.*)$", objects, re.M)}


def font_sources() -> dict[str, set[Path]]:
    inventory = subprocess.check_output(
        ["fc-list", "--format", "%{postscriptname}\t%{file}\t%{index}\n"], text=True
    )
    sources: dict[str, set[Path]] = {}
    for line in inventory.splitlines():
        name, path, index = line.split("\t")
        if index == "0" and Path(path).suffix.lower() in {".otf", ".ttf"}:
            sources.setdefault(name, set()).add(Path(path))
    return sources


def verify_font_flags(path: Path, *, allow_subset: bool) -> None:
    output = subprocess.check_output(["pdffonts", path], text=True).splitlines()
    for row in output[2:]:
        # Poppler prints embedding, subset and Unicode flags before the object ID.
        embedded, subset, _ = row.split()[-5:-2]
        if embedded != "yes" or (subset != "no" and not allow_subset):
            raise ValueError("PDF contains an unembedded or unsupported subset font")


def embed_full_fonts(source: Path, output: Path) -> None:
    source, output = Path(source).resolve(), Path(output).resolve()
    verify_font_flags(source, allow_subset=True)
    objects = font_objects(source)
    subset = r"[A-Z]{6}\+([A-Za-z0-9_.-]+)(?=[/> ])"
    sources = font_sources()
    programs: dict[tuple, str] = {}
    with TemporaryDirectory(dir=output.parent) as folder:
        work = Path(folder)
        commands = ["var pdf = new PDFDocument(scriptArgs[0]);"]
        for index, body in objects.items():
            if "/Type/FontDescriptor" in body:
                named = re.search(r"/FontName/" + subset, body)
                if not named:
                    continue
                name = named[1]
                ref = re.search(r"/FontFile([23]) (\d+) 0 R", body)
                if not ref:
                    raise ValueError(f"Unsupported embedded font stream for {name}")
                stream = int(ref[2])
                meta = objects[stream]
                if "/Subtype/CIDFontType0C" in meta:
                    kind = "cid"
                elif "/Subtype/Type1C" in meta:
                    kind = "simple"
                elif ref[1] == "2":
                    kind = "truetype"
                else:
                    raise ValueError(f"Unsupported font program format for {name}")
                paths = sorted(sources.get(name, []))
                if not paths:
                    raise ValueError(f"Install the original {name} font")
                if len({hashlib.sha256(p.read_bytes()).digest() for p in paths}) != 1:
                    raise ValueError(f"Conflicting installed originals for {name}")
                subset_name = named[0].removeprefix("/FontName/")
                assignments = cairo_cids(source, objects, index, stream, subset_name, paths[0]) if kind == "cid" else ()
                if kind == "simple":
                    embedded = subprocess.check_output(["mutool", "show", "-b", source, str(stream)])
                    differences = winansi_differences(embedded, paths[0])
                    if differences:
                        # Encoding belongs on each simple font using this descriptor.
                        parents = [ref for ref, obj in objects.items()
                                   if re.search(rf"/FontDescriptor {index} 0 R(?=[/> ])", obj)]
                        for parent in parents:
                            if "/Encoding/WinAnsiEncoding" not in objects[parent]:
                                raise ValueError(f"Expected WinAnsi encoding for {name}")
                            commands.append('var enc = pdf.newDictionary(), dif = pdf.newArray();')
                            commands.append('enc.put("Type",pdf.newName("Encoding"));')
                            commands.append('enc.put("BaseEncoding",pdf.newName("WinAnsiEncoding"));')
                            for code, glyph in differences.items():
                                commands.append(f'dif.push({code});dif.push(pdf.newName({json.dumps(glyph)}));')
                            commands.append('enc.put("Differences",dif);')
                            commands.append(f'pdf.newIndirect({parent},0).resolve().put("Encoding",enc);')
                key = (name, kind, assignments)
                if key not in programs:
                    filename = f"font-{len(programs)}.bin"
                    (work / filename).write_bytes(full_program(paths[0], name, kind, assignments))
                    programs[key] = filename
                commands.append(f'pdf.newIndirect({stream},0).writeStream(readFile("{programs[key]}"));')
                commands.append(f'pdf.newIndirect({index},0).resolve().delete("CIDSet");')
            else:
                named = re.search(r"/BaseFont/" + subset, body)
                if named:
                    allowed = (("/Subtype/Type0/" in body and "/Encoding/Identity-H" in body)
                               or "/Subtype/CIDFontType0/" in body
                               or ("/Subtype/CIDFontType2/" in body and "/CIDToGIDMap/Identity" in body)
                               or ("/Subtype/Type1/" in body and "/Encoding/WinAnsiEncoding" in body))
                    if not allowed:
                        raise ValueError(f"Unsupported PDF encoding or font subtype for {named[1]}")
            if named:
                field = "FontName" if "/Type/FontDescriptor" in body else "BaseFont"
                commands.append(f'pdf.newIndirect({index},0).resolve().put("{field}",pdf.newName({json.dumps(named[1])}));')

        candidate = work / "full.pdf"
        if programs:
            commands.append('pdf.save(scriptArgs[1],"compress,garbage=deduplicate");')
            script = work / "embed.js"
            script.write_text("\n".join(commands))
            subprocess.run(["mutool", "run", script, source, candidate], cwd=work, check=True)
        else:
            shutil.copyfile(source, candidate)
        verify_font_flags(candidate, allow_subset=False)
        if programs:
            def text(path: Path) -> bytes:
                return subprocess.check_output(["pdftotext", "-layout", path, "-"])
            if text(source) != text(candidate) or page_digest(source) != page_digest(candidate):
                raise ValueError("Full font programs changed text extraction or rendered pages")
        candidate.replace(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    embed_full_fonts(options.input, options.output)
