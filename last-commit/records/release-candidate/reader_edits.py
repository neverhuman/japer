"""Apply the reviewed sentence changes exactly once at the consuming chapter."""
import json
from pathlib import Path


def apply(chapters):
    edits = Path(__file__).parent / "editorial"
    for name in ("repetitions.json", "dagger-edits.json", "source-edits.json", "final-copy.json", "protocol-status.json", "closing-copy.json", "voice-copy.json", "final-gates.json"):
        for row in json.loads((edits / name).read_text()):
            number, old, new = row["chapter"], row["old"], row["new"]
            if number in (2, 10) or chapters[number].count(old) != 1:
                raise ValueError(f"Ambiguous or frozen sentence in chapter {number} from {name}")
            chapters[number] = chapters[number].replace(old, new)
