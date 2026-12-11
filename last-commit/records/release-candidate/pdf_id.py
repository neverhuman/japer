"""Replace LuaTeX's directory-dependent trailer ID with a content-derived ID."""
import hashlib
from pathlib import Path
import re
import sys

START = re.compile(rb"startxref\s+(\d+)\s+%%EOF\s*$")
IDENTIFIER = re.compile(rb"/ID\s*\[\s*<([A-Fa-f0-9]{32})>\s*<([A-Fa-f0-9]{32})>\s*\]")


def normalize(path):
    data = bytearray(path.read_bytes())
    trailer = START.search(data)
    if not trailer:
        raise ValueError("PDF lacks a final cross-reference offset")
    match = IDENTIFIER.search(data, int(trailer[1]))
    if not match:
        raise ValueError("Expected LuaTeX trailer ID in the cross-reference section")
    for group in (1, 2):
        start, end = match.span(group)
        data[start:end] = b"0" * 32
    identifier = hashlib.sha256(data).hexdigest()[:32].upper().encode("ascii")
    for group in (1, 2):
        start, end = match.span(group)
        data[start:end] = identifier
    path.write_bytes(data)


if __name__ == "__main__":
    normalize(Path(sys.argv[1]))
