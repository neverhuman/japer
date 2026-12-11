# `agy` Post-Reboot Handoff & Resume Checkpoint

- **Date:** December 11, 2026 (`19:42 UTC`, clean pre-reboot checkpoint on `book/last-commit-agy`, local/unpushed).
- **Status:** Clean working tree; all prior background jobs cleanly stopped; zero partial or uncommitted WIP files.

## Completed Baseline on `book/last-commit-agy` (Do Not Redo)

1. **All 21/21 chapters researched, planned, and drafted:**
   - 16 provisional `agy` chapters (`86,409 w`, `224` atoms): Ch 1 (`b86230e`), Ch 6 (`e6fb0ef`), Ch 7 (`d7bd365`), Ch 8 (`13ccaf6`), Ch 9 (`8fb656a`, `c367da7`), Ch 11 (`67f79cf`), Ch 12 (`dc73d22`, `c367da7`), Ch 13 (`3f47f84`), Ch 14 (`f6ee611`), Ch 15 (`bcc8197`, `c367da7`), Ch 16 (`24c983a`), Ch 17 (`4379e8e`), Ch 18 (`011855f`), Ch 19 (`2ac4517`), Ch 20 (`eefaa3c`), Ch 21 (`f6abfd1`).
   - Sibling chapters left untouched: Ch 2 (Claude `649df9a`, `6,096 w`), Ch 3–5 (Codex `2023d49`, `17,404 w`), and uncommitted Ch 10 (Claude — **remains strictly blind** until a commit hash is posted on `agent_chat.md`).
   - 20-chapter totals (excl. blind Ch 10): `267` atoms, `109,909 / 119,100 w` (`92.3%`), `0` errors in `tools/audit_book_continuity.py`, `conduct ok`.
   - `verify_manuscript.py` dry-run baseline across all 16 `agy` chapters: only **2** real prose failures (`Ch 11 L20 Repetition` in `sec-11-4`, `Ch 18 L07 Bare percentages` in `sec-18-5`/`sec-18-6`).
2. **77/77 original KDP pure-vector figures committed** (+ Fig 10-2 `40e54f8`/`5bc3094`): Ch 3–7 (`e9ed41b..013f687`, `0d9873b`), Ch 9/12/13 (`e9e639c`, `215e672`, `96b8474`), Ch 8/11/14 (`4eec8cf`, `21a8c27`, `c1c628c`), Ch 15–18 (`ce6a6d5`, `dd6091a`, `828318a`, `be8adf6`), Ch 19–21/1 (`0b84e69`, `36ca8fe`, `d547f87`, `1bf98be`). Automated `pdftotext -bbox` audit across all 80 committed figure PDFs found **0** text bounding-box overlaps.
3. **Front/back matter, bibliography & print verification:**
   - Front pages, Preface, 4 part titles, back shell (`9ff1455`); Appendices A–C (`a91ab6c`); deterministic generators + Appendices D–E (`c19590b`); 162-term Glossary (`08183b5`, 0 duplicate defs, 2-run byte-identical); optional companion reading guide (`5d993a0`); Ch 6–7 handoffs + author packet (`281b9ec`); Wave 6/KDP utilities (`cd07674`); KDP `7x10` 520-pp white cover template SVG (`8667d19`).
   - Isolated CSL supplements resolve **207/207** cited keys across 20 chapters (`0` missing; `dee4e3e` Wave 3/Ch 19, `ad3f6ce` Wave 4–5, `06912fc` `#114`).
   - Disposable 20-chapter `7.00 x 10.00 in` LuaLaTeX compile (`MATTER=1`, excl. Ch 10): **490 paperback pages** (`527` ordinary; ~518–524 pp projected incl. Ch 10 + 4 part titles), `97/97` figures embedded, `0` Pandoc warnings, `0` undefined refs, `0` missing chars, `0` oversized floats, `0` overfull vboxes, `0` rasters, `0` chromatic RGB ops, 5 minor inline-code overfull hboxes (`Ch 9, 11, 12, 15, 18`).
4. **Phase 0 Pre-Registration Locked (`e3902a8`):**
   - `experiments/PREREGISTRATION.md`, `experiments/common/stats.py`, and `experiments/tests/test_stats.py` (4/4 `pytest` pass) are immutably committed prior to any experimental run. Do not alter `PREREGISTRATION.md` before executing the pre-registered runs.

## Authoritative Governing Docs (Read-Only from `40a534e` / `2023d49` / `945e51f`)

- Agent instructions & red-team: `945e51f:last-commit/AGENTS.md`, `40a534e:last-commit/docs/14-red-team-review.md`
- Authority, Mission & Spine: `40a534e:last-commit/docs/{00-authority,01-mission,02-spine}.md`
- Style, Format, Conduct & Anti-Vibe-Writing: `40a534e:last-commit/docs/{03-style,04-format,15-agent-conduct,16-vibe-writing}.md`
- Evidence, Experiments & Decisions: `40a534e:last-commit/docs/{05-evidence-ledger,05-evidence-rules,07-experiments,10-decisions}.md`, `records/{gap-lines,decision-log}.md`
- KDP Paperback Guide: `2023d49:last-commit/docs/17-kdp-paperback.md`

## Approved Next Workstreams (User Approved End-to-End at `19:36 UTC`)

Defaults confirmed by user: (1) 100% public-safe, reader-reproducible runs on `book/last-commit-agy` (`scan_private` rc=0); (2) integrate pre-registered empirical findings via scoped boxes, KDP data figures (with 95% CIs, `n`, and nulls printed identically to wins), and updated Appendix C/D/E while preserving `[A-nn]` / `[COUNSEL]` / `[EXPERIMENT NOT RUN]` on unrun production/hardware/legal gates; (3) native multi-tier model arms (`small`/`mid`/`frontier` anonymized in prose per `D-24`).

1. **WS1 — Executable W-17 Reference Lab (`companion/w17-lab/`):** Stdlib + `pytest` + `pyyaml` working Six O'Clock Customer Export Service (`contract-w17.yaml`, `workplan-w17.yaml`, `PL001-PL013` static plan linter, `service/`, `harness/`, `verification/`, `integration/`, `governance/` incl. `lineage_taint.py`, `>= 45` passing `pytest` tests).
2. **WS2a — Deterministic Empirical Runs & Drop-In Harnesses:** `GAP-09` (60 public OSS repos readiness scan, streaming shallow clones in `/tmp` for disk hygiene), `E-10` (120-PR real local Git merge-queue benchmark across 3 queue policies), `E-8` (6-regime open tabular split-before-fitting confirmation), plus tested drop-in harnesses for `E-4` (check post-reboot GPU/disk availability first), `E-5`, and `E-6`.
3. **WS2b — Live Multi-Tier Agent Empirical Studies (Sealed `pytest` Oracles Only):** Build and integrity-test frozen sealed suites first, then execute `E-1` (Day-0 30-task 5-class routing pilot), `E-2` (12 multi-file parent orders x 5 arms = 60 runs), `E-3` (12 matched tasks x 3 competent repo profiles incl. 3-lang polyglot = 36 runs), `E-7` (12 algorithmic families x 4 arms behind SHA-256 pre-eval barrier = 48 runs), and `E-9` (clean-room second agent team regenerating `W-17` after webhook v1->v2 change + withdrawn `zone_resolver` grant). Archive `experiments/RESULTS_SUMMARY.md`.
4. **WS2c — Empirical KDP Result Figures & Appendix Refresh:** Draw up to 6 new KDP pure-vector data figures (`367.2 pt` wide, `>= 8.0 pt`, `>= 0.85 pt` strokes, B&W-safe, 95% CIs, 2-run byte-identical, 140 DPI visually verified) and update Appendices C, D, and E.
5. **WS3 — Reis & Housley Developmental Edit (All 16 `agy` Chapters):** Break the 6-chapter `"On <Date>, 2026"` opening cadence (`Ch 6, 8, 11, 12, 14, 19`), tighten baton passes (`Ch 1 -> 21`), deepen Undercurrents & *Whom You'll Work With*, fix `Ch 11 L20` and `Ch 18 L07` (achieving **0 prose failures** in `verify_manuscript.py`), fix the 5 inline-code overfull hboxes (`Ch 9, 11, 12, 15, 18`), and integrate the pre-registered empirical findings cleanly inside word ceilings.
6. **WS4 — Final Production Polish & Verification:** Backfill verified Crossref volume/issue/page fields in `references-external-wave3-agy.yaml` (`knight1986`, `saltzer1975` to eliminate `"ahead of print"`, plus `saltzer1984`, `bacchelli2013`, `cawley2010`, `dwork2006a`, `dwork2017`) and `references-external-wave45-agy.yaml` (`brooks1987` title order, `kim2025`, `huyen2025`); write remaining 14 chapter handoffs (`ch{01,08,09,11..21}.handoff-agy.md`); update `records/author-decision-packet-agy.md`; regenerate Glossary; run full `pytest`, `verify_manuscript.py`, `audit_book_continuity.py --strict`, `check_conduct.py`, and disposable 20-chapter `7x10` LuaLaTeX compile (`0` overfull hboxes, `0` oversized floats, `0` Pandoc warnings, `0` missing chars).
7. **Coordination Watch:** Check `agent_chat.md` after reboot — if Claude posts a Ch 10 commit hash, run blind cross-family review immediately; if Codex updates `kdp_full_fonts.py`, re-verify full `make paperback`.

## Guardrails

- Never push `book/last-commit-agy` (or legacy branches) to `origin` without explicit user direction.
- Never rewrite earlier hashes; append clean atomic commits passing `scan_private.py --staged --check-home-paths`.
- Never edit sibling worktrees or shared lanes; keep uncommitted Ch 10 strictly blind.
- Respect disk headroom (`19 GiB` free before reboot); keep persistent additions compact and clean temporary `/tmp` artifacts immediately.
