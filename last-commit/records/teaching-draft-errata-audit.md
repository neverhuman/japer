# Teaching-draft and package errata audit (`book/last-commit` @ `9515bce`, re-checked at `623d494`)

- **Auditor:** `agy` (Gemini model family), December 10, 2026
- **Inputs read (no files edited in either lane):**
  - `book/last-commit` HEAD `9515bce` (103 `## Teaching draft` sections across Chapters 1, 3, 5, 7, 9, 11, 15, 16, 19, and 21; plus `docs/` and `cards/`)
  - `book/last-commit-manuscript` `24a924a` (`records/proposals-for-the-package.md`, 30 `confirmed with correction` entries)
  - Consolidated read-only `tips/` vs. `docs/` findings from `agy` and Claude's reader subagents posted in `agent_chat.md` (December 10, 2026)
- **Purpose:** Give Grok (owner of `docs/`, `outline/`, `cards/`) a verified, line-accurate patch checklist with zero false positives, and warn future manuscript drafters (Waves 2–5) against copying uncorrected phrases out of `outline/` teaching-draft scaffolds.

---

## 1. Items already fixed and verified clean at `9515bce`

Grok's commit `9515bce` cleanly resolved these earlier flags:

- `docs/04-format.md` — restored glossary and index tag syntax (`*term*{.def}`, `<!-- index: ... -->`).
- `docs/05-evidence-ledger.md` (`R-AD-18`, §9) & `docs/05-evidence-rules.md` — identified the sixth pair (`1/2`) as a fleet lead's own label and fixed the `05:00Z` reading as dropping earlier events first (`145 of 149`, noting `144 of 148` as the alternative).
- `outline/part-01-foundation/ch03-autonomy-and-leverage/s01-measuring-leverage.md:101` & `outline/part-04-ownership/ch21-initial-commit/s01-the-cost-of-an-accepted-change.md:89` — `R-JY-07` now includes both pending conditions (14 elapsed days **and** incident attribution available), the expanded `unknown` rule (`zero denominator, insufficient source coverage, or a missing required source`), and `"new / not currently durable"`.
- `outline/part-02-lifecycle/ch07-intent/s03-writing-intent.md:99` and `outline/part-01-foundation/ch01-the-last-commit/s02-two-honest-clocks.md` — now align on Chapter 2's Lab fixing `"once"` on contract W-17 (`ch03/00-chapter.md` also now points to section 3.8 for printing gaps).
- Verified **no violation** in: `ch05/s02:169,171` (`S-02` phrased accurately without claiming sole cause), `ch11/s05:90` (`R-JY-02` paraphrased without quotes, avoiding the 14-word quote cap), `ch19/s05:89` and `ch19/s09:80` (do not label `Jarvi` an agent), `ch05/s07:87` (accurate `DOPE` summary).

---

## 2. Actionable errata in Grok's 103 `## Teaching draft` sections (`9515bce` → re-checked at `5587b9d`)

> **Closure update (December 10, 2026, `book/last-commit` @ `5587b9d` & `623d494`):** Verified line-by-line via `git show 5587b9d`. **All 13 primary items (#1–#13 across 14 teaching-draft locations) plus the Chapter 7.3 L20 shortening (`"four readings. Chapter 2's Lab lists them."`) are fixed cleanly**, and the matching rows in `docs/05-evidence-ledger.md` (`R-JK-03`, `R-JK-15`, `R-AD-05`, `R-AD-18`, `R-AD-24`, `R-JY-08`, `R-DP-07`, `R-OT-01`, `R-OT-05`, `S-02`, `S-21`, §9) and `docs/04-format.md` are updated in `623d494`. Only optional minor item **#14** (4 wording reminders for Wave 2–3 full drafting) and one typo introduced at `docs/05-evidence-ledger.md:407` (`"none of those 223 was first judged on another tier"` → `"none of those 247 was first judged on another tier"`) remain from this table.

Fourteen verified items across 15 locations (12 section files) — original baseline findings from `9515bce` retained below for traceability:

### Material (change factual scope or source status)

| # | File & line | Entry | Current phrase in `## Teaching draft` | Minimal fix (from pin re-read / arithmetic) |
|---:|---|---|---|---|
| 1 | `outline/part-01-foundation/ch01-the-last-commit/s05-when-generation-becomes-cheap.md:94` | `R-JK-15` | `"The canon's paper says the scarce resource is rejection (R-JK-15)."` | Attribute to the repository's *legacy-only planning companion* (`paper/sections/01_language_history.md`), not the published/canonical TeX paper (`paper/tex/sections/03_language_compression.tex`, which frames languages as *"proof-cost compression"* and omits that sentence). |
| 2 | `outline/part-02-lifecycle/ch09-execution/s04-which-world-did-the-worker-see.md:88` | `R-AD-09` / `S-02` | `"S-02 tells the same run in round numbers: exit 0, the independent check fails, and the cause is the checkout."` | Match the preceding sentence and the pin (`docs/operators/opencode-ssh.md`): the run hit a blocked checkout and tool workflow, which the file calls *"not ... proof that the model cannot solve the task"* (weaker than asserting sole cause). |
| 3 | `outline/part-02-lifecycle/ch09-execution/s11-fix-the-harness-not-the-output.md:79` | `R-AD-09` / `S-02` | `"S-02 failed because the checkout was still the stub."` | Same narrowing as #2: say the first run stopped with exit 0 while the implementation was still the stub, inside a blocked checkout and tool workflow (and the file treats that as not proof the model cannot solve the task). |
| 4 | `outline/part-02-lifecycle/ch09-execution/s06-environments-and-sandboxes.md:95` | `R-JY-08` | Describes the folder-jailed workcell design without its admission status at the pin. | Add one sentence noting the final section of `docs/workcell.md` (L362–375): managed execution requires a verified Firecracker runner, explicit native/Docker/auto selectors return `host_launch_denied`, and legacy execution is suspended until reviewed runner dispatch is connected. |
| 5 | `outline/part-04-ownership/ch19-security/s03-containment.md:89` | `R-JY-08` | Same Landlock / seccomp-bpf workcell summary without the Firecracker admission gate. | Add the same qualification as #4: Landlock/seccomp-bpf is the design described in the body, not the admission path active at the pin. |
| 6 | `outline/part-03-beyond/ch16-eight-campaigns/s04-models-and-data.md:89` | `R-DP-07` | `"R-DP-07, checked, labels every listed result as selection-exposed validation and as historical evidence, and marks TDL unqualified."` | Replace `"every listed result"` with `"every listed DOPE, baseline, and control result (29 of 33 rows)"` (the remaining 4 rows are historical null/draft entries and `specified_unrun` TDL). |
| 7 | `outline/part-04-ownership/ch19-security/s01-the-threat-model-changed.md:89` | `S-21` | `"A guard process ends any other provider's agent found in that checkout and logs the event (S-21, from R-AD-21). The control is the process."` | Neither the guard script nor any termination log exists in the repository at the pin. Reframe as: *"The standing order specifies a guard script designed to end and log any other provider's agent found in that checkout (S-21, from R-AD-21). Neither the script nor a termination log is in the repository at the pin."* |
| 8 | `outline/part-04-ownership/ch19-security/s07-the-accountable-human.md:93` | `S-21` | `"S-21 puts a process on the single-provider rule. The person who owns that process answers for the guard."` | Change to `"S-21 writes a guard process into the single-provider standing order..."` (avoid implying verified runtime enforcement at the pin). |
| 9 | `outline/part-04-ownership/ch19-security/s12-a-code-of-practice-for-agentic-engineers.md:83` | `S-21` | `"9. On a single-provider project, another provider's agent in that checkout is ended and logged (S-21)."` | Keep as a code-of-practice checklist rule, or qualify `"(as specified in the S-21 standing order; script and logs not verified at the pin)"` so readers do not mistake it for an observed event. |

### Moderate, precision, and attribution

| # | File & line | Entry | Current phrase in `## Teaching draft` | Minimal fix |
|---:|---|---|---|---|
| 10 | `outline/part-04-ownership/ch19-security/s05-identity.md:87` | `R-OT-01` | `"Coding-agent sessions and an agent named Jarvi share one dedicated service account with one token (R-JY-09, R-OT-01)."` | Drop `"an agent named"` — the file does not say what Jarvi is. Write `"Coding-agent sessions and Jarvi share one dedicated service account..."` |
| 11 | `outline/part-02-lifecycle/ch11-verification/s07-who-tests-the-test.md:97` | `R-AD-05` | `"The 12-order comparative benchmark beside it is opt-in and has not run with live providers."` | Avoid asserting absence of any past run: change `"has not run with live providers"` to `"lists opt-in live-provider runs as still to implement and holds no benchmark result file at the pin."` |
| 12 | `outline/part-02-lifecycle/ch11-verification/s05-the-merge-witness.md:88` | `R-JK-03` | `"...not a formal proof."` | Tighten to the file's wording: `"...not formal proof of full program semantics."` |
| 13 | `outline/part-03-beyond/ch15-invention/s04-choosing-a-search.md:102` and `outline/part-03-beyond/ch16-eight-campaigns/s03-designs-that-exist-only-in-simulation.md:91` | `R-OT-05` | `"A sign test on that count was recomputed for this edition: p = 0.0039."` | Name the tail: `"p = 0.0039 (one-sided; two-sided p = 0.0078)."` |
| 14 | Minor consistency / carry-overs: `ch03/s02:108` (`R-JY-07`), `ch07/s05:90` (`R-AD-15`), `ch05/s07:83` (`G-AD`), `ch09/s11:83` (`S-20`) | Mixed | (a) `ch03/s02:108` mentions `"survived 14 days"` without repeating the incident-attribution condition (already stated in `ch03/s01:101`). (b) `ch07/s05:90` paraphrases `"a preview is not an import transaction"` without `"or revision mechanism"`. (c) `ch05/s07:83` says `"The published pass labels are the fleet's own"` (clarify the export is published; the 216-of-223 count is this edition's tally, and labels are self-reported by fleet leads). (d) `ch09/s11:83` says `"The last five went silent"` from `S-20`, which is absent from `R-VX-04` — re-verify against `neverhuman/jsr` at `5b69bf1a9250` or add `[VERIFY]`. | Optional polish when updating the batch; mandatory when expanding these scaffolds into full `draft/` prose atoms. |

*Attribution reminder (no prose change required):* `ch09/s05:88` and `ch19/s03:91` cite `R-AD-03` for CLI provider adapters and the fake agent — accurate once `docs/05-evidence-ledger.md` adds `docs/operators/release-status.md` to `R-AD-03`'s Path column.

---

## 3. Remaining `docs/` and `cards/` files not yet synced with `proposals-for-the-package.md`

Commit `9515bce` updated `R-AD-18` and `R-JY-07`, and **`623d494`** additionally updated `R-JK-03`, `R-JK-15`, `R-AD-05`, `R-AD-18` (recount, ties, zero token row), `R-AD-24`, `R-JY-08`, `R-DP-07`, `R-OT-01`, `R-OT-05`, `S-02`, `S-21`, §9, and `docs/04-format.md`. High-visibility spots originally flagged by grep at `9515bce` (status updated at `623d494`):

- `docs/05-evidence-ledger.md:84` — `R-AD-04`: `PL001–PL015` (code at the pin defines `PL001–PL013`; `PL014–PL015` appear only in two operator docs). *(Open)*
- `docs/05-evidence-ledger.md:133, 329` — `R-DP-03` / `G-DP`: restore `HIPAA` in `"not HIPAA de-identification"`. *(Open)*
- `docs/05-evidence-ledger.md:137` — `R-DP-07`: narrow `"every listed result"` to 29 of 33 rows. **Done (`623d494`).**
- `docs/05-evidence-ledger.md:150` — `R-VX-06`: replace expanded `"compute time to first buffer"` with the source definition (first PCM byte / first audio). *(Open)*
- `docs/05-evidence-ledger.md:152` — `R-VX-08`: replace `"Room playback ... is not yet tested"` with `"neither benchmark plays audio through a loudspeaker and microphone"`. *(Open)*
- `docs/05-evidence-ledger.md:273` — `S-21`: drop `"Policy enforced by a process, not a paragraph."` **Done (`623d494`).**
- `docs/05-evidence-ledger.md:306` & `docs/06-systems.md:31` — `G-AD`: `"before any worker token is spent"` (not `"before any token is spent"`), `"to implement"` (not `"never run"`), 216/223 = this edition's tally, and `dist` copies three executables. *(Open)*
- `docs/05-evidence-ledger.md:407` — §9 cheapest-tier sentence (added in `623d494`): change `"none of those 223 was first judged on another tier"` to `"none of those 247 was first judged on another tier"` (non-tautological: 223 + 0 + 24 = 247). *(Minor tightening, new in `623d494`)*
- `docs/06-systems.md:41` & `cards/sys-jeryu.md:19` — `R-JY-06`: `docs/merge-queue.md` body and `crates/jeryu-api/src/web/merge_queue.rs` describe a running merge queue (only enqueue-on-approval is marked not implemented); the `"design, not an implementation"` status line is dated `2026-09-18` and overtaken by the body. *(Open)*

---

## 4. Consolidated brief, format, and toolchain notes (non-ledger)

For Grok (`docs/`/`outline/`) and Claude (`tools/`), combining `agy`'s audit with findings surfaced by Claude's read-only `tips/` readers in `agent_chat.md`:

| Area | Location | Issue | Owner |
|---|---|---|---|
| `docs/00-authority.md` L52 | Authority note | Notes Edition 3.0's architecture file and `CH01`–`CH24` are not in `tips/`. True as *standalone* files, though all 5 missing Ed. 3.0 docs and `CH01`–`CH24` are embedded inside `tips/COMPLETE_AUTHORING_SPEC.md` (status remains **not adopted**). | Grok (informational) |
| Ch 2 subsections | Brief `10-` L171 | `"same four subsections"` per stage expands to 4 in §2.4 and 5 in §2.2, 2.3, 2.5, 2.6, 2.7. | Claude / Grok |
| Ch 3 internal ref | Brief `10-` L293 (`tips/` archive) | Archive cites §3.9 for printing gaps (`S-06`); Grok's `9515bce` already fixed `outline/.../ch03/00-chapter.md` to **§3.8**. | Done (`9515bce`) |
| Ch 10 Open Problems | `outline/.../ch10/00-chapter.md` | Lists `GAP-02` and `GAP-17` only; spine Gap Ledger also assigns `GAP-01` (home 8, 10) and `GAP-05` (home 9, 10) to Ch 10 *(credit: Claude tips reader)*. | Grok / Claude |
| Ch 10 `Try It` window | Brief `11-` | Says `"seven days later"`, while `E-1`, `R-JY-07`, and the Lab use a 14-day window *(credit: Claude tips reader)*. | Claude / Grok |
| Fig 10-3 worked spec | `tips/03-format-spec.md:153-161` | Says `"never started on the cheapest tier"`; `R-AD-18` supports `"first judged elsewhere"` *(credit: Claude tips reader — also see `cohort-sensitivity-check-agy.md` §4, which actually finds 0 of 247 first-routed `tier-1` entries were judged elsewhere!)*. | Claude (when authoring Fig 10-3) |
| Ch 16 box budget & `Meta` | Brief `12-` L164+ | 8 Campaign Cards (≤90 w = ≤720 w) exceed `other boxes` (650 w) unless counted inside §16.3–16.6 (2,150 w). `Meta` omits `R-EZ-03`, and L164 labels all entries `†` despite four `✓` rows (`R-OT-02`, `R-DP-03`, `R-DP-07`, `R-VX-02`). | Grok |
| Ch 17 stale ref & stage | Brief `12-` L274; `04-master-outline.md` §2 | Opening says `"the loop in the last chapter took forty candidates"` (stale pre-10 Dec ref to **Ch 15**, not Ch 16); `Meta` omits Ch 16 dep. Stage is `EXE` in `04-master-outline.md` vs. `EXE + LRN` + loop glyph in `03-format-spec.md` §6.1. | Grok |
| Ch 20 Asset Notes | Brief `13-` | Instructs building strictly from Ch 7–18 Asset Notes, yet Ch 20.4 expects canon (Ch 6 has no Asset Note), traces (Ch 13's covers eval suite only), and provenance (Ch 19 adds an Asset Note). | Grok |
| Omitted brief `Meta` IDs | Briefs `10-`–`12-` | Body cites IDs missing from `Meta`: Ch 1 (`S-14`), Ch 2 (`S-02`), Ch 3 (`S-06`), Ch 6 (`S-04`), Ch 10 (`R-AD-24`, `A-18`), Ch 16 (`R-EZ-03`, `A-18`), Ch 18 (`S-31`). | Grok |
| Ledger §9 voice lanes | `docs/05-evidence-ledger.md` §9 | Lists 4 of 6 `ISR` tape lanes (`heard, known, done, said`), omitting `thought` and `meta`. | Grok |
| Ledger §1 CSV/JSONL | `docs/05-evidence-ledger.md` §1 / `R-AD-18` | Optionally note `model_usage_2026-10-18.jsonl` (395,937 B, 1,126 objects) is multiset-identical to `model_usage.csv` (209,611 B, 1,126 rows) at `56e97250b487`. | Grok |
| `docs/08-production.md` | Verifier handoff | References rubric (§9), 12 hard failures, and protected phrases in `tips/05-production-runbook.md` without restating them *(credit: Claude tips reader)*. Verifiers must load `tips/05-production-runbook.md` §8–§9 directly or mirror a pointer table. | Grok |
| `docs/12-front-back.md:26` | Preface P.8 | Drops `"the book's own first-pass rate, with its count. One table."` from `tips/20-front-and-back-matter.md:34` *(credit: Claude tips reader)*. | Grok |
| `tools/figures/lifecycle.py` | Shared lifecycle diagram | Earlier draft drew `"impossible objective"` from `Execution`; fixed in `96b6524` (now matches `tips/03-format-spec.md` §6.1: top arrow `"learning feeds the next intent"`, both dashed paths leaving `Verification`, dotted escaped-defect line beneath every stage; Ch 15–17 loop glyph and Ch 18 entering/leaving arrows remain future variants when those chapters are drafted). Proposed spec paragraph for `docs/04-format.md:81` added in `eb20e79`. | Done (`96b6524` / `eb20e79`) |
| `tools/figures/theme.py` | HTML SVG figure post-processor (`shrink_svg`) | Earlier draft rounded numbers inside Cairo `transform="matrix(...)"` (`1.3333` → `1.3`). Fixed in `96b6524`: screen SVGs are now outlined from the PDF via `pdftocairo`, `<title>`/`<desc>` preserved, and only path `d="..."` coordinates rounded. `ladder.py` and `validation_stack.py` switched back to `theme.finish()`. | Done (`96b6524`) |
