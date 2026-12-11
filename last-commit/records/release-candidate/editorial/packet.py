"""Compose the author decisions and chapter handoffs from the physical proof and adopted briefs."""
import csv
import hashlib
import re
from collections import Counter, defaultdict


def write(edition, out, paperback, pages, boxes, groups, book):
    starts = {}
    for index, page in enumerate(pages, 1):
        heading = re.match(r"\s*CHAPTER\s+(\d+)\s*\n", page)
        if heading:
            starts[int(heading[1])] = index
    if set(starts) != set(range(1, 22)):
        raise ValueError("A chapter opener is missing from the physical page map")
    by_chapter = defaultdict(Counter)
    for row in csv.DictReader((out / "chapter-checks.tsv").open(), delimiter="\t"):
        by_chapter[int(row["Chapter"])][row["Status"]] += 1
    with (out / "chapter-handoffs.tsv").open("w", newline="") as file:
        lines = csv.writer(file, delimiter="\t", lineterminator="\n")
        lines.writerow(("Chapter", "Physical start page", "Manuscript SHA-256", "Pass", "Warn", "Fail",
                        "Required human review (chapter contract)", "Human acceptance"))
        for n in sorted(starts):
            contract, = (book / "outline").glob(f"*/ch{n:02}-*/00-chapter.md")
            match = re.search(r"^## Human review\s*\n(.*?)(?=^## |\Z)", contract.read_text(), re.M | re.S)
            if not match:
                raise ValueError(f"Missing human assignment in {contract}")
            body = (edition / f"ch{n:02}.md").read_bytes()
            totals = by_chapter[n]
            lines.writerow((n, starts[n], hashlib.sha256(body).hexdigest(), totals["pass"], totals["warn"],
                            totals["fail"], " ".join(match[1].split()), "Awaiting reader record at this revision"))
    target = "../" + paperback.relative_to(edition).as_posix()

    def pdf(n):
        return f"[{n}]({target}#page={n})"

    def box_pages(label):
        return ", ".join(pdf(n) for kind,n in boxes if kind == label)

    def input_pages(*ids):
        locations = set()
        for token, occurrences in groups.items():
            if any(re.match(r"\[" + re.escape(key) + r"(?:\]|:)", token) for key in ids):
                locations.update(n for n,_ in occurrences)
        return ", ".join(pdf(n) for n in sorted(locations)) or "See the decision register"

    preface = next((n for n,p in enumerate(pages, 1) if "How This Book Was Made" in p and "CHAPTER" not in p[:50]
                    and "Contents" not in p[:160] and "......" not in p), 1)
    lines = [
        "# Decisions for the author",
        "",
        f"All page links open physical pages in this {len(pages)}-page paperback. Start with the preface and Chapters 1 and 21. The [chapter handoffs](chapter-handoffs.tsv) name the required readers and identify the exact chapter text they receive.",
        "",
        "| Decision | Recommended disposition | Physical pages |",
        "| ---- | ---- | ---- |",
        f"| Personal opening and closing | Supply the first-person account for the preface. Confirm each claim attributed to you in the opening and approve the final Chapter 21 commitment. Keep scene and interview placeholders until the account is yours to publish. | Preface {pdf(preface)}, Chapter 1 {pdf(starts[1])}, Chapter 21 {pdf(starts[21])} |",
        f"| Every Thesis | Approve the first-person claim, its falsifier and its stated limits. A model or forecast should retain that label. | {box_pages('Thesis')} |",
        f"| Every My Advice | Keep or rewrite the recommendation in your own words. Identify the experience behind first-person advice. | {box_pages('My Advice')} |",
        f"| Shared vocabulary and reported cohort | Read Chapters 2 and 10 together. Freeze the lifecycle names and W-17 contract. Check the recorded judge, population, coverage and interval with the statistician before approving the cohort interpretation. | {pdf(starts[2])}, {pdf(starts[10])} |",
        f"| Campaign evidence and permission | Release only cards supported by an inspectable record and permission to print. Leave the remaining card fields blank and retain the historical losing comparison. | Chapter 16 {pdf(starts[16])}, all uses of A-08, A-20 and A-21 at {input_pages('A-08','A-20','A-21')} |",
        f"| Regeneration, rights and examples | Supply the definition and two cleared examples requested by A-06. Have counsel review Chapter 20's rights statements for the named jurisdictions. | Chapter 20 {pdf(starts[20])}, A-06 at {input_pages('A-06')} |",
        f"| Personal names, excerpts and sensitive material | Confirm what can be attributed and released. Record exceptions by passage so the editor can apply one permission decision to its repeated uses. | A-16 and A-18 at {input_pages('A-16','A-18')} |",
        "",
        "The [marker index](decision-pages.tsv) lists every exact printed marker and all of its pages. The same generic counsel or author marker may cover several decisions. Read the passage at the listed page before applying a ruling. The [box index](author-box-pages.tsv) also includes boxes that carry no author marker.",
        "",
        "The [evidence-owner handoff](ledger-handoff/README.md) organizes the 69 proposed ledger labels by chapter and section. The editor owns the source and repetition checks in the [finding ledger](finding-owners.tsv). The [source-use table](source-uses.tsv) and [dagger list](dagger-uses.tsv) give section locators. Obtain the named human reviews and a rubric score of at least 85 for each chapter with all hard failures resolved before approving publication.",
    ]
    (out / "author-decisions.md").write_text("\n".join(lines) + "\n")
