#!/usr/bin/env python3
"""Read-only PDF/X-1a:2001 and Amazon KDP interior readiness inspector.

Performs purely structural inspection (PDF header, encryption, page count and
parity, page boxes, OutputIntents/GTS_PDFX, Trapped, /Info and Title presence,
font embedding via pdffonts, raster PPI via pdfimages, interactive/layer/
transparency dictionary tokens, and declared vs. actively painted color spaces).

Never extracts or prints document prose or /Info metadata string values, keeping
output safe to share for blind-review PDFs.

Stdlib-only Python 3 (optionally invoking Poppler's pdfinfo, pdffonts, and
pdfimages when available on PATH).
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import zlib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

KDP_MAX_BYTES = 650 * 1024 * 1024
DEFAULT_TRIM_TOL_PT = 0.5

OBJ_START_RE = re.compile(rb"(?:^|[\r\n\s])(\d+)\s+(\d+)\s+obj(?=$|[\s<\[(/%])")
STREAM_KW_RE = re.compile(rb"(?:^|[\r\n\s])stream(\r\n|\n|\r)")
LENGTH_INT_RE = re.compile(rb"/Length\s+(\d+)(?!\s+\d+\s+R)(?=$|[\s\[\]<>(){}/%])")
FILTER_RE = re.compile(rb"/Filter\s*(?:/([A-Za-z0-9._-]+)|\[([^\]]*)\])")
NAME_RE = re.compile(rb"/([^\s\[\]<>(){}/%]+)")
TRIM_ARG_RE = re.compile(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*[xX×]\s*([0-9]+(?:\.[0-9]+)?)\s*$")
NUM_RE = r"[+-]?(?:\d+\.?\d*|\.\d+)"
BOX_NAMES = ("MediaBox", "CropBox", "TrimBox", "BleedBox", "ArtBox")
BOX_RES = {
    name: re.compile(
        rf"/{name}\s*\[\s*({NUM_RE})\s+({NUM_RE})\s+({NUM_RE})\s+({NUM_RE})\s*\]".encode()
    )
    for name in BOX_NAMES
}

STR_STRIP_RE = re.compile(rb"\\.|[()]|%[^\r\n]*|<<|>>|<[0-9A-Fa-f\s]*>")
INLINE_IMAGE_RE = re.compile(
    rb"(?<![^\s\[\]<>(){}/%])BI(?=$|[\s\[\]<>(){}/%])(.*?)[\s]ID(?:\r\n|[\r\n\s])(.*?)[\r\n\s]EI(?=$|[\s\[\]<>(){}/%])",
    re.S,
)
CS_SELECT_RE = re.compile(rb"/([^\s\[\]<>(){}/%]+)\s+(cs|CS)(?=$|[\s\[\]<>(){}/%])")
PAINT_OP_RE = re.compile(
    rb"(?<![^\s\[\]<>(){}/%])(rg|RG|k|K|g|G|sc|SC|scn|SCN)(?=$|[\s\[\]<>(){}/%])"
)
COLOR_FAMILIES = (
    "DeviceRGB",
    "DeviceCMYK",
    "DeviceGray",
    "CalRGB",
    "CalGray",
    "Lab",
    "ICCBased",
    "Separation",
    "DeviceN",
    "Indexed",
    "Pattern",
)
STANDALONE_PATTERN_RE = re.compile(
    rb"/([^\s\[\]<>(){}/%]+)\s*\[\s*/Pattern\s*/(DeviceRGB|DeviceCMYK|DeviceGray|CalRGB|CalGray|Lab)\b"
)
COLORSPACE_DICT_REF_RE = re.compile(rb"/ColorSpace\s+(\d+)\s+\d+\s+R\b")
COLORSPACE_INLINE_RE = re.compile(rb"/ColorSpace\s*<<")
ICC_REF_RE = re.compile(rb"/ICCBased\s+(\d+)\s+\d+\s+R\b")
DEST_PROFILE_REF_RE = re.compile(rb"/DestOutputProfile\s+(\d+)\s+\d+\s+R\b")
NON_CONTENT_REF_RE = re.compile(
    rb"/(?:FontFile|FontFile2|FontFile3|ToUnicode|CIDSet|CMap)\s+(\d+)\s+\d+\s+R\b"
)
RGB_WITH_ARGS_RE = re.compile(
    rf"(?<![^\s\[\]<>(){{}}/%])({NUM_RE})\s+({NUM_RE})\s+({NUM_RE})\s+(rg|RG)(?=$|[\s\[\]<>(){{}}/%])".encode()
)
INFO_REF_RE = re.compile(rb"/Info\s+(\d+)\s+\d+\s+R\b")
INFO_INLINE_RE = re.compile(rb"/Info\s*<<")
CA_LOWER_RE = re.compile(
    rf"/ca\s+({NUM_RE})(?![A-Za-z0-9_.])".encode()
)
CA_UPPER_RE = re.compile(
    rf"/CA\s+({NUM_RE})(?![A-Za-z0-9_.])".encode()
)
SMASK_RE = re.compile(
    rb"/SMask(?:\s*/([A-Za-z0-9._-]+)|\s+(\d+)\s+\d+\s+R|\s*(<<))"
)
BM_RE = re.compile(
    rb"/BM(?:\s*/([A-Za-z0-9._-]+)|\s*\[([^\]]*)\])"
)
TRAPPED_RE = re.compile(rb"/Trapped\s*/(True|False|Unknown)\b")
PDFX_TAG_LITERAL_RE = re.compile(
    rb"/(GTS_PDFXVersion|GTS_PDFXConformance)\s*\(\s*(PDF/X-[0-9A-Za-z:.-]+)\s*\)"
)
XMP_PDFX_RE = re.compile(
    rb"(GTS_PDFXVersion|GTS_PDFXConformance)[^<>{]{0,40}?(PDF/X-[0-9A-Za-z:.-]+)"
)
PDFFONTS_LINE_RE = re.compile(
    r"^(?P<name>.+?)\s+"
    r"(?P<type>CID Type 0C|CID Type 0|CID TrueType|Type 1C \(OT\)|Type 1C|Type 1|Type 3|TrueType|OpenType)\s+"
    r"(?P<encoding>\S+(?:\s+\S+)*?)\s+"
    r"(?P<emb>yes|no)\s+"
    r"(?P<sub>yes|no)\s+"
    r"(?P<uni>yes|no)\s+"
    r"(?P<obj>\d+)\s+(?P<gen>\d+)\s*$"
)
SAFE_SEPARATION_NAMES = frozenset({"All", "Black", "None"})


@dataclass
class PdfObject:
    obj_num: int
    gen_num: int
    raw_dict: bytes
    stream: bytes | None


def parse_expect_trim(raw: str) -> tuple[float, float]:
    match = TRIM_ARG_RE.match(raw)
    if not match:
        raise ValueError(
            f"Invalid --expect-trim {raw!r}: expected WxH in PDF points (for example 504x720)."
        )
    w, h = float(match.group(1)), float(match.group(2))
    if w <= 0 or h <= 0:
        raise ValueError(f"Expected positive trim dimensions, got {raw!r}.")
    return w, h


def strip_pdf_strings_and_comments(buf: bytes) -> bytes:
    """Replace PDF literal strings, hex strings, and comments with whitespace.

    Preserves dictionary delimiters (<< and >>) and all names/operators while
    ensuring nested parenthesized strings cannot cause false token matches or
    leak document text.
    """
    out: list[bytes] = []
    depth = 0
    last = 0
    for match in STR_STRIP_RE.finditer(buf):
        tok = match.group(0)
        if depth == 0:
            if tok == b"(":
                out.append(buf[last : match.start()])
                out.append(b" ")
                depth = 1
            elif tok.startswith(b"%"):
                out.append(buf[last : match.start()])
                out.append(b"\n")
                last = match.end()
            elif tok in (b"<<", b">>"):
                continue
            elif tok.startswith(b"<"):
                out.append(buf[last : match.start()])
                out.append(b" ")
                last = match.end()
        else:
            if tok.startswith(b"\\"):
                continue
            if tok == b"(":
                depth += 1
            elif tok == b")":
                depth -= 1
                if depth == 0:
                    last = match.end()
    if depth == 0:
        out.append(buf[last:])
    return b"".join(out)


def extract_balanced_dict(buf: bytes, start_ltlt: int) -> tuple[bytes, int] | None:
    """Return slice from matching << through >> inclusive (on stripped bytes)."""
    if buf[start_ltlt : start_ltlt + 2] != b"<<":
        return None
    depth = 0
    pos = start_ltlt
    n = len(buf)
    while pos < n - 1:
        pair = buf[pos : pos + 2]
        if pair == b"<<":
            depth += 1
            pos += 2
        elif pair == b">>":
            depth -= 1
            pos += 2
            if depth == 0:
                return buf[start_ltlt:pos], pos
        else:
            pos += 1
    return None


def extract_balanced_array(buf: bytes, start_br: int) -> tuple[bytes, int] | None:
    """Return slice from matching [ through ] inclusive (on stripped bytes)."""
    if buf[start_br : start_br + 1] != b"[":
        return None
    depth = 0
    pos = start_br
    n = len(buf)
    while pos < n:
        ch = buf[pos : pos + 1]
        if ch == b"[":
            depth += 1
        elif ch == b"]":
            depth -= 1
            if depth == 0:
                return buf[start_br : pos + 1], pos + 1
        pos += 1
    return None


def unapply_png_predictor(raw: bytes, columns: int, colors: int, bpc: int) -> bytes:
    """Reverse PNG row predictors (PDF FlateDecode Predictor 10-15)."""
    bpp = max(1, (colors * bpc + 7) // 8)
    row_bytes = max(1, (columns * colors * bpc + 7) // 8)
    stride = row_bytes + 1
    out = bytearray()
    prev = bytearray(row_bytes)
    for offset in range(0, len(raw), stride):
        chunk = raw[offset : offset + stride]
        if len(chunk) < 2:
            break
        filt = chunk[0]
        row = bytearray(chunk[1:])
        if len(row) < row_bytes:
            row.extend(b"\x00" * (row_bytes - len(row)))
        if filt == 0:
            pass
        elif filt == 1:
            for i in range(bpp, row_bytes):
                row[i] = (row[i] + row[i - bpp]) & 0xFF
        elif filt == 2:
            for i in range(row_bytes):
                row[i] = (row[i] + prev[i]) & 0xFF
        elif filt == 3:
            for i in range(row_bytes):
                left = row[i - bpp] if i >= bpp else 0
                up = prev[i]
                row[i] = (row[i] + ((left + up) >> 1)) & 0xFF
        elif filt == 4:
            for i in range(row_bytes):
                a = row[i - bpp] if i >= bpp else 0
                b = prev[i]
                c = prev[i - bpp] if i >= bpp else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                row[i] = (row[i] + pr) & 0xFF
        else:
            raise ValueError(f"Unsupported PNG filter byte {filt}")
        out.extend(row)
        prev = row
    return bytes(out)


def _int_param(header: bytes, key: bytes, default: int) -> int:
    m = re.search(rf"/{key.decode()}\s+(\d+)\b".encode(), header)
    return int(m.group(1)) if m else default


def decode_stream(stripped_dict: bytes, raw_stream: bytes) -> bytes | None:
    """Decode uncompressed, ASCII85, and FlateDecode (incl. PNG predictor) streams."""
    fm = FILTER_RE.search(stripped_dict)
    if not fm:
        return raw_stream
    if fm.group(1):
        filters = [fm.group(1)]
    else:
        filters = NAME_RE.findall(fm.group(2))

    data = raw_stream
    for flt in filters:
        if flt in (b"ASCII85Decode", b"A85"):
            try:
                data = base64.a85decode(data.strip(), adobe=b"~>" in data)
            except ValueError:
                return None
        elif flt in (b"ASCIIHexDecode", b"AHx"):
            cleaned = re.sub(rb"[\s>]", b"", data)
            if len(cleaned) % 2 == 1:
                cleaned += b"0"
            try:
                data = bytes.fromhex(cleaned.decode("ascii"))
            except ValueError:
                return None
        elif flt in (b"FlateDecode", b"Fl"):
            try:
                data = zlib.decompress(data)
            except zlib.error:
                try:
                    data = zlib.decompressobj().decompress(data)
                except zlib.error:
                    return None
            if not data and raw_stream:
                return None
            predictor = _int_param(stripped_dict, b"Predictor", 1)
            if predictor == 1:
                continue
            if 10 <= predictor <= 15:
                cols = _int_param(stripped_dict, b"Columns", 1)
                colors = _int_param(stripped_dict, b"Colors", 1)
                bpc = _int_param(stripped_dict, b"BitsPerComponent", 8)
                try:
                    data = unapply_png_predictor(data, cols, colors, bpc)
                except ValueError:
                    return None
            else:
                return None
        else:
            return None
    return data


def parse_pdf_objects(data: bytes) -> tuple[dict[int, PdfObject], list[bytes], int]:
    """Parse indirect objects (including PDF 1.5+ ObjStm) and trailer dicts."""
    objects: dict[int, PdfObject] = {}
    trailers: list[bytes] = []
    undecoded_objstms = 0
    pos = 0
    total = len(data)

    while pos < total:
        match = OBJ_START_RE.search(data, pos)
        if not match:
            break
        obj_num = int(match.group(1))
        gen_num = int(match.group(2))
        body_start = match.end()

        # Find earliest endobj or stream keyword following object header.
        endobj_pos = data.find(b"endobj", body_start)
        if endobj_pos == -1:
            break
        stream_match = STREAM_KW_RE.search(data, body_start, endobj_pos)
        if stream_match:
            raw_dict = data[body_start : stream_match.start()]
            # Verify "stream" wasn't inside a literal string inside raw_dict.
            stripped_check = strip_pdf_strings_and_comments(raw_dict)
            stream_start = stream_match.end()
            len_match = LENGTH_INT_RE.search(stripped_check)
            stream_end = -1
            after_endstream = -1
            if len_match:
                declared_len = int(len_match.group(1))
                candidate = stream_start + declared_len
                if candidate <= total:
                    window = data[candidate : min(total, candidate + 32)]
                    es_rel = window.find(b"endstream")
                    if es_rel != -1 and window[:es_rel].strip() == b"":
                        stream_end = candidate
                        after_endstream = candidate + es_rel + len(b"endstream")
            if stream_end == -1:
                es_pos = data.find(b"endstream", stream_start)
                if es_pos == -1:
                    break
                stream_end = es_pos
                if data[stream_end - 2 : stream_end] == b"\r\n":
                    stream_end -= 2
                elif stream_end > stream_start and data[stream_end - 1 : stream_end] in (b"\n", b"\r"):
                    stream_end -= 1
                after_endstream = es_pos + len(b"endstream")
            next_endobj = data.find(b"endobj", after_endstream)
            if next_endobj == -1:
                pos = after_endstream
            else:
                pos = next_endobj + len(b"endobj")
            objects[obj_num] = PdfObject(obj_num, gen_num, raw_dict, data[stream_start:stream_end])
        else:
            raw_dict = data[body_start:endobj_pos]
            objects[obj_num] = PdfObject(obj_num, gen_num, raw_dict, None)
            pos = endobj_pos + len(b"endobj")

    # Collect classic trailer dictionaries.
    for tm in re.finditer(rb"(?:^|[\r\n\s])trailer\s*<<", data):
        lt_pos = tm.end() - 2
        window = data[lt_pos : min(total, lt_pos + 65536)]
        extracted = extract_balanced_dict(strip_pdf_strings_and_comments(window), 0)
        if extracted:
            trailers.append(window[: extracted[1]])

    # Expand compressed object streams (/Type /ObjStm).
    for obj in list(objects.values()):
        if obj.stream is None:
            continue
        stripped = strip_pdf_strings_and_comments(obj.raw_dict)
        if not re.search(rb"/Type\s*/ObjStm\b", stripped):
            continue
        decoded = decode_stream(stripped, obj.stream)
        if decoded is None:
            undecoded_objstms += 1
            continue
        count = _int_param(stripped, b"N", 0)
        first = _int_param(stripped, b"First", 0)
        if count <= 0 or first <= 0 or first > len(decoded):
            continue
        nums = [int(tok) for tok in re.findall(rb"\d+", decoded[:first])]
        pairs = [(nums[i], nums[i + 1]) for i in range(0, min(len(nums) - 1, count * 2), 2)]
        for idx, (inner_num, rel_off) in enumerate(pairs):
            seg_start = first + rel_off
            seg_end = first + pairs[idx + 1][1] if idx + 1 < len(pairs) else len(decoded)
            if 0 <= seg_start <= seg_end <= len(decoded):
                objects.setdefault(inner_num, PdfObject(inner_num, 0, decoded[seg_start:seg_end], None))

    # Also treat /Type /XRef dictionaries as trailer sources.
    for obj in objects.values():
        stripped = strip_pdf_strings_and_comments(obj.raw_dict)
        if re.search(rb"/Type\s*/XRef\b", stripped):
            trailers.append(obj.raw_dict)

    return objects, trailers, undecoded_objstms


def inspect_title_value(raw_info: bytes) -> tuple[bool, bool]:
    """Check whether /Title is present and non-empty without returning its text."""
    # Avoid matching /Title inside another string literal by stepping over strings.
    pos = 0
    n = len(raw_info)
    depth = 0
    while pos < n:
        ch = raw_info[pos : pos + 1]
        if depth > 0:
            if ch == b"\\":
                pos += 2
                continue
            if ch == b"(":
                depth += 1
            elif ch == b")":
                depth -= 1
            pos += 1
            continue
        if ch == b"(":
            depth = 1
            pos += 1
            continue
        if ch == b"%":
            nl = raw_info.find(b"\n", pos)
            pos = n if nl == -1 else nl + 1
            continue
        if raw_info[pos : pos + 6] == b"/Title" and (
            pos + 6 == n or raw_info[pos + 6 : pos + 7] in b" \t\r\n\f(<"
        ):
            val_pos = pos + 6
            while val_pos < n and raw_info[val_pos : val_pos + 1] in b" \t\r\n\f":
                val_pos += 1
            if val_pos >= n:
                return True, False
            lead = raw_info[val_pos : val_pos + 1]
            if lead == b"(":
                end_pos = val_pos + 1
                ldepth = 1
                while end_pos < n and ldepth > 0:
                    c = raw_info[end_pos : end_pos + 1]
                    if c == b"\\":
                        end_pos += 2
                        continue
                    if c == b"(":
                        ldepth += 1
                    elif c == b")":
                        ldepth -= 1
                    end_pos += 1
                inner = raw_info[val_pos + 1 : max(val_pos + 1, end_pos - 1)]
                if inner in (b"", b"\xfe\xff", b"\xff\xfe", b"\\376\\377"):
                    return True, False
                return True, len(inner.strip()) > 0
            if lead == b"<" and raw_info[val_pos : val_pos + 2] != b"<<":
                end_pos = raw_info.find(b">", val_pos + 1)
                if end_pos == -1:
                    return True, False
                hex_body = re.sub(rb"\s+", b"", raw_info[val_pos + 1 : end_pos]).upper()
                if hex_body in (b"", b"FEFF", b"FFFE"):
                    return True, False
                return True, len(hex_body) > 0
            # Indirect reference or other non-null token.
            if re.match(rb"\d+\s+\d+\s+R\b", raw_info[val_pos:]):
                return True, True
            if raw_info[val_pos : val_pos + 4] == b"null":
                return True, False
            return True, True
        pos += 1
    return False, False


def parse_top_level_dict_entries(dict_bytes: bytes) -> list[tuple[str, bytes]]:
    """Extract top-level (key_name, value_bytes) pairs from stripped <<...>> bytes."""
    if not (dict_bytes.startswith(b"<<") and dict_bytes.endswith(b">>")):
        return []
    inner = dict_bytes[2:-2]
    n = len(inner)
    pos = 0
    entries: list[tuple[str, bytes]] = []

    def skip_ws(idx: int) -> int:
        while idx < n and inner[idx : idx + 1] in b" \t\r\n\f\x00":
            idx += 1
        return idx

    while pos < n:
        pos = skip_ws(pos)
        if pos >= n or inner[pos : pos + 1] != b"/":
            pos += 1
            continue
        km = NAME_RE.match(inner, pos)
        if not km:
            break
        key = "/" + km.group(1).decode("latin1")
        pos = skip_ws(km.end())
        if pos >= n:
            break
        if inner[pos : pos + 2] == b"<<":
            ext = extract_balanced_dict(inner, pos)
            if not ext:
                break
            entries.append((key, ext[0]))
            pos = ext[1]
        elif inner[pos : pos + 1] == b"[":
            ext = extract_balanced_array(inner, pos)
            if not ext:
                break
            entries.append((key, ext[0]))
            pos = ext[1]
        elif inner[pos : pos + 1] == b"/":
            vm = NAME_RE.match(inner, pos)
            if not vm:
                break
            entries.append((key, vm.group(0)))
            pos = vm.end()
        else:
            ref_m = re.match(rb"\d+\s+\d+\s+R(?=$|[\s\[\]<>(){}/%])", inner[pos:])
            if ref_m:
                entries.append((key, ref_m.group(0)))
                pos += ref_m.end()
            else:
                tok_m = re.match(rb"[^\s\[\]<>(){}/%]+", inner[pos:])
                if not tok_m:
                    pos += 1
                else:
                    entries.append((key, tok_m.group(0)))
                    pos += tok_m.end()
    return entries


def classify_colorspace_value(
    val: bytes,
    stripped_objects: dict[int, bytes],
    depth: int = 0,
) -> dict[str, Any]:
    """Classify a PDF ColorSpace value (name, array, or indirect ref)."""
    val = val.strip()
    if depth > 6:
        return {"space": "unknown", "family": "Unknown", "is_pattern": False}
    ref_m = re.fullmatch(rb"(\d+)\s+\d+\s+R", val)
    if ref_m:
        target = stripped_objects.get(int(ref_m.group(1)), b"").strip()
        return classify_colorspace_value(target, stripped_objects, depth + 1)
    if val.startswith(b"/"):
        nm = NAME_RE.match(val)
        fam = nm.group(1).decode("latin1") if nm else "Unknown"
        return {"space": f"/{fam}", "family": fam, "is_pattern": fam == "Pattern"}
    if val.startswith(b"[") and val.endswith(b"]"):
        body = val[1:-1].strip()
        nm = NAME_RE.match(body)
        if not nm:
            return {"space": "array", "family": "Unknown", "is_pattern": False}
        head = nm.group(1).decode("latin1")
        rest = body[nm.end() :].strip()
        if head == "Pattern":
            if not rest:
                return {"space": "/Pattern", "family": "Pattern", "is_pattern": True}
            base = classify_colorspace_value(rest, stripped_objects, depth + 1)
            return {
                "space": f"/Pattern {base['space']}",
                "family": base["family"],
                "is_pattern": True,
            }
        if head == "ICCBased":
            rm = re.match(rb"(\d+)\s+\d+\s+R", rest)
            n_comp = None
            if rm:
                prof = stripped_objects.get(int(rm.group(1)), b"")
                cm = re.search(rb"/N\s+(\d+)\b", prof)
                if cm:
                    n_comp = int(cm.group(1))
            fam = f"ICCBased(N={n_comp})" if n_comp is not None else "ICCBased"
            return {"space": f"/{fam}", "family": fam, "is_pattern": False}
        if head in ("CalRGB", "CalGray", "Lab"):
            return {"space": f"/{head}", "family": head, "is_pattern": False}
        if head == "Separation":
            cm = NAME_RE.match(rest)
            colorant = cm.group(1).decode("latin1") if cm else "spot"
            safe_label = colorant if colorant in SAFE_SEPARATION_NAMES else "spot"
            return {
                "space": f"/Separation/{safe_label}",
                "family": f"Separation({safe_label})",
                "is_pattern": False,
            }
        if head == "DeviceN":
            return {"space": "/DeviceN", "family": "DeviceN", "is_pattern": False}
        if head == "Indexed":
            base = classify_colorspace_value(rest, stripped_objects, depth + 1)
            return {
                "space": f"/Indexed {base['space']}",
                "family": f"Indexed({base['family']})",
                "is_pattern": False,
            }
        return {"space": f"/{head}", "family": head, "is_pattern": False}
    return {"space": "unknown", "family": "Unknown", "is_pattern": False}


def family_bucket(family: str) -> str:
    """Bucket a color space family into gray, rgb, cmyk, device_indep, spot, or other."""
    if family.startswith("Indexed(") and family.endswith(")"):
        return family_bucket(family[8:-1])
    if family == "DeviceGray":
        return "gray"
    if family == "DeviceRGB":
        return "rgb"
    if family == "DeviceCMYK":
        return "cmyk"
    if family in ("CalRGB", "CalGray", "Lab") or family.startswith("ICCBased"):
        return "device_indep"
    if family in ("Separation(Black)", "Separation(All)", "Separation(None)"):
        return "gray_spot"
    if family.startswith("Separation") or family == "DeviceN":
        return "spot"
    if family == "Pattern":
        return "pattern"
    return "other"


def _run_tool(cmd: list[str]) -> tuple[bool, str]:
    if shutil.which(cmd[0]) is None:
        return False, ""
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return False, proc.stderr.strip()
    return True, proc.stdout


def parse_pdfinfo_output(text: str) -> dict[str, Any]:
    """Extract strictly structural non-prose fields from `pdfinfo -box`."""
    info: dict[str, Any] = {"boxes_pt": {}}
    box_re = re.compile(
        r"^(MediaBox|CropBox|BleedBox|TrimBox|ArtBox):\s*"
        r"([+-]?\d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)\s+"
        r"([+-]?\d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)"
    )
    for line in text.splitlines():
        bm = box_re.match(line.strip())
        if bm:
            llx, lly, urx, ury = (float(bm.group(i)) for i in range(2, 6))
            info["boxes_pt"][bm.group(1)] = {
                "rect": [round(llx, 2), round(lly, 2), round(urx, 2), round(ury, 2)],
                "width": round(abs(urx - llx), 2),
                "height": round(abs(ury - lly), 2),
            }
            continue
        if ":" not in line:
            continue
        key, val = (part.strip() for part in line.split(":", 1))
        if key == "Pages" and val.isdigit():
            info["pages"] = int(val)
        elif key == "Encrypted":
            info["encrypted"] = not val.lower().startswith("no")
        elif key == "PDF version":
            info["pdf_version"] = val
        elif key == "Form":
            info["form"] = val
        elif key == "JavaScript":
            info["javascript"] = val.lower() == "yes"
        elif key == "Page rot" and val.lstrip("-").isdigit():
            info["page_rot"] = int(val)
    return info


def parse_pdffonts_output(text: str) -> dict[str, Any]:
    """Summarize font embedding counts from `pdffonts` stdout."""
    lines = text.splitlines()
    entries: list[dict[str, Any]] = []
    for line in lines[2:]:
        if not line.strip():
            continue
        m = PDFFONTS_LINE_RE.match(line)
        if m:
            entries.append(
                {
                    "name": m.group("name").strip(),
                    "type": m.group("type"),
                    "emb": m.group("emb") == "yes",
                    "sub": m.group("sub") == "yes",
                }
            )
    unembedded = sum(1 for e in entries if not e["emb"])
    embedded = sum(1 for e in entries if e["emb"])
    subset = sum(1 for e in entries if e["emb"] and e["sub"])
    full_embedded = sum(1 for e in entries if e["emb"] and not e["sub"])
    type3 = sum(1 for e in entries if e["type"] == "Type 3")
    unique_names = len({e["name"] for e in entries})
    return {
        "available": True,
        "total": len(entries),
        "unique_names": unique_names,
        "embedded": embedded,
        "unembedded": unembedded,
        "subset": subset,
        "full_embedded": full_embedded,
        "type3": type3,
    }


def parse_pdfimages_output(text: str) -> dict[str, Any]:
    """Summarize raster image counts and PPI extremes from `pdfimages -list`."""
    lines = text.splitlines()
    image_count = 0
    smask_count = 0
    mask_count = 0
    ppis: list[float] = []
    below_300 = 0
    above_600 = 0
    color_spaces: Counter[str] = Counter()

    for line in lines[2:]:
        parts = line.split()
        if len(parts) < 14:
            continue
        kind = parts[2]
        if kind == "smask":
            smask_count += 1
            continue
        if kind != "image":
            mask_count += 1
            continue
        image_count += 1
        color_spaces[parts[5]] += 1
        row_ppis: list[float] = []
        for tok in (parts[12], parts[13]):
            if tok != "-":
                try:
                    val = float(tok)
                    row_ppis.append(val)
                    ppis.append(val)
                except ValueError:
                    pass
        if row_ppis:
            if min(row_ppis) < 300.0:
                below_300 += 1
            if max(row_ppis) > 600.0:
                above_600 += 1

    return {
        "available": True,
        "image_count": image_count,
        "smask_count": smask_count,
        "mask_count": mask_count,
        "min_ppi": round(min(ppis), 1) if ppis else None,
        "max_ppi": round(max(ppis), 1) if ppis else None,
        "below_300_count": below_300,
        "above_600_count": above_600,
        "color_spaces": dict(sorted(color_spaces.items())),
    }


def build_gs_command(pdf_path: str, out_pdf: str, expect_gray: bool) -> list[str]:
    """Return a clean Ghostscript pdfwrite command for PDF/X-1a:2001 normalization."""
    cmd = [
        "gs",
        "-dPDFX",
        "-dBATCH",
        "-dNOPAUSE",
        "-dNOOUTERSAVE",
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.3",
        "-dEmbedAllFonts=true",
        "-dSubsetFonts=false",
        "-dAutoRotatePages=/None",
        "-dHaveTransparency=false",
    ]
    if expect_gray:
        cmd.extend(
            [
                "-sColorConversionStrategy=Gray",
                "-dProcessColorModel=/DeviceGray",
            ]
        )
    else:
        cmd.extend(
            [
                "-sColorConversionStrategy=CMYK",
                "-dProcessColorModel=/DeviceCMYK",
            ]
        )
    cmd.extend(
        [
            f"-sOutputFile={out_pdf}",
            "PDFX_def.ps",
            pdf_path,
        ]
    )
    return cmd


def format_shell_command(argv: list[str]) -> str:
    return " \\\n  ".join(shlex.quote(arg) for arg in argv)


def inspect_pdf(
    pdf_path: Path,
    expect_trim: tuple[float, float] | None = None,
    trim_tol: float = DEFAULT_TRIM_TOL_PT,
    expect_gray: bool = False,
    gs_out: str | None = None,
) -> dict[str, Any]:
    """Inspect a PDF file for PDF/X-1a:2001 and KDP interior readiness."""
    raw = pdf_path.read_bytes()
    file_size = len(raw)

    hdr_match = re.search(rb"%PDF-(\d+\.\d+)", raw[:1024])
    header_version = hdr_match.group(1).decode("ascii") if hdr_match else None

    objects, trailers, undecoded_objstms = parse_pdf_objects(raw)
    stripped_objects: dict[int, bytes] = {
        num: strip_pdf_strings_and_comments(obj.raw_dict)
        for num, obj in objects.items()
    }
    stripped_trailers = [strip_pdf_strings_and_comments(t) for t in trailers]

    # Run optional Poppler inspection helpers (none extract document prose).
    pdf_str = str(pdf_path)
    ok_info, out_info = _run_tool(["pdfinfo", "-box", pdf_str])
    poppler_info = parse_pdfinfo_output(out_info) if ok_info else {}
    ok_fonts, out_fonts = _run_tool(["pdffonts", pdf_str])
    fonts = (
        parse_pdffonts_output(out_fonts)
        if ok_fonts
        else {"available": False, "total": None, "unembedded": None, "type3": None}
    )
    ok_images, out_images = _run_tool(["pdfimages", "-list", pdf_str])
    images = (
        parse_pdfimages_output(out_images)
        if ok_images
        else {"available": False, "image_count": None, "min_ppi": None, "max_ppi": None}
    )

    # Encryption check (trailer/xref or pdfinfo).
    raw_encrypt = any(bool(re.search(rb"/Encrypt\b", st)) for st in stripped_trailers)
    encrypted = raw_encrypt or bool(poppler_info.get("encrypted", False))

    # Page count and parity.
    raw_page_objs = [
        num
        for num, st in stripped_objects.items()
        if re.search(rb"/Type\s*/Page(?![A-Za-z0-9_])", st)
    ]
    pages = poppler_info.get("pages", len(raw_page_objs))
    is_even = (pages % 2 == 0) if pages > 0 else False

    # Explicit page box counts and unique W x H sizes across all objects.
    explicit_boxes: dict[str, dict[str, Any]] = {}
    for bname in BOX_NAMES:
        dims: Counter[str] = Counter()
        count = 0
        bre = BOX_RES[bname]
        for st in stripped_objects.values():
            for m in bre.finditer(st):
                count += 1
                x0, y0, x1, y1 = (float(m.group(i)) for i in range(1, 5))
                w = round(abs(x1 - x0), 2)
                h = round(abs(y1 - y0), 2)
                dims[f"{w:.2f}x{h:.2f}"] += 1
        explicit_boxes[bname] = {
            "declared_count": count,
            "unique_sizes_pt": dict(sorted(dims.items())),
        }

    both_trim_and_art = sum(
        1
        for num in raw_page_objs
        if BOX_RES["TrimBox"].search(stripped_objects[num])
        and BOX_RES["ArtBox"].search(stripped_objects[num])
    )

    # MediaBox vs TrimBox match check on page objects declaring both.
    media_trim_mismatches = 0
    for num in raw_page_objs:
        st = stripped_objects[num]
        mm = BOX_RES["MediaBox"].search(st)
        tm = BOX_RES["TrimBox"].search(st)
        if mm and tm:
            mrect = [float(mm.group(i)) for i in range(1, 5)]
            trect = [float(tm.group(i)) for i in range(1, 5)]
            if any(abs(a - b) > 0.01 for a, b in zip(mrect, trect)):
                media_trim_mismatches += 1

    # OutputIntents, GTS_PDFX, Trapped, /Info & Title metadata.
    output_intents_count = sum(
        len(re.findall(rb"/OutputIntents\b", st)) for st in stripped_objects.values()
    )
    gts_pdfx_intent_count = sum(
        len(re.findall(rb"/S\s*/GTS_PDFX\b", st)) for st in stripped_objects.values()
    )
    output_condition_count = sum(
        len(re.findall(rb"/OutputConditionIdentifier\b", st))
        for st in stripped_objects.values()
    )

    pdfx_versions: set[str] = set()
    pdfx_conformances: set[str] = set()
    for obj in objects.values():
        for m in PDFX_TAG_LITERAL_RE.finditer(obj.raw_dict):
            tag = m.group(1).decode("ascii")
            val = m.group(2).decode("ascii")
            if tag == "GTS_PDFXVersion":
                pdfx_versions.add(val)
            else:
                pdfx_conformances.add(val)

    info_present = False
    info_raw: bytes | None = None
    info_obj_id: int | None = None
    for raw_tr, st_tr in zip(trailers, stripped_trailers):
        rm = INFO_REF_RE.search(st_tr)
        if rm:
            info_present = True
            info_obj_id = int(rm.group(1))
            if info_obj_id in objects:
                info_raw = objects[info_obj_id].raw_dict
        elif INFO_INLINE_RE.search(st_tr):
            info_present = True
            im = INFO_INLINE_RE.search(raw_tr)
            if im:
                info_raw = raw_tr[im.end() - 2 :]

    info_keys: list[str] = []
    title_present = False
    title_non_empty = False
    trapped_value: str | None = None
    if info_raw is not None:
        st_info = strip_pdf_strings_and_comments(info_raw).strip()
        lt = st_info.find(b"<<")
        if lt != -1:
            ext = extract_balanced_dict(st_info, lt)
            if ext:
                info_keys = sorted(
                    k.lstrip("/") for k, _ in parse_top_level_dict_entries(ext[0])
                )
        title_present, title_non_empty = inspect_title_value(info_raw)
        tr_m = TRAPPED_RE.search(st_info)
        if tr_m:
            trapped_value = tr_m.group(1).decode("ascii")

    if trapped_value is None:
        for st in stripped_objects.values():
            tr_m = TRAPPED_RE.search(st)
            if tr_m:
                trapped_value = tr_m.group(1).decode("ascii")
                break

    has_trailer_id = any(bool(re.search(rb"/ID\s*\[", st)) for st in stripped_trailers)

    # Interactive, scripting, optional-content, and transparency dictionary scan.
    link_count = 0
    uri_count = 0
    outlines_count = 0
    acroform_count = 0
    js_count = 0
    oc_count = 0
    transparency_group_count = 0
    smask_total = 0
    smask_non_none = 0
    ca_lower_total = 0
    ca_lower_lt_1 = 0
    ca_upper_total = 0
    ca_upper_lt_1 = 0
    min_alpha: float | None = None
    bm_total = 0
    bm_non_normal: Counter[str] = Counter()

    for st in stripped_objects.values():
        link_count += len(re.findall(rb"/Subtype\s*/Link\b", st))
        uri_count += len(re.findall(rb"/S\s*/URI\b", st))
        outlines_count += len(re.findall(rb"/Type\s*/Outlines\b", st))
        acroform_count += len(re.findall(rb"/AcroForm\b", st))
        js_count += len(re.findall(rb"/(?:JavaScript|JS)(?=$|[\s\[\]<>(){}/%])", st))
        oc_count += len(re.findall(rb"/OCProperties\b", st))
        transparency_group_count += len(re.findall(rb"/S\s*/Transparency\b", st))

        for sm in SMASK_RE.finditer(st):
            smask_total += 1
            if sm.group(1) != b"None":
                smask_non_none += 1

        for cm in CA_LOWER_RE.finditer(st):
            val = float(cm.group(1))
            ca_lower_total += 1
            min_alpha = val if min_alpha is None else min(min_alpha, val)
            if val < 1.0 - 1e-6:
                ca_lower_lt_1 += 1

        for cm in CA_UPPER_RE.finditer(st):
            val = float(cm.group(1))
            ca_upper_total += 1
            min_alpha = val if min_alpha is None else min(min_alpha, val)
            if val < 1.0 - 1e-6:
                ca_upper_lt_1 += 1

        for bm in BM_RE.finditer(st):
            bm_total += 1
            if bm.group(1) is not None:
                mode = bm.group(1).decode("latin1")
                if mode != "Normal":
                    bm_non_normal[mode] += 1
            else:
                modes = [m.decode("latin1") for m in NAME_RE.findall(bm.group(2))]
                for mode in modes:
                    if mode != "Normal":
                        bm_non_normal[mode] += 1

    # Gather declared resource ColorSpace entries (indirect & inline) plus non-content stream IDs.
    non_content_stream_ids: set[int] = set()
    cs_dict_obj_ids: set[int] = set()
    image_cs_counts: Counter[str] = Counter()
    shading_cs_counts: Counter[str] = Counter()
    raw_cs_token_counts: Counter[str] = Counter()

    for num, st in stripped_objects.items():
        for fam in COLOR_FAMILIES:
            hits = len(re.findall(rf"/{fam}(?=$|[\s\[\]<>(){{}}/%])".encode(), st))
            if hits:
                raw_cs_token_counts[fam] += hits
        for im in ICC_REF_RE.finditer(st):
            non_content_stream_ids.add(int(im.group(1)))
        for dm in DEST_PROFILE_REF_RE.finditer(st):
            non_content_stream_ids.add(int(dm.group(1)))
        for nm in NON_CONTENT_REF_RE.finditer(st):
            non_content_stream_ids.add(int(nm.group(1)))
        for cm in COLORSPACE_DICT_REF_RE.finditer(st):
            target_id = int(cm.group(1))
            if target_id in stripped_objects and b"<<" in stripped_objects[target_id]:
                # Exclude /Image /ColorSpace indirect arrays (only resource dicts).
                if not re.search(rb"/Subtype\s*/Image\b", st):
                    cs_dict_obj_ids.add(target_id)

        if re.search(rb"/Subtype\s*/Image\b", st):
            lt = st.find(b"<<")
            ext = extract_balanced_dict(st, lt) if lt != -1 else None
            if ext:
                for k, v in parse_top_level_dict_entries(ext[0]):
                    if k == "/ColorSpace":
                        cls = classify_colorspace_value(v, stripped_objects)
                        image_cs_counts[cls["space"]] += 1

        if re.search(rb"/ShadingType\b", st):
            lt = st.find(b"<<")
            ext = extract_balanced_dict(st, lt) if lt != -1 else None
            if ext:
                for k, v in parse_top_level_dict_entries(ext[0]):
                    if k == "/ColorSpace":
                        cls = classify_colorspace_value(v, stripped_objects)
                        shading_cs_counts[cls["space"]] += 1

    declared_resources: list[dict[str, Any]] = []
    seen_decl: set[tuple[int, str]] = set()

    def record_cs_dict(owner_id: int, dict_slice: bytes) -> None:
        for res_name, val in parse_top_level_dict_entries(dict_slice):
            key = (owner_id, res_name)
            if key in seen_decl:
                continue
            cls = classify_colorspace_value(val, stripped_objects)
            if cls["family"] == "Unknown":
                continue
            seen_decl.add(key)
            declared_resources.append(
                {
                    "name": res_name,
                    "space": cls["space"],
                    "family": cls["family"],
                    "bucket": family_bucket(cls["family"]),
                    "is_pattern": cls["is_pattern"],
                    "object_id": owner_id,
                }
            )

    for obj_id in sorted(cs_dict_obj_ids):
        st = stripped_objects[obj_id]
        lt = st.find(b"<<")
        ext = extract_balanced_dict(st, lt) if lt != -1 else None
        if ext:
            record_cs_dict(obj_id, ext[0])

    for num, st in sorted(stripped_objects.items()):
        for im in COLORSPACE_INLINE_RE.finditer(st):
            ext = extract_balanced_dict(st, im.end() - 2)
            if ext:
                record_cs_dict(num, ext[0])
        for pm in STANDALONE_PATTERN_RE.finditer(st):
            res_name = "/" + pm.group(1).decode("latin1")
            fam = pm.group(2).decode("latin1")
            key = (num, res_name)
            if key not in seen_decl:
                seen_decl.add(key)
                declared_resources.append(
                    {
                        "name": res_name,
                        "space": f"/Pattern /{fam}",
                        "family": fam,
                        "bucket": family_bucket(fam),
                        "is_pattern": True,
                        "object_id": num,
                    }
                )

    # Scan eligible content streams (page contents, Form XObjects, tiling patterns).
    op_counts: Counter[str] = Counter()
    cs_selections: Counter[str] = Counter()
    streams_scanned = 0
    streams_skipped_non_content = 0
    undecoded_content_streams = 0
    rgb_op_stream_ids: list[int] = []
    cmyk_op_stream_ids: list[int] = []
    rgb_chromatic = 0
    rgb_achromatic = 0
    inline_image_cs: Counter[str] = Counter()

    for num, obj in sorted(objects.items()):
        if obj.stream is None:
            continue
        st = stripped_objects[num]
        if num in non_content_stream_ids:
            streams_skipped_non_content += 1
            continue
        if re.search(rb"/Type\s*/(?:ObjStm|XRef|EmbeddedFile)\b", st):
            streams_skipped_non_content += 1
            continue
        if re.search(rb"/Type\s*/Metadata\b", st):
            streams_skipped_non_content += 1
            meta = decode_stream(st, obj.stream)
            if meta:
                for xm in XMP_PDFX_RE.finditer(meta):
                    tag = xm.group(1).decode("ascii")
                    val = xm.group(2).decode("ascii")
                    if tag == "GTS_PDFXVersion":
                        pdfx_versions.add(val)
                    else:
                        pdfx_conformances.add(val)
            continue
        if re.search(
            rb"/Subtype\s*/(?:Image|Type1C|CIDFontType0C|OpenType)\b|/Length[12]\b",
            st,
        ):
            streams_skipped_non_content += 1
            continue

        decoded = decode_stream(st, obj.stream)
        if decoded is None:
            undecoded_content_streams += 1
            continue
        if b"begincmap" in decoded[:1024]:
            streams_skipped_non_content += 1
            continue

        streams_scanned += 1
        cleaned = strip_pdf_strings_and_comments(decoded)
        if b"BI" in cleaned and b"ID" in cleaned:
            def _strip_inline(match: re.Match[bytes]) -> bytes:
                hdr = match.group(1)
                csm = re.search(rb"/(?:CS|ColorSpace)\s*/([A-Za-z0-9._-]+)", hdr)
                if csm:
                    inline_image_cs[csm.group(1).decode("latin1")] += 1
                return b" "

            cleaned = INLINE_IMAGE_RE.sub(_strip_inline, cleaned)

        for csm in CS_SELECT_RE.finditer(cleaned):
            cs_name = "/" + csm.group(1).decode("latin1")
            cs_selections[cs_name] += 1

        no_names = NAME_RE.sub(b" ", cleaned)
        for rgbm in RGB_WITH_ARGS_RE.finditer(no_names):
            r_val = float(rgbm.group(1))
            g_val = float(rgbm.group(2))
            b_val = float(rgbm.group(3))
            if abs(r_val - g_val) <= 1e-6 and abs(g_val - b_val) <= 1e-6:
                rgb_achromatic += 1
            else:
                rgb_chromatic += 1
        local_rgb = 0
        local_cmyk = 0
        for opm in PAINT_OP_RE.finditer(no_names):
            op = opm.group(1).decode("ascii")
            op_counts[op] += 1
            if op in ("rg", "RG"):
                local_rgb += 1
            elif op in ("k", "K"):
                local_cmyk += 1
        if local_rgb:
            rgb_op_stream_ids.append(num)
        if local_cmyk:
            cmyk_op_stream_ids.append(num)

    # Link declared color space resources against actual cs/CS invocations.
    name_to_buckets: dict[str, set[str]] = {}
    declared_referenced: list[dict[str, Any]] = []
    declared_unreferenced: list[dict[str, Any]] = []
    for entry in declared_resources:
        invocations = cs_selections.get(entry["name"], 0)
        enriched = {**entry, "cs_invocations": invocations}
        name_to_buckets.setdefault(entry["name"], set()).add(entry["bucket"])
        if invocations > 0:
            declared_referenced.append(enriched)
        else:
            declared_unreferenced.append(enriched)

    cs_bucket_ops: Counter[str] = Counter()
    for cs_name, count in cs_selections.items():
        bare = cs_name.lstrip("/")
        if bare in COLOR_FAMILIES:
            cs_bucket_ops[family_bucket(bare)] += count
        elif cs_name in name_to_buckets:
            for bkt in name_to_buckets[cs_name]:
                cs_bucket_ops[bkt] += count
        else:
            cs_bucket_ops["other"] += count

    active_rgb_ops = op_counts["rg"] + op_counts["RG"] + cs_bucket_ops["rgb"]
    active_cmyk_ops = op_counts["k"] + op_counts["K"] + cs_bucket_ops["cmyk"]
    active_gray_ops = op_counts["g"] + op_counts["G"] + cs_bucket_ops["gray"]
    active_device_indep_ops = cs_bucket_ops["device_indep"]
    active_spot_ops = cs_bucket_ops["spot"]

    # Trim expectation check.
    trim_check: dict[str, Any] | None = None
    if expect_trim is not None:
        exp_w, exp_h = expect_trim
        source_box = (
            "TrimBox" if explicit_boxes["TrimBox"]["declared_count"] > 0 else "MediaBox"
        )
        observed = list(explicit_boxes[source_box]["unique_sizes_pt"].keys())
        if not observed and source_box in poppler_info.get("boxes_pt", {}):
            binfo = poppler_info["boxes_pt"][source_box]
            observed = [f"{binfo['width']:.2f}x{binfo['height']:.2f}"]
        mismatched: list[str] = []
        for dim_str in observed:
            ow, oh = (float(p) for p in dim_str.split("x"))
            if abs(ow - exp_w) > trim_tol or abs(oh - exp_h) > trim_tol:
                mismatched.append(dim_str)
        trim_check = {
            "expected_pt": f"{exp_w:.2f}x{exp_h:.2f}",
            "tolerance_pt": trim_tol,
            "checked_box": source_box,
            "observed_sizes_pt": observed,
            "matched": bool(observed) and not mismatched,
            "mismatched_sizes_pt": mismatched,
        }

    # Assemble PDF/X-1a:2001 & requested-constraint blockers vs. warnings.
    blockers: list[str] = []
    warnings: list[str] = []

    if file_size > KDP_MAX_BYTES:
        blockers.append(
            f"File size {file_size / (1024 * 1024):.1f} MiB exceeds KDP 650 MiB upload limit."
        )
    if header_version != "1.3":
        blockers.append(
            f"PDF header is {header_version or 'missing'}; PDF/X-1a:2001 requires PDF 1.3."
        )
    if encrypted:
        blockers.append("PDF is encrypted (disallowed by PDF/X-1a:2001 and KDP).")
    if pages == 0:
        blockers.append("Could not detect any PDF pages.")
    elif not is_even:
        warnings.append(
            f"Page count ({pages}) is odd; bound KDP interiors require an even page count."
        )
    if explicit_boxes["MediaBox"]["declared_count"] == 0:
        blockers.append("No explicit /MediaBox dictionary entry found.")
    if (
        explicit_boxes["TrimBox"]["declared_count"] == 0
        and explicit_boxes["ArtBox"]["declared_count"] == 0
    ):
        blockers.append(
            "Neither explicit /TrimBox nor /ArtBox found (PDF/X-1a:2001 requires exactly one per page)."
        )
    elif (
        explicit_boxes["TrimBox"]["declared_count"] > 0
        and pages > 0
        and explicit_boxes["TrimBox"]["declared_count"] < pages
        and explicit_boxes["ArtBox"]["declared_count"] == 0
    ):
        blockers.append(
            f"Explicit /TrimBox declared {explicit_boxes['TrimBox']['declared_count']} time(s) for {pages} page(s)."
        )
    if both_trim_and_art > 0:
        blockers.append(
            f"{both_trim_and_art} page(s) declare both /TrimBox and /ArtBox (PDF/X-1a:2001 forbids both)."
        )
    if media_trim_mismatches > 0:
        warnings.append(
            f"{media_trim_mismatches} page(s) have /TrimBox differing from /MediaBox (expected only for full-bleed interiors)."
        )
    if trim_check is not None and not trim_check["matched"]:
        blockers.append(
            f"{trim_check['checked_box']} {trim_check['observed_sizes_pt']} does not match "
            f"expected {trim_check['expected_pt']} pt (+/- {trim_tol} pt)."
        )
    if output_intents_count == 0 or gts_pdfx_intent_count == 0:
        blockers.append("Missing /OutputIntents entry with /S /GTS_PDFX.")
    if not pdfx_versions:
        blockers.append("Missing /GTS_PDFXVersion identifier.")
    if trapped_value not in ("True", "False"):
        blockers.append(
            f"/Trapped is {trapped_value or 'missing'}; PDF/X-1a:2001 requires /True or /False."
        )
    if not info_present:
        blockers.append("Missing trailer /Info dictionary.")
    elif not title_present or not title_non_empty:
        blockers.append("Missing or empty /Title entry in /Info dictionary.")
    if not has_trailer_id:
        warnings.append("Missing trailer /ID file identifier array.")

    if not fonts["available"]:
        warnings.append("pdffonts unavailable on PATH; font embedding was not verified.")
    else:
        if fonts["unembedded"] > 0:
            blockers.append(
                f"{fonts['unembedded']} unembedded font entry/entries reported by pdffonts."
            )
        if fonts["type3"] > 0:
            warnings.append(
                f"{fonts['type3']} Type 3 font entry/entries reported by pdffonts."
            )

    if not images["available"]:
        warnings.append("pdfimages unavailable on PATH; raster resolution was not verified.")
    else:
        if images["below_300_count"] > 0:
            warnings.append(
                f"{images['below_300_count']} raster image(s) below 300 PPI (min {images['min_ppi']} PPI)."
            )
        if images["above_600_count"] > 0:
            warnings.append(
                f"{images['above_600_count']} raster image(s) above 600 PPI (max {images['max_ppi']} PPI)."
            )

    if link_count > 0:
        blockers.append(f"Found {link_count} /Subtype /Link annotation(s).")
    if uri_count > 0:
        blockers.append(f"Found {uri_count} /S /URI action(s).")
    if outlines_count > 0:
        warnings.append(f"Found {outlines_count} /Type /Outlines bookmark dictionary/dictionaries.")
    if acroform_count > 0:
        blockers.append(f"Found {acroform_count} /AcroForm entry/entries.")
    if js_count > 0:
        blockers.append(f"Found {js_count} /JavaScript or /JS entry/entries.")
    if oc_count > 0:
        blockers.append(f"Found {oc_count} /OCProperties optional-content layer dictionary/dictionaries.")
    if smask_non_none > 0:
        blockers.append(f"Found {smask_non_none} non-/None /SMask soft-mask entry/entries.")
    if ca_lower_lt_1 > 0 or ca_upper_lt_1 > 0:
        blockers.append(
            f"Found translucent graphics state alpha < 1.0 (/ca: {ca_lower_lt_1}, /CA: {ca_upper_lt_1}, min {min_alpha})."
        )
    if bm_non_normal:
        modes_desc = ", ".join(f"/{m} ({c})" for m, c in sorted(bm_non_normal.items()))
        blockers.append(f"Found non-/Normal blend mode(s): {modes_desc}.")
    if transparency_group_count > 0:
        warnings.append(
            f"Found {transparency_group_count} /S /Transparency group attribute(s)."
        )

    if active_rgb_ops > 0:
        objs_desc = f", objs={rgb_op_stream_ids[:10]}" if rgb_op_stream_ids else ""
        blockers.append(
            f"Found {active_rgb_ops} active RGB paint/selection op(s) across {len(rgb_op_stream_ids)} stream(s) "
            f"(rg={op_counts['rg']}, RG={op_counts['RG']}, chromatic={rgb_chromatic}, "
            f"achromatic_equal_channel={rgb_achromatic}, cs/CS->RGB={cs_bucket_ops['rgb']}{objs_desc})."
        )
    if expect_gray and active_cmyk_ops > 0:
        objs_desc = f", objs={cmyk_op_stream_ids[:10]}" if cmyk_op_stream_ids else ""
        blockers.append(
            f"--expect-gray set: found {active_cmyk_ops} active CMYK paint/selection op(s) "
            f"across {len(cmyk_op_stream_ids)} stream(s) (k={op_counts['k']}, K={op_counts['K']}, "
            f"cs/CS->CMYK={cs_bucket_ops['cmyk']}{objs_desc})."
        )
    if active_device_indep_ops > 0:
        blockers.append(
            f"Found {active_device_indep_ops} active device-independent color space selection(s) (Cal/Lab/ICCBased)."
        )
    if expect_gray and active_spot_ops > 0:
        blockers.append(
            f"--expect-gray set: found {active_spot_ops} active Separation/DeviceN spot color selection(s)."
        )

    for space, count in sorted(image_cs_counts.items()):
        fam = space.lstrip("/")
        bkt = family_bucket(fam.split()[-1] if " " in fam else fam)
        if bkt in ("rgb", "device_indep"):
            blockers.append(f"Found {count} raster image XObject(s) using {space}.")
        elif expect_gray and bkt in ("cmyk", "spot"):
            blockers.append(f"--expect-gray set: found {count} raster image XObject(s) using {space}.")

    for inline_cs, count in sorted(inline_image_cs.items()):
        if inline_cs in ("RGB", "DeviceRGB"):
            blockers.append(f"Found {count} inline image(s) using /{inline_cs}.")
        elif expect_gray and inline_cs in ("CMYK", "DeviceCMYK"):
            blockers.append(f"--expect-gray set: found {count} inline image(s) using /{inline_cs}.")

    for space, count in sorted(shading_cs_counts.items()):
        fam = space.lstrip("/")
        bkt = family_bucket(fam.split()[-1] if " " in fam else fam)
        if bkt in ("rgb", "device_indep") or (expect_gray and bkt in ("cmyk", "spot")):
            warnings.append(f"Found {count} shading dictionary/dictionaries declaring {space}.")

    for entry in declared_unreferenced:
        bkt = entry["bucket"]
        flagged = bkt in ("rgb", "device_indep") or (expect_gray and bkt in ("cmyk", "spot"))
        if flagged:
            kind = "pattern color space" if entry["is_pattern"] else "color space"
            warnings.append(
                f"Declared but unreferenced {kind} {entry['name']} ({entry['space']}) "
                f"in obj {entry['object_id']} (0 cs/CS invocations in scanned content streams)."
            )

    if undecoded_objstms > 0:
        warnings.append(f"Could not decompress {undecoded_objstms} /ObjStm object stream(s).")
    if undecoded_content_streams > 0:
        warnings.append(
            f"Could not decompress {undecoded_content_streams} candidate content stream(s); "
            "paint-operator counts may be incomplete."
        )

    gs_argv = build_gs_command(pdf_str, gs_out, expect_gray) if gs_out else None

    return {
        "file_name": pdf_path.name,
        "file_size_bytes": file_size,
        "file_size_mib": round(file_size / (1024 * 1024), 2),
        "header_version": header_version,
        "poppler_version": poppler_info.get("pdf_version"),
        "encrypted": encrypted,
        "pages": pages,
        "pages_even": is_even,
        "boxes": {
            "explicit": explicit_boxes,
            "poppler_effective_pt": poppler_info.get("boxes_pt", {}),
            "pages_with_both_trim_and_art": both_trim_and_art,
            "pages_media_trim_mismatch": media_trim_mismatches,
        },
        "trim_check": trim_check,
        "pdfx_metadata": {
            "output_intents_count": output_intents_count,
            "gts_pdfx_intent_count": gts_pdfx_intent_count,
            "output_condition_identifier_count": output_condition_count,
            "gts_pdfx_versions": sorted(pdfx_versions),
            "gts_pdfx_conformances": sorted(pdfx_conformances),
            "trapped": trapped_value,
            "info_present": info_present,
            "info_object_id": info_obj_id,
            "info_keys": info_keys,
            "title_present": title_present,
            "title_non_empty": title_non_empty,
            "trailer_id_present": has_trailer_id,
        },
        "fonts": fonts,
        "images": images,
        "interactive_and_layers": {
            "link_annotations": link_count,
            "uri_actions": uri_count,
            "outlines": outlines_count,
            "acroform": acroform_count,
            "javascript": js_count,
            "oc_properties": oc_count,
        },
        "transparency": {
            "smask_total": smask_total,
            "smask_non_none": smask_non_none,
            "ca_fill_total": ca_lower_total,
            "ca_fill_lt_1": ca_lower_lt_1,
            "ca_stroke_total": ca_upper_total,
            "ca_stroke_lt_1": ca_upper_lt_1,
            "min_alpha": min_alpha,
            "blend_mode_total": bm_total,
            "blend_mode_non_normal": dict(sorted(bm_non_normal.items())),
            "transparency_groups": transparency_group_count,
        },
        "color": {
            "expect_gray": expect_gray,
            "streams_scanned": streams_scanned,
            "streams_skipped_non_content": streams_skipped_non_content,
            "undecoded_content_streams": undecoded_content_streams,
            "raw_dict_token_counts": dict(sorted(raw_cs_token_counts.items())),
            "declared_referenced": declared_referenced,
            "declared_unreferenced": declared_unreferenced,
            "image_xobject_color_spaces": dict(sorted(image_cs_counts.items())),
            "inline_image_color_spaces": dict(sorted(inline_image_cs.items())),
            "shading_color_spaces": dict(sorted(shading_cs_counts.items())),
            "cs_selections": dict(sorted(cs_selections.items())),
            "device_operators": {
                op: op_counts[op]
                for op in ("rg", "RG", "k", "K", "g", "G", "sc", "SC", "scn", "SCN")
            },
            "active_totals": {
                "rgb": active_rgb_ops,
                "rgb_chromatic": rgb_chromatic,
                "rgb_achromatic_equal_channel": rgb_achromatic,
                "rgb_streams": len(rgb_op_stream_ids),
                "rgb_stream_objects": rgb_op_stream_ids,
                "cmyk": active_cmyk_ops,
                "cmyk_streams": len(cmyk_op_stream_ids),
                "cmyk_stream_objects": cmyk_op_stream_ids,
                "gray": active_gray_ops,
                "device_independent": active_device_indep_ops,
                "spot": active_spot_ops,
            },
        },
        "blockers": blockers,
        "warnings": warnings,
        "pdfx1a_ready": len(blockers) == 0,
        "gs_command": format_shell_command(gs_argv) if gs_argv else None,
        "gs_argv": gs_argv,
    }


def render_markdown(report: dict[str, Any]) -> str:
    """Render inspection findings as Markdown with >=4-dash table separators."""
    meta = report["pdfx_metadata"]
    fonts = report["fonts"]
    images = report["images"]
    inter = report["interactive_and_layers"]
    trans = report["transparency"]
    color = report["color"]
    ops = color["device_operators"]
    act = color["active_totals"]

    verdict = "READY (0 blockers)" if report["pdfx1a_ready"] else f"NOT READY ({len(report['blockers'])} blocker(s), {len(report['warnings'])} warning(s))"
    lines = [
        f"# PDF/X-1a:2001 & KDP Readiness Report: `{report['file_name']}`",
        "",
        f"**Verdict:** {verdict}",
        "",
        "| Check | Observed | Status |",
        "| -------- | -------- | -------- |",
        f"| File size | {report['file_size_mib']:.2f} MiB ({report['file_size_bytes']} bytes) | {'OK' if report['file_size_bytes'] <= KDP_MAX_BYTES else 'BLOCKER'} |",
        f"| PDF header version | {report['header_version'] or 'missing'} (target: 1.3 for PDF/X-1a:2001) | {'OK' if report['header_version'] == '1.3' else 'BLOCKER'} |",
        f"| Encrypted | {'yes' if report['encrypted'] else 'no'} | {'BLOCKER' if report['encrypted'] else 'OK'} |",
        f"| Pages (parity) | {report['pages']} ({'even' if report['pages_even'] else 'odd'}) | {'OK' if report['pages'] > 0 and report['pages_even'] else ('BLOCKER' if report['pages'] == 0 else 'WARN')} |",
        f"| `/OutputIntents` (`/GTS_PDFX`) | {meta['output_intents_count']} intent container(s), {meta['gts_pdfx_intent_count']} `/GTS_PDFX` | {'OK' if meta['output_intents_count'] > 0 and meta['gts_pdfx_intent_count'] > 0 else 'BLOCKER'} |",
        f"| `/GTS_PDFXVersion` | {', '.join(meta['gts_pdfx_versions']) if meta['gts_pdfx_versions'] else 'missing'} | {'OK' if meta['gts_pdfx_versions'] else 'BLOCKER'} |",
        f"| `/Trapped` | {meta['trapped'] or 'missing'} | {'OK' if meta['trapped'] in ('True', 'False') else 'BLOCKER'} |",
        f"| `/Info` & `/Title` | info={'present' if meta['info_present'] else 'missing'} (keys: {', '.join(meta['info_keys']) if meta['info_keys'] else 'none'}); title={'non-empty' if meta['title_non_empty'] else ('empty' if meta['title_present'] else 'missing')} | {'OK' if meta['info_present'] and meta['title_non_empty'] else 'BLOCKER'} |",
    ]

    if report["trim_check"] is not None:
        tc = report["trim_check"]
        obs = ", ".join(tc["observed_sizes_pt"]) if tc["observed_sizes_pt"] else "none"
        lines.append(
            f"| Expected trim (`{tc['checked_box']}`) | {obs} pt (expected {tc['expected_pt']} +/- {tc['tolerance_pt']} pt) | {'OK' if tc['matched'] else 'BLOCKER'} |"
        )

    if fonts["available"]:
        f_status = "BLOCKER" if fonts["unembedded"] > 0 else ("WARN" if fonts["type3"] > 0 else "OK")
        lines.append(
            f"| Fonts (`pdffonts`) | total={fonts['total']} (unique={fonts['unique_names']}), full={fonts['full_embedded']}, subset={fonts['subset']}, unembedded={fonts['unembedded']}, Type 3={fonts['type3']} | {f_status} |"
        )
    else:
        lines.append("| Fonts (`pdffonts`) | unavailable | WARN |")

    if images["available"]:
        ppi_desc = (
            f"PPI {images['min_ppi']}-{images['max_ppi']}"
            if images["min_ppi"] is not None
            else "PPI n/a"
        )
        i_status = "WARN" if (images["below_300_count"] > 0 or images["above_600_count"] > 0) else "OK"
        lines.append(
            f"| Raster images (`pdfimages`) | count={images['image_count']}, smask={images['smask_count']}, mask={images['mask_count']}, {ppi_desc} (<300: {images['below_300_count']}, >600: {images['above_600_count']}) | {i_status} |"
        )
    else:
        lines.append("| Raster images (`pdfimages`) | unavailable | WARN |")

    lines.extend(
        [
            f"| Links / URIs / Outlines | `/Link`={inter['link_annotations']}, `/URI`={inter['uri_actions']}, `/Outlines`={inter['outlines']} | {'BLOCKER' if (inter['link_annotations'] or inter['uri_actions']) else ('WARN' if inter['outlines'] else 'OK')} |",
            f"| Forms / JS / Layers | `/AcroForm`={inter['acroform']}, `/JS`={inter['javascript']}, `/OCProperties`={inter['oc_properties']} | {'BLOCKER' if (inter['acroform'] or inter['javascript'] or inter['oc_properties']) else 'OK'} |",
            f"| Transparency | `/SMask` non-`/None`={trans['smask_non_none']}/{trans['smask_total']}, `/ca`<1={trans['ca_fill_lt_1']}/{trans['ca_fill_total']}, `/CA`<1={trans['ca_stroke_lt_1']}/{trans['ca_stroke_total']}, `/BM` non-`/Normal`={sum(trans['blend_mode_non_normal'].values())}/{trans['blend_mode_total']}, groups={trans['transparency_groups']} | {'BLOCKER' if (trans['smask_non_none'] or trans['ca_fill_lt_1'] or trans['ca_stroke_lt_1'] or trans['blend_mode_non_normal']) else ('WARN' if trans['transparency_groups'] else 'OK')} |",
            "",
            "## Page boxes (explicit dictionary entries vs. Poppler effective page 1)",
            "",
            "| Box | Explicit count | Unique explicit sizes (pt) | Poppler page-1 effective (pt) |",
            "| -------- | -------- | -------- | -------- |",
        ]
    )
    for bname in BOX_NAMES:
        exp = report["boxes"]["explicit"][bname]
        sizes = (
            ", ".join(f"{k} ({v})" for k, v in exp["unique_sizes_pt"].items())
            if exp["unique_sizes_pt"]
            else "omitted"
        )
        pop = report["boxes"]["poppler_effective_pt"].get(bname)
        pop_str = (
            f"{pop['width']:.2f}x{pop['height']:.2f}"
            + (" (defaulted)" if exp["declared_count"] == 0 else "")
            if pop
            else "n/a"
        )
        lines.append(f"| `/{bname}` | {exp['declared_count']} | {sizes} | {pop_str} |")

    lines.extend(
        [
            "",
            "## Color space analysis (declared vs. actively painted)",
            "",
            f"Scanned {color['streams_scanned']} content stream(s) "
            f"(skipped {color['streams_skipped_non_content']} font/image/metadata/ICC/structural stream(s); "
            f"undecoded={color['undecoded_content_streams']}).",
            "",
            "| Category | Count | Detail |",
            "| -------- | -------- | -------- |",
            f"| Active RGB paint/selection | {act['rgb']} | `rg`={ops['rg']}, `RG`={ops['RG']} (chromatic={act['rgb_chromatic']}, achromatic R=G=B={act['rgb_achromatic_equal_channel']}), streams={act['rgb_streams']} |",
            f"| Active CMYK paint/selection | {act['cmyk']} | `k`={ops['k']}, `K`={ops['K']}, streams={act['cmyk_streams']} |",
            f"| Active Gray paint/selection | {act['gray']} | `g`={ops['g']}, `G`={ops['G']} |",
            f"| Active Cal/Lab/ICCBased `cs`/`CS` | {act['device_independent']} | device-independent color spaces |",
            f"| Active Separation/DeviceN `cs`/`CS` | {act['spot']} | non-black/non-all spot inks |",
            f"| Generic color ops | {ops['sc'] + ops['SC'] + ops['scn'] + ops['SCN']} | `sc`={ops['sc']}, `SC`={ops['SC']}, `scn`={ops['scn']}, `SCN`={ops['SCN']} |",
        ]
    )

    if color["declared_referenced"] or color["declared_unreferenced"]:
        lines.extend(
            [
                "",
                "| Declared resource | Color space | Object ID | Content `cs`/`CS` refs | Usage |",
                "| -------- | -------- | -------- | -------- | -------- |",
            ]
        )
        for entry in color["declared_referenced"]:
            lines.append(
                f"| `{entry['name']}` | `{entry['space']}` | {entry['object_id']} | {entry['cs_invocations']} | referenced |"
            )
        for entry in color["declared_unreferenced"]:
            lines.append(
                f"| `{entry['name']}` | `{entry['space']}` | {entry['object_id']} | 0 | declared only (unreferenced) |"
            )

    if report["blockers"]:
        lines.extend(["", "## PDF/X-1a blockers", ""])
        for item in report["blockers"]:
            lines.append(f"- {item}")

    if report["warnings"]:
        lines.extend(["", "## Warnings and advisories", ""])
        for item in report["warnings"]:
            lines.append(f"- {item}")

    if report["gs_command"]:
        lines.extend(
            [
                "",
                "## Ghostscript PDF/X-1a:2001 normalization command",
                "",
                "Supply a press `OutputIntent` PostScript definition file at `PDFX_def.ps`, "
                "run the conversion below, then re-verify with `--strict` and final visual/font checks.",
                "",
                "```sh",
                report["gs_command"],
                "```",
            ]
        )

    return "\n".join(lines) + "\n"


def _build_minimal_pdf(
    version: str,
    objects: list[tuple[int, bytes, bytes | None]],
    trailer_entries: bytes,
) -> bytes:
    """Assemble a structurally valid synthetic PDF byte payload for self-testing."""
    buf = bytearray(f"%PDF-{version}\n%\xe2\xe3\xcf\xd3\n".encode("latin1"))
    offsets: dict[int, int] = {}
    for num, dict_bytes, stream_bytes in objects:
        offsets[num] = len(buf)
        buf.extend(f"{num} 0 obj\n".encode("ascii"))
        if stream_bytes is not None:
            compressed = zlib.compress(stream_bytes)
            hdr = dict_bytes.rstrip()
            if hdr.endswith(b">>"):
                hdr = hdr[:-2] + f"/Length {len(compressed)}/Filter/FlateDecode>>".encode("ascii")
            buf.extend(hdr + b"\nstream\n" + compressed + b"\nendstream\nendobj\n")
        else:
            buf.extend(dict_bytes + b"\nendobj\n")
    xref_pos = len(buf)
    max_num = max(offsets)
    buf.extend(f"xref\n0 {max_num + 1}\n0000000000 65535 f \n".encode("ascii"))
    for i in range(1, max_num + 1):
        if i in offsets:
            buf.extend(f"{offsets[i]:010d} 00000 n \n".encode("ascii"))
        else:
            buf.extend(b"0000000000 65535 f \n")
    buf.extend(
        f"trailer\n<</Size {max_num + 1}".encode("ascii")
        + trailer_entries
        + f">>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )
    return bytes(buf)


def run_self_test() -> int:
    """Verify synthetic PDF cases, no-prose redaction, parser helpers, and Markdown."""
    secret_title = "PRIVATE_TITLE_SENTINEL_9417"
    secret_body = "PRIVATE_BODY_SENTINEL_8263"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)

        # Case 1: PDF 1.7 grayscale interior with unreferenced /pgfprgb and deceptive string literals.
        p1 = tmp_dir / "gray_pgfprgb.pdf"
        content_1 = (
            f"q 0 g 0.5 G BT /F1 11 Tf ({secret_body} 1 0 0 rg (nested 0 1 0 0 K) /JavaScript) Tj ET Q\n"
            f"% 1 0 0 RG comment must be ignored\n"
        ).encode("ascii")
        p1.write_bytes(
            _build_minimal_pdf(
                "1.7",
                [
                    (1, b"<</Type/Catalog/Pages 2 0 R>>", None),
                    (2, b"<</Type/Pages/Count 2/Kids[3 0 R 4 0 R]>>", None),
                    (3, b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 504 720]/TrimBox[0 0 504 720]/Resources<</ColorSpace 5 0 R/ExtGState 6 0 R>>/Contents 7 0 R>>", None),
                    (4, b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 504 720]/TrimBox[0 0 504 720]/Resources<</ColorSpace 5 0 R>>>>", None),
                    (5, b"<</pgfprgb[/Pattern/DeviceRGB]>>", None),
                    (6, b"<</GS1<</ca 1/CA 1/BM/Normal/SMask/None>>>>", None),
                    (7, b"<<>>", content_1),
                    (8, b"<</Type/FontDescriptor/FontFile2 9 0 R>>", None),
                    (9, b"<<>>", b"raw font bytes K 1 0 0 rg end"),
                ],
                b"/Root 1 0 R",
            )
        )
        r1 = inspect_pdf(p1, expect_trim=(504.0, 720.0), expect_gray=True, gs_out="out.pdf")
        assert r1["header_version"] == "1.7"
        assert r1["pages"] == 2 and r1["pages_even"]
        assert r1["trim_check"]["matched"] is True
        assert r1["color"]["active_totals"]["rgb"] == 0
        assert r1["color"]["active_totals"]["cmyk"] == 0
        assert r1["color"]["active_totals"]["gray"] == 2
        assert len(r1["color"]["declared_unreferenced"]) == 1
        assert r1["color"]["declared_unreferenced"][0]["name"] == "/pgfprgb"
        assert r1["color"]["declared_referenced"] == []
        assert r1["interactive_and_layers"]["javascript"] == 0
        assert r1["transparency"]["ca_fill_lt_1"] == 0
        assert r1["transparency"]["smask_non_none"] == 0
        assert not r1["pdfx1a_ready"]
        assert "-sColorConversionStrategy=Gray" in r1["gs_command"]
        assert secret_body not in json.dumps(r1)
        md1 = render_markdown(r1)
        assert secret_body not in md1
        for line in md1.splitlines():
            if line.startswith("|") and set(line.replace("|", "").replace(" ", "")) == {"-"}:
                cells = [c.strip() for c in line.strip("|").split("|")]
                assert all(len(c) >= 4 for c in cells), f"Short separator: {line}"

        # Case 2: PDF with active RGB/CMYK paint ops, interactive elements, layers, and transparency.
        p2 = tmp_dir / "dirty.pdf"
        content_2 = b"1 0 0 rg 0.2 0.2 0.2 RG 0 1 0 0 k 1 0 0 0 K /pgfprgb cs 0 0 1 scn\n"
        p2.write_bytes(
            _build_minimal_pdf(
                "1.5",
                [
                    (1, b"<</Type/Catalog/Pages 2 0 R/Outlines 8 0 R/AcroForm<<>>/OCProperties<<>>/OpenAction<</S/JavaScript>>>>", None),
                    (2, b"<</Type/Pages/Count 1/Kids[3 0 R]>>", None),
                    (3, b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 432 648]/Resources<</ColorSpace 4 0 R/ExtGState 5 0 R>>/Annots[7 0 R]/Contents 6 0 R>>", None),
                    (4, b"<</pgfprgb[/Pattern/DeviceRGB]>>", None),
                    (5, b"<</GS1<</ca 0.5/CA 0.8/BM/Multiply/SMask 9 0 R>>>>", None),
                    (6, b"<<>>", content_2),
                    (7, b"<</Type/Annot/Subtype/Link/A<</S/URI>>>>", None),
                    (8, b"<</Type/Outlines/Count 0>>", None),
                    (9, b"<</Type/Mask>>", None),
                ],
                b"/Root 1 0 R/Encrypt<<>>",
            )
        )
        r2 = inspect_pdf(p2, expect_trim=(504.0, 720.0), expect_gray=True, gs_out="out.pdf")
        assert r2["encrypted"] is True
        assert r2["trim_check"]["matched"] is False
        assert r2["color"]["device_operators"]["rg"] == 1
        assert r2["color"]["device_operators"]["RG"] == 1
        assert r2["color"]["device_operators"]["k"] == 1
        assert r2["color"]["device_operators"]["K"] == 1
        assert r2["color"]["active_totals"]["rgb"] == 3
        assert r2["color"]["active_totals"]["rgb_chromatic"] == 1
        assert r2["color"]["active_totals"]["rgb_achromatic_equal_channel"] == 1
        assert r2["color"]["active_totals"]["cmyk"] == 2
        assert len(r2["color"]["declared_referenced"]) == 1
        assert r2["interactive_and_layers"]["link_annotations"] == 1
        assert r2["interactive_and_layers"]["uri_actions"] == 1
        assert r2["interactive_and_layers"]["outlines"] == 1
        assert r2["interactive_and_layers"]["acroform"] == 1
        assert r2["interactive_and_layers"]["javascript"] == 1
        assert r2["interactive_and_layers"]["oc_properties"] == 1
        assert r2["transparency"]["smask_non_none"] == 1
        assert r2["transparency"]["ca_fill_lt_1"] == 1
        assert r2["transparency"]["ca_stroke_lt_1"] == 1
        assert r2["transparency"]["blend_mode_non_normal"] == {"Multiply": 1}

        # Case 3: Minimal structurally compliant PDF/X-1a:2001 skeleton (zero prose leakage).
        p3 = tmp_dir / "ready_pdfx1a.pdf"
        p3.write_bytes(
            _build_minimal_pdf(
                "1.3",
                [
                    (1, b"<</Type/Catalog/Pages 2 0 R/OutputIntents[<</Type/OutputIntent/S/GTS_PDFX/OutputConditionIdentifier(CGATS TR 001)>>]>>", None),
                    (2, b"<</Type/Pages/Count 2/Kids[3 0 R 4 0 R]>>", None),
                    (3, b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 504 720]/TrimBox[0 0 504 720]/Contents 6 0 R>>", None),
                    (4, b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 504 720]/TrimBox[0 0 504 720]>>", None),
                    (5, f"<</Title({secret_title})/Trapped/False/GTS_PDFXVersion(PDF/X-1:2001)>>".encode("ascii"), None),
                    (6, b"<<>>", b"0 g\n"),
                ],
                b"/Root 1 0 R/Info 5 0 R/ID[<01><01>]",
            )
        )
        r3 = inspect_pdf(p3, expect_trim=(504.0, 720.0), expect_gray=True)
        assert r3["pdfx1a_ready"] is True, f"Unexpected blockers: {r3['blockers']}"
        assert r3["pdfx_metadata"]["title_non_empty"] is True
        assert "Title" in r3["pdfx_metadata"]["info_keys"]
        assert secret_title not in json.dumps(r3)
        assert secret_title not in render_markdown(r3)

    # Non-gray GS command check.
    gs_cmyk = " ".join(build_gs_command("in.pdf", "out.pdf", expect_gray=False))
    assert "-sColorConversionStrategy=CMYK" in gs_cmyk
    assert "-sColorConversionStrategy=Gray" not in gs_cmyk

    # pdffonts and pdfimages parser unit checks.
    sample_fonts = (
        "name                                 type              encoding         emb sub uni object ID\n"
        "------------------------------------ ----------------- ---------------- --- --- --- ---------\n"
        "EBGaramond12-Regular                 CID Type 0C       Identity-H       yes no  yes      8  0\n"
        "MissingFont                          TrueType          WinAnsi          no  no  yes     12  0\n"
        "BitmapGlyphs                         Type 3            Custom           yes yes no      18  0\n"
    )
    pf = parse_pdffonts_output(sample_fonts)
    assert (pf["total"], pf["embedded"], pf["unembedded"], pf["full_embedded"], pf["type3"]) == (3, 2, 1, 1, 1)

    sample_imgs = (
        "page   num  type   width height color comp bpc  enc interp  object ID x-ppi y-ppi size ratio\n"
        "--------------------------------------------------------------------------------------------\n"
        "   1     0 image    1200  1200  gray     1   8  flate  no      20  0   240   240  10K  1%\n"
        "   2     1 image    3600  3600  gray     1   8  flate  no      21  0   720   720  20K  1%\n"
        "   2     2 smask    3600  3600  gray     1   8  flate  no      22  0   720   720   5K  1%\n"
    )
    pi = parse_pdfimages_output(sample_imgs)
    assert (pi["image_count"], pi["smask_count"], pi["min_ppi"], pi["max_ppi"], pi["below_300_count"], pi["above_600_count"]) == (2, 1, 240.0, 720.0, 1, 1)

    print("check_pdfx_readiness.py self-test: PASS (all assertions succeeded)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read-only PDF/X-1a:2001 and KDP interior readiness inspector (no prose extraction)."
    )
    parser.add_argument(
        "pdf_path",
        nargs="?",
        type=Path,
        help="Path to the PDF file to inspect.",
    )
    parser.add_argument(
        "--expect-trim",
        help="Expected page trim WxH in PDF points (for example 504x720).",
    )
    parser.add_argument(
        "--trim-tol",
        type=float,
        default=DEFAULT_TRIM_TOL_PT,
        help=f"Trim tolerance in PDF points (default: {DEFAULT_TRIM_TOL_PT}).",
    )
    parser.add_argument(
        "--expect-gray",
        action="store_true",
        help="Flag RGB/CMYK/spot resources and configure GS normalization for DeviceGray.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON output.",
    )
    parser.add_argument(
        "--print-gs-command",
        metavar="OUT_PDF",
        help="Include a Ghostscript pdfwrite command writing normalized PDF/X-1a:2001 output to OUT_PDF.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 if any PDF/X-1a blocker is detected.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run built-in synthetic PDF verification tests and exit.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    if args.pdf_path is None:
        parser.error("pdf_path is required unless --self-test is given.")
    if not args.pdf_path.is_file():
        parser.error(f"PDF file not found: {args.pdf_path}")

    expect_trim = None
    if args.expect_trim is not None:
        try:
            expect_trim = parse_expect_trim(args.expect_trim)
        except ValueError as exc:
            parser.error(str(exc))

    report = inspect_pdf(
        pdf_path=args.pdf_path,
        expect_trim=expect_trim,
        trim_tol=args.trim_tol,
        expect_gray=args.expect_gray,
        gs_out=args.print_gs_command,
    )

    if args.as_json:
        print(json.dumps(report, indent=2))
    else:
        print(render_markdown(report), end="")

    if args.strict and not report["pdfx1a_ready"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
