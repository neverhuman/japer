"""Record the reader files, content pins and physical measurements of this proof."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build/author-review"
sys.path.insert(0, str(ROOT / "tools"))
from manuscript_lib import count_words


def sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def main():
    manifest = json.loads((ROOT / "records/release-candidate/manifest.json").read_text())
    verification = json.loads((OUT / "verification.json").read_text())
    inputs = json.loads((OUT / "sources.json").read_text())
    paperback = OUT / "author-review-kdp/paperback-interior-proof.pdf"
    ordinary = OUT / "author-review.pdf"
    if sha(paperback) != verification["sha256"]["kdp"] or sha(ordinary) != verification["sha256"]["ordinary"]:
        raise ValueError("PDFs differ from the render verification")
    if sha(OUT / "author-review.md") != manifest["joined_sha256"] or sha(OUT / "union-bibliography.yaml") != manifest["bibliography_sha256"]:
        raise ValueError("Manuscript or bibliography differs from the release manifest")
    pdfinfo = verification["editions"]["kdp"]
    if pdfinfo["pages"] % 2 or pdfinfo["page_size"] != "504 x 720 pts":
        raise ValueError("Unexpected paperback geometry")
    print_log = (OUT / "paperback.log").read_text()
    dimensions = re.search(r"(\d+) pages; smallest type ([\d.]+) pt; (\d+) raster placements; (\d+) embedded fonts; (\d+) blank pages; (\d+) printed folios", print_log)
    if not dimensions or int(dimensions[1]) != pdfinfo["pages"]:
        raise ValueError("Paperback log differs from the verified page count")
    files = [ordinary, paperback, OUT / "author-review.html", OUT / "author-review.artifact.html", OUT / "cover/wrap.pdf"]
    receipt = dict(
        files={str(p.relative_to(OUT)):sha(p) for p in files},
        source_sha256=inputs["joined_md_sha256"], bibliography_sha256=manifest["bibliography_sha256"],
        ordinary_pages=verification["editions"]["ordinary"]["pages"], paperback_pages=pdfinfo["pages"],
        minimum_type_pt=float(dimensions[2]), raster_placements=int(dimensions[3]),
        embedded_fonts=int(dimensions[4]), blank_pages=int(dimensions[5]), printed_folios=int(dimensions[6]),
        minimum_stroke_pt=float(re.search(r"Thinnest stroked line ([\d.]+) pt", print_log)[1]),
        chapter_words=sum(count_words(p.read_text()) for p in OUT.glob("ch??.md")),
        figures=verification["printed_figures"], tables=verification["printed_tables"],
        expected_markers=verification["expected_tokens"],
        tools={tool:subprocess.check_output(args,text=True).splitlines()[0] for tool,args in
               (("pandoc",["pandoc","--version"]),("lualatex",["lualatex","--version"]),("ghostscript",["gs","--version"]))},
    )
    (OUT / "proof-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")


if __name__ == "__main__":
    main()
