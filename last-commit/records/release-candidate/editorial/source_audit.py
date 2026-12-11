"""Assemble chapter source-use audits in reading order for the author packet."""

from pathlib import Path


def assembled_bytes() -> bytes:
    """Return one TSV, retaining the original column header and line endings."""
    chapters = Path(__file__).resolve().parent / "chapters"
    files = sorted(chapters.glob("ch[0-9][0-9]/source-audit.tsv"))
    if not files:
        raise ValueError("No chapter source audits found")
    result = bytearray()
    for file in files:
        header, *rows = file.read_bytes().splitlines(keepends=True)
        if not result:
            result.extend(header)
            expected_header = header
        elif header != expected_header:
            raise ValueError(f"Column header differs in {file.parent.name}")
        expected_chapter = str(int(file.parent.name[2:])).encode()
        if not rows or any(row.partition(b"\t")[0] != expected_chapter for row in rows):
            raise ValueError(f"Missing or misplaced records in {file.parent.name}")
        result.extend(b"".join(rows))
    return bytes(result)
