"""Check the proposed ledger rows against the registered sources and the author proof."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[3]
PROOF = BOOK / "build/author-review"
JOINED = "5e2e049c02680ced2f686ded57a14463f68ecc64614499d4bdf9f28ac765847e"
ADOPTED = {"L-39", "L-40", "L-42", "L-43"}


def rows(path):
    with path.open() as table:
        return list(csv.DictReader(table, delimiter="\t"))


@cache
def original(revision, filename):
    return subprocess.check_output(
        ["git", "show", f"{revision}:{filename}"], cwd=BOOK, text=True
    ).splitlines()


def check():
    catalog = json.loads((BOOK / "records/full-edition-review/registry.json").read_text())
    if hashlib.sha256((PROOF / "author-review.md").read_bytes()).hexdigest() != JOINED:
        raise ValueError("Regenerate the packet for the supplied author proof")
    locations = defaultdict(list)
    for use in rows(PROOF / "editorial/source-uses.tsv"):
        locations[use["Label"]].append(f"{use['Section']} @ {use['Line']}")
    found = set()
    decisions = Counter()
    for file in sorted(HERE.glob("ch??.tsv")):
        chapter = int(file.stem[2:])
        audit = rows(HERE.parent / "chapters" / file.stem / "source-audit.tsv")
        manuscript = (PROOF / f"{file.stem}.md").read_text().splitlines()
        for row in rows(file):
            label = row["Label"]
            entry = catalog[label]
            if label in found or entry["chapters"] != [chapter]:
                raise ValueError(f"Repeated or misplaced label {label}")
            found.add(label)
            key = row["CSL key"]
            if entry["candidate_keys"] != [key]:
                raise ValueError(f"CSL key differs for {label}")
            scopes = {a["scope_supported_by_records"] for a in audit if a["trace"] == label}
            if label in {"L-68b", "L-63c"}:
                if len(scopes) != 1:
                    raise ValueError(f"Expected one historical audit scope for {label}")
                note = HERE / f"primary-{file.stem}.md"
                scopes = {line.removeprefix("**Proposed scope** ") for line in note.read_text().splitlines()
                          if line.startswith("**Proposed scope** ")}
                if row["Proposed decision"] != "Limit scope" or note.name not in row["Owner check"]:
                    raise ValueError(f"Missing primary-note qualification for {label}")
            if scopes != {row["Proposed ledger scope"]}:
                raise ValueError(f"Proposed scope differs from the audited scope for {label}")
            for column, pin in (("Research passage", entry["locator"]),
                                ("Checker disposition", entry["research_record"][0]["locator"])):
                if row[column] != pin:
                    raise ValueError(f"Changed {column} for {label}")
                revision, filename, line = pin.split(":")
                passage = original(revision, filename)[int(line) - 1]
                if label not in passage and key not in passage:
                    raise ValueError(f"Source identity missing at {pin}")
            uses = row["Proof locations (section, source line)"].split(" | ")
            if uses != locations[label]:
                raise ValueError(f"Proof locators differ for {label}")
            for use in uses:
                section, line = use.split(" @ ")
                if label not in manuscript[int(line) - 1]:
                    raise ValueError(f"Trace missing at {file.stem}, {section}, line {line}")
            if not row["Owner check"] or row["Proposed decision"] not in {"Adopt scope", "Limit scope", "Hold"}:
                raise ValueError(f"Missing owner decision for {label}")
            decisions[row["Proposed decision"]] += 1
    if found != set(catalog) - ADOPTED:
        raise ValueError("Proposals must cover every outstanding label exactly once")
    total_uses = sum(len(locations[label]) for label in found)
    print(f"{len(found)} labels, {total_uses} author-proof trace locations, {dict(decisions)}")


if __name__ == "__main__":
    check()
