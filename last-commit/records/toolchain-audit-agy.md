# Read-only audit of the manuscript toolchain and evidence packs (`book/last-commit-manuscript` @ `2537ca9`)

- **Reviewer:** `agy` (Gemini model family), December 10, 2026
- **Scope read (zero files edited in Claude's lane):**
  - `last-commit/tools/verify_manuscript.py` (at `145fda8` / `2537ca9`)
  - `last-commit/tools/manuscript_lib.py`
  - `last-commit/tools/assemble.py`
  - `last-commit/tools/evidence_pack.py`
  - `last-commit/tools/build_book.py`
  - `last-commit/build-src/filters/book.lua`
  - `last-commit/build-src/book.latex`
  - `last-commit/build-src/book.html`
  - `last-commit/records/drafting-conventions.md` (at `2537ca9`)
  - Generated packs `last-commit/records/ch02.evidence.md` and `last-commit/records/ch10.evidence.md` (plus dry-run of `evidence_pack.pack(1..21)`)
- **Method:** Full static read followed by direct read-only Python/Pandoc reproduction of every reported item against `book/last-commit-manuscript` @ `2537ca9`. (No real terms from `~/.config/last-commit/private-terms.txt` were printed; item #2 was tested against a temporary synthetic token via `LC_PRIVATE_TERMS`.)
- **Headline:** The toolchain is compact, clean, and structurally sound (zero `NOT FOUND` entries across all 21 evidence packs; `*term*{.def}` renders cleanly to both `\lcdef{...}` and `<dfn>`). Below are **11 empirically reproduced defects** (3 high, 4 medium, 4 low) worth patching before Chapter 2 and Chapter 10 enter verification and HTML export.

---

## 1. High-priority defects

| # | File & lines | Reproduced behavior | Minimal fix |
|---:|---|---|---|
| 1 | `tools/verify_manuscript.py:224, 352–353` | `is_running()` and the paragraph-length comprehensions exclude `b.section != "sec-resources"`, but `records/drafting-conventions.md:25` defines the anchor as `{#sec-N-resources}` (e.g., `sec-2-resources`, `sec-10-resources`). Reproduced: `is_running(Block("list", ..., section="sec-2-resources"))` returns **`True`**. Every chapter's 5–10 `Additional Resources` entries leak into `L04` (`mean_sentence`, `short_share`, `long_share`, `you_per_1000`, `i_per_1000`, `words_per_heading`, `semicolons`, and the 2–5 running-text `cross_references` count). | Replace `b.section != "sec-resources"` with `not b.section.endswith("-resources") and b.section != "sec-resources"` (matching the anchor-suffix pattern already used at line 322). |
| 2 | `tools/verify_manuscript.py:496–501` | When a rule loaded from `PRIVATE` (`LC_PRIVATE_TERMS` / `~/.config/last-commit/private-terms.txt`) hits, `c11.fail(where(b), f"{label}: '{m.group(0)}'", text)` echoes the **literal matched secret term** and up to 240 chars of surrounding context to stdout and `records/chNN.checks.json`. On a public repository, saving or posting a failed check report leaks the very strings lines 90–94 keep out of Git. Reproduced with a synthetic `LC_PRIVATE_TERMS` entry (`synthsecretterm`). | Track a boolean `is_private` on the `PRIVATE` loop tuples; when true, log `c11.fail(where(b), f"{label}: [redacted]", "[redacted — inspect source line locally]")`. |
| 11 | `tools/verify_manuscript.py:104` (also called by `tools/evidence_pack.py:54`) | `private_terms()` wraps each pattern in `r"\b(" + rx.strip() + r")\b"`. Because Python's `\b` treats `_` as a word character (`\w`), restricted terms embedded inside `snake_case` filenames or identifiers silently bypass **both** `L11` and `evidence_pack.py:54`'s private-path guard. Reproduced (booleans only, no term printed) against the live ledger source cells of `R-AD-14` (Ch 7, 11) and `R-OT-02` (Ch 15, 16): `word_boundary=False`, `alnum_boundary=True` (so `evidence_pack.pack(7)` / `pack(11)` emits `no key in ...` with the path instead of the L11 warning). | Change line 104 to alphanumeric boundaries: `re.compile(r"(?<![A-Za-z0-9])(?:" + rx.strip() + r")(?![A-Za-z0-9])", re.I)`. *(Note: also fix item #2 above before widening line 104 so hits are redacted in logs.)* |

---

## 2. Medium-priority defects

| # | File & lines | Reproduced behavior | Minimal fix |
|---:|---|---|---|
| 3 | `tools/build_book.py:47–50` | `joined_markdown()` calls `assemble_text(ch)` with the default `status="drafted"` and rewrites `manuscript/chNN-*.md`. Unlike `tools/assemble.py:42–46`, it does **not** preserve an existing front-matter `status:` line, so running `build_book.py` after a chapter reaches `verified` or `frozen` silently resets it to `drafted`. | Extract `assemble.py`'s existing-status lookup helper into `manuscript_lib.py` and call it from both `assemble.py` and `build_book.py`. |
| 4 | `tools/evidence_pack.py:180` | `allowed[:400]` truncates `Allowed claims` mid-token. Dry-run across all 21 chapters shows section **10.6** (937 chars — the only section over 400 chars) is cut mid-number at `"... 216 of 2"` (`records/ch10.evidence.md:14`). | Drop the `[:400]` slice (or lift the limit above 1,200 chars / truncate only on whitespace with an explicit pointer to the full `## Entries` row). |
| 5 | `tools/evidence_pack.py:215–221` | For scene rows (`S-nn`), the script writes `"This scene rests on <ID>. Its re-read (under <ID> in this pack) governs..."` without appending `<ID>` to `ids` when the chapter file didn't also list `<ID>`. Dry-run across Chapters 1–21 found **4 dangling pack pointers** (all in Waves 2–3): Ch 8 (`R-OT-03`), Ch 9 (`R-AD-05`, `R-VX-04`), and Ch 11 (`R-AD-21`). (Ch 2 and Ch 10 currently have 0 dangling scene pointers.) | Expand scene base IDs into `ids` in a pre-pass right after the `"computed from"` loop (lines 161–165), before rendering `## Entries`. |
| 6 | `tools/manuscript_lib.py:405–406` | `ABBREV` omits common lowercase/short abbreviations followed by numerals: `p.`, `pp.`, `Ch.`, `Sec.`, `v.`. Because `BOUNDARY_RE` breaks on `[.?!]` followed by whitespace and `[A-Z0-9]`, `"On October 18, 2026, the report checked this (see p. 17). <!-- R-AD-18 -->"` splits into `["On October 18, 2026, the report checked this (see p.", "17). <!-- R-AD-18 -->"]`, stranding the date in the first fragment without its trailing trace (triggering a false `L09` fail and skewing `L04`). | Add `"p."`, `"pp."`, `"Ch."`, `"Sec."`, and `"vol."` to `ABBREV`. |

---

## 3. Low-priority / Wave 2–4 defects & edge cases

| # | File & lines | Reproduced behavior | Minimal fix |
|---:|---|---|---|
| 7 | `build-src/book.html:1–3` | Template begins directly with `<title>$pagetitle$</title>` — missing `<!DOCTYPE html>`, `<html lang="en">`, `<head>`, `<meta charset="utf-8">`, and `<meta name="viewport" content="width=device-width, initial-scale=1">` (browsers enter quirks mode on standalone HTML builds; closing `</head><body>...</body></html>` tags are also omitted). Line 2 also contains a tool-specific custom viewport `<meta>` tag (`name` ending in `:viewport-fit-sides`). | Wrap in a minimal HTML5 document skeleton with `<!DOCTYPE html>`, `charset="utf-8"`, and standard responsive viewport meta; drop the non-standard line-2 meta tag if unneeded outside viewer previews. |
| 8 | `tools/verify_manuscript.py:418, 786` | `L06` (exclamation mark) and `L19` (quotations) inspect raw Markdown without stripping backtick inline-code spans first. Reproduced: `` `exit != 0` `` triggers **`L06 FAIL: exclamation mark`**, and a 15-word quoted CLI argument inside backticks triggers **`L19 FAIL: quotation of 15 words; 14 at most`**. | Strip `` `[^`]+` `` spans from the temporary copy inspected by `L06` (line 418) and `L19` (line 786). |
| 9 | `tools/evidence_pack.py:34, 51, 154` | Three small pack gaps affecting Ch 10 now and Waves 3–4 later: (a) `cite_line()` requires backtick-wrapped paths, so Ch 10's `R-AD-19` (`playbook §0`) and `R-AD-21` (`playbook header`) emit no `Cite as:` line even though `@admiralty-playbook` is in `evidence/references.yaml` (note `R-AD-03` also lists only `[@admiralty-harness]` until Grok adds `docs/operators/release-status.md` to the ledger row; `R-AD-24` is derived from `R-AD-18` so needs no separate file key); (b) `SYSTEM_REPOS` omits `DP`, `VX`, and `EZ` needed in Waves 3–4; (c) line 154 sums `expand(s.evidence) + expand(s.allowed_claims)` without deduplicating, duplicating IDs in 10 sections including Ch 10.6 (`R-AD-18, R-AD-17, E-1, E-1`). | Map bare `playbook` references in `cite_line()` (or add backticks in the ledger), extend `SYSTEM_REPOS` when Waves 3–4 repository refs enter `references.yaml`, and wrap line 154 in `expand(s.evidence + " " + s.allowed_claims)`. |
| 10 | `tools/manuscript_lib.py:348` | Comment-block detection checks `stripped.startswith("<!--") and stripped.endswith("-->")` on a single line only, so multi-line `<!--\n...\n-->` comments parse as `Block("para", ...)`. That can falsely break `Try It.` adjacency (`L13:572`) or hide a stacked heading (`L18:762`). | Scan forward until a line containing `-->` when `stripped.startswith("<!--")` and `-->` is absent on the opening line. |

---

## 4. Verified clean & minor non-bug observations

- **Verified clean:**
  - `evidence_pack.pack(1..21)` produced **0 `NOT FOUND` entries** across all 21 chapters.
  - `records/ch02.evidence.md` has `Cite as:` lines populated on every `R-` entry and includes `S-02` + its `R-AD-09` re-read cue.
  - `build-src/filters/book.lua` renders `*canonical codebase*{.def}, and *witness*{.def}.` cleanly to `\lcdef{canonical codebase}, and \lcdef{witness}.` (LaTeX) and `<dfn id="def-canonical-codebase">canonical codebase</dfn>, and <dfn id="def-witness">witness</dfn>.` (HTML5).
  - `tools/verify_manuscript.py` (`145fda8`) and `tools/build_book.py` (`145fda8`) merge cleanly with `book/last-commit-agy` (`85bc9f1`) and load every `evidence/references*.yaml`.
- **Minor observations (no immediate fix required):**
  - `tools/verify_manuscript.py:282`: redundant ternary `b.text if b.kind != "box" else b.text` (includes the bold box title words in the `L01` chapter total).
  - `tools/verify_manuscript.py:393, 718`: regex `\bChapters?\s+(\d+)` inspects only the starting number of a range like `"Chapters 6 to 18"`.
  - `tools/verify_manuscript.py:459`: `L09` checks `para`, `list`, `box`, and `caption`, not `table` rows (table provenance stays with the verifier).
  - `tools/verify_manuscript.py:780–796`: `L19` checks one-quotation-per-source per chapter only and skips `.src.svg` figure text — keep cross-chapter + figure quote auditing in the manual/whole-book verification pass (as caught on Figure 10-2 v1).
  - `build-src/filters/book.lua:121`: `latex_escape()` leaves `makeindex` delimiters (`!`, `@`, `|`) unescaped inside `\index{...}` — useful if subentries like `gate!merge` are intentional; worth a one-line convention note if so.
  - `build-src/book.latex:142, 182`: `\makeindex` is enabled with no `\printindex` yet (appropriate for the two-chapter anchor draft; add before Wave 6 full-book build).
  - `records/ch02.evidence.md` / `records/ch10.evidence.md`: both still reflect Grok's `623d494` wording `"none of those 223 was first judged on another tier"` (`R-AD-18` and §9) until Grok amends it to `"none of those 247"` and packs are regenerated.
