"""Apply the chapter-local reader edits in their reviewed sequence."""
import json
from pathlib import Path


def apply(chapters):
    directory = Path(__file__).parent / "editorial/chapters"
    sequence = {}
    for path in sorted(directory.glob("ch[0-9][0-9]/edits*.json")):
        chapter = int(path.parent.name[2:])
        for row in json.loads(path.read_text()):
            order = row["order"]
            if order in sequence:
                raise ValueError(f"Duplicate reader edit {order} in {path}")
            sequence[order] = (chapter, path.name, row)

    for order in sorted(sequence):
        chapter, filename, row = sequence[order]
        old = row["old"]
        if chapter in (2, 10) or chapters[chapter].count(old) != 1:
            raise ValueError(f"Ambiguous or frozen reader edit {order} in chapter {chapter}, {filename}")
        chapters[chapter] = chapters[chapter].replace(old, row["new"])
