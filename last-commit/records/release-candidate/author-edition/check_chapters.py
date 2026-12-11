"""Verify the 21 chapter slices of the assembled author edition against their pinned briefs."""
import csv
import hashlib
import json
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "editorial"))
import review


def extract_chapters(text, inputs):
    headings = list(re.finditer(r"^# [^\n]+$", text, re.M))
    seen = []
    for index, heading in enumerate(headings):
        match = re.search(r"\{#ch-(\d+)\}$", heading[0])
        if match:
            number = int(match[1])
            end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
            body = text[heading.start():end].rstrip("\n") + "\n"
            (inputs / f"ch{number:02}.md").write_text(body)
            seen.append(number)
    if seen != sorted(review.CHAPTERS):
        raise ValueError("Expected exactly one ordered H1 for each of 21 chapters")


def matrix(path):
    with path.open() as stream:
        return {(r["Chapter"], r["Check"]): (r["Status"], int(r["Items"]))
                for r in csv.DictReader(stream, delimiter="\t")}


def main():
    base = review.BOOK / "build/author-review"
    edition = review.BOOK / "build/author-edition"
    out = edition / "editorial"
    out.mkdir(exist_ok=True)
    manuscript = (edition / "author-edition.md").read_bytes()
    manifest = json.loads((base / "sources.json").read_text())
    baseline_receipt = json.loads((base / "editorial/receipt.json").read_text())
    if manifest["joined_md_sha256"] != baseline_receipt["chapter_source_sha256"]:
        raise ValueError("The baseline chapter results do not match the source manifest")
    baseline = matrix(base / "editorial/chapter-checks.tsv")
    with tempfile.TemporaryDirectory(prefix="chapter-verification-", dir=out) as scratch:
        temp = Path(scratch)
        inputs = temp / "inputs"
        inputs.mkdir()
        extract_chapters(manuscript.decode(), inputs)
        (inputs / "figures").symlink_to(edition / "figures", target_is_directory=True)
        (inputs / "union-bibliography.yaml").symlink_to(base / "union-bibliography.yaml")

        def check(group, numbers):
            root = review.prepare(temp / group, group, inputs, manifest, out)
            review.verify(root, inputs, numbers, temp)

        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(check, "authoring", review.AGY),
                    pool.submit(check, "review", review.CHAPTERS - review.AGY)]
            for job in jobs:
                job.result()
        counts = review.chapter_results(temp, out)
    if (edition / "author-edition.md").read_bytes() != manuscript:
        raise ValueError("The author edition changed during chapter verification")
    current = matrix(out / "chapter-checks.tsv")
    if current.keys() != baseline.keys():
        raise ValueError("Chapter/check coverage differs from the release candidate")
    changes = [(n, check, *baseline[n, check], *current[n, check])
               for n, check in current if current[n, check] != baseline[n, check]]
    review.table(out / "changed-checks.tsv",
                 ("Chapter", "Check", "Prior status", "Prior items", "Final status", "Final items"), changes)
    new_failures = [f"Ch{n} {k}" for n, k, prior, _, final, _ in changes if final == "fail" and prior != final]
    report = {"manuscript_sha256": hashlib.sha256(manuscript).hexdigest(),
              "baseline_sha256": manifest["joined_md_sha256"], "checks": counts, "changed_status_or_count": len(changes), "new_hard_failures": new_failures}
    (out / "chapter-report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    if new_failures:
        raise SystemExit("New hard chapter failures require editorial review")


if __name__ == "__main__":
    main()
