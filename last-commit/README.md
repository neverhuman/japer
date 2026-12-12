# *The Last Commit: Agentic Engineering from the First Agent to the Autonomous Fleet*

**[v5.0.0 author review](v5.0.0-review/README.md)** · [Full PDF](v5.0.0-review/v5.0.0-The-Last-Commit.pdf) · [Companion](v5.0.0-review/v5.0.0-Companion.zip) · [Audit](audit-v5/Audit.md) · [Edition roadmap](docs/23-editions.md)

The source at Git tag `last-commit-v5.0.0` reproduces the 457-page review. The 504-page V4 below follows a separate editorial branch. Its editable chapters, extended experiments and Appendix F remain available on main.

### V4 evidence and runnable labs


**Author:** Jepson Taylor  
**Edition:** **v4 Evidence, Catalogs & Runnable Labs 21-Chapter Edition (`main` / `book/last-commit-v2`)**  
**Format:** `7.00 × 10.00 in` Amazon KDP Paperback, Digital Color Vector PDF, Kindle / Apple Books EPUB3, and Standalone HTML5 Web Reader (**21/21 chapters** across 4 parts, **6 appendices A–F**, unified glossary, **109 numbered vector figures** with compact control-loop stage banners, numbered runnable Listings, executable `W-17` companion lab + minimal harness + `F1–F8` fault suite + forge lab, and 15 pre-registered empirical protocols)

---

## Published Editions & Downloads (`main`)

Every edition below includes **all 21 chapters** (`Chapters 1–21`, `0` FoDE boilerplate headings), Part I–IV Title Dividers, *Preface: How This Book Came to Be*, *Where Everything Lives*, and *Quarterly Living-Layer Refresh Schedule*, **Appendices A–F** (including Appendix B runnable YAML/JSON schemas and **Appendix F** printing all 48 Jankurai `v1.7.6` rules, `PL001–PL013`/`PB001–PB004`, and `F1–F8`/`I1–I11`), Unified Glossary, *About the Author*, *Colophon*, and zero-duplicate Print Index (`759` headwords, `0` case-variant duplicates). All builds pass with **0 undefined references, 0 overfull hboxes/vboxes, 0 oversized floats, 0 Pandoc warnings, 100% embedded fonts (`352/352`), 0 raster placements in print, `7.15 pt` min type, `0.799 pt` min stroke, and 0 privacy/leak hits**.

| Edition | Specs | File in Repo |
| -------- | -------- | -------- |
| **Full Showcase Edition (Cover-to-Cover)** | `549 pp`, `8.2 MB`, Front Cover + Color Vector Interior + Back Cover (`MODE=reader`, zero workflow clutter) | [build/The-Last-Commit-Full-Edition.pdf](build/The-Last-Commit-Full-Edition.pdf) |
| **Amazon KDP Print Interior (B&W)** | `504 pp`, `4.5 MB`, `7.00 × 10.00 in` no-bleed B&W print interior (`MODE=reader`, `352/352` embedded fonts, `0` rasters, `7.15 pt` min type, `0.799 pt` min stroke) | [build/the-last-commit-reader-kdp.pdf](build/the-last-commit-reader-kdp.pdf) |
| **Screen Color Interior (No Cover)** | `547 pp`, `4.6 MB`, `#16697A` teal vector diagrams, clickable TOC & cross-references (`MODE=reader`) | [build/the-last-commit-reader-screen.pdf](build/the-last-commit-reader-screen.pdf) |
| **Kindle / Apple Books eBook (EPUB3)** | `6.5 MB`, validated EPUB3 ZIP/XHTML/CSS (`38` XHTML files, `109` compressed SVG vector figures, `0` reader leaks, `0` Pandoc warnings) | [build/The-Last-Commit.epub](build/The-Last-Commit.epub) |
| **Standalone HTML5 Web Reader** | `31 MB`, single-file self-contained HTML5 edition with embedded vector figures & collapsible TOC (`0` Pandoc warnings) | [build/The-Last-Commit.html](build/The-Last-Commit.html) |
| **Author-Review KDP Proof** | `492 pp`, `4.5 MB`, `7.00 × 10.00 in` B&W (`MODE=review`, `352/352` embedded fonts, `0` overfulls) | [build/the-last-commit-review-kdp.pdf](build/the-last-commit-review-kdp.pdf) |
| **Amazon KDP Full-Wrap Print Cover** | Exact `504 pp` white-stock spine (`15.3850 × 10.2500 in`, `1.1350 in` spine, `330 DPI`, Concept A Obsidian Monograph) | [cover/kdp-7x10-504pp-white-cover.pdf](cover/kdp-7x10-504pp-white-cover.pdf) |
| **eBook Front Cover (`1600×2560`)** | Amazon KDP eBook & listing artwork (switch concepts via `tools/build_cover.py --concept a\|b\|c`) | [cover/ebook-front-1600x2560.png](cover/ebook-front-1600x2560.png) |

---

## Executable Companion Lab & Empirical Experiments (`707 / 707` Passing Tests)

- **Executable `W-17` Reference Lab, Minimal Harness, `F1–F8` Conformance & Forge Lab (`90/90` pytest):** [companion/w17-lab/](companion/w17-lab/) — pure Python 3.12 + stdlib implementing `contract-w17.yaml`, `workplan-w17.yaml`, `PL001–PL013` static plan linter, **`minimal_harness.py`** (260-line CLI wrapper with 3 deterministic interlocks + crash handoff), **`attention_governor.py`** (9-day fleet replay), **`test_fault_conformance_f1_f8.py`** (all 8 Admiralty seeded faults `F1–F8` against `I1–I11`), **`forge_lab.py`** (20-PR real-Git speculative queue + verbatim 14-day Delivery Scorecard JSON), 4-field HMAC receipt, 5-value closed merge witness, 5-mutant fault-attribution gate, release digest `D1`/`D0` rollback, and 5-layer rights/taint ledger.
- **Pre-Registered Empirical Suites (`576/576` pytest):** [experiments/RESULTS_SUMMARY.md](experiments/RESULTS_SUMMARY.md), [experiments/PREREGISTRATION.md](experiments/PREREGISTRATION.md), & [experiments/PREREGISTRATION_V4.md](experiments/PREREGISTRATION_V4.md) — 12 executed public benchmarks (`GAP-09`, `E-1`, `E-2`, `E-2v2` fixed-seam live rerun, `E-3`, `E-3v2` `36×3` types-vs-maps disentanglement, `E-7`, `E-7v2` matched-tier rerun, `E-8`, 3-attempt `E-9`, `E-10`, and `P4-SW` 3 seed-replayable software innovation campaigns `SW-1`/`SW-2`/`SW-3`) + 3 unit-tested drop-in harnesses (`E-4`, `E-5`, `E-6`).
- **Build & Verification Tooling Tests (`41/41` pytest):** [tools/tests/](tools/tests/) — including self-hosted CI runner enforcement (`check_ci_runners.py`, strictly `neverhuman-lan`, `0` GitHub-hosted runners).
- **External Review & Living-Layer Kit:** [docs/19-external-review-kit.md](docs/19-external-review-kit.md) — 5 specialist reviewer briefs, 3 outside case-study templates, 30-minute independent replay checklist, and quarterly living-layer refresh cadence.

---

## Authoring System, Governance & Build Commands

Start at [docs/00-authority.md](docs/00-authority.md) for rule precedence, [docs/18-v2-editorial-standard.md](docs/18-v2-editorial-standard.md) for the Control-Loop & Blueprints Editorial Standard, [docs/02-spine.md](docs/02-spine.md) for the 22 spine terms and 10 theses, and [docs/17-kdp-paperback.md](docs/17-kdp-paperback.md) for Amazon KDP print specifications.

From `last-commit/`:

```sh
# Style, conduct, 21-chapter continuity, tooling, companion lab, and all experiment suites (707/707 tests)
python3 tools/check_ci_runners.py
python3 tools/style_scan.py
python3 tools/check_conduct.py
python3 tools/audit_book_continuity.py --draft-dir draft --chapters 1-21 --strict
python3 -m pytest -q tools/tests
(cd companion/w17-lab && make test && make lint-plan && make witness && make drill && make conformance && make forge-lab)
make -C experiments test

# Build all 21 chapters into KDP paperback, color screen PDF, HTML5, EPUB3, and exact-spine full-wrap cover
ALL21="1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21"
make CHAPTERS="$ALL21" MATTER=1 MODE=reader NAME=the-last-commit-reader paperback
python3 tools/build_book.py --name the-last-commit-reader --chapters "$ALL21" --formats html --skip-figures --mode reader --reader-matter
python3 tools/build_cover.py --concept a --pages 504 --panels
python3 tools/build_full_pdf.py --front cover/front-7x10.pdf --interior build/the-last-commit-reader-screen.pdf --back cover/back-7x10.pdf --output build/The-Last-Commit-Full-Edition.pdf
python3 tools/build_epub.py --markdown build/the-last-commit-reader.md --cover cover/ebook-front-1600x2560.png --output build/The-Last-Commit.epub
```
