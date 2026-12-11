# Wave 2 Chapter Plans (Ch 3–7) — Independent Cross-Family Reviews (`agy` / Gemini)

- **Target revision:** `c970b4d` (`book/last-commit-manuscript`, `last-commit/records/ch0{3..7}.plan.md`)
- **Review date:** 2026-12-11 UTC
- **Reviewer family:** `agy` / Gemini (five independent clean-context reviewers run in parallel, one per chapter)

## Summary Table

| Ch | Title | Verdict | High | Medium | Low | Top blocker / action |
|---:|---|---|---:|---:|---:|---|
| 3 | Autonomy and Leverage | **HOLD** | 4 | 5 | 2 | `X-06` scope/under-elicitation & forbidden `"lag"`; `GAP-17` retired phrasing & wrong `E-1` closure (must be `B-02`); uncommitted `L-15..L-18`, `s06:35`, `ladder.py` updates; Gap Ledger blank-cell overstatement (`L383, L391`) |
| 4 | Trained on the Wrong Thing | **HOLD** | 3 | 6 | 4 | `R-AD-19` drops credit unit/Standard speed/equal-tokens basis & calls credits `"cost"`/`"priced"`; `X-06` undated, omits TH1.1/TH2, keeps stale `31 of 34`; Dec 11 default tokens `D-30`/`D-21`/`D-06` unpropagated & `D-21` site ambiguous |
| 5 | Designing Good Agentic Architecture | **READY WITH MINOR EDITS** | 2 | 5 | 2 | `D-06` word budget omits `5.7.2` s2 (`24 w`); `R-VX-07` contradiction across `:154–156, :277, :604` *(note: `osmani-agentic-eng` subtitle ask `#114` flagged in Medium #6 is already resolved on `book/last-commit-agy` at `06912fc`)* |
| 6 | The Canonical Codebase | **READY WITH MINOR EDITS** | 2 | 4 | 2 | Mandatory outline heading `s02:56` leaks `"characterized"` before 6.9.3 credits Feathers; conflicting token addenda (`:807` drops `[A-18]` & `[DECISION: D-30]`, `:798` references nonexistent token table) |
| 7 | Intent | **READY WITH MINOR EDITS** | 1 | 6 | 4 | Internal `§12` contradiction (`:845` `"No D-21."` vs `:879` requiring `D-21`/`D-06`/`D-12`); also note `records/author-queue.md:34` Failure File mismatch (describes Ch 11's topic) |

**Totals across Wave 2 (Ch 3–7):** `12 High · 26 Medium · 14 Low`.

---

## Chapter 3

# Wave 2 Plan Review — Chapter 3 (`ch03-autonomy-and-leverage`) @ `c970b4d`

**Verdict:** `HOLD` — **4 High · 5 Medium · 2 Low**
*(Scope note: structural plan, arithmetic, budgets, and Ch 2 boundary discipline are strong. Hold is for 4 pre-drafting evidence/contract blockers at `c970b4d` plus syncing stale body copy-blocks against Section 12. `last-commit/records/ch03.evidence.md` is not committed at `c970b4d`, so rows were checked against `docs/05-evidence-ledger.md`, `evidence/reverification.md`, `evidence/ledger-additions.md`, and `records/wave2-research.md`.)*

## High

1. **`X-06` (METR) scope leak, missing under-elicitation caveat, and forbidden `"lag"`** (`records/ch03.plan.md:329, 332, 531, 748`; `records/wave2-research.md:147, 161, 578`; `records/gap-lines.md:16`).
   - Drafted 3.6.1 block (`L329`) drops *"METR's own tasks"* (required by Lead decision 24, `L748`), generalizing to *"where a task offers no clear empirical feedback on its choices."*
   - Both `L329` and decision 24 (`L748`) omit the Ch 4 checker's qualifier (`wave2-research.md:147, 161`) that the finding covers only METR's own hard-to-verify/judgment tasks (TH2: 4 families, 5 tasks) and section 3.B.2's caveat that models are *"somewhat likely ... underelicited on these kinds of problems."*
   - `L332` retains the withdrawn lifecycle-cost / *"level, not pace"* text rescinded by `L748`.
   - Conditional Additional Resources line (`L531`) reads *"where agents' judgment appears to lag"* — `"lag"` is disallowed by `gap-lines.md:16` (reads as pace, unsettled by METR per `wave2-research.md:578`).
   - **Smallest fix:** Update `L329` to scope to METR's own tasks requiring choices without clear empirical feedback and add that METR considers models somewhat likely to be under-elicited on them; strip the withdrawn lifecycle-cost / `"level, not pace"` lines from `L332`; change `L531` to *"...where agents appear to show worse judgment than human experts on METR's tasks without clear empirical feedback."* Keep `X-06` omitted until `s06:8` lists it and `docs/05-evidence-ledger.md:217` is corrected (`decision-log.md:51`).

2. **`GAP-17` prints retired absence phrasing and wrong `E-1` closure** (`records/ch03.plan.md:386, 407, 506, 605, 775`; `records/gap-lines.md:30`; `records/decision-log.md:60`; `docs/07-experiments.md:15`).
   - `L386` (3.8.1: *"no shared measure of leverage"*), `L407` (3.9.1: *"not yet a shared measure either"*), `L506` (Open Problems: *"The lack of a shared measure of leverage"*), and absence table `L605` all keep the unscoped across-teams absence phrase retired by `gap-lines.md:30`.
   - Both `L386` and `L506` still claim running **`E-1` with tokens recorded** closes `GAP-17`, contradicting `gap-lines.md:30` and decision 30 (`L775`), which set **`B-02`** as closure — and contradicting `ch03.plan.md:427` itself (`E-1` records no hours of attention, per `docs/07-experiments.md:15`).
   - **Smallest fix:** Rewrite `L386` and `L506` in place to print *"Measuring leverage and cost per validated outcome"* (`gap-lines.md:30`), closing on **B-02** (joins including measured tokens and human touch; drop `E-1` as closure, and do not equate `human touch` with attention hours before owner ask `#147`). Rewrite `L407` to state that the book keeps measuring leverage and cost per validated outcome open in the Gap Ledger as `GAP-17`; refresh `L605` and have `L775` cite `L407` and `L506`.

3. **Uncommitted upstream drafting gates at `c970b4d`** (`records/ch03.plan.md:130, 564, 615-619, 626, 726-727, 732`).
   - Lineage rows `L-15`–`L-18` (and bib keys `amdahl1967`, `graicunas1937`, `parasuraman2000`, `paulk1993`; plus reserve `L-19`/`sheridan1978`) are absent from `evidence/ledger-additions.md` (ends at `L-14`) and `evidence/references.yaml`; `L-15`/`L-16` block 3.3 under L09/L10. Ensure `amdahl1967` records publisher *Thompson Book Co., Washington, D.C.* (`wave2-research.md:23`), not ACM Press.
   - `outline/part-01-foundation/ch03-autonomy-and-leverage/s06-where-the-ladder-breaks.md:35` still carries `"Where six zeros are real today"`, triggering decision 8's stop-and-ask gate (`L732`). Both `s06:8` and `s08:8` remain `evidence: []` (gating `X-06` and `R-AD-12` under decision 2, `L726`).
   - `tools/figures/ladder.py` (reused as Fig. 3-3) still emits `"1Mx"` (`L180`, violates `D-26`), lacks `"what the human still validates"` (`00-chapter.md:66`; decision 3 `L727`), prints `"Removes reading diffs"` (`L43`) instead of `spine:105`'s `"Human review of every change"`, drops `"Mechanisms exist;"` on `10,000x` (`L43`, diverging from 3.6.3 `L348`), and has no Dec 10, 2026 data date (`L130`).
   - **Smallest fix:** Merge `L-15`–`L-18` + bib keys, land the `s06:35` retitle, and regenerate `figures/shared/ladder.*` via `tools/figures/ladder.py` (updating its spec/alt text to match) before launching the drafter; commit or confirm generation of `records/ch03.evidence.md`.

4. **Factual overstatement of the Gap Ledger table** (`records/ch03.plan.md:383, 391` vs `docs/02-spine.md:258-277`).
   - `L383` plans *"Twenty gaps, each with its evidence, blocker, and chapters"* (`<!-- spine -->`), but 6 of 20 rows in `docs/02-spine.md:258-277` have blank Blocker cells (`GAP-03`, `GAP-07`, `GAP-09`, `GAP-13`, `GAP-14`, `GAP-15`) and `GAP-12` has a blank Evidence cell. `L391` similarly states *"when evidence answers its blocker."*
   - **Smallest fix:** Reword `L383` to *"Twenty gaps, tabled with their stage, home chapters, evidence where recorded, and blocker where assigned"* and `L391` to *"answers its blocker or closure condition."*

## Medium

5. **Token-placement drift and ambiguities vs. `decision-log.md:48, 54, 59`** (`records/ch03.plan.md:100, 109, 111, 175, 321, 468, 579, 709, 744, 752, 774`).
   - Opening sentence 1 (`L100`) lacks the three required inline tokens `[DECISION: D-30]`, `[DECISION: D-06]`, and `[A-18]` before its full stop; `L109` and `L709` still instruct *"No `[A-18]` here"*; checklist `L579` omits `D-30`, says `D-06` takes none, omits `D-21`, and lists `[A-18]` only on Additional Resources.
   - Decision 29 (`L774`) says `"[DECISION: D-21] in the first sentence that names W-17 or opens the Lab box"`, which risks misplacement in the Lab (`3.7`, `L468`) instead of **`3.6.1` (`L321`)**, the actual first sentence naming `W-17` in reading order.
   - `L774` should also note: (a) omit `[DECISION: D-12]` if `"undercurrent"` stays solely inside `3.1.1`'s inline note (`L175`), since `decision-log.md:59` forbids tokens on notes; (b) under the plain opening fallback (`L111`), `[DECISION: D-06]` and `[A-18]` move to `3.1.1`'s first `R-JY-07` sentence (`L172`), while `[DECISION: D-30]` stays in opening sentence 1.
   - **Smallest fix:** Insert the tokens directly into `L100` and `L321`, update `L579` (and remove the stale notes at `L109, 709`), and add the two-line clarification to `L111` and `L774`.

6. **Shared `validation_stack.py` alt text strips spine evidence qualifiers** (`records/ch03.plan.md:134, 348`; `tools/figures/validation_stack.py:54-55`; `figures/shared/validation-stack.spec.md:10`; `docs/02-spine.md:102-103`).
   - `L134` copies `figures/shared/validation-stack.*` *"keeping the shared elements and alt text"*, yet lines 54–55 call 10x Assistance and 100x Delegation bare `evidence` — omitting `"mixed"` (`spine:102`) and `"on verifiable work"` (`spine:103`), contradicting Ch 3's own 3.6.3 rule (`L348`).
   - **Smallest fix:** Add a generator request on `tools/figures/validation_stack.py:54-55` to read `evidence, mixed` and `evidence on verifiable work` (matching `spine:102-103`).

7. **Stale body directives overriding/clashing with Section 12** (`records/ch03.plan.md:3, 130, 207, 278, 389, 417, 449, 477, 479, 531, 535, 596, 620`).
   - **3.4 order:** `L130, 278, 417` place the opening paragraph *before* the Thesis box, clashing with decision 9 (`L733`: Thesis -> paragraph -> Fig. 3-3, per `00-chapter.md:51`). Also clarify that decision 9's *"A rung the box names points to Figure 3-3"* is satisfied by `L281` directly below rather than altering the spine's `Evidence today` row (`L422`).
   - **3.2.2 eligibility list:** `L207` and `L535` still direct a forward note to Ch 21 pilot classes; decision 25 (`L749`) drops it and promises nothing forward.
   - **`R-AD-12`:** `L449, 531, 596` retain `R-AD-12` as an option in Run the Numbers (and `L596` miscounts its 9-word quote as 8); decision 10 (`L734`) confines it to 3.8.1 only. In `L389`/`L531`, align with `evidence/reverification.md:321-322` (*"component candidate"* that *"always leaves its savings claim false"*), and give the reference harness its spine name + role at first mention if `L389` prints (`ch02.handoff.md:256`).
   - **Other stale text:** `L477, 479` leave the Lab judge conditional (decision 22 `L746` fixes **product owner**; 4 filled, 8 unknown); `L3` still says drafting awaits answers to Section 10; `L620` allows `L-19` swap-in if `L-18`/`L-03` drops, contradicting `L771`'s OCR-only unticked status (*"nothing prints from it"*).
   - **Smallest fix:** Inline-patch those lines to mirror Section 12 so the drafter cannot copy superseded blocks.

8. **Amdahl `1/h` independence caveat and Figure 3-2 `y`-axis clipping** (`records/ch03.plan.md:127, 240-250, 291`).
   - `L250` warns that `h` moves only if *"cheaper work invites more orders or harder ones"*, missing that automation and parallelism themselves can *add* human work (contract writing, check upkeep, triage of retries/failures — `h` is not static or independent of the rung/stream count) and that the bound holds the validated-outcome quality bar fixed (`D-15` statistician check). Similarly, `L291`'s 54-min removal -> ceiling `100` omits assuming the replacement check adds zero human minutes.
   - In Figure 3-2 (`L127`), with log `y` starting at `1`, `1/(h + o)` for `h = 1, o = 0.1` equals `0.91 < 1` and clips below the axis.
   - **Smallest fix:** Add one clause to `L250` (holding the quality bar fixed, and noting added spec/verification/supervision work raises `h` rather than staying fixed below `T`) plus a brief parenthetical in `L291` (*"assuming the replacement check adds none"*); start Figure 3-2's `y`-axis slightly below `0.9` or restrict/annotate plotted curves to `1/(h + o) >= 1`.

9. **Minor evidence-scope tightening on `L-03` and `R-JY-07`** (`records/ch03.plan.md:172, 404, 747`; `evidence/ledger-additions.md:13`; `docs/05-evidence-ledger.md:116`; `evidence/reverification.md:449-450`).
   - `L404` (*"Delivery measures rest on a published program of survey research"*) over-generalizes to *all* delivery measures.
   - `L172` (`R-JY-07`) correctly prints both pending conditions and the tile durability gap (and decision 23 `L747` properly holds the unmeasured human-minutes tile pending a ledger edit), but *"marks new or not currently durable"* slightly compresses `ledger:116`'s *"marks New, calls a new source, or calls not currently durable."*
   - **Smallest fix:** Change `L404` to *"One widely used set of delivery measures rests on..."*; match `ledger:116`'s wording in `L172` (*"marks or describes as new or not currently durable"*). Keep the 12 `unknown` tiles unstated as values (`reverification.md:450`).

## Low

10. **Pin-page locators and reprint-year cue on quotes** (`records/ch03.plan.md:267, 370`; `records/wave2-research.md:27, 69, 88`). Add `, p. 184` to `[@graicunas1937]` and write *"published in 1933 and reprinted in 1937"* so body and footnote years align; add `, p. 25` to `[@paulk1993]` (11-word verbatim quote matches `wave2-research.md:87`). Note minor traceability lag: `wave2-research.md:27` still records NTRL as lacking a PDF and initials-only for `L-19`, superseded by the row check in `L771` (`c92e0e7`).
11. **Minor repetition & trace formatting** (`records/ch03.plan.md:391, 407, 409`). 3.9.2's month test (`L409`) nearly repeats 3.9.1's (`L407`); focus 3.9.2's MT on rejecting a single index and pricing the next bottleneck. In `L391`, `<!-- E-1 E-10 -->` uses range endpoints only; list all ten IDs if downstream trace auditing parses individual tokens.

## Checks passed

- **Print-once cohort rule (`docs/02-spine.md:175`):** Zero occurrences of the Ch 10.6 cohort sentence/count/rate; `3.2.5:224` points to Ch 10 with `[A-01]` and `[DECISION: D-24]`.
- **`T-10` verbatim & `"1Mx"` rule (`docs/02-spine.md:173`, `D-26`, `D-34`):** `L420` matches `T-10` verbatim after `"I believe"` with no token on the thesis line; unverified evaluation count dropped (`L427, 731`); `"1Mx"` absent from drafted prose.
- **Word & box budgets (`records/ch03.budgets.json`, `00-chapter.md:78-94`, `docs/04-format.md:48-59`):** Moved ceilings sum to `4,860`, all within ±20% (`3.7` exactly `+20%`, `3.3` `+18%`); planned total `5,600` (91.8% of `6,100`), sum of caps `6,092 ≤ 6,100`; every section plans 87.1%–95.8% of its moved ceiling (`≥25` w slack). All five boxes fit limits, `Try It` sits last before closers, and Failure File is validly omitted with `[SCENE NEEDED]` (`3.7.2`).
- **Exhibits count (`docs/04-format.md:71, 87`):** 4 figures (in 4–6 range) + 1 twelve-row table (at max 12, caption above), covering all 5 brief exhibits.
- **`{.def}` rules & Ch 2 continuity (`decision-log.md:47`, `ch02.handoff.md:77-116, 273-288`):** 6 spine definitions/frames match verbatim (with serial commas); `validated outcome` (`L170`) uses a colon lead-in avoiding Ch 2's L20 run; `observation window` (`L83, 217`) stays unmarked; 4 non-spine book terms marked once; zero Ch 2 re-teaching or quoted-fragment reuse; zero internal 8-word duplicates across drafted code blocks.
- **Arithmetic & credit hygiene:** `3.1.3`, `3.1.5` (500 person-years), `3.2.5`, `3.4.2` (including the `>1/10` bottleneck condition), `Run the Numbers` (40 = 34+2+4; 19×/4×/3.4× vs 0.1/h), and Gap Ledger home count (3 of 20 start in Ch 3: `GAP-03`, `GAP-14`, `GAP-17`) are accurate. Drafted quotations are verbatim and ≤14 words, one per source (3, 4, 11 w); `L-15` credits Amdahl's argument (not formula), `L-16` avoids Graicunas's limits and `"span of control"` coinage, `L-17` cites `parasuraman2000` only for its own framework, and `L-18` retains Paulk's allowance.

---

## Chapter 4

# Chapter 4 Wave 2 Plan Review (`c970b4d`, independent cross-family / Gemini)

**Verdict:** `HOLD` *(targeted plan-sync only; architecture, non-Ch-2 examples, and pacing are strong — no structural rework)*  
**Counts:** **3 High · 6 Medium · 4 Low**

*Scope:* Read strictly via `git show c970b4d:...`. Note: `records/ch04.evidence.md` is not committed at `c970b4d`. Bare line citations below refer to `last-commit/records/ch04.plan.md`.

## High

1. **`R-AD-19` drops unit/speed basis and equal-tokens caveat, and labels credit proxies "cost" / "priced"** (`:177, :185, :187, :191–192, :316`; stale errata `:837`; cf. `docs/05-evidence-ledger.md:100`, `evidence/reverification.md:365–366`, `records/decision-log.md:32`).  
   Only the internal data note (`:179`) states the table basis (`credits per million tokens at Standard speed`, output column `12.5 / 250 / 1,250`, ratios `1 : 20 : 100`). The visible axis (`:185`), caption (`:191`), alt text (`:192`), and 4.1.3 text (`:316`) omit `credits per million tokens at Standard speed`, omit the **equal-output-tokens** caveat (rate ratios are not per-task cost ratios when input tokens, output length, or retries differ), omit `"for routing"` and `"credits, not dollars"` in footer line 1 (`:187`), and call the proxy `"relative cost"` (`:316`) and `"priced them"` (`:192`). Also, `:837` backwards-faults `docs/05-evidence-ledger.md:100` for reading `"per 1M tokens"` — row 100 already matches the re-read basis at `c970b4d`.  
   *Smallest fix:* Set the axis title (`:185`) to `"output-column credit rate relative to cheapest rung (per 1M tokens, Standard speed; equal output tokens)"`; change `"relative cost"` (`:316`) to `"relative output-column credit rates"` and `"priced them"` (`:192`) to `"listed them in credits per million tokens at Standard speed (equal output tokens)"`; add the basis + equal-tokens qualifier to caption (`:191`) and `"for routing (credits, not dollars)"` to footer (`:187`); fix `:837` to flag only the vendor/product names in row 100.

2. **`X-06` (METR) beat in 4.6.3 is undated, omits suite names, and keeps the unpropagated `31 of 34` count** (`:623, :834, :891, :944, :984` vs. §12 item 3 `:1056`; cf. `records/wave2-research.md:21, :147, :168, :172`, `00-chapter.md:115`).  
   On the recommended path (`s06` listing `X-06`), `:623` prints `"METR ... reports that on its combined suites the 50% time horizon has been doubling roughly every 3.61 months ... 31 of its 34 new tasks are researchers' estimates"`. That leaves a perishable capability trend undated in present-perfect tense, omits the **TH1.1 and TH2** suite names, and omits §12 item 3's denominator/basis correction (`:1056`: 36 new tasks, 34 with `(score, time)` points, 31 from researcher estimates and 3 from human baselines). Also, if `:1090` is reused to write the ledger correction, tighten its cost-subset line to match `wave2-research.md:21, :147`: `"appear to be improving at similar rates"` on tasks costlier to turn into RL training environments, over a restricted range, with METR `"uncertain about the relative growth rates"` (and TH2 has 4 judgment families, 5 tasks).  
   *Smallest fix:* Anchor `:623` to `"In November 2026, METR reported that on its combined TH1.1 and TH2 task suites..."` and revise the count sentence to `"of its 36 new tasks, 34 have (score, time) points, 31 from researchers' estimates (which it calls 'quite speculative') and 3 from human baselines"`; sync `:834, :891, :944, :984` and append the checker's uncertainty/task-count note to `:1090`.

3. **Dec 11 default tokens (`D-30`, `D-21`, `D-06`) not propagated into token table, drafts, or fallback — and `D-21`'s site is ambiguous** (`:139, :193, :287, :316, :320, :707, :713, :864–874` vs. `:1102–1103`, `records/decision-log.md:54, :59`).  
   Line `:1102` says `"The token table gains the row"`, yet `:864–874` omits `[DECISION: D-30]`, `[DECISION: D-21]`, and `[DECISION: D-06]`, and the drafted sentences omit them too. Line `:1103` also leaves `[DECISION: D-21]` as `"names W-17 or opens the Lab box"`, risking late placement in the Lab box (`:695`, after 4.2) instead of the actual first sentence naming W-17 in **4.1.1** (`:287`). Separately, at `c970b4d`, `tools/manuscript_lib.py`'s `plain()` still counts each `[DECISION: D-nn]` as **2 words** (and `[A-18]` as **1**), adding +4 words to `4.1` (against `ch04.budgets.json`'s `605`) and pushing Thesis box body to **150/150** under the 4.1.3 fallback (`147 + [A-18] + [DECISION: D-06]`) until token-stripping merges.  
   *Smallest fix:* Add all three rows to `:864–874` and place each inline before the full stop: `[DECISION: D-30]` in opening sentence 1 (`:139`), `[DECISION: D-21]` pinned unambiguously to 4.1.1's first W-17 sentence (`:287`), and `[DECISION: D-06]` in 4.1.3 sentence 1 (`:316`, moving to Thesis box sentence 2 `:707` under the Figure 4-2 fallback at `:193, :320, :713`). Reserve 4 words in `4.1` if drafting precedes token-stripping.

## Medium

4. **Unscoped existential absence claim in Thesis box (plus corpus-contents guard in 4.3.3)** (`:707, :454` vs. `records/decision-log.md:43, :60`, `:285`, `:1075`).  
   Unlike Open Problems (`:775`, properly in the ruled form), Thesis box `:707` prints `"There is no controlled result."`, reading as a global absence rather than scoping to this evidence. Also, 4.3.3's load-bearing claim (`:454`) says `"and the corpus carries only the first"` — if echoed into prose, it makes an unsupported corpus-contents claim contradicting `:285` and item 22 (`:1075`) and will date against documented RL/execution-feedback pipelines.  
   *Smallest fix:* Change `:707` to `"It includes no controlled result."` (same 5 words; Thesis body stays 147). Reword `:454` to `"a saved file carries only the code, not a protected check's verdict."`

5. **`S-02` Failure File multi-change boundary, 4.3.4 over-mapping, and tool-name `A-18` queue item** (`:729, :461, :970, :987` vs. `records/decision-log.md:22, :46`, `evidence/reverification.md:302–303`, `records/ch02.handoff.md:244`).  
   Sentence 2 of `:729` avoids blaming the checkout alone (listing the three additions `"together"`), but calling them `"the fix changed the setup"` leaves `"no single cause is isolated"` only in planner commentary (`:733, :1069`). In 4.3.4 (`:461`), pointing to the Failure File as `"a recorded case of the second symptom"` (`"Approvals and credentials that assume a person at a screen"`) over-reads `R-AD-09` (no credentials appear in the re-read, and the refused external read's purpose must stay unstated). Also, the `R-AD-09` citation entry in `evidence/references.yaml` carries a coding tool's name in its filename; per item 4 (`:1057`) / `decision-log.md:46`, Ch 4's print must be queued on `A-18`.  
   *Smallest fix:* In `:729`, change `"and the fix changed the setup rather than the model: the owner added..."` to `"and no single cause was isolated: the owner changed the setup rather than the model, adding..."`; in `:461`, narrow to `"a recorded case of a permission block alongside missing checkout setup"`; add Ch 4's `R-AD-09` citation note to the `A-18` author-queue bullets (`:970, :987`).

6. **Other stale plan-body instructions superseded by Section 12** (`:102, :374, :614, :624, :855, :868, :874, :918, :967, :1067`).  
   Five §12 rulings are contradicted above: (a) **4.6.3 fallback** (`:624`) drops Sutton's `"seem to scale"` hedge and `[@sutton2019]` (`:1096, :1100`); (b) **4.2.3** (`:374, :855, :918`) still claims Ch 7 keeps `L-26`'s 12-word specification-gaming quote, reversed by `:1084, :1089` (Ch 4 is the home and may quote it after re-opening the post; Ch 7 points back); (c) **§3** (`:102`) sets drafting-order marking for `*time horizon*{.def}`, reversed by book-wide item 9 (`:1062`: reading order; leave unmarked for 1.8); (d) **item 14** (`:1067, :967`) clears Figure 4-4 for drawing at drafting open, contradicting item 1 (`:1054, :225`), which gates Figure 4-4's remedy order on `A-19`; (e) **4.6.2** (`:614`) and token table (`:868, :874`) still treat `X-16` / `[DECISION: D-19]` / `[VERIFY]` as pending call 4, though item 4 (`:1057`) ruled `X-16` out.  
   *Smallest fix:* Hedge `:624` without adding a second quote from `sutton2019` (keeping L19's one-quote-per-source cap with `:601`: e.g., `"the two methods Sutton describes as seeming to scale [@sutton2019]"`); sync `:374, :855, :918` to `:1084, :1089`, `:102` to `:1062`, `:967, :1067` to hold Figure 4-4 with Figure 4-3 for `A-19`, and remove open-call conditional `X-16`/`D-19`/`[VERIFY]` instructions from `:614, :868, :874`.

7. **Cross-chapter bare-heading references violate `docs/04-format.md:91`** (`:530, :661`).  
   Instructing the drafter to reference other chapters' sections (`13.9.5`, `14.3.1`, `13.7.3`) `"by section heading only, never by running-text chapter number"` to stay under L04's 5-reference cap contradicts `"A section reference names the section and the chapter"` and strands print readers.  
   *Smallest fix:* Drop both bare-heading pointers (4.4.3's heading already names Chapters 13 and 14; 4.7.1 already points to Chapter 13).

8. **`T-01` / diagram-caption / thesis-adjacent advice tightening** (`:231, :468, :509, :533` vs. `docs/04-format.md:73`, `docs/02-spine.md:59`, `records/decision-log.md:60`).  
   Figure 4-4's caption (`:231`) states `"from cheapest to change and easiest to undo"` without its diagram note's `"ordered by reasoning"` qualifier (`docs/04-format.md:73`: diagram captions make no claim). In 4.4.2 (`:509`), `"are narrowed by a platform"` reads indicatively — draft modally (`"would be narrowed"` / `"targets"`) and note the forge remedy has no dedicated Ch 4 experiment (unlike E-3/E-4). In 4.3.5 (`:468`), `"much of a repository's work"` is an unmeasured population quantifier (`decision-log.md:60`). In 4.4.4 (`:533`), pair any running-text advice to fund code first with the unrun E-3/E-4 tests in the same paragraph (`decision-log.md:60`).  
   *Smallest fix:* Insert `"ordered by reasoning"` in `:231`; change `:509` to `"would be narrowed"`; change `"much of"` (`:468`) to `"where"`; note the E-3/E-4 dependency in 4.4.4 (`:533`).

9. **Pre-drafting tree & citation-key gates not yet committed at `c970b4d`** (`:787, :911, :1092`; `evidence/ledger-additions.md`, `evidence/references*.yaml`, `s01`–`s07`).  
   Not plan prose errors, but live gates: `records/ch04.evidence.md` is absent; `s01`–`s07` remain `evidence: []` / teaching-only (covered by plan fallbacks); `L-23`–`L-26`, `L-29`, and `L-30` (cited as drafted in `:1092`) are not yet in `evidence/ledger-additions.md` (Ch 2 and Ch 10 only) or `evidence/references.yaml`; and `metr2026-q4`, `admiralty-models`, and `jankurai-paper` live only in `references-*-agy.yaml` (confirm the build merges them, and emit `[@admiralty-models]` in 4.1.3 text at `:317` so it is not trapped inside Figure 4-2 SVG text at `:181`).  
   *Smallest fix:* Land those entries/pack (and resolve `A-19`, `:1054`) before unlocking drafting; add `[@admiralty-models]` at `:317`.

## Low

10. **Box first-person `[AUTHOR: approve]` sentence pairing** (`:707, :720` vs. `records/decision-log.md:59`).  
    Line 59 waives `[DECISION: D-17]` where `"every first-person sentence carries [AUTHOR: approve]"`. In the Thesis box (`:707`, `"my own"`, `"I call"`) and `My Advice` (`:720`, `"I would allow"`), `[AUTHOR: approve]` sits on the closing sentence (`:709`, `:720` end) rather than on the first-person sentence itself. *Fix:* Align `[AUTHOR: approve]` onto the `"I"` sentences once token-stripping ships (respecting the Thesis box's 150-word cap).

11. **Minor spine-definition, `R-AD-06` date-zone, and `GAP-10`/`GAP-11` closure precision** (`:85, :191, :775, :882`).  
    (a) `:85` joins `entropy`'s two spine sentences (`docs/02-spine.md:20`) with `", and "`; split with a period after `act.` for verbatim fidelity (spine shingles are L20-exempt). (b) `:191, :882` print `"October 17, 2026"` with no UTC companion (21:45 MDT = Oct 18, 03:45 UTC); add timezone context on first print if `decision-log.md:33` applies to date-only mentions. (c) `GAP-10`/`GAP-11` (`:775`) are explicitly approved by `records/gap-lines.md:43`, though specifying `"a named hosted-tier baseline"` (`gap-lines.md:24`) and noting a null result settles `GAP-10`'s question (`gap-lines.md:23`) tighten both closures.

12. **Minor arithmetic & citation nits** (`:44, :149, :248`).  
    Per `tools/manuscript_lib.count_words`: `4.6` headings total **26** words, not `25` (`:44`, subsection plan sums to 516 vs. 515); Table 4-1 totals **213** words (`32 + 181`), not `214` (`:248`). Line `:149` cites `docs/04-format.md:71` for `"one to three tables"`, which specifies only 4–6 figures (line `:87` sets column/row caps). Keep Figure 4-3 (`5×6` grid) as a vector diagram SVG, not a Markdown table, to hold the 4-figure minimum.

13. **Light editorial repetition & minor overclaim** (`:434–469, :451, :555, :659`).  
    Notably free of generic LLM-101 filler. In drafting: differentiate 4.3.3's missed-boundary-case hypothetical (`:451`) from 4.2.1's missed-last-page pagination test (`:354`); vary the 5× `"Today a person/reviewer..."` ending in 4.3.1–4.3.5 (`:434–469`); avoid repeating 4.1.1's saved-file boilerplate verbatim across 4.3.2 and 4.3.3; change 4.5.1's `"A harness catches failures"` (`:555`) to `"catches or contains"` to match 4.2.4 / Table 4-1 (`GAP-07`); soften 4.7.2's `"The only capability claim that predicts your results"` (`:659`) to `"The capability claim to route on"`.

## Checks passed

- **Rejected lineage absent:** `L-21` (actually Ch 3's sole rejected candidate; `wave2-research.md:9, :29`) and its author/title are completely absent from `ch04.plan.md`, as are Ch 4's researcher-declined candidates (Ch 4 had 0 checker rejections; `L-27`/`L-28` stay out while `"prompt injection"` stays unprinted, `:383, :922`).
- **`X-06` judgment/rate restraint:** No judgment-task growth-rate or level-vs.-rate gap claim prints in Ch 4; `:1090` logs METR's own-tasks and under-elicitation caveats and bans level-vs.-rate wording; time horizon is defined in 4.1.2 (`:297`) before any figure in 4.6.3 (`00-chapter.md:54`).
- **Dell'Acqua (`L-23`) locator:** §12 (`:1087`) correctly locates the 3-word phrase in the abstract (printed p. 2 / PDF p. 4) and Introduction (p. 1 / PDF p. 5) of the Sept 22, 2023 working paper (noting printed p. 4 has only `"jagged Frontier,"`), and `:1099` / `:305` cite `[@dellacqua2023]` without a page (consultants-not-coders caveat kept; no percentages).
- **Context rot (`L-25`), spec gaming (`L-26`), Sutton (`L-29`), and quote caps:** `L-25` credits the name only via `"goes back at least to"` (`:362`, no token count, not called coinage); `L-26` attributes the coding-test extension to the book and excludes `"reward hacking"`; all quoted strings verified verbatim and `<= 14` words (`R-AD-08` 14w, `L-26` 12w, `L-29` 10w, `W-17` 8/3/4w split apart, `L-23` 3w, `X-06` 2w).
- **Contract, `T-01`, `E-3`/`E-4`, `My Advice`, budgets & exhibits:** `T-01` (`:705`) matches `docs/02-spine.md:164` verbatim (no token on the thesis line); `E-3`/`E-4` carry `[EXPERIMENT NOT RUN]` and unrun framing; `My Advice` (`:720`) is dated (December 2026) and on the diagnosis (distinct from Ch 10's default-tier box); `records/ch04.budgets.json` matches `:72`, summing to `4,420` (all 7 moves within `±20%` of `00-chapter.md:85–91`), plus captions `113`, opening `245`, Lab `245/248`, other boxes `643/650`, closers `349/350`, total `6,018 / 6,100` (verified with `manuscript_lib.count_words`, modulo #12's 1-word nits); 4 figures + 1 table (7×5) fit format rules; zero model/product names in drafted text (`D-24`); no `"undercurrent"` (`D-12`) or `"legacy"` (`D-08`) printed; Run the Numbers (`0.3585→36`, `0.8179→82`, `0.0025→1 in 400`, `0.9512→95`) and Lab cell arithmetic (`4+2+4+2=12`) verify.

---

## Chapter 5

# Wave 2 Plan Review — Chapter 5 (`c970b4d`, independent cross-family / Gemini)

**Verdict:** `READY WITH MINOR EDITS`  
**Counts:** 2 High · 5 Medium · 2 Low  
**Scope:** Strictly `git show c970b4d:...` on `ch05.plan.md` (632 lines), `ch05.budgets.json`, outline (`00-chapter.md`, `s02`, `s04`, `s06`, `s07`, `s09`), `gap-lines.md`, `decision-log.md`, `ch02.handoff.md`, `wave2-research.md`, `wave3-research.md` (X-23), `docs/02-spine.md`, `docs/03-style.md`, `docs/04-format.md`, `docs/05-evidence-ledger.md`, `docs/06-systems.md`, `docs/07-experiments.md`, `docs/10-decisions.md`, `docs/16-vibe-writing.md`, `cards/`, `evidence/reverification.md`, and `evidence/references*.yaml`. (`records/ch05.evidence.md` is not tracked at `c970b4d`, so unread.)

## Findings

1. **[High] D-06 per-chapter share (`~295 w`) omits 5.7.2's harness sentence and under-budgets two 5.7.1 paragraphs** — `ch05.plan.md:587-593`, `:269`, `:276-277`, `:279`, `:386-388`, `:154`.  
   Section 12 item 3 targets `~295 w` (`5.0%` of `5,880 w` = `294 w`) so Ch 5 clears D-06 per chapter without waiting on the book-wide hold: `5.6.3` ~60 w (55 w after item 3's cut) + `5.7` ~175 w + Open Problems items 1 & 3 ~60 w (currently 74 w combined at `:386` [27 w] and `:388` [47 w], with the ~14 w cut unspecified). Inside `5.7`, item 3's listed pieces (`:589`) already total ~173 w (opener stack sentence 23 w + figure sentence ~13 w + 5 × 20 w + Figure 5-4 caption 25 w + 5.7.2 first-person sentence ~12 w), omitting `5.7.2` sentence 2 (`:279`, 24 w on the reference harness's unqualified native execution vs. plan lint) and sentence 4 (`:279`, 13 w). Adding sentence 2 lifts D-06 to ~312–317 w (5.3%–5.4%; ~330 w / 5.6% with sentence 4). Moreover, 20 w per system (`:589`) leaves only 8–10 w after the role phrase for the speech systems (12 w at `:277`) and data compiler (10 w at `:276`) to fit status, caveats, and an open item at least as long as the support.  
   **Fix:** In `§12` item 3 (`:588-591`), specify the ~14 w trim to Open Problems 1 & 3, cut `5.7.2` sentence 2 (Figure 5-4 and `GAP-05` already carry it), and shift ~10–15 w inside `5.7` from opener/caption to the speech and data-compiler clauses (or note reliance on the book-wide D-06 reading in `decision-log.md:24` if the `count_words` audit exceeds 294 w).

2. **[High] `R-VX-07` evidence/caption contradiction in `5.7.1` & Figure 5-4, plus dropped `v5.0.0`→`v5.2.0` owner ask** — `ch05.plan.md:154-156`, `:277`, `:431`, `:604`, `:613`; `docs/04-format.md:73, 93`; `docs/02-spine.md:189`; `docs/05-evidence-ledger.md:415`; `evidence/reverification.md:587, 605-606`.  
   `§12` item 10 (`:604`) drops the speech-runtime repository note and limits `5.7.1` item 5 to *"only the spine's status … and the pack's E-6b wording, traced, with no note."* Three lines disagree: (a) `:277` still traces `<!-- E-6b R-VX-07 -->` instead of `<!-- E-6b spine -->`; (b) Figure 5-4's alt text (`:156`) includes *"cloud use only by explicit setting"*, which is in neither `docs/02-spine.md:189` nor ledger `§9`'s `E-6b` row (`docs/05-evidence-ledger.md:415`) — it comes solely from `R-VX-07` with no repo note; (c) Figure 5-4's caption/trace (`:154`) still prints `R-VX-07`, gives only `"December 2026"` (no day `December 10, 2026`), and puts the ledger IDs mid-sentence rather than in parentheses at the caption's end as `§12` item 13 (`:613`) mandates. Separately, erratum 11 (`:431`) flags the ledger's `"runtime v5.0.0"` recognizer label without recording the pinned version **`v5.2.0`** (`reverification.md:587, 605-606`), and `§12` item 10 (`:604`) forgets to send that mismatch to the ledger's owner (Ch 5 itself rightly prints no version).  
   **Fix:** In `:604`, either remove `R-VX-07` and *"cloud use only by explicit setting"* from `:154-156` and switch `:277`'s trace to `<!-- E-6b spine -->`, or authorize citing the verified speech-runtime README key (`evidence/references-repos-agy.yaml:253`, rev `325a57409e15`); append the `v5.0.0` → `v5.2.0` correction to item 10's owner ask; move `(December 10, 2026; ...)` to the end of Figure 5-4's caption (`:154`).

3. **[Medium] Cutting `5.6.3` sentence 2 strands Open Problems item 3 (`R-JY-05`) without a repository note and omits its adapter qualifier** — `ch05.plan.md:256`, `:388`, `:588`; `docs/04-format.md:93`; `decision-log.md:10`; `evidence/reverification.md:435-436, 487`.  
   `§12` item 3 (`:588`) trims `5.6.3` sentence 2 (`:256`) to *"only the release clause"*, removing `R-JY-01`, `R-JY-05`, and their repo citation keys. Open Problems item 3 (`:388`) then states a repository fact traced `<!-- R-JY-05 -->` with **no pandoc repository note**, leaving a repo fact uncited. Also, `:388` writes *"any other operation under an account's own credentials gets a 501"*, omitting `reverification.md:435-436`'s second allowed item (*"plus the exact draft command adapter"*).  
   **Fix:** Specify in `:588` that `5.6.3` sentence 2 keeps only `R-JY-13` and the forge release doc key (optionally noting authenticated, repo-authorized `POST` per `reverification.md:487`), add the forge GraphQL doc key (`evidence/references-repos-agy.yaml:145`) to `:388`, and narrow `:388` to *"outside that subset and its draft command adapter"*.

4. **[Medium] `[DECISION: D-21]` placement is unpinned and risks missing W-17's first mention** — `ch05.plan.md:198`, `:217`, `:221`, `:233`, `:325`, `:449`, `:631`; `decision-log.md:59`.  
   `§12` item 27 (`:631`) repeats the generic phrasing *"in the first sentence that names W-17 or opens the Lab box"*, and neither `5.2.2` (`:198`) nor `§10.2` (`:449`) lists `D-21`. Because Ch 5 cites W-17 qualitatively four times before the Lab box (`5.2.2` `:198`, `5.3.2` `:217`, `5.3.6` `:221`, `5.4.5` `:233`), putting `D-21` in the Lab box (`:325`, after `5.5.4`) misses the first dependent sentence in reading order (`decision-log.md:59`).  
   **Fix:** Pin `[DECISION: D-21]` explicitly inside `5.2.2`'s W-17 sentence (`:198`, before its full stop) and add it to `§10.2` (`:449`).

5. **[Medium] Un-synced plan body vs. `§12` Lead decisions (7 drafter traps + 2 narrow fallback gaps)** — `ch05.plan.md`:
   - *`5.4.4` "lights on / lights off" & `L-36`* (`:133`, `:232`, `:235` vs. `:617`): Figure 5-3's alt text (`:133`) and `5.4.4`'s prose/example (`:232`, footer `:235`) still use `"lights on"`/`"lights off"` and the `osmani2026` (`L-36`) credit that `§12` item 17 replaced with *"with and without a reader"* (moving `L-36` to reserve). Also, item 17's contingency (*"a checked credit row for the talk of June 30, 2026"*, `:617`) drops Lead call 17's note (`:508`; `wave2-research.md:312-313`) that keeping `"lights off"` requires reconsidering `L-37` (`shapiro2026`), whom that talk credits for coining the term.
   - *`GAP-02` & unclosed sentence* (`:387` vs. `:616`, `:632`): `:387` still prints *"Success is often self-reported."* (superseded by `"Self-reported success"`, `gap-lines.md:15` / `decision-log.md:60`) and *"None of this book's experiments compares harnesses from different makers."* (deleted by item 16).
   - *`[A-18]` & `[DECISION: D-04]`* (`:255`, `:277`, `:449` vs. `:597-598`): body still places `[A-18]` on `5.6.3` sentence 1 (bare spine forge name) instead of sentence 2 (first repo note, `decision-log.md:48`) and omits `[DECISION: D-04]` on `5.7.1`'s speech sentence (`:277`).
   - *Reference-harness role phrase* (`:274` vs. `:626`): body still appends *"and fleet controller"* inside the appositive instead of matching `ch02.handoff.md:256`'s exact phrase (with fleet control moved to a clause per item 22).
   - *Stale key `lin2026` & incomplete failure fallback* (`:455`, `:487`, `:493` vs. `:618`, `:621`, `:623`): `:455` and `:487` still list `lin2026` instead of `lin2026-scaling` (clear of `lin2026-agentic-harness`). In `:623`, *"section 8's fallback applies to that item alone"* covers only Additional Resources (`:411`), not `lin2026-scaling` in `5.4.2` (where row failure requires dropping the borrowed trio per `decision-log.md:49` and `:511`), `bezos2016` (`:493`), or the two X-23 keys in `5.6.2`.
   - *Platforms `My Advice` scope* (`:349` vs. `:627`): `:349` still reads *"The case for staying, in full (D-08)"*, contradicting item 23 (*"at its premise"* in Ch 5; *"in full"* in Ch 12).
   - *Budget display* (`:27-28`, `:31`, `:35`, `:37`, `:251`, `:268`, `:459` vs. `ch05.budgets.json`, `:630`): body still shows `5.6 = 375`, `5.7 = 320`, sections `4,545`, chapter `5,945`. `ch05.budgets.json` sums to `4,505`, giving `200 + 4,505 + 240 + 610 + 350 = 5,905`; `:630`'s *"about 5,880"* silently subtracts ~24 w from Open Problems items 1–3 (`§12` items 3 and 16).  
   **Fix:** Add inline supersede tags (or sync those lines, especially Figure 5-3's alt text `:133` and `:455/:487`), record the `5.4.2` / X-23 fallback in `:623`, restore the `L-37` note in `:617`, and show the `5,905 → ~5,880` closer reduction in `:630`.

6. **[Medium] `M-07`/`X-01` (`osmani-agentic-eng`) and `lin2026-scaling` key-drafting instructions omit research fixes** — `ch05.plan.md:463`, `:621-622`; `evidence/references-external-agy.yaml:31-40`; `wave2-research.md:303-305, 311, 342, 360-361`.  
   `§12` item 19 (`:622`) requests only adding the subtitle to `osmani-agentic-eng`, omitting `wave2-research.md:303-304, 342`'s other corrections to `references-external-agy.yaml:31-40`: the entry's `note` still cites the unconfirmed `"early vs. September 2027"` announcement instead of O'Reilly's two conflicting fields (catalog `publication_date` `2027-04-25` vs. copyright page `September 2027: First Edition`; second early release `2026-12-02`, all 18 chapters listed), omits `"forthcoming in 2027"`, and lacks publisher place `Santa Rosa, CA` (same for `ford2027`, `:621` — not Sebastopol). For `lin2026-scaling` (`:621`), `wave2-research.md:311` notes a later site rebrand banner and instructs keeping the originally published `container-title` plus archiving the `2026-01-14 22:41 UTC` Wayback URL.  
   **Fix:** Add those bibliographic fields directly to `§12` item 19 (`:621-622`).

7. **[Medium] Editorial / vibe-writing risk: Noun-Swap misses in `5.2`, decorative Conway in `5.8`, and `5.2` density** — `ch05.plan.md:185-186`, `:198-199`, `:203`, `:285`; `docs/16-vibe-writing.md:51-52`.  
   - *Noun-Swap (`docs/16-vibe-writing.md:51`):* `5.2.7` (`:203`, reading/editing/authoring one's own test) and `5.2.3` (`:199`, splitting until a cheaper tier can pass the check) still survive replacing `"agent"` with `"junior contractor"`; `5.2.2` (`:198`) is borderline, and `5.2.6` (`:202`) repeats `5.2.5` (`:201`)'s prompt-injection clause.
   - *Earlier-practice citation (`docs/16-vibe-writing.md:52`):* Fowler (`5.1.1` `:177`) and Bezos (`5.3.5` `:220`) explain what changes when agents act; Conway (`5.8` `:285`) sits as a generic paraphrase without naming what changes for agent architecture.
   - *Pacing & sloganizing (`:185-186`):* At `1,580 w` (140 opener + 82 headings + 12 × ~113 w body), 6–7 mandatory moves per principle (~16–19 w each) push `5.2` toward staccato aphorisms and template monotony (P-29), reinforced by short maxim `"Claim:"` beats across `5.1`–`5.9` (*"own what decides"*, *"price the outcome, not the call"*, *"the exit is designed at entry"*).  
   **Fix:** Tie `5.2.7` to unattended inner-loop retries over a shared checkout/workspace, `5.2.3` to stateless per-turn token rereading across isolated workers at a tier boundary, and `5.2.2` to zero session state outside written text; link Conway (`:285`) to an agent control-plane seam (platform/security split from work-order owners) or cut optional `L-33`; ease `5.2`'s packing by dropping repetitive per-principle `"Month test:"` closers (covered by Figure 5-1, Questions to Ask, and Try It) or spending +60–80 w of the 95 w section headroom (still under L03's ±20% cap on outline `1,500`).

8. **[Low] `X-23` expansion guardrail and `[VERIFY]` clearance condition** — `ch05.plan.md:253`, `:426`, `:628`; `wave2-research.md:301-302, 322, 326`; `docs/05-evidence-ledger.md:234`.  
   Both planned X-23 sentences (`:253`) hold as written and retain `[VERIFY]`, avoiding PR-per-task and app-identity approval statements. However, `:253` and `:426` do not flag `wave2-research.md:301-302`'s corrections against the uncorrected researcher body at `:322`; also `:628` says `[VERIFY]` drops once `evidence/reverification.md` is updated, whereas `docs/05-evidence-ledger.md:234` carries `X-23 †` (`wave2-research.md:326`; `wave3-research.md:430`).  
   **Fix:** Note at `:253` that if expanded, GitHub text must keep *"at most one pull request per task"*, the app-identity extra-approval qualifiers (only when the repo already requires ≥1 approval; default-on and admin-toggleable in rulesets; always on in branch protection), `"by default"` on workflow approval, single rename, and GitLab's Free-with-credits note; add ledger-row update to `:628`.

9. **[Low] Guard `5.2.6`/`5.2.7` Lab forward pointers against accidental detail leak** — `ch05.plan.md:202-203`, `:325-327`, `:629`.  
   Plan logic is consistent (`5.2.6` and `5.2.7` use distinct hypotheticals and leave both W-17 failures to the Lab box after `5.5.4`, honoring `s02:129`). Add one constraint at `:202-203` forbidding naming the shared test file or queue credential in those pointer clauses.

## Checks passed
- **Credits & scope:** `lin2026-scaling` (`:230`, `:624`) makes no scale or "first" claim, credits only the three role names as a set, separates this book's judge from the source's, avoids product names in prose, and carries `[DECISION: D-19]`. `M-07`/`X-01` (`:408`, `:411`) uses `"working with"` (not `"using"`), keeps further-reading neutrality, and does not assign `"harness engineering"` to Osmani. `M-08` (`:409`, `:411`, `:621`) uses full name Chris Ford, leads with the current O'Reilly title (*also listed as* the alternate), and avoids criticism. `L-31` (`:190`, `:595`) covers both model-book chapters (incl. `5.5`) without printing chapter titles. `L-32` (`:220`, `:601`) and `L-34` (`:177`) honor primary-source limits and quotation length (`≤14` w). `X-30` stays uncited (`:603`). `E-5`/`A-04` (`:257-258`, `:388`) are marked `[EXPERIMENT NOT RUN]`/`[A-04]` with no parity claim. `GAP-05` (`:386`, `:615`) matches `decision-log.md:57` and `gap-lines.md:18`. `ch02.handoff.md:391` reversibility rule holds in `5.3.5` (`:220`).
- **Contract & arithmetic:** `Questions to Ask` has 8 verbatim questions (within 5–9, `docs/04-format.md:53`; outline's 12 routed to erratum 7, Figure 5-1 + Try It cover the 12-row review). Engine Room is dropped (`docs/06-systems.md:71` omits Ch 5). `My Advice` count is 2 (`≤2` limit). Default tokens `D-30` (`:105`, opening sentence 1), `D-04` (`:598`), `D-06` (`:255`), `D-08` (`:349`), `D-12` (`:295`), `D-13` (`:231`), `D-19` (`:230`), `[A-18]` on first repo note (`:597`), and `[AUTHOR: approve]` on all 4 first-person sentences (obviating `D-17`) follow `decision-log.md:48, 54, 59`. Exhibits = 4 figures + 1 table (meets 4–6 figures, `docs/04-format.md:71`). `ch05.budgets.json` sums to `4,505` (outline `4,600`), every section move within `±20%` (`-12.5%` to `+5.3%`), boxes sum to `610/650`, closers to `350/350`. `Run the Numbers` math (`:339-345`) and all 6 verbatim spine definitions (`:68-73`) verify exact. Zero `"legacy"` in planned text; A-18 product-name note list (`:618`) recorded per `decision-log.md:46`.

---

## Chapter 6

# Wave 2 Plan Review — Chapter 6 (`ch06-the-canonical-codebase`, rev `c970b4d`)

**Verdict:** `READY WITH MINOR EDITS` (patch High items #1–#2 before drafting opens, alongside the standing Wave 1 read, Ch 2 vocabulary freeze, and `L-39..L-43` lineage-addition holds)  
**Counts:** 2 High · 4 Medium · 2 Low

## Findings

### High

1. **`6.2.5`'s mandatory outline heading prints "characterized" before 6.9.3 credits Feathers.**  
   - *Where:* `outline/part-02-lifecycle/ch06-the-canonical-codebase/s02-key-engineering-considerations-for-the-codebase.md:56` (`### 6.2.5 What must be characterized before anything changes?`); `records/ch06.plan.md:271, :800–805`.  
   - *Defect:* Line `:271` requires printing every section file's heading verbatim. Section 12's "Characterization before 6.9.3" addendum (`:800–805`, enforcing `records/decision-log.md:49`) strips the term from Table 6-1, 6.7.3, Table 6-2, and 6.2.5's *body* (`:804`), but misses 6.2.5's *heading*. Neither §10.5/§12 item 16 (`:685, :776`) nor `records/owner-asks.md:170–178` asks to retitle `s02:56`.  
   - *Smallest fix:* Log an owner ask to retitle `s02:56` to `"What Must Be Recorded Before Anything Changes?"` (keeps 6/7 = 85.7% of words, safely above L02's 60% floor), and add an explicit interim handling note at `ch06.plan.md:800–805` (matching item 10's handling of 6.8.1 at `:766`).

2. **Conflicting token instructions and unpatched drafted lines against Section 12 addenda.**  
   - *Where:* `records/ch06.plan.md:96, :149, :232, :260, :298, :304, :323, :355, :367, :380, :423, :456, :520, :552, :575, :602, :681, :747, :769, :772, :783, :796, :798, :800–808`.  
   - *Defect:* Multiple §12 addenda overwrite earlier text without unifying it, creating verbatim copy traps for the drafter:  
     - *Opening sentence 1 token drop (`:149, :783, :798, :807`):* Three rules converge on sentence 1 (`decision-log.md:48, :54, :59`): `[A-18]` (`:783`), `[DECISION: D-30]` (`:798`), and `[DECISION: D-06]` (`:807`). Yet item 22's quoted snippet (`:807`: `"… and recorded 20,024 findings [@jankurai-paper] [DECISION: D-06]."`) drops both `[A-18]` and `[DECISION: D-30]`. Also `:798` says `"and the token table gains the row"`, **but `ch06.plan.md` has no token table**.  
     - *Superseded token guidance:* `:149, :681, :769` leave `D-06` on the disclosure sentence; `:681, :772` still say `"D-12 is not carried"` (contradicting `:807`, while `6.13`'s drafted opener `:423` omits `[DECISION: D-12]`); `:96, :380, :575, :681, :747` retain the retired second version of `[A-18]`; `[DECISION: D-21]` (`:807`) is omitted from `:520` and ambiguous if a qualitative `W-17` example (`:284` onward) prints `"W-17"` before the Lab box.  
     - *Stale body blocks:* `:552` still prints the barred unscoped `"GAP-10: no published evidence that canon conformance predicts agent success."` and old `GAP-09` closure (overridden by `:808` / `decision-log.md:60`); `:304` still instructs `"Belady and Lehman's law"` (barred by `:796`); `:232, :260, :298, :367` still print `"characterization"` (barred by `:800–804`); `:323, :355, :456` and §2 tables (`:57–89`) remain at uncut 523 D-06 words (Decision 13 at `:773` mandates the ~486-word cut path); `:602` still cites Ch 7 for `R-JK-13` (struck by Decision 1 at `:757`).  
   - *Smallest fix:* Add a single authoritative token table at the end of §12 giving the exact stitched opening sentence 1 (`… 20,024 findings [@jankurai-paper] [A-18] [DECISION: D-06] [DECISION: D-30].`), confirming whether `6.1.1` names `"W-17"` or keeps `D-21` on `:520`, and placing `D-12` on `:423`; propagate the `:757, :773, :796, :800–808` edits into lines `:149, :232, :260, :298, :304, :367, :423, :520, :552, :602`.

### Medium

3. **Section 12 item 23 can push the five closers over the 350-word format cap (plus punctuation and `B-05` nuance).**  
   - *Where:* `records/ch06.plan.md:70, :552, :564, :808`; `docs/04-format.md:65`; `records/gap-lines.md:22–23`; `docs/03-style.md:96`.  
   - *Defect:* Closers total **348/350** (only 2 words spare), with old `:552` at 106 words. Applying item 23 with `"E-3 would settle it."` yields 105 words (347/350), **but** item 23 says `"so 'null or not' may stay"` — retaining `"E-3 closes it when it runs and its result, null or not, is printed."` raises Open Problems to **115 words** (closers **357/350**). Item 23's `GAP-09` closure also uses a semicolon where a period works (`"… measure posture again; whether posture is readiness is open."`, `docs/03-style.md:96`). Finally, keeping `<!-- E-3 B-05 -->` on `GAP-10` without noting `B-05`'s narrower bar blurs `gap-lines.md:23` (`E-3` null settles `GAP-10` as a question, while `B-05` stays open until conformance earns its upkeep).  
   - *Smallest fix:* Lock `GAP-10`'s closure to `"E-3 would settle it, null or not."` (108 words → trim 1 word from `Open Problems` or `Conclusion` to stay ≤ 350), replace the semicolon in `GAP-09`'s closure with a period, and note in planner prose that `B-05` still requires net gain after maintenance cost (`docs/05-evidence-ledger.md:388`).

4. **Unscoped `B-05` absence phrasing in Engine Room `Blocker`.**  
   - *Where:* `records/ch06.plan.md:460`; `records/decision-log.md:43, :60`.  
   - *Defect:* `"B-05: no causal link from conformance or language count to agent outcomes"` borrows ledger shorthand (`docs/05-evidence-ledger.md:388`) verbatim, but in reader-facing prose reads as either a negative fact or a universal absence rather than an absence in the inspected sources. (The barred spine phrase `"no study relating conformance to agent outcomes"` does **not** appear anywhere in the plan.)  
   - *Smallest fix:* Scope `:460` to `"B-05: no causal link in the sources from conformance or language count to agent outcomes, and E-3, the experiment that would look for one, has not been run."` (matching `6.11.1` at `:411`).

5. **First reader-facing "proof" in `6.2.2` lacks `R-JK-03`'s boundary, trace, and an introduced referent.**  
   - *Where:* `records/ch06.plan.md:295, :334`; `outline/.../s02-key-engineering-considerations-for-the-codebase.md:35`; `evidence/reverification.md:151–152`; `docs/03-style.md:75`.  
   - *Defect:* Because `6.2.2` keeps its heading containing `"proof"`, `:295` tells the drafter to gloss it `"in the standard's sense in one clause: a repository-local receipt that a path's checks ran."` At `6.2.2`, no standard/Jankurai has been introduced yet (that waits until `6.4`, `:323`), the gloss drops `R-JK-03`'s required disclaimer `"not formal proof of full program semantics"`, and carries no `<!-- R-JK-03 -->` / `[@jankurai-mission]` guidance (`s02` is also absent from owner ask `#85`, `records/owner-asks.md:30`). At `6.5.2` (`:334`), the drafted gloss omits an explicit `<!-- R-JK-03 -->` trace and replaces `"does not mean"` with `"never"`.  
   - *Smallest fix:* At `:295`, gloss `"proof"` self-contained (without calling it `"the standard's sense"` ahead of `6.4`): `"a repository-local receipt that a path's checks ran, not formal proof of full program semantics"` with `[@jankurai-mission]` / `<!-- R-JK-03 -->` (add `R-JK-03` for `s02` to `#85`, or propose retitling `s02:35`). At `:334`, append `<!-- R-JK-03 -->` and use `"not formal proof"`.

6. **Figure 6-3 printed labels and caption omit required `R-JK-01/04/05/06/07/16/17` qualifiers.**  
   - *Where:* `records/ch06.plan.md:208–214`; `evidence/reverification.md:138–139, :159, :165–167, :179`; `docs/04-format.md:73`.  
   - *Defect:*  
     - *Panel 1 (`:209`, `R-JK-05`):* Planner prose scopes the 10-item contract to `HL3` or higher, but the printed panel title says `"What a repository must carry"`, overstating it across `HL0–HL2`.  
     - *Panel 4 (`:212`, `R-JK-04`):* Printing `"How far adoption has gone"` directly above Jankurai's `HL0–HL5` projects the book's adoption gloss onto the standard's own panel (no pinned file frames `HL0–HL5` as measuring adoption; the standard defines each level by what the audit enforces).  
     - *Panel 2 (`:210`, `R-JK-07`):* Keeps `"controlled"`, but flattens normative `MUST` (`"an error contract of twelve fields for every controlled error"`).  
     - *Caption & trace (`:214`, `docs/04-format.md:73`):* Header prints `R-JK-01` data (`0.9.0`, `May 12, 2026`, `pre-1.0`) and Panel 2 prints `R-JK-06, R-JK-07, R-JK-16, R-JK-17` data, yet `R-JK-01` is missing from **both** the caption and trace, and `R-JK-06/07/16/17` are missing from the real-data caption parenthetical.  
   - *Smallest fix:* Label Panel 1 `"What a repository claiming HL3 or higher must carry"`, Panel 4 `"What each conformance level enforces"`, add `"required"` in Panel 2's §12 line, and list `R-JK-01`–`R-JK-07`, `R-JK-16`, `R-JK-17` in both the caption and trace at `:214`.

### Low

7. **Minor source/credit precision gaps.**  
   - `:149` (`R-JK-09`/`R-JK-11`): `"without running any of them"` is verified on `R-JK-11` (`reverification.md:204`) / `S-04` (`docs/05-evidence-ledger.md:256`), not quoted in `R-JK-09`'s excerpt (`:188–192`); add `R-JK-11` to sentence 1's trace (or confirm the wording in the paper file when drafting).  
   - `:355` (`R-JK-10`): Change `"The project's planning notes"` to `"The project's legacy planning notes"` (matching `README.md`'s `"legacy-only planning companions"`, `reverification.md:198`, `:759`) and append `<!-- R-JK-10 -->`.  
   - `:323` (`R-JK-01`/`R-JK-09`): Pair `[@jankurai-standard; @jankurai-paper]` on the sentence covering both `0.9.0` and the opening scan (and note `README.md` beside the hub revision in Engine Room `:452` per `docs/04-format.md:93` / `decision-log.md:26`).  
   - `:552` (`R-JK-12`/`G-JK`): Replace `"with a change process"` with `"with durable governance documents"` so it does not imply `JEP-0001` does not exist (aligns with `:458` and `reverification.md:211`).  
   - `:377` (`6.8.1`): Add a one-line fallback replacing `"The heading is the reference coding standard's own line"` in case owner ask `#86` retitles `6.8.1` before drafting.  
   - `:317` (`L-40`/`L-41`): Add `"together, BCP 14"` (per `records/wave2-research.md:498, :504`) and note RFC 8174 also makes the key words optional (matching `:806`).

8. **Editorial / D-06 neutrality and precision watchpoints.**  
   - Principle-first structure and neutral tone are strong (51 words Gaps vs. 21 Wins in Engine Room; 230 words case for variety vs. 65 answer in `6.10`; no stack scores/bands printed; no Ch 2 re-teaching). Still, execute all three Decision 13 cuts (`:91, :773`) to hold Ch 6 to **~486 D-06 words (7.4%)** — Ch 2 (898) + Ch 6 (~486) already use ~22% of the 6,250-word book-wide 5% allowance (`records/style-baseline.md:35`), excluding Figure 6-3's ~190 label words reported beside the tally (`:779`).  
   - Soften `:402`'s `"produces no new variation by itself"` slightly (`"little deliberate variation"`). Optionally note at `:405` that `6.11`'s brief title `"What Would Prove This Chapter Wrong"` (`s11:12`) addresses thesis falsification, not a system (`docs/03-style.md:92`), and add `B-14` (`docs/05-evidence-ledger.md:397`) beside `A-14` in planner notes (`:490, :510`).

## Checks passed

- **`T-02` Thesis box (`:440–444`):** `Thesis` and `Evidence today` rows match `docs/02-spine.md:165` verbatim; 3 required rows; no token on thesis line; 78/150 words.  
- **`Asset Note` (`:66, :607, :774`):** Correctly omitted (`docs/04-format.md:58` restricts it to Ch 7–18).  
- **`Engine Room` (`:452–462`):** Version, revisions, read date, and all 5 required rows (`What it is`, `Wins`, `Gaps`, `Blocker`, `How it closes`); 184/220 words; Gaps ≥ Wins; `R-JK-14` scoped to `v1.7.6` with `"only"` dropped; `R-JK-12` credits one accepted governance proposal (`JEP-0001`).  
- **Other `R-JK` & external rows:** `R-JK-01` cites `@jankurai-standard` (not `mission.md`) at `:323`; `R-JK-05` lists all 10 items, keeps `"or equivalent"`, sanitizes the canonical runbook root, and drops the forge-portal parity clause (`:209, :466`); `R-JK-15` credits the canonical TeX title `"Languages as Proof-Cost Compression"` (`@jankurai-language-compression-tex`) and bars quoting `"The scarce resource is rejection."` (`:344`); `X-30` is properly excluded since `6.5` has no shared-instruction-file beat (`records/wave2-research.md:478`); `L-39` (PEP 20, 13 words, escaped ASCII double hyphens), `L-40` (RFC 2119, 13 words + §6 qualifier), `L-42` (Feathers without quoting the `"simply"` sentence or unseen p. 186), and `L-43` (Belady & Lehman, 10 words + condition, no `"software entropy"` or thermodynamics) all verify.  
- **Placeholders:** `Failure File` (`:488`) carries `[SCENE NEEDED]`; `From the Floor` (`:508`) carries `[INTERVIEW]` waiting on `A-14`, refusing `R-AD-13` substitution (`docs/04-format.md:57`).  
- **`Figure 6-1` & exhibits (`:178–265`):** `Figure 6-1` is the master lifecycle with substrate band highlighted (`docs/04-format.md:71, :81`); 5 figures (within 4–6) + 2 tables (within 1–3); `Table 6-2` approved (`:763`) and logged (`owner-asks.md:173`, `#84`).  
- **`{.def}` marks (`:102–127, :781`):** Spine terms (`substrate`, `entropy`, `canon`) verbatim with Ch 2's serial comma rule; non-spine terms checked for first definition in reading order; `brownfield` and `undercurrent` not re-marked.  
- **Budgets (`records/ch06.budgets.json`):** Sums exactly to **5,170** (`00-chapter.md:8, :80`); all 13 section moves within ±20% (max `6.4` +18.0%, `6.13` −17.5%); planned total 6,578 ≤ 6,800; boxes 687 ≤ 780; Lab 242 ≤ 250; `Run the Numbers` math exact (`40 × 3,000 = 120,000`; `40 × 6 = 240`). Note `:25` still mentions counting tokens inside L01 (now excluded per `decision-log.md:59`).
- **Unqualified `"prove"`/`"proof"`:** `00-chapter.md:26` `"owners and proof"` (`:166`), `:34` `"agents can prove things"` (`:13`, owner ask `#83`), and `:124` `"proof routing"` (`:558`) are all cleaned in reader text; `"proves"` barred on systems (`:135, :381, :532`). Zero occurrences of `"no study relating conformance to agent outcomes"`.

---

## Chapter 7

# Chapter 7 (`ch07-intent`) Independent Plan Review (`c970b4d`)

**Verdict:** `READY WITH MINOR EDITS` — **1 High, 6 Med, 4 Low**

All citations refer to `last-commit/records/ch07.plan.md` at `c970b4d` unless another path is named.

## Findings

1. **[High] Internal Section 12 contradiction on `D-21` / missing line-59 default tokens & stale token-count rule (`:47`, `:148`, `:152`, `:479`, `:485`, `:719–729`, `:771`, `:845`, `:879`).**
   - Section 12 contradicts itself: item 7 (`:845`, echoing call 7 `:771`) rules **"No D-21."**, whereas item 19 (`:879`, applying `records/decision-log.md:59`) requires `[DECISION: D-21]`, `[DECISION: D-06]`, and `[DECISION: D-12]` (and hedges *"if one does"*, though the drafted text already uses *"undercurrents"*).
   - None of the three appear in the drafted prose or token table (`:719–729`). Also `:47` states *"Tokens count as words"*, contradicting `decision-log.md:59` (*"no count includes them"*).
   - **Smallest fix:** Strike *"No D-21."* at `:845` (pointing to item 19), update `:47` and `:719–729`, and insert tokens inside their first sentences before the full stop: `[DECISION: D-21]` at `:148` s8 (*"Contract W-17 now records…"*), `[DECISION: D-12]` at `:152` (*"…and undercurrents around Intent…"*), and `[DECISION: D-06]` at `:479` s2 (with a fallback note at `:485` moving `D-06` to 7.9.4 `:528` if `R-AD-14` is dropped). *(Note: even before token-stripping in counts, Opening 243 + 4 token words = 247 ≤ 250.)*

2. **[Med] `X-06` (METR) omits 3.B.2 underelicitation/small-suite caveats, widens Additional Resources scope, and pushes Closers over 350 (`:628`, `:640`, `:642`, `:661`).**
   - `:640` rightly scopes to *"its tasks requiring choices without clear empirical feedback"* and avoids any growth-rate / *"level, not rate"* claim (`wave2-research.md:578`, `:871`). However, it omits the Ch 4 clean-context checker's 3.B.2 caveats (`wave2-research.md:147`): TH2 has 4 such families (5 tasks), and METR cautions *"we think it is somewhat likely that models are underelicited on these kinds of problems"* (plus `:41`, good judgment *"of unclear generality"* on some ML tasks).
   - Additional Resources (`:661`) drops *"its"* (*"on tasks without clear empirical feedback"*), reading wider than METR's own suites. If Call 10 activates, Closers climb from 346 to 367+ (vs. 350 in `00-chapter.md:11, 69` and `docs/04-format.md:65`; `:628` only trims *"toward 355"*).
   - **Smallest fix:** If Call 10 fires, append a concise clause noting METR flags likely underelicitation on that small task set (5 tasks across 4 families) and trim Conclusion (135, floor 120) / Resources (52) to ≤ 350. Change `:661` to *"on its tasks without clear empirical feedback."*

3. **[Med] Figure 7-2 caption contradicts Section 12 item 2; one-page SVG height risk & col-3 "person" claim (`:99`, `:196–209`, `:216`, `:840`).**
   - Item 2 (`:840`) requires that *"the caption and the alt text also name the figure as the Lab's constructed contract"*, but `:216` omits *"the Lab"* (*"Figure 7-2. Contract W-17, constructed, on one page…"*).
   - At 24 logical lines drawn as a constructed SVG figure (not fenced code or a blank template), Figure 7-2 clears `00-chapter.md:46`'s 40-line cap and avoids `docs/04-format.md:89`'s 25-line code / 12-line template excerpt caps. Still, 15 prose-heavy 3-column rows + 6 group headers + banner/title at ≥ 8 pt within max width 5.5 in (`docs/04-format.md:77`) will wrap to ~42–48 text lines and risk overflowing one page with its caption. Also `:99` (*"every cell in [col 3] names a person"*) conflicts with lines 6, 8, 11, 12 (`Worker; product owner`) and 19 (`Every holder above`).
   - **Smallest fix:** Revise `:216` to *"Figure 7-2. The Lab's constructed contract W-17 on one page, with each line tied to the check that will verify it."* Pin one-page target height/column widths in the SVG spec, and change `:99` to *"every deciding-check cell names a person."*

4. **[Med] `[A-18]` Additional Resources fallback contradicts `decision-log.md:48, 59` (`:530`, `:664`, `:858`).**
   - While 7.9.4 (`:528`) places `[A-18]` correctly inside the sentence before the full stop, `:664` instructs putting `[A-18]` *"at the note's first print of the repository's name"* (tokens never go inside notes, `decision-log.md:59`) and attaches `[A-18]` to *both* `admiralty-readme` and `jankurai-moonshot` instead of the **first** repository item only (`decision-log.md:48`; `:858`).
   - **Smallest fix:** Update `:664` so `[A-18]` sits inside the first repository Additional Resources list-item sentence before its full stop (never in the footnote, and once in that list). Cite `decision-log.md:48, 59` at `:530` instead of `:31`.

5. **[Med] `R-AD-14` unpublished-material key hygiene & upstream `records/author-queue.md:34` Failure File mismatch (`:482`, `:574`, `:594`, `:731`, `:856`).**
   - `ch07.plan.md` never prints the restricted `R-AD-14` filename, path, or project (L11 clean). However, item 18 (`:856`) bars only *"file name, path or project"* from the planned citation key; because the source heading also includes the fleet's internal role name (D-13) and raw issuer/timestamp metadata, explicitly bar those from the entry's title field too (and note item 18 at `:482`, `:731`).
   - Upstream drift: `records/author-queue.md:34` asks the author for a scene where *"a specification passed its checks and the outcome was wrong"* (Ch 11's topic), contradicting `00-chapter.md:91` and `:594` (*"a contract with no non-goals"*). Also tag blocker **`B-14`** alongside `A-14` at `:574` and `records/author-queue.md:35` (`docs/05-evidence-ledger.md:397`).
   - **Smallest fix:** Add *"no internal fleet role name or raw source heading"* to `:856`; update `author-queue.md:34` to match `00-chapter.md:91` and append `B-14` to `:574` / `author-queue.md:35`.

6. **[Med] Lineage-credit & row-check drift on `L-49`/`L-50`, `L-47`, and `L-26` Table 7-1 row 5 (`:252`, `:254`, `:368`, `:435`, `:445`, `:753–754`, `:867–870`, `:874–875`).**
   - **Test-oracle credit (`L-49`/`L-50`):** `:435` omits typeset locator `, 510` on `@barr2015` (`:869`), says *"Howden's 1978 paper"* singular despite same-titled May 1978 ICSE and July 1978 TSE versions (`wave2-research.md:581`; `:868`), and omits *"in the published testing literature"* (`wave2-research.md:636`; `:875`). `:754` still says `Credit for "oracle"` → narrow to `"test oracle"`.
   - **Meyer (`L-47`):** `:753` still reads `Credit for "contract"` (narrowed at `wave2-research.md:579` and `:867` to *Design by Contract* and its client–supplier routine contract). `7.4.1` (`:368`) omits naming *Design by Contract* even though `7.6.1` (`:435`) prints the term via Fowler — tie it to Meyer in `7.4.1` (with no first year, per `:867`). `:874` erroneously says **"7.6.3's box"** (no such box; it is prose at `:445`). At `:445`, *"Adapting Meyer's rule…"* is safer than *"Following…"*, since Meyer scopes it to *"honest parties"* (`p. 41`, `:874`).
   - **Krakovna / Table 7-1 row 5 (`L-26`):** `:252` cites bare `[@krakovna2020]` without the post's secondary source line requested at `:870`; change to `[@krakovna2020, citing Popov et al., 2017]` and stop calling it *"the post's own"* at `:254`.

7. **[Med] Editorial/technical precision, Noun-Swap Test gaps, and Lab-vs-Figure 7-2 overlap (`:343`, `:349`, `:445`, `:502`, `:546`, `:564`, `:586`).**
   - **Overstated mechanism (`:445`, `:349`):** Claiming a case drafted by *"a separate agent… apart from the work"* *"does not"* carry the worker's reading is too strong — the same model tier on the same ambiguous contract can share the same default reading; narrow to *"does not inherit the worker's session."* At `:349`, soften *"because the diff never will"* to *"the diff records what was built, not who authorized the reading."*
   - **Noun-Swap risk (undrafted bullets):** `7.8.1` (`:502`, *"has no recipient to ask"*), `7.11.4` (`:564`, *"chat log holds every reading and no decision"*), and `7.10.1` (`:546`) read as contractor-era requirements advice. Anchor each bullet to stateless sessions, silent completion without clarification pauses, or dropped chat context on regeneration.
   - **Lab overlap (`:586` vs. `:195–208`, `:840`):** Despite promising to carry *"only what the figure cannot show"*, `:586` restates the read-only credential refusal, one sink, spending cap, UTC/zone rule, and arrival rule already in Figure 7-2. Trim repeated rule clauses so `:586` highlights only the concrete example setups and the held-back revised-deadline case. Likewise keep `7.3.3` (`:343`) brisk on the four readings already listed at `:148`.

8. **[Low] Quotation word counts off in plan prose/checklist (`:412`, `:530`, `:741`).**
   - `R-AD-02` (*"does not establish executed or accepted work"*) is **7 words**, not 6 (`:530`, `:741`). Weyuker (*"non-testable if either an oracle does not exist"*) is **8 words** (9 split on hyphen), not 11 (`:412`, `:741` — *"A program is"* sits outside quotes). Both stay well under the 14-word cap. Fix the counts.

9. **[Low] Unnumbered delegated-authority Open Problem closure looser than its question (`:644`, `:847`).**
   - The first sentence (*"This book does not settle whether one written grant can serve across teams and harnesses."*) cleanly replaces the brief's unscoped field-absence claim (`00-chapter.md:107`). However, *"enforced, unchanged, by the tools that run the work"* doesn't specify cross-team/cross-harness enforcement. Tighten to *"when separate teams and harnesses enforce one grant unchanged."*

10. **[Low] `R-AD-15` erratum guardrail & stale pre-Section-12 cross-notes (`:584`, `:681`, `:683`, `:691`, `:765`, `:781`, `:839`).**
    - `R-AD-15` is properly dropped (`:839`), so it is not printed; add its verified lowercase clause (*"a preview is not an import transaction or revision mechanism"*, `evidence/reverification.md:339–340`) to erratum 4 (`:691`) only as a guardrail if ever restored.
    - Clean stale body text: `:681`/`:781` treat Ch 4's `L-26` quote as unresolved (settled at `:855`, `decision-log.md:49`, `ch04.plan.md:1084`); `:683`/`:765`/`:839` cite `ch06.plan.md:555` (now line **602** in `ch06.plan.md`); `:584` says *"7.7.1's and Figure 7-2's"* spoken-request sentence, though `:469` keeps it in Figure 7-2 only.

11. **[Low] Unnumbered headings vs. `"Section 7.M"` pointers & Opening L20 join (`:148`, `:263`, `:314–318`).**
    - `docs/04-format.md:28` specifies unnumbered printed headings (and `:91` asks section refs to name the chapter too); in `7.2.1–7.2.5` (`:314–318`), point by heading title or relative phrasing (matching `ch04.plan.md:5`). In `:148`, `"Warn me once" and "Leave the queue alone."` creates an 8-word non-spine run (`decision-log.md:49`); safe vs. Ch 2 and Ch 4 today, but splitting into two sentences prevents future collisions.

## Checks passed
- **Block-stacking row (`:252`, `:877`):** Uses **"meant"** (not *"asked"*); no L-53 duplication (rides on Ch 4's `L-26`).
- **Specification gaming (`:528`, `:664`, `:855`):** Points back to Ch 4 with no duplicated 12-word quote, no re-teaching, and no Krakovna entry in Additional Resources.
- **`R-AD-14` / `S-08` / `R-AD-02` / `R-AD-15`:** Zero occurrences of `R-AD-14`'s restricted filename/path/project, raw usernames, or home paths; `S-08`/`R-AD-14` 9-word clause and `R-AD-02` 7-word clause match `evidence/reverification.md` verbatim; `R-AD-15` dropped; `X-06` makes no growth-rate gap claim.
- **`From the Floor` (`:576`, `:843`) & `Failure File` (`:594`, `:842`):** Both carry required tokens (`[INTERVIEW]` / `[SCENE NEEDED]`) inside their sentences before the full stop, with 120 words reserved each.
- **`D-30` opening (`:148`):** Plain opening with `[DECISION: D-30]` inside sentence 1 before the full stop.
- **`GAP-03` (`:637`):** Matches `records/gap-lines.md:16, 43` named-problem form without *"lag"*.
- **`{.def}` marks (`:92–95`, `:366`, `:435`, `:467`, `:850`):** Spine `contract` and `oracle` verbatim (with serial comma + `means` avoiding Ch 2 L20 hits); `acceptance example` and `authority grant` are not defined in Ch 2–6.
- **Exhibits & templates (`:173–256`, `:840–841`):** 4 figures (within 4–6) incl. mandatory `Figure 7-1` (*Intent highlighted*, title/alt-text compliant with `ch02.handoff.md:393`) + 1 table (within 1–3); `Figure 7-4` hits the 12-line template excerpt cap (`docs/04-format.md:89`).
- **Asset Note (`:580`):** Present (first chapter per `docs/04-format.md:58`); 3 sentences, 55 body words (57 with label) ≤ 60.
- **Budgets & Ch 2 continuity:** `ch07.budgets.json` sums to **4,030** (all 11 moves within ±20%; `7.8`/`7.11` at −20.0%); planned sections 3,943, Lab 177 body / 180 total (≤ 250), boxes 427 (≤ 520), total 5,139 (95.2% of 5,400); **0** eight-word non-spine shingle collisions against `manuscript/ch02-the-lifecycle.md` and strong Ch 2 delta table (`:27–34`).
