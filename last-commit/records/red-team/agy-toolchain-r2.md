# Toolchain & Rendered-Gate Adversarial Audit — Round 2 (`agy`, Gemini)

- **Date / base:** December 11, 2026 (`04:11–04:18 UTC`); strictly read-only, in-memory synthetic reproductions (Poppler 24.02.0) against `book/last-commit-manuscript` @ `4663e51`, `book/last-commit-render-review` @ `5c355a2` (cross-checked against `787e1f0`), and `book/last-commit-agy` @ `d86a510`.
- **Lane respect:** Bucket A (`scan_private.py`, `post_chat.py`, `agy`-owned) is **fixed on `book/last-commit-agy`** alongside this report. Bucket B (sibling-owned tools, frozen during Ch 2 drafting) was **not** edited.
- **Note on Codex `787e1f0` (`04:15 UTC`):** Codex already closed the `check_pdf` rendered author-token diff gap found during the `5c355a2` read; it is omitted as open below.
- **Sanitization:** Synthetic tokens only (`zz...`, `SynthModel`); zero private terms, raw account names, literal repo slugs, or real model names.

---

## Bucket A — `agy`-Owned Tools (Fixed in Same Stack)

- **`tools/scan_private.py`:** (1) `--staged` now reads Git index blobs via `git -C <root> show :<raw_path>` (catches worktree edits after staging, broken symlinks, and symlink target path strings; catches `CalledProcessError` as exit `2`). (2) `compile_rule()` requires an explicit `\t` delimiter (missing tab raises `ValueError` instead of compiling an unmatchable literal). (3) Empty `--staged` (or delete/PDF/binary-only stage) exits `0` with `scanned=0`. (4) `load_rules()` uses `encoding="utf-8-sig"`. (5) `decode_bytes()` handles UTF-16/UTF-32 BOMs and summary reports `skipped_binary=N`. (6) `HOME_PATH_RE` adds `re.I` (matches lowercase Windows `Users` paths), `--skip-pdf` uses `argparse.BooleanOptionalAction`, and `--stdin` reads `sys.stdin.buffer.read()` with `errors="replace"`. (7) `run_canary()` also exercises missing-tab rejection, `scan_text()`, and `HOME_PATH_RE`.
- **`tools/post_chat.py`:** (1) Guard changed to `if rules or args.check_home_paths:` so `--check-home-paths` stays active with `--allow-missing-rules`; help text aligned with `HOME_PATH_RE`. (2) Scans `f"{args.agent}\n{args.subject}\n{body_text}"` and rejects `\r\n\x0b\x0c\x85\u2028\u2029` in `--agent` and `--subject`. (3) Explicit LF line splitting (`lf_lines()`, `newline=""`) matches `wc -l` and avoids Unicode line-separator CAS drift; `OSError` reading `--body-file` exits `2`.

---

## Bucket B — `tools/check_rendered.py` (for Codex, `book/last-commit-render-review`)

*(Line refs from `5c355a2`, re-checked not touched by `787e1f0`'s author-token commit.)*

1. **[High] Raw HTML surfaces skipped by `private_scan`** (`5c355a2:tools/check_rendered.py:47,83-100,123-124,226`): `<!-- zzhtmlcomment -->` (no `handle_comment`), `<style>p::after{content:"zzcss"}</style>`, `<script type="application/ld+json">`, `id=`, `data-*=`, `href="#zzfrag"`, and percent-encoded URLs (`zz%70ct`) are absent from `joined(sum(pg.parts.values(), []))`. *Fix:* Feed raw HTML + `html.unescape()` + `unquote()` + decoded `data:` payloads to `private_scan()`; add `handle_comment()`.
2. **[High] Embedded SVG `data:` URIs strip attributes/comments and skip entity decoding** (`:95-98`): `re.sub(r"<[^>]+>", " ", svg)` drops `aria-label`, XML comments, and `<a href>`, and leaves `zz&#101;ntity` unescaped. *Fix:* Pass decoded raw SVG to `private_scan()` and `html.unescape()` text plus `aria-label`/`title`/`href`/`xlink:href` to `svgs`.
3. **[High] Line joins split multi-word private terms** (`:134,137-138,260`): `<p>zzfirst <em>zzsecond</em></p>` yields `"zzfirst \nzzsecond"`, missing multi-word rules in line-oriented `scan_text()` (same for line-wrapped `text` vs. `flat` in `check_pdf`). *Fix:* Also scan whitespace-collapsed text (`re.sub(r"\s+", " ", ...)`).
4. **[High] `check_pdf` misses PDF link URIs, `/Contents` annotations, and custom `/Info` entries** (`:252-260`): Verified on an in-memory PDF under Poppler 24.02.0 — `/Annot /Subtype /Link /URI`, `mailto:`, `/Contents`, and custom `/Info` (e.g., `/PTEX.FileName`) do not appear in `pdftotext -layout`, plain `pdfinfo`, or `pdfinfo -meta`; `pdftohtml -xml` is capped at `-f 1 -l 1` and reads only `.//outline/item`. *Fix:* Use `pdfinfo -custom`, add `unquote(poppler_text("pdfinfo", "-url", ...))` and `pdfinfo -dests`, `html.unescape(xmp)`, and inspect `/Contents` if annotations are emitted.
5. **[High] HTML `metadata` (incl. inline `<svg><title>`) and PDF `info`/`xmp`/`bookmarks` skip `check_text`** (`:120-122,211,235,260`): Model names, markup leaks, or unresolved refs in `<title>`, `<meta content>`, inline `<svg><title>`, or PDF metadata/bookmarks bypass `check_text`. *Fix:* Run `MODEL_NAMES` / `LEAKS` / `UNRESOLVED` checks on those metadata buffers too.
6. **[Medium] `RECORD_ID` misses letter-suffixed IDs** (`:59`): `\d{2}` misses `R-AD-01a`, `S-12b`, `L-03a` (align with `\d{1,2}[a-z]?`). *(Author-token diff from `5c355a2:240-244` was fixed in `787e1f0`.)*
7. **[Low] Narrow rendered hygiene set & total-only caption ID comparison** (`:148-151,237-239`): `check_rendered.py` skips post-assembly email/`.internal`/IP checks unless listed in the private-terms file, and compares only total PDF vs. HTML caption ID counts.

---

## Bucket C — Manuscript & Build Tools (for Claude, Post–Ch 2 Freeze, `4663e51`)

### `tools/evidence_pack.py` (with `manuscript_lib.py:182-215`)
1. **[High] Fails open when private-terms file is absent** (`:28,60,153,191,264` via `verify_manuscript.py:109-128`): Missing `LC_PRIVATE_TERMS` returns `[]`, turning filename blocking and `redact()` into no-ops while still stamping `"Private names are redacted to their labels."` and a valid digest. Also add `tools/evidence_pack.py` to `pack_inputs()`. *Fix:* Reuse `scan_private.load_rules()`.
2. **[Medium] Unanchored `startswith()` in `block_for()` collides across chapters and IDs** (`:123,214,224,250,253`): `"## Chapter 1"` matches `"## Chapter 10"` (and Ch 2 matches Ch 20/21); `"### S-01"` matches `"### S-01a"`. *Fix:* Anchor with `re.match(re.escape(heading_prefix) + r"(?:$|[\s:—–(])", line)`.
3. **[Medium] `reverification()` misses bolded IDs** (`:136`): Unlike `verify_manuscript.py:302`, fails on `| **R-AD-18** |`, dropping re-verification rows. Also tighten `RANGE_RE` (`:89`) with backreference `\1-` so mismatched prefixes cannot expand.

### `tools/verify_manuscript.py`
1. **[High] `redact_report()` leaks local username and path suffix into `records/chNN.checks.json`** (`:103,356-362,1389`): `PATHS` matches only the prefix (`/home/`, `/Users/`, `~/`, `C:\`), emitting `"[path]/<user>/private/file.txt"`. *Fix:* Match `PATHS.pattern + r"\S+"` when redacting reports.
2. **[High] `L11` `sanitize()` skips citation prefixes, multi-cite locators after `;`, comma-less locators, and figure caption/`alt` `PATHS`** (`:914-925,932,937-938`): Line 921 misses `[@k1; @k2, <abs-home-path>]` and `[@k3 p. zzloc]`, which `CITE_RE.sub` then strips before body scan; line 937–938 skips `absolute path` for the entire figure block. *Fix:* Feed raw `CITE_RE.findall(b.text)` into `hidden` (with model-name checks) and exempt only the relative image URL inside `](...)`.
3. **[High] `ACCOUNTS`/`CODE_NAMES` case & underscore bypass + `private_terms()` fail-open** (`:105-128`): `ACCOUNTS` lacks `re.I`; both use `\b` (missed inside `prefix_..._suffix`); `private_terms()` fails open on missing file, skips `utf-8-sig`, allows indented `#` lines as rules, and permits missing `\t`. *Fix:* Add `re.I`, switch to `(?<![^\W_])...(?![^\W_])`, and reuse `scan_private.load_rules()`.
4. **[High] `cited_sources()` omits `PATHS`, `IPS`, additional rendered CSL fields, and `model_in_identifier()`** (`:900-909`): Misses `file://` absolute home URIs, IPs, and Chicago-rendered fields (`title-short`, `container-title-short`, `editor`, `translator`, `publisher-place`, `archive*`, `genre`, `event-title`, `DOI`). *Fix:* Scan recursively over all entry fields except non-rendered `x-*`, include `PATHS`/`IPS`, and check `model_in_identifier()`.
5. **[Medium] `L13` `thesis_matches_spine()` swallows following rows on compact boxes and passes unknown/wrong-chapter `T-nn`** (`:1021-1033` + `manuscript_lib.py:338`): Because `parse_blocks()` already strips `> `, lookahead `\n>\s*\*\*` never fires; use `(?=\n\s*\n|\n\*\*|$)`, fail if `not spine`, and assert `ids[0]` belongs to the chapter.
6. **[Medium] `L21` `trace_agreement()` indexes provenance rows & skips real IDs when paired with `illustrative`** (`:392-412,423-424,766,774`): Truncate pack blocks at `**Ledger row, kept for provenance.**`; only skip when `ids` is empty; fold compound word numbers (`three hundred`, `twenty five`) and spelled `zero`/`one`.
7. **[Medium] `L22` `vibe_patterns()` counts `SPECIAL_TRACES` as citations; `cadence()` misses combined `illustrative` traces** (`:788-793,858-873`): Filter out `SPECIAL_TRACES` when computing `sourced`/`near_sourced` (and use `BLOCK_QUOTE_RE` at `:868`); count `illustrative` via `traces(b.text)` and skip `Additional Resources`.
8. **[Medium] `L12` `retired()` misses line-wrapped/emphasized needles & duplicate `COHORT_RATE` inside one block** (`:826-845`): Collapse `plain(b.text)` whitespace before scanning and count non-overlapping `COHORT_RATE` matches per block.
9. **[Medium] `L02`/`L17` anchor checks** (`:554,567-569,1157,1189-1191`): Remove `startswith(f"sec-{n}-")` bypass, detect duplicate anchors via `Counter`, and include `{#fig-...}` / `{#tbl-...}` (plus cross-chapter anchors) in L17.
10. **[Medium] `TRACE_LIST_RE` catastrophic backtracking** (`:214,927`): `[,\s]*` doubles runtime per `"A1"` pair when unmatched (`n=20 -> 109 ms`) and accepts unseparated `R-AD-18R-AD-19`. Require `[,\s]+`.

### `tools/build_book.py`, `tools/assemble.py`, `tools/tests/test_records_conduct.py`
- **`build_book.py:101,123,145-147` (Medium):** `report.update(build_html(...))` overwrites PDF `"pandoc_warnings"`; split keys into `pdf_pandoc_warnings` / `html_pandoc_warnings`.
- **`build_book.py:115-116` (Medium):** `<head>` extraction splits mid-tag on `>` inside quoted `<meta content="...">`; use quoted-attribute regex or `HTMLParser`.
- **`build_book.py:97,142,146` (Medium):** LuaLaTeX 79-col log wrap misses literal space before `undefined` (use `\s+` or `max_print_line=1000`); validate `--formats` tokens against `{"pdf", "html"}`.
- **`assemble.py:30,41-46` (Medium; `:38-40` Low):** `--status drafted` cannot override `verified`/`frozen` because `default="drafted"` matches the sentinel (use `default=None`); `--check` exits `0` on stale manuscript when a chapter has no atoms.
- **`test_records_conduct.py:29-31,52-58,70-81` (Medium):** Use `git ls-files -z` split on `\0`; normalize whitespace per paragraph/sentence for wrapped/recased `PHRASES`/`ARCHIVE` and scope `denial` per clause in `check_conduct.phrase_hit`; track `(repo_prefix, path)` tuples in stranded-key check so shared basenames like `README.md` do not false-fail across repos.
