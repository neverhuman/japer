"""Run the book's chapter verifier on the edition supplied on the command line.

The archived chapters have two governing input sets. Rebuild those in a private
scratch directory under the edition. Raw extracts and evidence packs stay there.
Only counts, finding locations, source identifiers and owner actions are exported.
"""
import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

BOOK = Path(__file__).resolve().parents[3]
AGY = {1, 6, 7, 8, 9, *range(11, 22)}
CHAPTERS = set(range(1, 22))
TOOLS = ("verify_manuscript", "manuscript_lib", "check_conduct", "outline_lib", "enrich_sections")
PINS = {"authoring": "40a534e", "review": "02fb68f"}
sys.path.insert(0, str(BOOK / "tools"))
from check_rendered import text_tokens
from manuscript_lib import COMMENT_RE
import anchors
import packet


def table(path, header, rows):
    with path.open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def blob(ref, path):
    result = subprocess.run(["git", "show", f"{ref}:last-commit/{path}"], cwd=BOOK, capture_output=True)
    return result.stdout if result.returncode == 0 else None


def extract(dest, ref, paths):
    args = ["git", "archive", ref, *("last-commit/" + name for name in paths)]
    archive = subprocess.check_output(args, cwd=BOOK.parent)
    with tarfile.open(fileobj=io.BytesIO(archive)) as stream:
        stream.extractall(dest, filter="data")


def prepare(parent, group, edition, manifest, out):
    ref = PINS[group]
    extract(parent, ref, ["docs", "records", "cards", "outline", "evidence"])
    root = parent / "last-commit"
    if group == "authoring":
        extract(parent, manifest["new_text_revision"], ["docs", "evidence"])
        # The authoring branch adopted the Wave 2 rows after the Agy evidence
        # snapshot was cut. Preserve the actual adoption. The separate research
        # crosswalk has no authority to add the other proposed entries.
        (root / "evidence/ledger-additions.md").write_bytes(blob("700603b", "evidence/ledger-additions.md"))
        evidence = root / "evidence/reverification.md"
        text = evidence.read_text()
        corrected = blob("9aea7e9", "evidence/reverification.md").decode()
        for pattern in (r"^\| R-OT-05 \|[^\n]+", r"^### R-OT-05\n[\s\S]*?(?=^### R-OT-06)"):
            passage = re.search(pattern, corrected, re.M).group()
            text, n = re.subn(pattern, lambda _: passage, text, flags=re.M)
            if n != 1:
                raise ValueError("Expected one superseded fluid-screen record")
        evidence.write_text(text)
        for n in AGY:
            budget = blob(manifest["new_text_revision"], f"records/ch{n:02}.budgets-agy.json")
            if budget:
                (root / f"records/ch{n:02}.budgets.json").write_bytes(budget)
        ledger = root / "docs/05-evidence-ledger.md"
        marker = "## Release candidate experiment records"
        supplement = (BOOK / "docs/05-evidence-ledger-release.md").read_text().split("\n", 1)[1]
        ledger.write_text(ledger.read_text().rstrip() + "\n\n" + marker + supplement)
    (root / "tools").mkdir()
    for name in TOOLS:
        shutil.copyfile(BOOK / f"tools/{name}.py", root / f"tools/{name}.py")
    (root / "manuscript").mkdir()
    for n in sorted(CHAPTERS):
        shutil.copyfile(edition / f"ch{n:02}.md", root / f"manuscript/ch{n:02}-edition.md")
    for artwork in sorted((edition / "figures").rglob("*.svg")):
        if artwork.name.endswith(".src.svg"):
            continue
        rel = artwork.relative_to(edition)
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(artwork, target)
        spec = rel.with_suffix(".spec.md")
        if (edition / spec).exists():
            shutil.copyfile(edition / spec, root / spec)
        else:
            for rev in (ref, manifest["new_figure_revision"], manifest["shared_generator_revision"],
                        manifest["figure_10_2_revision"], "0b42ed2", "649df9a"):
                data = blob(rev, spec)
                if data:
                    (root / spec).write_bytes(data)
                    break
    if group == "authoring":
        pack_report(root, edition, out)
    return root


def pack_report(root, edition, out):
    evidence = root / "evidence"
    # The book bibliography is a union, with corrections applied while building
    # the edition. Keep a single copy visible to the pack generator.
    previous = root.parent / "source-bibliographies"
    previous.mkdir()
    for old_file in evidence.glob("references*.yaml"):
        old_file.rename(previous / old_file.name)
    shutil.copyfile(edition / "union-bibliography.yaml", evidence / "references.yaml")
    program = root / "tools/evidence_pack.py"
    program.write_bytes(blob("02fb68f", "tools/evidence_pack.py"))
    chapters = ",".join(map(str, sorted(AGY)))
    gen = [sys.executable, "-B", program, "--chapters", chapters]
    subprocess.run(gen, cwd=root, check=True, stdout=subprocess.DEVNULL)
    subprocess.run(gen + ["--check"], cwd=root, check=True, stdout=subprocess.DEVNULL)
    art, = (edition / "figures/ch10").glob("fig-10-2-*.pdf")
    text = subprocess.check_output(["pdftotext", "-layout", art, "-"], text=True)
    patterns = (r"(\d+) judged task labels", r"(\d+) of (\d+) \((\d+\.\d+)%",
                r"UTC, read (\d+\.\d+)")
    denied = set()
    for pattern in patterns:
        matched = re.search(pattern, text)
        if not matched:
            raise ValueError("Could not determine local cohort-screen terms from frozen exhibit")
        denied.update(matched.groups())
    reserved = re.compile(r"(?<![\w.])(?:" + "|".join(map(re.escape, denied)) + r")(?![\w.])")
    packs = out / "packs"
    packs.mkdir(exist_ok=True)
    index = []
    for n in sorted(AGY):
        src = root / f"records/ch{n:02}.evidence.md"
        scanned = subprocess.run([sys.executable, BOOK / "tools/scan_private.py", "--summary-only",
                                  "--check-home-paths", "--paths", src], capture_output=True, text=True)
        if scanned.returncode not in (0, 1):
            raise RuntimeError("Private scan could not run")
        content = src.read_text()
        cohort_hit = bool(reserved.search(content))
        allowed = scanned.returncode == 0 and not cohort_hit
        dest = packs / src.name
        if allowed:
            shutil.copyfile(src, dest)
        elif dest.exists():
            dest.unlink()
        index.append((n, hashlib.sha256(src.read_bytes()).hexdigest(),
                      "pass" if not scanned.returncode else "restricted match",
                      "restricted match" if cohort_hit else "pass",
                      f"packs/{src.name}" if allowed else "Provenance only"))
    table(out / "evidence-packs.tsv", ("Chapter", "Pack SHA-256", "Private scan", "Cohort screen", "Available"), index)


def verify(root, edition, chapters, out):
    runner = """
import json, sys, yaml
from pathlib import Path
sys.path.insert(0, str(Path('tools').resolve()))
import verify_manuscript as v
entries = {r['id']: r for r in yaml.safe_load(Path(sys.argv[1]).read_text())['references']}
v.bibliography_entries = lambda: entries
v.bibliography_keys = lambda: set(entries)
for raw in sys.argv[3:]:
    n = int(raw)
    chapter = Path(f'manuscript/ch{n:02}-edition.md').read_text()
    result = v.Verifier(v.load_chapter(n), chapter, False, None).run()
    (Path(sys.argv[2]) / f'ch{n:02}.json').write_text(json.dumps(result))
"""
    subprocess.run([sys.executable, "-B", "-c", runner, str(edition / "union-bibliography.yaml"),
                    str(out), *map(str, sorted(chapters))], cwd=root, check=True)


def disposition(check, item):
    message = item["msg"]
    if check == "L20":
        if item["where"].startswith("sec-17-open") or ("GAP" in item["text"] and "sec-21-5" in item["where"]):
            return "Retain registered gap terminology", "Continuity editor compares the exact overlap with the adopted gap line"
        if "decision d" in message or "a 18 decision" in message:
            return "Retain decision IDs", "Chapter editor checks surrounding reader prose only"
        if "source preview revision" in message or "read december" in message:
            return "Retain source locator", "Copy editor checks for a removable repeated explanation beside the pin"
        return "Review repeated wording", "Copy editor compares the flagged passage with its earlier use"
    if check == "L21":
        if "work order" in message:
            return "Reconcile chapter contract", "Evidence editor checks whether the cited entry belongs in the chapter brief"
        return "Reopen numeric source", "Evidence editor checks event, population, units and denominator at the cited passage"
    if check == "L10":
        if "dagger entry" in message:
            return "Retain evidence hold", "Evidence owner checks the source and records its limits at this use"
        if "traced ID" in message:
            return "Pending ledger adoption", "Evidence owner compares this use with source-uses.tsv and the research disposition"
        return "Inspect evidence pack", "Evidence editor reconciles the pack with its pinned inputs"
    if check == "L22" and "quoted words" in message:
        return "Confirm quotation", "Source editor opens the cited edition and checks the locator"
    actions = {
        "L01": ("Frozen owner edit", "Claude tests the prepared length edit before releasing revised text"),
        "L02": ("Check heading", "Chapter owner reconciles this heading with the section brief"),
        "L03": ("Check section budget", "Chapter editor compares the allocation with the authorized budget transfer"),
        "L04": ("Style review", "Copy editor reads the flagged rhythm or voice statistic in context"),
        "L05": ("Review terminology", "Chapter editor identifies the subject of the flagged term"),
        "L06": ("Review hidden comment", "Copy editor checks whether the nonprinting comment contains needed attribution"),
        "L07": ("Reopen rate", "Evidence editor names its denominator and observation unit"),
        "L08": ("Check multiplier", "Evidence editor recomputes with numerator, denominator and comparison baseline"),
        "L09": ("Trace required", "Evidence editor binds the individual claim to its appropriate source"),
        "L11": ("Review printed bibliographic title", "Source editor verifies the original title and permitted exception"),
        "L13": ("Review box limit", "Owner tests the Chapter 10 proposal against its Thesis limit"),
        "L15": ("Review caption", "Exhibit editor checks caption length, unit and accessible description in the proof"),
        "L18": ("Review heading case", "Copy editor checks capitalization against the chapter contract"),
        "L22": ("Style review", "Copy editor reviews the flagged punctuation or sentence pattern in context"),
    }
    return actions.get(check, ("Chapter review", "Chapter owner reconciles this passage with its brief"))


def chapter_results(temp, out):
    matrix, findings, dagger, repeats = [], [], [], Counter()
    totals = Counter()
    for n in sorted(CHAPTERS):
        report = json.loads((temp / f"ch{n:02}.json").read_text())
        for key, check in sorted(report["checks"].items()):
            status = check["status"]
            matrix.append((n, key, status, len(check["items"])))
            totals[status] += 1
            for i, item in enumerate(check["items"], 1):
                loc = item["where"]
                # Keep verifier excerpts and private diagnostic strings out of exported files.
                if item["level"] in ("warn", "fail"):
                    findings.append((n, key, i, item["level"], loc, *disposition(key, item)))
                if key == "L20" and item["level"] in ("warn", "fail"):
                    other = re.search(r"shared with Chapter (\d+)", item["msg"])
                    disposition_name, _ = disposition(key, item)
                    repeats[(n, loc or "opening", int(other[1]) if other else n, disposition_name)] += 1
                match = re.search(r"dagger entry ([A-Z0-9-]+) is not re-verified", item["msg"])
                if match:
                    dagger.append((n, loc, match[1], "Reopen source at pin or retain a verification hold on this use"))
    if len(matrix) != 462:
        raise ValueError(f"Expected 462 checks, got {len(matrix)}")
    table(out / "chapter-checks.tsv", ("Chapter", "Check", "Status", "Items"), matrix)
    table(out / "finding-owners.tsv", ("Chapter", "Check", "Item", "Severity", "Location", "Disposition", "Next action"), findings)
    table(out / "dagger-uses.tsv", ("Chapter", "Location", "Source ID", "Disposition"), dagger)
    table(out / "repetition-groups.tsv", ("Chapter", "Section", "Compare chapter", "Disposition", "Overlapping messages"),
          ((*key, count) for key, count in sorted(repeats.items())))
    return dict(sorted(totals.items()))


def source_uses(edition, out):
    catalog = json.loads((BOOK / "records/full-edition-review/registry.json").read_text())
    bibliography = {r["id"] for r in yaml.safe_load((edition / "union-bibliography.yaml").read_text())["references"]}
    labels = re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, sorted(catalog, key=len, reverse=True))) + r")(?![\w-])")
    rows = []
    locations = defaultdict(list)
    quotations = defaultdict(list)
    for n in sorted(CHAPTERS):
        lines = (edition / f"ch{n:02}.md").read_text().splitlines()
        section = f"ch-{n:02}"
        for line_no, line in enumerate(lines, 1):
            anchor = re.search(r"^#+ .*?\{#([\w-]+)", line)
            if anchor:
                section = anchor[1]
            start = 0
            for comment in COMMENT_RE.finditer(line):
                preceding = line[start:comment.start()]
                start = comment.end()
                for match in labels.finditer(comment[1]):
                    label = match[0]
                    locations[label].append((n, section, line_no))
                    if line.startswith("!"):
                        continue
                    for quote in re.findall(r'"([^"]+)"', preceding):
                        if 3 <= len(quote.split()) <= 40:
                            quotations[label].append((n, section, line_no, quote))
    quote_rows = []
    def words(text):
        normalized = unicodedata.normalize("NFKC", text).replace("’", "'").casefold()
        return " ".join(re.findall(r"[\w']+", normalized))
    for label, entry in sorted(catalog.items()):
        keys = entry["candidate_keys"]
        if not set(keys) <= bibliography:
            raise ValueError(f"Missing CSL entry for {label}")
        passages = []
        for field in (entry["locator"], entry["research_record"][0]["locator"]):
            ref, path, line = field.split(":")
            source = blob(ref, path.removeprefix("last-commit/")).decode().splitlines()
            position = int(line) - 1
            passage = source[position]
            end = position + 1
            while end < len(source) and end < position + 20 and not source[end].startswith(("#", "|")):
                end += 1
            passages.append(words(" ".join(source[position:end])))
            if label not in passage and not any(key in passage for key in keys):
                raise ValueError(f"Unidentified research locator for {label} at {field}")
        for n, section, line_no, quote in quotations[label]:
            quoted = words(quote)
            title = quoted == words(entry["bibliography"]["title"])
            matched = any(quoted in passage for passage in passages)
            outcome = "Bibliographic title" if title else ("Found in the cited research excerpt" if matched
                                                            else "Open original to verify exact wording")
            locator = entry["locator"]
            if label == "L-97" and quoted == "replaces the reward model with a verification function":
                outcome = "Confirmed against published conference paper"
                locator = "https://openreview.net/pdf/9c0d921fcc7c90227f3e1bcba16bfea6f63ad480.pdf#page=7"
            quote_rows.append((label, n, section, line_no, len(quote.split()), outcome, locator))
        for n, section, line_no in locations[label]:
            rows.append((n, section, line_no, label, ",".join(keys), entry["locator"],
                         entry["research_record"][0]["locator"],
                         "Adopted in 700603b; confirm this use stays within its row" if label in {"L-39", "L-40", "L-42", "L-43"}
                         else "Compare sentence scope with primary passage before ledger adoption"))
    table(out / "source-uses.tsv", ("Chapter", "Section", "Line", "Label", "CSL key", "Research locator",
                                    "Disposition locator", "Adoption"), rows)
    table(out / "quotation-checks.tsv", ("Label","Chapter","Section","Line","Words","Normalized comparison","Research locator"),
          quote_rows)
    return {"quotation_checks": dict(Counter(row[5] for row in quote_rows)),
            "adopted_wave2_labels":["L-39", "L-40", "L-42", "L-43"], "mapped_labels": len(catalog), "labels_in_edition": len(locations), "located_uses": len(rows)}


def page_index(edition, out):
    pdf, = edition.glob("*-kdp/paperback-interior-proof.pdf")
    stem = pdf.parent.name.removesuffix("-kdp")
    expected = text_tokens(COMMENT_RE.sub(" ", (edition / f"{stem}.md").read_text()))
    extracted = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"]).decode()
    pages = extracted.split("\f")
    if pages[-1] == "":
        pages.pop()
    groups = defaultdict(list)
    found = Counter()
    boxes = []
    for number, page in enumerate(pages, 1):
        counted = text_tokens(page, pdf_expected=expected)
        found.update(counted)
        for token, count in counted.items():
            groups[token].append((number, count))
        for line in page.splitlines():
            compact = "".join(line.split())
            if compact in {"MYADVICE", "THESIS"}:
                boxes.append(("My Advice" if compact == "MYADVICE" else "Thesis", number))
    # The two labels are uppercase small caps in this exporter; Poppler places
    # a space inside ADVICE on some pages. Check the inventory against the TeX.
    tex = (edition / f"{stem}.tex").read_text()
    wanted_boxes = Counter(re.findall(r"\\begin\{lcbox\}\{[^}]+\}\{(My Advice|Thesis)\}", tex))
    wanted_boxes["Thesis"] += tex.count(r"\begin{lcthesis}{Thesis}")
    if Counter(label for label, _ in boxes) != wanted_boxes:
        raise ValueError(f"Box page map disagrees with typesetter inventory: {wanted_boxes}")
    table(out / "decision-pages.tsv", ("Exact review marker", "Uses", "Physical PDF pages (uses on page)"),
          ((token, sum(count for _, count in loc), ", ".join(f"{n} ({c})" for n, c in loc))
           for token, loc in sorted(groups.items())))
    table(out / "author-box-pages.tsv", ("Box label", "Physical PDF page"), boxes)
    packet.write(edition, out, pdf, pages, boxes, groups, BOOK)
    return {"pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "pdf_pages":len(pages),
            "review_marker_uses":sum(found.values()), "distinct_marker_texts":len(found),
            "expected_marker_uses":sum(expected.values()), "marker_difference":sum((found-expected).values())+sum((expected-found).values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    args = parser.parse_args()
    edition = args.edition.resolve()
    out = edition / "editorial"
    out.mkdir(exist_ok=True)
    manifest = json.loads((edition / "sources.json").read_text())
    paperback, = edition.glob("*-kdp/paperback-interior-proof.pdf")
    stem = paperback.parent.name.removesuffix("-kdp")
    verified = json.loads((edition / "verification.json").read_text())["sha256"]
    consuming = {name: anchors.digest(path) for name, path in
                 (("md", edition / f"{stem}.md"), ("ordinary", edition / f"{stem}.pdf"), ("kdp", paperback))}
    if consuming != verified or consuming["md"] != manifest["joined_md_sha256"]:
        raise SystemExit("The typeset edition and source receipts refer to different inputs")
    with tempfile.TemporaryDirectory(prefix="verification-", dir=out) as directory:
        temp = Path(directory)
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = []
            for group, chapters in (("authoring", AGY), ("review", CHAPTERS - AGY)):
                root = prepare(temp / group, group, edition, manifest, out)
                jobs.append(pool.submit(verify, root, edition, chapters, temp))
            for job in jobs:
                job.result()
        subprocess.run([sys.executable, "-B", Path(__file__).with_name("probes.py"), edition, BOOK,
                        temp, temp / "review/last-commit"], check=True)
        probes = json.loads((temp / "probes.json").read_text())
        totals = chapter_results(temp, out)
    summary = {"chapter_source_sha256":consuming["md"], "checks":totals, "probes":probes, **source_uses(edition, out), **page_index(edition, out)}
    summary["anchor_review"] = anchors.check(edition, stem, paperback, BOOK)
    (out / "receipt.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    if summary["marker_difference"]:
        raise SystemExit("Decision page map failed exact source/PDF marker comparison")


if __name__ == "__main__":
    main()
