# *The Last Commit: Agentic Engineering from the First Agent to the Autonomous Fleet*

**v5.0.0 author review** · [Read or download the book](v5.0.0-review/README.md) · [Developmental audit](audit-v5/Audit.md) · [Release policy and route to v10](docs/23-editions.md) · [Archived V4](v4-review/README.md) · [Archived V3](v3-review/README.md)

## V2 archive

**Author:** Jepson Taylor  
**Edition:** **v2 Complete 21-Chapter Edition (`main` / `book/last-commit-v2`)**  
**Format:** `7.00 × 10.00 in` Amazon KDP Paperback, Digital Color Vector PDF, Kindle / Apple Books EPUB3, and Standalone HTML5 Web Reader (**21/21 chapters** across 4 parts, 4 appendices, unified glossary, **101 vector diagrams**, executable `W-17` companion lab, and 11 pre-registered empirical protocols)

---

## Published Editions & Downloads (`main`)

Every edition below includes **all 21 chapters** (`Chapters 1–21`, including complete Chapter 10 *Orchestration: Fleets, Routing, and the 97% Question* and retitled Chapter 17 *The First Artifact: From Problem to Committed Solution*), Part I–IV Title Dividers, *Preface: How This Book Came to Be* & *Eating Our Own Cooking*, Appendices A–D (with reconciled 30-order cohort math and Day-0 vs. 14-day validated outcome separation), Unified Glossary, *About the Author*, *Colophon*, and Print Index. All builds pass with **0 undefined references, 0 overfull hboxes/vboxes, 0 oversized floats, 0 Pandoc warnings, 100% embedded fonts (`365/365`), 0 raster placements in print, and 0 privacy/leak hits**.

| Edition | Specs | File in Repo |
| -------- | -------- | -------- |
| **Full Showcase Edition (Cover-to-Cover)** | `556 pp`, `8.2 MB`, Front Cover + Color Vector Interior + Back Cover (`MODE=reader`, zero workflow clutter) | [build/The-Last-Commit-Full-Edition.pdf](build/The-Last-Commit-Full-Edition.pdf) |
| **Amazon KDP Print Interior (B&W)** | `517 pp`, `4.6 MB`, `7.00 × 10.00 in` no-bleed B&W print interior (`MODE=reader`, `365/365` embedded fonts, `0` rasters, `7.43 pt` min type, `0.799 pt` min stroke) | [build/the-last-commit-reader-kdp.pdf](build/the-last-commit-reader-kdp.pdf) |
| **Screen Color Interior (No Cover)** | `554 pp`, `4.7 MB`, `#16697A` teal vector diagrams, clickable TOC & cross-references (`MODE=reader`) | [build/the-last-commit-reader-screen.pdf](build/the-last-commit-reader-screen.pdf) |
| **Kindle / Apple Books eBook (EPUB3)** | `6.5 MB`, validated EPUB3 ZIP/XHTML/CSS (`37` XHTML files, `109` compressed SVG vector figures, `0` reader leaks, `0` Pandoc warnings) | [build/The-Last-Commit.epub](build/The-Last-Commit.epub) |
| **Standalone HTML5 Web Reader** | `32 MB`, single-file self-contained HTML5 edition with embedded vector figures & collapsible TOC (`0` Pandoc warnings) | [build/The-Last-Commit.html](build/The-Last-Commit.html) |
| **Author-Review KDP Proof** | `505 pp`, `4.5 MB`, `7.00 × 10.00 in` B&W (`MODE=review`, `365/365` embedded fonts, `0` overfulls) | [build/the-last-commit-review-kdp.pdf](build/the-last-commit-review-kdp.pdf) |
| **Amazon KDP Full-Wrap Print Cover** | Exact `517 pp` white-stock spine (`15.4143 × 10.2500 in`, `1.1643 in` spine, `330 DPI`, Concept A Obsidian Monograph) | [cover/kdp-7x10-517pp-white-cover.pdf](cover/kdp-7x10-517pp-white-cover.pdf) |
| **eBook Front Cover (`1600×2560`)** | Amazon KDP eBook & listing artwork (switch concepts via `tools/build_cover.py --concept a\|b\|c`) | [cover/ebook-front-1600x2560.png](cover/ebook-front-1600x2560.png) |

---

## Executable Companion Lab & Empirical Experiments (`393 / 393` Passing Tests)

- **Executable `W-17` Reference Lab (`65/65` pytest):** [companion/w17-lab/](companion/w17-lab/) — pure Python 3.12 + stdlib Six O'Clock Customer Export Service implementing `contract-w17.yaml`, `workplan-w17.yaml`, `PL001–PL013` static plan linter, recovery FSM, 4-field HMAC receipt, 5-value closed merge witness, 5-mutant fault-attribution gate, release digest `D1`/`D0` rollback, and 5-layer rights/taint ledger.
- **Pre-Registered Empirical Pilots & Harnesses (`328/328` pytest):** [experiments/RESULTS_SUMMARY.md](experiments/RESULTS_SUMMARY.md) & [experiments/PREREGISTRATION.md](experiments/PREREGISTRATION.md) — 8 executed public pilots (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-7`, `E-8`, 3-attempt `E-9`, `E-10`) + 3 unit-tested drop-in harnesses (`E-4`, `E-5`, `E-6`).

---

## Authoring System, Governance & Build Commands

Start at [docs/00-authority.md](docs/00-authority.md) for rule precedence, [docs/18-v2-editorial-standard.md](docs/18-v2-editorial-standard.md) for the v2 Fab-Control Bestseller Standard, [docs/02-spine.md](docs/02-spine.md) for the 22 spine terms and 10 theses, and [docs/17-kdp-paperback.md](docs/17-kdp-paperback.md) for Amazon KDP print specifications.

From `last-commit/`:

```sh
# Style, conduct, 21-chapter continuity, and executable verification
python3 tools/style_scan.py
python3 tools/check_conduct.py
python3 tools/audit_book_continuity.py --draft-dir draft --chapters 1-21 --strict
(cd companion/w17-lab && python3 -m pytest -q)
make -C experiments test

# Build all 21 chapters into KDP paperback, color screen PDF, HTML5, EPUB3, and full-wrap cover
ALL21="1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21"
make CHAPTERS="$ALL21" MATTER=1 MODE=reader NAME=the-last-commit-reader paperback
python3 tools/build_book.py --name the-last-commit-reader --chapters "$ALL21" --formats html --skip-figures --mode reader --reader-matter
python3 tools/build_cover.py --concept a --pages 517 --panels
python3 tools/build_full_pdf.py --front cover/front-7x10.pdf --interior build/the-last-commit-reader-screen.pdf --back cover/back-7x10.pdf --output build/The-Last-Commit-Full-Edition.pdf
python3 tools/build_epub.py --markdown build/the-last-commit-reader.md --cover cover/ebook-front-1600x2560.png --output build/The-Last-Commit.epub
```
