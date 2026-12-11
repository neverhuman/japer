# Wave 1–5 Figure-Pipeline Audit & `e68e90a` Triage (`agy`, Gemini)

- **Date / revisions inspected:** December 11, 2026 (`04:11–04:17 UTC`); read-only on `book/last-commit-manuscript` @ `4663e51` (`00-chapter.md` identical to `3f1035b`), parked `book/last-commit-agy-ch03-pilot` @ `e68e90a` (`tools/figures/` & `figures/ch03/` only — prose untouched), and `book/last-commit-agy` @ `d86a510` (`ch10_count.py`).
- **Sanitization:** Zero private terms, account names, repository code names, model names, or retired phrases.

## 1. Existing Generator Findings (`4663e51`)

- `tools/figures/build.py` runs `shared = ["lifecycle", "ladder", "validation_stack"]`, then `sorted(HERE.glob("ch[0-9][0-9]*.py"))` (no CLI flags).
- `tools/figures/lifecycle.py` **already implements** `HIGHLIGHT` for Ch 6–18 (L48–62) and `--all` (L199; no `--chapter N` or `--highlight` flag yet). Do **not** rebuild it from scratch — fix two small metadata bugs (in Claude's lane, after Ch 2 freeze):
  1. `lifecycle.py:151` passes un-highlighted module constants `TITLE, ALT` to `svg()`, so rendered SVG `<title>`/`<desc>` omit which stage is highlighted (reproduced on `figures/ch10/fig-10-1-lifecycle.src.svg`).
  2. `lifecycle.py:178` hardcodes singular `"stage is"` whenever `highlight != {"substrate"}`, emitting `"The Execution and Learning stage is"` for Ch 15–17.
- Total exhibit count across Ch 1–21: **106 figures** (`101` brief exhibits + `13` mandatory `Figure N-1` in Ch 6–18 − `8` explicit tables) + **8 explicit tables** (+8 Ch 16 campaign cards). Only **6** assets exist at `4663e51` (`shared/{lifecycle,ladder,validation-stack}`, `ch02/fig-02-1-lifecycle`, `ch10/fig-10-1-lifecycle`, `ch10/fig-10-2-count-behind-the-headline`; Ch 2's three new generators remain uncommitted during repair r1 and were not opened).

## 2. 21-Chapter Exhibit & Blocker Summary

*(Waves from `outline/00-book-map.md`. `1+k` = mandatory highlighted lifecycle `Fig N-1` + `k` chapter brief non-table exhibits. `E-1`–`E-10` are all Not run; `A-16`/`A-18` also apply book-wide.)*

| Ch | Wave | Figs | Tbls | Shared gen fit | Primary blockers / notes |
|---:|---|---:|---:|---|---|
| 1 | W5 | 5 | 0 | optional timeline | `A-14`; `X-26 † [VERIFY]` |
| 2 | W1 | 5 | 1 | `lifecycle.py`, `six_places.py` | none (active W1) |
| 3 | W2 | 4 | 1 | `ladder.py`, `validation_stack.py`, `scorecard.py`, `chart_kit.py` | `E-1, A-01, A-10`; carryover 5-levels `[VERIFY]` |
| 4 | W2 | 4 | 1 | — | `E-3, E-4, A-19` |
| 5 | W2 | 5 | 0 | optional stack helper | `E-5, A-04`; `X-23 †, X-30 †` |
| 6 | W2 | 1+5 | 0 | `lifecycle.py` (substrate) | `E-3, A-11`; `X-30 †`; carryover `AGENTS.md` post `[VERIFY]` |
| 7 | W2 | 1+4 | 0 | `lifecycle.py` (Intent) | none — ready in W2 |
| 8 | W3 | 1+5 | 0 | `lifecycle.py` (Planning), `chart_kit.py` | `E-2, A-17` |
| 9 | W3 | 1+5 | 0 | `lifecycle.py` (Execution), opt. `rings.py` | no `E-*`/`A-*` (`X-18 †`) |
| 10 | W1/W3 | 1+4 | 1 | `lifecycle.py` (Execution), `chart_kit.py` | `E-1, E-2, A-01, A-10, A-12, A-13, A-18` (Fig 10-2 P1–P5 unblocked) |
| 11 | W3 | 1+5 | 0 | `lifecycle.py` (Verification) | none — ready in W3 |
| 12 | W3 | 1+4 | 1 | `lifecycle.py` (Integration), `chart_kit.py` | `E-5, E-10, A-04`; `X-27 † [VERIFY]`; `X-21/23/28/29 †` |
| 13 | W3 | 1+5 | 0 | `lifecycle.py` (Learning), `six_places.py`, `chart_kit.py` | `E-8, A-15` |
| 14 | W3 | 1+5 | 0 | `lifecycle.py` (Learning), `chart_kit.py` | `E-4, A-05`; `X-24 † [VERIFY]`; `X-12..14/16/20 †` |
| 15 | W4 | 1+4 | 1 | `lifecycle.py` (Exec+Learn) | `A-09`; `X-08..11/16/17 †` |
| 16 | W4 | 1+2 | 2 (+8) | `lifecycle.py` (Exec+Learn), `chart_kit.py` | `E-7, A-08/09/18/20/21`; `X-25 † [VERIFY]`; `[COUNSEL]` |
| 17 | W4 | 1+4 | 0 | `lifecycle.py` (Exec+Learn), `chart_kit.py` | `E-7, A-07`; `X-25 † [VERIFY]`; `X-10/19 †` |
| 18 | W4 | 1+5 | 0 | `lifecycle.py` (Intent), `chart_kit.py` | `E-6, A-02/03/16`; carryover voice post `[VERIFY]` |
| 19 | W5 | 4 | 0 | opt. `rings.py` | `[COUNSEL]` (`D-15`), `X-21/22 †` (no `E-*`) |
| 20 | W5 | 5 | 0 | `chart_kit.py` | `E-9, A-06, [COUNSEL]` (`D-15`), `X-22 †` |
| 21 | W5 | 4 | 0 | `ladder.py`, `scorecard.py` | `A-10, A-14`; `X-21 †`; 3 early-career `[VERIFY]` |

## 3. Triage of Parked Chapter 3 Figures (`book/last-commit-agy-ch03-pilot` @ `e68e90a`)

**Never merge** `e68e90a`'s `draft/` prose, `records/ch03.evidence.md`, `build.py`, `theme.py` (lacks `SOURCE_DATE_EPOCH`), or `validation_stack.py` (stale L160 footer emits an internal repo path already stripped on `4663e51`). All 4 figure generators pass `367.2 pt` width (`5.10 in`), `role="img"` / `<title>` / `<desc>`, zero `<image>`, strict 6-hex palette, `Linux Biolinum O` at `8.0–8.5 pt`, `theme.finish()`, and **0** private-term/account/code-name/model/retired-claim matches.

| Asset (`figures/ch03/...`) | Size (`pt`) | Findings | Wave 2 Verdict |
|---|---:|---|---|
| `fig-03-1-autonomy-scorecard` | `367.2 × 244.0` | (1) Card 3 uses `ACCENT` hue without border/weight redundancy; (2) L87 says `"no line-by-line review"` vs. `docs/02-spine.md:38` `"no line-by-line reading"`; (3) alt text L53/L56 claims `"date window"` (not rendered) and `"five equal companion cards"` (layout is 3+2); (4) rebuild on `4663e51` `theme.py`. | **REVISE** |
| `fig-03-2-validation-bound` | `367.2 × 248.0` | Math/geometry (`1/h`, `h=0.05 -> 20x`, `1Mx ~= 500 person-yrs`) and monochrome encoding pass. Rebuild on `4663e51` `theme.py`; drop duplicate `ladder.main()`/`validation_stack.main()` (L287–288); optionally add `INK` stroke on `h=0.05` dot (L223) and sync alt L160 with L190. | **REVISE** *(minor)* |
| `fig-03-3-ladder` | `367.2 × 352.0` | `.src.svg` byte-identical to `4663e51:figures/shared/ladder.src.svg`. Re-emit PDF on `4663e51` `theme.py`. | **REUSE** |
| `fig-03-4-validation-stack` | `367.2 × 313.0` | Built from stale `e68e90a:validation_stack.py:160` (internal repo path in rendered footer). Re-emit verbatim from `4663e51` `validation_stack.py`. | **REVISE** *(regen)* |

## 4. Recommended Post–Wave 1 Shared Modules (After Claude/Grok Check)

Skip a standalone `six-undercurrents` figure (zero chapters request it; already sits inside `lifecycle.py`). Highest-leverage reusable generators (`>= 2` chapters each):
1. **`tools/figures/chart_kit.py`** (Ch 3, 8, 10, 12, 13, 14, 16, 17, 18, 20): promote `clip_diag_hatch()` from `ch10_count.py` plus zero-baseline stacked bar, capped Wilson/CI whisker, and linear/log-log 2D curve primitives.
2. **`tools/figures/six_places.py`** (Ch 2 & Ch 13): single parameterized definition of *"Six places to keep a lesson"* (`Memory, Skills, Harness, Canon, Weights, Solver`) in compact and 4-attribute modes.
3. **`tools/figures/scorecard.py`** (Ch 3 & Ch 21): data-driven autonomy scorecard + five companions extracted from parked `ch03.py` with `docs/02-spine.md:38` wording and card-3 monochrome cue fixed. *(Optional W3: `rings.py` for Ch 9 & Ch 19.)*
