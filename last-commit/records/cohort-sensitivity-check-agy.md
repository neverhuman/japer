# Cohort tie, unit-of-count, and sensitivity audit (R-AD-18, R-AD-24, S-15, and ledger arithmetic)

- **Reviewer:** `agy` (Gemini model family), December 10, 2026
- **Source:** repository `neverhuman/admiralty`, pinned revision `56e97250b487`, read directly via `git show` with zero modification to the clone
- **Scope:** independent cross-model reproduction of `R-AD-18`, `R-AD-24`, `R-AD-20`, and `S-15`, plus sensitivity analyses on (1) unit of count and compound labels, (2) first-routed versus first-judged denominators, (3) simultaneous-timestamp tie ordering, (4) `05:00Z` cutoff variants, (5) nonzero token coverage, (6) between-project clustering, and (7) non-cohort arithmetic checks (`R-OT-05`, `R-DP-02/03`, `R-VX-01/03`)
- **Comparison baseline:** `evidence/cohort-tally.json` and `evidence/cohort-tally.md` on `book/last-commit-manuscript` (`24a924a`)
- **Sanitization:** model identifiers are replaced by tier labels (`tier-1` = cheapest hosted tier; `tier-2` = mid tier; `other` = all remaining models), and project identifiers follow `evidence/cohort-tally.md` (`P1`–`P5` for the five projects; `P6` for the fleet lead's own bucket), pending author permission `A-18`.

## Independence disclosure (Blocker B-02 hygiene)

During initial workspace reconnaissance (prior to claiming this audit), this session read lines 1–100 of `tools/tally_cohort.py`. The reproduction below was then written from scratch against the raw git blobs (`model_usage.csv`, `model_usage_2026-10-18.jsonl`, and `history.csv`) without importing or executing `tools/tally_cohort.py`, and its output was compared afterward against `evidence/cohort-tally.json`. Because this is an automated check and because the script header had been glanced at earlier, **this record is a cross-model verification artifact — it does not close Blocker `B-02`**, which still requires an independent human analyst and prospective Experiment `E-1`.

---

## 1. Source blob provenance and CSV/JSONL equivalence

| Path at `56e97250b487` | Bytes | Git blob SHA-1 | SHA-256 | Rows |
|---|---:|---|---|---:|
| `data/history/ledger/model_usage.csv` | 209,611 | `d3f8c589517f8265e5d5bda6bf4685ce42fc5894` | `f83060f64866f3011f8ee79a450b1092f78c79ef76621c96f507d21000ed2670` | 1,126 |
| `data/history/ledger/model_usage_2026-10-18.jsonl` | 395,937 | `951efbbe8b9c6a797f1b2d3cb91697f791a473b8` | `8d4964e78e39427616d1fd7f0d8ab19c1b280cd5f74a79e12bca5a60fb24f42d` | 1,126 |
| `data/history/timeseries/history.csv` | 185,244 | `ecfb4540b48e921b44b47045bfed27c4b347366e` | `793fd9894fe4bf610edd8f3eb2c8c5cd03ac6f0790bbca986d0274eebaf72cea` | 350 |

- **CSV vs. JSONL parity:** both files contain the exact same 16 fields (`attempt`, `class`, `effort`, `escalated_to`, `host`, `minutes`, `model`, `outcome`, `project`, `reason`, `screen`, `source_format`, `task`, `tier`, `tokens`, `ts`) and are **100% multiset-identical** across all 1,126 rows on `(ts, project, task, model, outcome, tokens)`. The discrepancy noted in `tips/` between citations to `.csv` and `.jsonl` does not change any number.
- **Time window:** `2026-10-18T02:50:00Z` to `2026-10-18T17:22:35Z`.
- **Raw `outcome` column counts (1,126 rows):** `started` 398, `pass` 372, blank 306, `deescalated` 30, `fail` 14, `escalated` 5, `loop` 1 (`timeout` 0). Judged outcomes (`pass`, `fail`, `loop`, `timeout`, `escalated`) total 392 rows.
- **Blank-identifier rows:** 327 rows have a blank `task` (239 blank `project` + blank `task`; 88 non-empty `project` + blank `task`). Zero rows have a blank `project` with a non-empty `task`. Eight judged rows have a blank `task` (all with blank `project`: 5 `tier-1` `pass`, 3 `other` `pass`) and are excluded from task-level counts.

---

## 2. Core reconciliation with `evidence/cohort-tally.json`

Every core field in `evidence/cohort-tally.json` reproduces with zero discrepancy:

| Metric | Ledger / `cohort-tally.json` | This reproduction | Match |
|---|---:|---:|:---:|
| Total event rows | 1,126 | 1,126 | Exact |
| Rows with blank `task` / blank `outcome` | 327 / 306 | 327 / 306 | Exact |
| Distinct non-empty `task` labels / `(project, task)` pairs | 396 / 397 | 396 / 397 | Exact |
| Judged tasks (earliest judged event, file order) | 351 | 351 | Exact |
| First judged on `tier-1` (share of 351) | 223 (63.5%) | 223 (63.53%) | Exact |
| `tier-1` first-judged outcomes (file order) | 216 pass, 5 fail, 2 escalated | 216 pass, 5 fail, 2 escalated | Exact |
| `tier-1` first-judged pass share (95% Wilson CI) | 96.86% (93.7%–98.5%) | 96.8610% (93.66%–98.47%) | Exact |
| Of 7 `tier-1` non-passes, later passed on `tier-1` | 5 | 5 | Exact |
| First judged on `tier-2` (pass / total) | 77 / 78 | 77 / 78 *(tie-sensitive; see §5)* | Exact |
| First judged on `other` (pass / total) | 48 / 50 | 48 / 50 | Exact |
| First judged outside `tier-1` | 128 of 351 | 128 of 351 (36.47%) | Exact |
| First chronological event on `tier-1` / never judged | 247 / 24 | 247 / 24 | Exact |
| Post-`05:00Z` filter, then first judged (`tier-1`) | 145 / 149 (97.3%) | 145 / 149 (97.32%; CI 93.3%–99.0%) | Exact |
| Whole-day first judged falling at/after `05:00Z` (`tier-1`) | 144 / 148 | 144 / 148 (97.30%; CI 93.3%–98.9%) | Exact |
| Rows with non-empty `tokens` (`tier-1` / all) | 4 of 683 / 8 of 1,126 | 4 of 683 / 8 of 1,126 *(1 is literal `0`; see §6)* | Exact |
| `class` labels on 223 `tier-1` first-judged | simple 31, medium 49, hard 4, other 10, none 129 | simple 31, medium 49, hard 4, `A` 10, none 129 | Exact |
| By bucket (`P1`–`P5` + `P6` lead label) | 61/61, 47/47, 39/41, 35/36, 33/36, 1/2 | 61/61, 47/47, 39/41, 35/36, 33/36, 1/2 | Exact |
| Compound labels (`,` or `..`) vs. remaining | 31/31 vs. 185/192 (96.4%, CI 92.7%–98.2%) | 31/31 vs. 185/192 (96.35%, CI 92.7%–98.2%) | Exact |

*Minor detail:* the `effort` field on the 223 `tier-1` first-judged events records `medium` for 221 entries and blank for 2. The 10 rows labeled `other` in the ledger's difficulty list hold literal value `A` in the `class` column. Zero event rows fall at the exact timestamp `2026-10-18T05:00:00Z`, so `>` and `>=` produce identical subsets.

---

## 3. Question 1: Unit of count and compound labels

1. **`task`-only vs. `(project, task)` grouping.** Only **one** `task` label appears under two different projects (`2026-10-18T04:54:56Z` and `04:55:00Z`, both `other`, both `started`, neither ever judged). Grouping by `task` gives 396 total / 45 unjudged; grouping by `(project, task)` gives 397 total / 46 unjudged. Both yield the exact same **351 judged entries** and **223 `tier-1` first-judged entries**.
2. **Compound / multi-item labels inside the 223.** Task strings range from 3 to 43 characters (median 8). Several entries clearly bundle multiple work items in one log key using comma lists (17 entries), `..` range syntax (22 entries; 8 contain both), hyphenated numeric ranges `a-b` (`0 < b - a < 50`, up to 4 digits), multiple alphanumeric prefix-number tokens, or batch keywords (`wave`, `phase`, `batch`, `bundle`, `sweep`, `suite`, `slice`, `group`, `multi`, `all`, `epic`, `sprint`, `round`, `part`). Zero contain `+`, `/`, or whitespace.

| Compound-label rule (applied to the 223 `tier-1` keys) | Flagged compound pass/total (95% Wilson CI) | Remaining single-label pass/total (95% Wilson CI) |
|---|---|---|
| Comma (`,`) only | 17/17 = 100.00% (81.6%–100.0%) | 199/206 = 96.60% (93.2%–98.3%) |
| `..` range only | 22/22 = 100.00% (85.1%–100.0%) | 194/201 = 96.52% (93.0%–98.3%) |
| **`,` or `..` (matches `cohort-tally.json`)** | **31/31 = 100.00% (89.0%–100.0%)** | **185/192 = 96.35% (92.7%–98.2%)** |
| `,`, `..`, or small hyphen-range (`a-b`) | 43/46 = 93.48% (82.5%–97.8%) | 173/177 = 97.74% (94.3%–99.1%) |
| Explicit multi-item union (`,`, `..`, `a-b`, or ≥2 prefix+number codes) | 72/75 = 96.00% (88.9%–98.6%) | 144/148 = 97.30% (93.3%–98.9%) |
| Union plus batch keyword | 76/79 = 96.20% (89.4%–98.7%) | 140/144 = 97.22% (93.1%–98.9%) |

**Reading for Chapter 10.** Across every nested exclusion rule, the remaining single-label pass share stays inside **96.4%–97.7%** (dropping the 31 explicit comma/`..` bundles lowers the rate slightly from 96.9% to 96.4%). However, the log label is **not** guaranteed to be one atomic coding task: at least 31 entries (and up to 75–79 under broader syntax heuristics, which should be verified manually before printing because some multi-code strings may be structured single IDs) represent grouped identifiers. In prose or a note, describe the 223 as ledger task entries rather than atomic diffs or parent orders.

---

## 4. Question 2: First routed versus first judged

Grouping by `(project, task)` (397 valid entries) and classifying by earliest chronological event (file order; zero cross-tier timestamp ties exist at first event):

| Earliest-event tier (`first_routed`) | Total | Never judged in window | First judged on `tier-1` | First judged on `tier-2` | First judged on `other` |
|---|---:|---:|---:|---:|---:|
| `tier-1` (cheapest hosted) | **247** | **24** | **223** (216 pass, 5 fail, 2 esc.) | 0 | 0 |
| `tier-2` (mid) | 86 | 8 | 0 | 78 (77 pass, 1 fail) | 0 |
| `other` | 64 | 14 | 0 | 0 | 50 (48 pass, 2 fail) |
| **Total** | **397** | **46** | **223** | **78** | **50** |

- **No silent pre-judgment escape from `tier-1`:** zero of the 247 entries whose first chronological event was on `tier-1` received their first judgment on `tier-2` or `other`. The entire 24-entry gap (`247 - 223 = 24`) consists of entries with **no judged event** before the export closed at `17:22:35Z`: 20 recorded a single `started`, 2 recorded three `started` events, and 2 recorded `deescalated` followed by `started`.
- **Worst-case attrition bound:** if all 24 unjudged `tier-1` entries were counted in the denominator as non-passes, the first-pass share would be **216 / 247 = 87.45%** (95% Wilson CI **82.7%–91.0%**). (By the same window logic, 22 of the 24 fall inside the post-`05:00Z` subset: `171` first-routed on `tier-1`, `149` first-judged, `22` unjudged, `145` pass; `145 / 171 = 84.80%`.)
- **Any-mention check (`255`):** exactly 8 additional `(project, task)` entries mention `tier-1` on some event without starting there (`247 + 8 = 255`, of which 24 are unjudged). All 8 were first routed to `tier-2` and first judged `pass` on `tier-2`.
- **Same-tier recovery of the 7 `tier-1` non-passes:** 5 later passed on `tier-1` (all within ~8–21 minutes of the initial non-pass; 2 passed after an intermediate `escalated` event, 2 after tied `escalated`/`fail` events, and 1 directly after `fail`). Two (`03:52:00Z` and `09:16:50Z`) have no later judged event in the export. Including same-tier retries gives `221 / 223 = 99.10%` (95% Wilson CI `96.8%–99.8%`).

---

## 5. Simultaneous-timestamp tie sensitivity

Three judged `(project, task)` entries have two judged events sharing the exact same one-second UTC timestamp at their earliest judgment:

| Timestamp (UTC) | Tier | File-order rows and outcomes | Effect on pass/total | Effect on failure subtype |
|---|---|---|---|---|
| `2026-10-18T04:23:19Z` | `tier-2` | row 151 `fail`, row 152 `pass` | File / pessimistic: **77/78**; optimistic (pass-first): **78/78** | Flips `tier-2` fail count 1 ↔ 0 |
| `2026-10-18T08:56:27Z` | `tier-1` | row 538 `escalated`, row 543 `fail` | None (both non-pass) | File / esc-first: `escalated`; fail-first: `fail` |
| `2026-10-18T08:56:27Z` | `tier-1` | row 539 `escalated`, row 542 `fail` | None (both non-pass) | File / esc-first: `escalated`; fail-first: `fail` |

- **`216 of 223` (`96.86%`) is 100% invariant** across file order, pessimistic (non-pass before pass), and optimistic (pass before non-pass) tie-breaking.
- **Subtype sensitivity (worth noting for Ch 10 / `tally_cohort.py`):** the printed breakdown `5 fail, 2 escalated` holds under file order and `escalated`-before-`fail`, but shifts to **`7 fail, 0 escalated`** under `fail`-before-`escalated`. Both tied `tier-1` entries passed on `tier-1` at `09:16:49Z`.
- **`tier-2` sensitivity:** `77 of 78` holds under file order and pessimistic tie-breaking; optimistic tie-breaking yields `78 of 78`.

---

## 6. Token coverage (literal zero row)

Of the **8** rows (out of 1,126) carrying a non-empty `tokens` field, **one is a `started` event on `tier-1` with literal value `0`**:

| CSV row (0-indexed data) | Timestamp (UTC) | Tier | Outcome | `tokens` |
|---:|---|---|---|---:|
| 300 | `2026-10-18T05:04:59Z` | `other` | `pass` | 108,000 |
| 441 | `2026-10-18T06:52:47Z` | `other` | `pass` | 12,000 |
| 467 | `2026-10-18T07:36:17Z` | `other` | `pass` | 15,000 |
| 540 | `2026-10-18T08:56:27Z` | `other` | `fail` | 619,043 |
| 565 | `2026-10-18T09:16:50Z` | `tier-1` | `fail` | 70,704 |
| **604** | **`2026-10-18T09:50:30Z`** | **`tier-1`** | **`started`** | **`0`** |
| 698 | `2026-10-18T11:41:40Z` | `tier-1` | `pass` | 120,905 |
| 731 | `2026-10-18T11:56:29Z` | `tier-1` | `pass` | 82,130 |

- Non-empty `tokens` field: **4 of 683** `tier-1` event rows (**8 of 1,126** overall) — matches ledger `R-AD-18`.
- **Nonzero** `tokens` count: **3 of 683** `tier-1` event rows (**7 of 1,126** overall), corresponding to **3 of 223** `tier-1` first-judged task entries (all 3 recorded directly on their first-judged event). None of `tier-2`'s 319 rows carry a token count. This reconciles the ledger's `"4 of 683 rows"` with the older `tips/04_` count of `"3 of 223 groups"`.

---

## 7. Between-project clustering diagnostic (for statistician review, D-15)

The 95% Wilson interval (`93.7%–98.5%`) treats the 223 observations as independent Bernoulli draws. Grouping by the recorded bucket shows nontrivial heterogeneity (`61/61`, `47/47`, `39/41`, `35/36`, `33/36`, plus `1/2` for lead label `P6`):

| Sample | Pass / Total | Share | Naive SRS SE | Wilson 95% CI | Cluster ratio SE (Taylor) | Design effect (DEFF) |
|---|---:|---:|---:|---|---:|---:|
| All 6 buckets (`P1`–`P6`) | 216 / 223 | 96.86% | 1.17 pp | 93.7%–98.5% | 1.61 pp | **1.90** |
| 5 projects only (`P1`–`P5`, excl. lead bucket `P6`) | 215 / 221 | 97.29% | 1.09 pp | 94.2%–98.8% | 1.54 pp | **1.98** |

With only 5–6 clusters, asymptotic cluster SEs are imprecise and presented strictly as a diagnostic (not a substitute interval for print). They reinforce the spine's caveat that the printed Wilson interval reflects *binomial sampling error only* — ignoring project-level clustering nearly halves the apparent variance, on top of self-judging and routing selection.

---

## 8. Time-series step (`S-15`) and coverage (`R-AD-20`) in `history.csv`

- **Rows and span:** 350 snapshots, `2026-10-18T04:17:32Z` (row 0) to `2026-10-18T17:21:45Z` (row 349).
- **Pre-step series (18 snapshots, `04:17:32Z`–`04:55:28Z`):** range is **`6.9` to `11.8`** (starts at `11.8`, dips to a trough of **`6.9`** at `04:39:41Z`, rises to `9.4` at `04:41:55Z`, then declines to `7.3` at `04:53:11Z` and `04:55:28Z`). *Minor wording note for `S-15`:* avoid saying the series fell monotonically from 11.8 to 7.3; say it ranged from 6.9 to 11.8 and read 7.3 immediately before the step.
- **The step:** row 17 (`04:55:28Z`) reads `7.3` with failure total `3` and active `tier-1` count `36`; row 18 (`04:58:09Z`) reads `97.1` with failure total `3` and active `tier-1` count `36`.
- **Post-step series (332 snapshots, `04:58:09Z`–`17:21:45Z`):** range is **`95.5` to `97.8`**, ending at `96.8` (failure total `20`).
- **Attribution coverage (`ty_coverage_pct`):** starts `57.6%` (`04:17:32Z`), reaches peak `59.0%` (`04:30:58Z`–`04:41:55Z`), drops to `52.8%` (`04:44:13Z`), reaches minimum **`34.4%`**, and ends at **`39.3%`** (`17:21:45Z`). Confirms Claude's correction to `R-AD-20` (*"about 57–59% overnight"*).

---

## 9. Non-cohort ledger arithmetic spot-checks

| Entry | Check | Result | Actionable note |
|---|---|---|---|
| `R-OT-05` | Exact binomial sign test for 8 of 8 seeds (null `p = 0.5`) | `0.5^8 = 0.003906` (**one-sided**); `2 × 0.5^8 = 0.007812` (**two-sided**) | Ledger prints `p = 0.0039` without naming the tail. Label explicitly as *one-sided* (or print both) in Ch 15 and Ch 16. |
| `R-DP-02` vs. `R-DP-03` | `87.9 - 77.2` vs. reported paired diff `+10.8` | `10.70` (diff of `0.1` consistent with rounding of means before subtraction) | Do not recompute `+10.8` by subtracting the two rounded scalars in prose; quote the paired difference row directly. |
| `R-VX-01` vs. `R-VX-03` | `31.5 / 14.0` and `0.331 / 0.593` vs. paired `2.2×` and `57%` | `2.25×` and `55.82%` (vs. paired full-panel R8 block ratios `2.2×` and `57%`) | Do not derive `2.2×` or `57%` by dividing the summary table entries in prose; keep them labeled as paired-run ratios. |

---

## 10. Sanitization observation for the manuscript lane

`evidence/cohort-tally.json` currently includes a `first_judged_by_model` dictionary listing raw model strings. That file is not compiled into chapter prose and `evidence/cohort-tally.md` is already properly anonymized (`P1`–`P6`, tier labels only), so this does not break `L11` on `draft/` — flagging solely because the repository is public and `docs/10-decisions.md` (`D-24`) restricts log model names to dated exhibits with permission `A-18`. (The upstream Admiralty CSV itself is already public at `56e97250b487`.)
