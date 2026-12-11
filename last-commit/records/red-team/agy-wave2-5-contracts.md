# Pre-Wave-2–5 Outline Contract Audit (`agy`, Gemini)

- **Date / base:** December 11, 2026 (`04:11–04:20 UTC`); strictly read-only against `book/last-commit` @ `3f1035b`.
- **Scope:** All 19 non-Wave-1 chapters — **Parts 1–2** (`Ch 1, 3–9, 11–12`: 10 chapter files, 111 section files) and **Parts 3–4 + front/back map + `cards/`** (`Ch 13–21`: 9 chapter files, 106 section files, `outline/00-book-map.md`, part intros, `docs/12-front-back.md`). Ch 2 and Ch 10 were excluded (owned/active in Wave 1). Zero edits made to `outline/`, `docs/`, or `cards/`.
- **Purpose:** Surface Insight-3 contract contradictions *before* Wave 2–5 planners hit them (Grok owns all fixes).
- **Sanitization:** Zero private terms, raw account names, literal repo slugs, or verbatim retired phrases.

## Summary (53 findings across 227 outline files + `cards/`)

| Scope | High | Medium | Low | Total |
|---|---:|---:|---:|---:|
| Parts 1–2 (`Ch 1, 3–9, 11–12`) | 16 | 10 | 9 | 35 |
| Parts 3–4 (`Ch 13–21` + map/`cards/`) | 9 | 7 | 2 | 18 |
| **Total** | **25** | **17** | **11** | **53** |

**Baseline checks (exit 0 at `3f1035b`):** `0` broken/unassigned/superseded internal IDs (`D-05/10/29/32`, `S-27/28`, `EX*`); `0` broken cross-chapter `X.Y` / `X.Y.Z` pointers; `0` chapters exceeding 6 figures; `0` word-budget arithmetic errors (`124,900 <= 125,000`, `368` body pages, `2,400`-word preface); `0` thesis-text drifts vs. `docs/02-spine.md`; `0` unrun experiments asserted as run; `0` `## Open problems` Gap Ledger omissions.

---

## 1. Highest-Priority Contract Contradictions (Fix Before Opening Each Wave)

1. **`ch03-autonomy-and-leverage/00-chapter.md:56` (High, W2):** Permits the fleet cohort count/rate sentence to appear in Ch 3 using ledger §9 text, contradicting `docs/02-spine.md:175` (print-once strictly inside section 10.6 under `T-04`). *Fix:* Point Ch 3 to section 10.6 and mark `R-AD-18` pointer-only at `:22`.
2. **`ch08-planning/00-chapter.md:49` vs. `s06:7` & `s01:7` (High, W3):** Chapter places Thesis `T-03` at 8.1, while `s06-planning-with-the-strongest-model.md:7` holds `home_concepts: [T-03]` (and `s01:7` is `[]`). *Fix:* Align `home_concepts` and `00-chapter.md:49` onto one section.
3. **`ch17-the-single-shot/00-chapter.md:50` vs. `s06:7` & `s04:7` (High, W4):** Chapter places Thesis `T-07` at 17.4 (`s04`), while `s06-the-first-artifact-test.md:7` holds `home_concepts: [T-07]` (and `s04:7` is `[]`). *Fix:* Move `T-07` to `s04:7`.
4. **`ch13-learning/00-chapter.md:51` (High, W3):** Calls `"real data being better than synthetic"` an "Author thesis until E-8 reports" — contradicting `docs/02-spine.md:55,158-173` (Ch 13 has no `T-nn`), `docs/07-experiments.md:22` (`E-8` thesis is `none`), and inverting `C-08` (`docs/05-evidence-ledger.md:369`, converter direction). *Fix:* Forbid the superlative converter phrasing until `E-8` closes `B-08`; drop "Author thesis".
5. **`ch19-security/00-chapter.md:96` (High, W5):** Schedules an `Asset Note` outside `docs/04-format.md:58`'s Ch 7–18 scope (and `ch20/00-chapter.md:22,53` says "collects the Asset Notes of Chapters 7 to 18"), even though `ch20/s04:59` lists `Provenance records`. *Fix:* Widen rule to Ch 7–19 across those three files, or remove Ch 19's box and trace `20.4.5` to Ch 16 & Ch 18.
6. **`ch05-designing-good-agentic-architecture/00-chapter.md:90` (High, W2):** `Questions to Ask: a twelve-question review` exceeds `docs/04-format.md:53`'s `5 to 9 questions` cap. *Fix:* Trim to 5–9 items and keep the 12-question review in 5.2 / exhibit / Appendix B.
7. **`cards/campaigns.md:11,19-24,34` (High, W4):** States the roster of eight is unestablished and lists only 6 rows (`R-OT-02, R-OT-04, R-OT-05, R-OT-06, R-OT-07, R-EZ-01`), omitting `R-DP-09` (`16.4.2`), `R-VX-11` (`16.4.3`), and `R-EZ-03`/`R-OT-08` (`16.6.1`) while listing `R-OT-02` (earlier wave of `R-OT-04`). *Fix:* Index all 8 brief-assigned candidate rows while keeping `D-35` / `A-20` holds.
8. **Ch 16 & Ch 21 drop below the 4-figure minimum (High, W4–W5):**
   - `ch16-eight-campaigns/00-chapter.md:46,61,65`: *both* the 8-campaign summary **and** *A blank campaign card* (9-row table per `docs/04-format.md:63`) are explicit tables, leaving only 1–2 listed figures (2–3 even with `Figure 16-1`).
   - `ch21-initial-commit/00-chapter.md:60,64`: no `Figure N-1` in Part IV, and *The Gap Ledger at press time* is a 20-row table — leaving 2–3 figures and exceeding `docs/04-format.md:87`'s 12-rows-per-page limit (Appendix D holds the full table).
9. **Part I & Ch 7 `<4`-figure risk + Part II/III omitted `Figure N-1` (High, W2–W5):** Separating natural tables risks `<4` figures on `ch01:62`, `ch03:70` (also calls ladder a table vs. `docs/04-format.md:83` figure), `ch04:69`, `ch05:62`, `ch07:61` (and Ch 17/19/20 are borderline). All 12 chapter `## Exhibits` lines in `ch06–09, ch11–18` omit mandatory reused `Figure N-1`. *Fix:* Prefix every exhibit with `[Figure]` or `[Table]` and list `Figure N-1` explicitly.

---

## 2. `## Evidence to load: NONE` Gaps (High — Same Class as Ch 2 `2.10`)

- **Parts 1–2 (107/111 sections set `NONE`; 20 cite IDs in subsection `- example:` lines):**
  - `ch01/s08:75` (`X-06`; also `s01:68` mentions `A-14`); `ch03/s08:61` (`S-06, R-JY-04`), `s01:75` or `s02:82` (`R-JY-07`); `ch04/s01:67, s07:53` (`X-06, R-AD-19`), `s03:74` (`A-19, R-JK-09`); `ch05/s06:67` (`X-23, A-04`), `s07:53` (`R-AD-01, R-JK-13, R-JY-01/02/05/13, R-VX-07` or `G-*`); `ch06/s06:67` (`R-JK-08, R-JK-10`, also add `R-JK-10` to `00-chapter.md:55`), `s08:61` (append `R-JK-03, R-JK-11`); `ch07/s07:67` (`S-08, R-AD-14`), `s09:67` (`R-AD-02`); `ch08/s01:60` (`B-04, E-2, A-17`), `s06:68` (append `B-04, R-AD-06, S-09, S-13`), `s07:60` (`R-AD-04`), `s09:60` (`S-26`), `s11:53` (`E-2`), plus unhomed `X-04, S-23`; `ch09/s04:60` (`S-02, R-AD-09`), `s06:67` (`R-AD-03, R-AD-10, R-AD-22`), `s08:67` (`S-10`), `s09:67` (`R-AD-16`), `s11:53` (`S-02, S-20`; add `R-VX-04` to `00-chapter.md:22`); `ch11/s01:60, s09:60, s13:81` (`S-22, R-AD-21`), `s02:74, s07:67` (`R-AD-05`), `s03:60` (`R-AD-02`), `s04:60, s13:81` (`S-08, R-AD-14`), `s05:60` (`R-JK-03`), `s11:53` (`GAP-14, X-01`) — also add `R-AD-21, X-01` to `ch11/00-chapter.md:22` and home `R-JK-11`; `ch12/s12:61` (`X-23, C-01, E-5, A-04, R-JY-05, R-JY-14`) and `s13:55` (`R-JY-09`).
- **Parts 3–4 (100/106 sections set `NONE`; 24 teaching-draft sections cite IDs/§9 metrics in beats; 11 non-drafted sections miss mandatory `00-chapter.md` assignments):**
  - *Non-drafted (11):* `ch13/s07:61` (`X-06`); `ch14/s05:61` (`X-02, X-03/X-16, X-24`), `s07:61` (`X-12..14, X-20`), `s09:61` (`R-AD-08, R-AD-09`), `s10:61` (`E-4, A-05, B-09`); `ch17/s07:61` (`R-EZ-01..03, R-OT-08, B-10, X-19, X-25`); `ch18/s02:68` (`R-VX-06`), `s04:61` (`R-VX-08, E-6`), `s09:61` (`R-VX-07`); `ch20/s05:61` (`B-07`), `s06:69` (`X-22`).
  - *Populated-but-partial (3) + `## Meta` omissions (3):* `ch13/s10:76` (add `R-DP-01, R-DP-02, R-DP-08, A-15, B-08`); `ch14/s01:62` (add `R-AD-08, R-AD-09, A-05, B-09`); `ch18/s05:76` (add `R-VX-12, R-VX-04, A-02, B-11`); `ch16/00-chapter.md:22` (add `R-EZ-03`); `ch18/00-chapter.md:22` (add `S-31`); `ch14/00-chapter.md:22,53` (add/prefer primary `X-16` over secondary `X-03`).
  - *Teaching-draft chapters (24 sections in Ch 15, 16, 19, 21):* `ch15/s01, s03–s07`; `ch16/s01–s06`; `ch19/s01–s06, s10, s12` (plus `s08` beat tied to `X-21`); `ch21/s01, s05, s08, s09`. Also 18/40 Ch 15/16/19/21 `## Teaching draft` sections reference ledger `†` rows without `[VERIFY]` (`ch15/s03–s07`, `ch16/s01, s03–s08`, `ch19/s03, s05, s06, s08, s10`, `ch21/s01`). (`tools/audit_gaps.py:124` bypasses checks when `Allowed claims` is teaching-only.)
- **YAML `evidence: []` mismatch (Medium/Low):** Front-matter `evidence:` is `[]` on all 217 audited sections, including the 10 with populated `## Evidence to load` (only `ch02/s10` populates YAML `evidence:`). Pick one source of truth.

---

## 3. Medium & Low Items Checklist

- **Boxes & devices:**
  - `ch05/00-chapter.md:90` (unlisted Engine Room host packing 7 systems; overlaps 5.7 exhibit `:62`) and `ch11/00-chapter.md:95` (pairs `G-JK` and `G-AD`, though `docs/06-systems.md:71` lists Admiralty on Ch 8–10 only — also `ch19:96` uses `G-AD`, omitted in `cards/sys-admiralty.md:5`).
  - `ch05/00-chapter.md:47` ("Each contested choice ends with a My Advice box") vs. `docs/04-format.md:56` (max 2, matching `:90`).
  - `ch05:90` (`My Advice on platforms`) overlaps `ch12:102` (`My Advice on incumbents`, `D-08`).
  - `ch15:57` (Opening) and `ch16:92` (Failure File) both reuse `S-11`; `ch15:94` and `ch17:100` both draw Engine Room from `G-IV` (and no `cards/*.md` has `id: G-IV`); `ch20:103` omits `, dated` on `My Advice`.
  - `ch06:104` and `ch07:91` schedule `From the Floor` without `[INTERVIEW]` / `A-14` (`B-14`).
  - `ch03/s04:7`, `ch04/s03:7`, `ch06/s11:7` omit `T-10`/`T-01`/`T-02` from `home_concepts`; `ch04:95` repeats `Thesis box T-01` inside `## Devices`.
  - `ch17:22` stage label omits `Learning` (cf. `docs/04-format.md:81`: Execution and Learning); `part-03-beyond/00-part.md:28` is silent on selective undercurrent closer subsets (`ch15` 4/6, `ch16` 2/6, `ch17` 3/6, `ch18` 3/6).
- **Gate tags & word budgets:**
  - `ch16/00-chapter.md:46,71,84,92`: 8 campaign cards × 90 w = 720 w lacks a declared bucket (overflows `budget_boxes` 650 or `16.4`'s 650-word split if charged at cap). Across 17/19 chapters, `budget_boxes` sits below the sum of per-box maxima — note sub-split targets for planners.
  - `[COUNSEL]` `note:` appears only on `ch19/s10:9` and `ch20/s06:9`, missing legal-material sections `ch20/s05, s09, s10, s11, s13` and `ch19/s08, s12` (`part-04-ownership/00-part.md:25`).
  - Add `[AUTHOR]` to `ch21/s08–s09` (and pre-draft contract blocks on `s07–s09`); add `[INTERVIEW]` to `ch21/s02:57, s04:50` contracts; specify `E-6b (not run; B-12)` at `ch18/00-chapter.md:57`.
  - `ch07/00-chapter.md:46,95`: Contract W-17 inline `"under 40 lines"` conflicts with `docs/04-format.md:89` (code cap 25 lines; template excerpt `<=12` lines, full template in Appendix B).
  - `ch05/00-chapter.md:54`: `[SCENE]` should be canonical `[SCENE NEEDED]`.
  - `ch12/00-chapter.md:53`: expand shorthand `R-JY-04, 05, 06, 09, 13, 14` to full `R-JY-nn` tokens so pack loaders parse all six.
- **Style & archival pointers (outside `## Teaching draft`):**
  - `ch09/s06:49,52`: banned filler word (`docs/03-style.md:86`) remains inside `## Subsections` (skipped by `style_scan.py:77-83`).
  - 11 archival `"bible"` references in `00-chapter.md` (`ch01:46,47; ch03:38; ch04:38; ch05:22,45,49; ch06:38; ch07:47; ch08:38; ch12:38`) should point to `docs/02-spine.md` (and `docs/06-systems.md` for `ch05:49`).
  - Unqualified `"proof"`/`"prove"` (`docs/03-style.md:75,92`) at `ch12/00-chapter.md:102`, `ch12/s01:16,35,38`, and `ch06/00-chapter.md:34`.
  - `ch03/00-chapter.md:26`: qualify `"next tenfold gain"` as the next rung on the labeled ladder model.
  - 9 sections list `## Lab: NONE` while subsection examples invoke `W-17` / Lab (`ch01/s02; ch05/s02; ch07/s04; ch09/s08; ch11/s02, s06, s07, s08, s13`).
  - 4 day-first dates (`docs/03-style.md:96`): `ch01/s02:32, s08:32; ch06/s08:51; ch11/s01:39`.
  - `cards/sys-xsr.md:2` and `cards/sys-isr.md:2` reuse ledger IDs (`R-VX-06`/`R-VX-07`) rather than `G-VX`; all 14 `cards/blocker-b-*.md` leave `chapters: []`.
