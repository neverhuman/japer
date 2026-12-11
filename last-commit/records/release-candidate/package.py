"""Package the verified print and reading files with their physical-page decisions."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from editorial.source_audit import assembled_bytes
from matter import study_summary
from portable_notes import add_notes, verify_links

ROOT = Path(__file__).resolve().parents[2]
RECORD = Path(__file__).resolve().parent
OUT = ROOT / "build/author-review"


def evidence_handoff():
    source = RECORD / "editorial"
    guide = source / "ledger-handoff/README.md"
    paths = [*sorted(guide.parent.glob("*.md")), *sorted(guide.parent.glob("ch??.tsv")),
             *sorted((source / "chapters").glob("ch??/source-audit.tsv"))]
    targets = []
    for path in paths:
        target = OUT / path.relative_to(RECORD)
        target.parent.mkdir(parents=True, exist_ok=True)
        if path == guide:
            text = guide.read_text().replace("../../../../build/author-review/editorial/quotation-checks.tsv",
                                             "../quotation-checks.tsv")
            target.write_text(text.replace("](../chapters/)", "](../chapters/README.md)"))
        else:
            shutil.copyfile(path, target)
        targets.append(target)
    return targets


def main():
    proof = json.loads((OUT / "proof-receipt.json").read_text())
    sha = proof["files"]["author-review-kdp/paperback-interior-proof.pdf"]
    editorial = json.loads((OUT / "editorial/receipt.json").read_text())
    if editorial["pdf_sha256"] != sha:
        raise ValueError("The author decisions refer to a different interior")
    comparison = OUT / "page-review"
    historical = ROOT / "build/full-experiment-edition/full-experiment-edition-kdp/paperback-interior-proof.pdf"
    if historical.exists():
        subprocess.run([sys.executable, RECORD / "page_map.py", "--expected-sha256", sha,
                        "--output", comparison], check=True)
    else:
        comparison.mkdir(exist_ok=True)
        for path in (RECORD / "page-review").iterdir():
            if path.is_file():
                shutil.copyfile(path, comparison / path.name)
    shutil.copyfile(RECORD / "page-review/README.md", comparison / "README.md")
    mapping = json.loads((comparison / "proofs.json").read_text())
    if mapping["candidate_sha256"] != sha:
        raise ValueError("Regenerate the page map against the verified historical PDF")
    reread = RECORD / "authoring/changes-since-author-proof.md"
    include_reread = reread.is_file() and f"Current interior SHA-256: `{sha}`" in reread.read_text()
    counts = editorial["checks"]
    text = f"""# The Last Commit

This author proof contains {proof['chapter_words']:,} chapter words across 21 chapters. Start with [the decisions](editorial/author-decisions.md), then open the [paperback](author-review-kdp/paperback-interior-proof.pdf) or [reading edition](author-review.html). The decision packet uses physical PDF pages.

The paperback has {proof['paperback_pages']} pages. The [cover wrap](cover/wrap.pdf) uses that pagination and leaves the barcode area clear. Its back-cover copy, the byline and the ISBN choice await author and publisher review.

The [page comparison](page-review/candidate-to-historical.tsv) maps each page against the historical proof. The [reverse map](page-review/historical-to-candidate.tsv) locates material from an earlier page. The [chapter changes](changed-chapters.json) identify the edited sources. [Appendix C measurements](experiments.md) summarize the trials and their limits.

The [four independent reading reports](editorial/reader-review.md) and [source dispositions](editorial/source-review.md) give the evidence behind the handoffs.

The editorial verifier recorded {counts['pass']} passes, {counts['warn']} warnings and {counts['fail']} failed checks. The [evidence-owner handoff](editorial/ledger-handoff/README.md) covers 69 proposed labels. The [chapter handoffs](editorial/chapter-handoffs.tsv) identify the required readers. The [finding list](editorial/finding-owners.tsv) assigns follow-up actions. Human and statistical review, rights decisions, publisher authorization, KDP Print Previewer and a physical proof remain open.
"""
    if include_reread:
        text += "\nThe [reread guide](changes-since-author-proof.md) lists pages changed since the previous author proof.\n"
    (OUT / "author-review.md.txt").write_text(text)
    with TemporaryDirectory(dir=OUT) as scratch:
        result = Path(scratch) / "author-review.zip"
        with ZipFile(result, "w", compression=ZIP_DEFLATED, compresslevel=4) as package:
            package.write(OUT / "author-review.md.txt", "README.md")
            if include_reread:
                package.write(reread, "changes-since-author-proof.md")
            cold = RECORD / "receipts/cold-render.json"
            if cold.is_file() and json.loads(cold.read_text()).get("matched_files") == proof["files"]:
                package.write(cold, "cold-render.json")
            package.writestr("experiments.md", study_summary())
            package.writestr("editorial/source-audit.tsv", assembled_bytes())
            package.write(ROOT / "docs/05-evidence-ledger-release.md", "docs/05-evidence-ledger-release.md")
            package.write(RECORD / "resources.md", "records/release-candidate/resources.md")
            package.write(RECORD / "figure-review.md", "records/release-candidate/figure-review.md")
            package.write(RECORD / "fig-16-6-spec.md", "records/release-candidate/fig-16-6-spec.md")
            for study in ("e08", "operations", "w17", "routing", "planning-artifacts"):
                for path in sorted((RECORD / study).rglob("*")):
                    if path.is_file() and "__pycache__" not in path.parts:
                        package.write(path, "records/release-candidate/" + str(path.relative_to(RECORD)))
            for name in [*proof["files"], "proof-receipt.json", "verification.json", "changed-chapters.json", "fresh-reassembly.json",
                         "physical-margins.json", "matter-verification.json"]:
                package.write(OUT / name, name)
            add_notes(package)
            for path in evidence_handoff():
                package.write(path, path.relative_to(OUT))
            for directory in [comparison, OUT / "editorial"]:
                for path in sorted(directory.iterdir()):
                    if path.is_file():
                        package.write(path, path.relative_to(OUT))
        with ZipFile(result) as package:
            print(f"Verified {verify_links(package)} local Markdown links in the author packet")
            if package.testzip():
                raise ValueError("Review archive integrity check failed")
        result.replace(OUT / result.name)


if __name__ == "__main__":
    main()
