# Redacted Ledger vs. Re-Verification Reconciliation (`agy`, Gemini)

- **Date / base:** December 11, 2026 (`04:11–04:18 UTC`); read-only comparison of `docs/05-evidence-ledger.md` and `evidence/reverification.md` at `book/last-commit-manuscript` @ `4663e51` (with CSL check against `references.yaml` @ `4663e51` and `references-repos-agy.yaml`).
- **Purpose:** Copy-ready checklist for Grok's post-Wave-1 ledger pass (respecting Grok's `02:04 UTC` hold policy — no edits made to `docs/05-evidence-ledger.md`).
- **Sanitization:** Zero private terms, raw account usernames, literal repository code names, real model product names, or verbatim retired `check_conduct.py` phrases.

## 1. Status Counts (`97` `### <ID>` blocks — 1:1 parity across summary, table, and blocks)

| Status | Total | `✓` | `†` | `none` |
|---|---:|---:|---:|---:|
| `confirmed` | **54** | 37 | 14 | 3 |
| `confirmed with correction` | **30** | 12 | 13 | 5 |
| `not confirmed` / `contradicted` | **0** | 0 | 0 | 0 |
| `not checkable` | **13** | 0 | 13 | 0 |
| **All** | **97** | **49** | **40** | **8** |

**Already synced at `4663e51` (7 of 30 `confirmed with correction`):** `R-JK-03` (L61; 2 residual inline `†`), `R-AD-18` (L98), `R-JY-07` (L116; residual inline `†` & `G-JY` ripple), `R-JY-08` (L117; minor non-proof caveat from `workcell.md` L362–375 & portal README 3rd container note remain), `R-DP-07` (L137; minor plural wording nit on the 4 other rows), `R-OT-01` (L162; see `R-JY-09` ripple), `S-21` (L273; see `R-AD-21` ripple). Confirmed spot-checks `R-AD-19` (L100) and `R-AD-24` (L99) align (sanitize vendor/product names in running text on `R-AD-19`).

---

## 2. Still-Open Held Mismatches (23 of 30 `confirmed with correction`)

*(All 21 Tier-1 missing companion/correction repository files surfaced by this pass have now been added to `evidence/references-repos-agy.yaml` using `x-repository-url` and descriptive spine system container titles.)*

| ID | Ch | Ledger line | Defect class | Redacted gap & replacement direction |
|---|---|---:|---|---|
| **R-JK-01** | 6 | L59 | `missing file/line`, `wrong count` | Attributes version, date, and quoted thesis line to `docs/mission.md` (which has a different thesis line) and pluralizes singular `"Public thesis line"`; cite `docs/agent-native-standard.md` (L3, L4, L6) or quote both. |
| **R-JK-04** | 6 | L62 | `overstated scope` | Second sentence (levels measure adoption, not reliability or organizational autonomy) is absent from all four pinned Jankurai repos; drop or mark explicitly as book gloss while summarizing HL1–HL4 enforcement rules. |
| **R-JK-05** | 6, 12 | L63 | `missing qualifier`, `wrong count`, `overstated scope` | Omits `HL3`-or-higher precondition, two required items (`agent/JANKURAI_STANDARD.md`, `agent/zyal/**/*.zyal`), `.jankurai/` prefix on `repo-score.json`, and `"or equivalent"` on `generated-zones.toml`; qualify Jeryu portal parity. |
| **R-JK-07** | 6 | L65 | `missing qualifier` | Drops `"controlled"` and weakens normative `"MUST carry"` to `"carries"`; restore exact boundary-error clause (all 12 fields verified). |
| **R-JK-10** | 6 | L68 | `missing file/line`, `stale status` | Omits `paper/` prefix (`sections/...`); point scores (94/90/89/88/87) come from a legacy-only planning companion rather than release material. Flag via `paper/sections/README.md` or use canonical TeX bands (`91–97` to `82–92`). |
| **R-JK-14** | 6 | L72 | `missing qualifier`, `missing file/line` | Unscoped Linux x86-64-only statement omits macOS Apple Silicon binaries shipped through v1.7.1; scope to v1.7.6 (or v1.7.2+) and add `docs/install.md` and `docs/release.md` to Path. |
| **R-JK-15** *(part.)* | 6 | L73 | `missing file/line`, `missing qualifier` | Prose attributes rejection quote to legacy companion, but Path lacks `paper/` prefix and canonical TeX / README paths; note `"bottleneck compression"` is also legacy-only (canonical TeX uses `"proof-cost compression"`). |
| **R-AD-03** | 9, 10 | L83 | `missing file/line` | `docs/operators/harness.md` does not list provider-CLI adapters or fake agent; add `docs/operators/release-status.md` (L18, L20) to Path. |
| **R-AD-04** | 8, 9 | L84 | `wrong count`, `missing file/line` | Lists `PL001–PL015` (doc text only), while compiled code implements 13 codes `PL001–PL013` (`PL012–PL013` warnings; no `PL014–PL015`); Path writes bare `crates` — pin `lint.rs` and `baseline.rs`. |
| **R-AD-05** *(part.)* | 9, 10 | L85 | `missing file/line` | Opt-in live-provider prose clause is fixed, but Path omits `tests/integration/harness_seeded_benchmark.rs` and `docs/operators/release-status.md` (L20). |
| **R-AD-11** | 10 | L91 | `missing file/line`, `missing qualifier` | Uses README role names without citing `docs/operators/native-observer.md` (L12) mapping legacy titles, and omits inactive-prototype qualifier (plus critical reserves 2/2/2, max refs 16/16/8). |
| **R-AD-15** | 8 | L95 | `missing qualifier` | Truncated quote (`"A preview is not an import transaction."`) is not verbatim at the pin; restore exact lowercase clause `"a preview is not an import transaction or revision mechanism"` (L44–45) or paraphrase unquoted. |
| **R-AD-20** | 10 | L101 | `missing qualifier`, `missing file/line` | Drops `"overnight"` bound on ~57–59% attribution coverage; `history.csv` drops from 59% (`04:30:58Z`) to 34.4% (`16:16:29Z`), ending at 39.3% (`17:21:45Z`). Note cost index covers one provider family only. |
| **R-JY-06** | 12 | L115 | `overstated scope`, `stale status`, `missing qualifier` | Drops `"on the same base"` for rebased PRs; `"on that day"` widens a named-PR-cycle quote; treats 2026-09-18 `Status: design` header as current when body logs a running queue and `merge_queue.rs` exists at pin (only enqueue-on-approval is unimplemented). |
| **R-JY-12** | 12 | L121 | `missing file/line` | Migration sentence (moves webhook/app metadata, not live secrets) lives in `docs/MIGRATION_WEBHOOKS_AND_APPS.md` (L3), not Jeryu portal `README.md`; `"centrally pinned"` is at README table L27 (not L246). |
| **R-DP-01** | 13 | L131 | `missing file/line`, `stale status` | `"declared target"` and `"fitted summaries and schema"` are in `docs/briefs/ceo-brief.md` (L8, L23), not `README.md`; scope `v3.0.0` to the 25 Nov README (`engine/Cargo.toml` and `CHANGELOG.md` read `4.0.1`). |
| **R-DP-03** | 13 | L133 | `overstated scope` | Broadens disclaimer by omitting `"HIPAA"`; restore `"not HIPAA de-identification"` (`README.md` L105; `ceo-brief.md` L11, L56). |
| **R-VX-06** | 18 | L150 | `wrong unit`, `missing file/line` | Expands `TTFB` as `"compute time to first buffer"`; `docs/paper/sections/protocol.tex` defines `TTFB = t_first_pcm - t_request` (first PCM audio arrival). Update text and Path. |
| **R-VX-08** | 18 | L152 | `overstated scope` | `"not yet tested"` infers from absence (`barge_in.rs` notes a 160 ms laptop DAC+room+mic settle); narrow to `"neither benchmark plays audio through a loudspeaker and microphone"`. |
| **S-07** | 10, 13 | L259 | `missing qualifier` | Drops `"independently"` from the metric dictionary warning and omits `"Self-reported selected ledger cohort"`. |
| **S-15** *(part.)* | 10 | L267 | `missing qualifier`, `wrong count` | Non-causal and unknown-stop-time bounds are synced; add `history.csv` exact series figures (`11.8` at `04:17:32Z` → `7.3` at `04:55:28Z`, step at `04:58:09Z` to `97.1`, 332 post-step rows `95.5–97.8`, failure counts `0→2→3→5`) with zero causal gloss and no metric column names. |
| **S-17** | 12 | L269 | `overstated scope` | `501 Not Implemented` answers `POST` release creation only (`GET` returns an empty compatibility list); narrow `"a release request"` to `"a request to create a release"`. |
| **G-AD** *(part.)* | 8–10 | L306–311 | `overstated scope`, `wrong count`, `missing qualifier` | L306: tighten `"before execution"` to `"before worker execution"` (planner uses up to 3 model runs before lint). L308: replace absolute negative on live benchmark with `R-AD-05`'s unimplemented / no-result-file wording. L309: clarify `216/223` is this edition's tally of published rows. L311: note remote-probe Python payloads ship as data (`R-AD-13`) and `single-binary.md` installs 3 executables (`admiralty`, `admiraltyd`, `admiralty-observe`). |

---

## 3. Non-Corrected Ledger Defects, Ripples & `not checkable` Notes

- **5 non-corrected ledger defects:**
  1. §1 **L34:** labels DOPE pin `3808969b45fa` as `3.0.0` (25 Nov README only); `Cargo.toml`/`CHANGELOG.md` read `4.0.1`.
  2. §1 **L35:** labels JSR pin `5b69bf1a9250` as `v5.0.0`; ISR `pins.toml`/`Cargo.toml` pin that exact SHA as `v5.2.0`.
  3. **R-JY-09** (L118): still calls the `R-OT-01` service-account co-user `"an agent"`, contradicting synced `R-OT-01` (L162).
  4. **R-AD-21** (L102): states termination/logging guard declaratively without noting script and log are absent at pin (cf. synced `S-21`).
  5. **G-JK** (L295): says no durable change process exists, overlooking `docs/jeps/JEP-0001-governance-and-rfc-process.md` (`Status: Accepted`) at pin.
- **8 residual cross-section ripples:** `S-03` L255 (from `R-JY-06`); `S-24` L276 (`R-DP-07` 29/33 scope); `G-JY` L319 (workcell omits Firecracker admission; merge queue called design-only); `G-JY` L321 (`R-JY-07`); `G-DP` L328 (`R-DP-07` scope); `G-DP` L329 (omits `"HIPAA"`, from `R-DP-03`); `C-01` L362 (`R-JY-06` design-stage wording); §9 **L415** (acoustic room-latency absence wording, cf. `R-VX-08`).
- **`not checkable` (13 rows — 0 ID-level `✓`):** `R-DP-09` (note 1 of 6 panels is exposed diagnostic actuarial split), `R-VX-09..12` (`R-VX-11` uses `"owner decision"`, `R-VX-12` already has an off-by-default phoneme head; `3.77`/`4.03 ms` unmatched verbatim), `R-OT-04..08` (`R-OT-06` ROC-AUC intervals likely difference vs. baseline — check under `A-21`), `R-EZ-01..03`.
- **Stale `†` bookkeeping (non-blocking):** 14 `confirmed` + 13 `confirmed with correction` ID-level `†` remain in §2, plus inline `†` on 7 `✓` rows (`R-JK-03, R-AD-06, R-JY-07, R-JY-09, R-JY-12, R-DP-03, R-DP-08`). Two minor truncated paths in `evidence/reverification.md` status table: L41 (`b_artifact_manifest.t`) and L129 (`crates/admiralty-harness/p`).
