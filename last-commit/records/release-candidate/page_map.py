"""Generate the proof comparison and cover guide from the measured paperback PDFs."""
import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from matter import study_summary

RECORD = Path(__file__).resolve().parent
ROOT = RECORD.parents[1]
HISTORY = "b0ba570af7009ff4494991333d50cb301c245f5c6d55d3bfa725690f000f3fbf"
CALCULATOR = "877f5c9b21a1d5b82417f611a20a4e38e99537d9:last-commit/tools/cover_calc.py"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def edition(name):
    pdf = ROOT / "build" / name / f"{name}-kdp/paperback-interior-proof.pdf"
    sha = digest(pdf)
    info = subprocess.check_output(["pdfinfo", pdf], text=True)
    count = int(re.search(r"(?m)^Pages:\s+(\d+)$", info)[1])
    if not re.search(r"(?m)^Page size:\s+504 x 720 pts", info):
        raise ValueError(f"Unexpected page geometry in {name}")
    pages = subprocess.check_output(["pdftotext", "-layout", pdf, "-"], text=True).split("\f")
    if pages.pop() or len(pages) != count:
        raise ValueError("PDF text extraction lost page boundaries")
    render = subprocess.run(["mutool", "draw", "-s", "5", "-r", "144", pdf],
                            capture_output=True, text=True, check=True)
    images = re.findall(r" ([0-9a-f]{32})$", render.stdout + render.stderr, re.M)
    if len(images) != count or digest(pdf) != sha:
        raise ValueError("PDF changed during extraction or a rendered page is missing")
    return sha, pages, images


def labels(pages):
    section = "Title"
    result = []
    for text in pages:
        heading = next((line.strip() for line in text.splitlines() if line.strip()), "")
        if re.fullmatch(r"CHAPTER \d+", heading):
            section = heading.title()
        elif re.match(r"Appendix [A-E]:", heading):
            section = heading[:10]
        elif re.match(r"Part [IV]+:", heading):
            section = heading.split(":")[0]
        elif heading in {"Contents", "A Note on This Proof", "Preface", "Glossary", "Colophon", "Index"}:
            section = heading
        result.append(section)
    return result


def passages(text):
    # Page numbers, running headers and short repeated labels are poor anchors.
    words = re.findall(r"\w+", text.casefold())
    return set(zip(*(words[n:] for n in range(7))))


def changed_chapter_passages(name, other):
    changes = json.loads((RECORD / "manifest.json").read_text())["changes"]
    tagged = {}
    for filename, reason in changes.items():
        chapter = "Chapter " + str(int(filename[2:4]))
        current = passages((ROOT / "build" / name / filename).read_text())
        previous = passages((ROOT / "build" / other / filename).read_text())
        tagged[chapter] = (current - previous, reason)
    return tagged


def entries(source, dest, tags, appendix_titles=()):
    _, pages, renders = source
    _, old_pages, old_renders = dest
    exact = defaultdict(list)
    normalized = defaultdict(list)
    locations = defaultdict(set)
    for i, (text, image) in enumerate(zip(old_pages, old_renders), start=1):
        exact[image].append(i)
        normalized[" ".join(text.split())].append(i)
        for anchor in passages(text):
            locations[anchor].add(i)
    result = []
    for i, (text, image, section) in enumerate(zip(pages, renders, labels(pages)), start=1):
        plain = " ".join(text.split())
        if image in exact:
            matches = [min(exact[image], key=lambda n: abs(i-n))]
            change = "Same rendered page"
        elif plain and plain in normalized:
            matches = [min(normalized[plain], key=lambda n: abs(i-n))]
            change = "Same extracted text, changed rendering"
        else:
            hits = Counter()
            for anchor in passages(text):
                references = locations.get(anchor, ())
                if len(references) == 1:
                    hits.update(references)
            matches = sorted(n for n, score in hits.items() if score >= max(1, .08 * hits.total()))
            change = "Changed text or pagination" if matches else "No distinct shared passage"
        reason = ""
        if section == "Appendix C" and appendix_titles:
            normalized_page = " ".join(re.findall(r"\w+", text.casefold()))
            reason = " / ".join(title for title in appendix_titles
                                if " ".join(re.findall(r"\w+", title.casefold())) in normalized_page)
        elif section in tags and passages(text) & tags[section][0]:
            reason = tags[section][1]
        result.append((i, section, ",".join(map(str, matches)), change, reason))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected-sha256", help="Require this exact candidate PDF")
    parser.add_argument("--output", type=Path, default=RECORD / "page-review")
    args = parser.parse_args()
    old = edition("full-experiment-edition")
    if old[0] != HISTORY:
        raise ValueError("Historical PDF differs from the verified 532-page proof")
    new = edition("author-review")
    if args.expected_sha256 and args.expected_sha256 != new[0]:
        raise ValueError("Candidate PDF SHA-256 differs from the expected proof")
    args.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.output) as directory:
        work = Path(directory)
        counts = {}
        for name, a, b in [("candidate-to-historical", new, old), ("historical-to-candidate", old, new)]:
            tags = (changed_chapter_passages("author-review", "full-experiment-edition")
                    if name == "candidate-to-historical" else
                    changed_chapter_passages("full-experiment-edition", "author-review"))
            appendix_titles = (re.findall(r"(?m)^### (.+)$", study_summary())
                               if name == "candidate-to-historical" else [])
            rows = entries(a, b, tags, appendix_titles)
            with (work / f"{name}.tsv").open("w", newline="") as handle:
                writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
                writer.writerow(["physical_page", "section", "corresponding_physical_pages", "comparison", "chapter_edit"])
                writer.writerows(rows)
            counts[name] = dict(Counter(row[3] for row in rows))
        calc = subprocess.check_output(["git", "show", CALCULATOR], cwd=ROOT)
        output = subprocess.run([sys.executable, "-", "--pages", str(len(new[1])), "--trim", "7x10",
                                 "--paper", "white", "--format", "json", "--svg-out", "cover-guide.svg"],
                                input=calc, cwd=work, capture_output=True, check=True)
        measured = json.loads(output.stdout)
        stock = measured["stocks"][0]
        summary = dict(historical_sha256=old[0], historical_pages=len(old[1]),
                       candidate_sha256=new[0], candidate_pages=len(new[1]), counts=counts,
                       cover_stock=stock["paper"], cover_bound_pages=stock["bound_pages"],
                       spine_in=stock["spine_in_exact"], wrap_width_in=stock["full_width_in_exact"],
                       wrap_height_in=stock["full_height_in_exact"], cover_bleed_in=stock["bleed_in"])
        (work / "proofs.json").write_text(json.dumps(summary, indent=2) + "\n")
        for file in work.iterdir():
            file.replace(args.output / file.name)
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
