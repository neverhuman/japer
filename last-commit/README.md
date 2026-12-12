# *The Last Commit: Agentic Engineering from the First Agent to the Autonomous Fleet*

**Author:** Jepson Taylor  
**Format:** `7.00 × 10.00 in` Amazon KDP Paperback & Digital Color Vector Edition (21 chapters across 4 parts, 5 appendices, unified 87-term glossary, executable `W-17` companion lab, and 11 pre-registered empirical protocols)

---

## Published Editions & Downloads (`book/last-commit-agy`)

All PDFs below compile with **0 undefined references, 0 overfull hboxes/vboxes, 0 oversized floats, 0 Pandoc warnings, 100% embedded fonts, and 0 privacy/sanitization hits**. Interior builds on this authoring branch include **20 of 21 chapters** (`Chapters 1–9, 11–21`) plus *Preface: How This Book Came to Be*, Appendices A–E, Unified Glossary, *About the Author*, *Colophon*, and Index (preserving the blind-review wall on Chapter 10).

| Edition | Specs | File in Repo |
| -------- | -------- | -------- |
| **Full Showcase Edition (Cover-to-Cover)** | `~543 pp`, Front Cover + Color Vector Interior + Back Cover (`MODE=reader`, zero workflow clutter) | [build/The-Last-Commit-Full-Edition.pdf](build/The-Last-Commit-Full-Edition.pdf) |
| **Amazon KDP Print Interior (B&W)** | `~501 pp`, `7.00 × 10.00 in` no-bleed B&W print interior (`MODE=reader`, `346/346` embedded fonts, `0` rasters, `7.43 pt` min type) | [build/the-last-commit-reader-kdp.pdf](build/the-last-commit-reader-kdp.pdf) |
| **Screen Color Interior (No Cover)** | `~541 pp`, `#16697A` teal vector diagrams, clickable TOC & cross-references (`MODE=reader`) | [build/the-last-commit-reader-screen.pdf](build/the-last-commit-reader-screen.pdf) |
| **Author-Review KDP Proof** | `~502 pp`, `7.00 × 10.00 in` B&W (`MODE=review`, open `[AUTHOR]`/`[DECISION]`/`[A-nn]` review markers visible) | [build/the-last-commit-review-kdp.pdf](build/the-last-commit-review-kdp.pdf) |
| **Amazon KDP Full-Wrap Print Cover** | `538 pp` white-stock spine (`15.4616 × 10.2500 in`, `1.2116 in` spine, `330 DPI`, Concept A Obsidian Monograph) | [cover/kdp-7x10-538pp-white-cover.pdf](cover/kdp-7x10-538pp-white-cover.pdf) |
| **eBook Front Cover (`1600×2560`)** | Amazon KDP eBook & listing artwork (switch concepts via `tools/build_cover.py --concept a\|b\|c`) | [cover/ebook-front-1600x2560.png](cover/ebook-front-1600x2560.png) |

> **21-Chapter Author-Review Cross-Link:** For the companion 21-chapter review packet including frozen Chapter 10 and the editable Word master (`.docx`), switch to branch `book/last-commit-author-review` (`last-commit/author-review/`).

---

## Executable Companion Lab & Empirical Experiments (`393 / 393` Passing Tests)

- **Executable `W-17` Reference Lab (`65/65` pytest):** [companion/w17-lab/](companion/w17-lab/) — pure Python 3.12 + stdlib Six O'Clock Customer Export Service implementing `contract-w17.yaml`, `workplan-w17.yaml`, `PL001–PL013` static plan linter, recovery FSM, 4-field HMAC receipt, 5-value closed merge witness, 5-mutant fault-attribution gate, release digest `D1`/`D0` rollback, and 5-layer rights/taint ledger.
- **Pre-Registered Empirical Pilots & Harnesses (`328/328` pytest):** [experiments/RESULTS_SUMMARY.md](experiments/RESULTS_SUMMARY.md) & [experiments/PREREGISTRATION.md](experiments/PREREGISTRATION.md) — 8 executed public pilots (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-7`, `E-8`, 3-attempt `E-9`, `E-10`) + 3 unit-tested drop-in harnesses (`E-4`, `E-5`, `E-6`).

---

## Authoring System, Governance & Build Commands

Start at [docs/00-authority.md](docs/00-authority.md) for rule precedence, [docs/02-spine.md](docs/02-spine.md) for the 22 spine terms and 10 theses, [docs/17-kdp-paperback.md](docs/17-kdp-paperback.md) for Amazon KDP print specifications, and [records/author-decision-packet-agy.md](records/author-decision-packet-agy.md) for remaining author sign-off items.

From `last-commit/`:

```sh
# Style, conduct, continuity, and executable verification
python3 tools/style_scan.py draft/front-matter/*.md draft/back-matter/*.md
python3 tools/check_conduct.py
python3 tools/audit_book_continuity.py --strict
(cd companion/w17-lab && python3 -m pytest -q)
make -C experiments test

# Build Amazon KDP paperback proofs (review or clean reader mode) & covers
make CHAPTERS=1,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21 MATTER=1 MODE=reader NAME=the-last-commit paperback
python3 tools/build_cover.py --concept a --pages 538 --panels
python3 tools/build_full_pdf.py --front cover/front-7x10.pdf --interior build/the-last-commit.pdf --back cover/back-7x10.pdf --output build/The-Last-Commit-Full-Edition.pdf
```
