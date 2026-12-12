# v2 Editorial Standard: The Fab-Control Bestseller Spec

Adopted December 12, 2026 (`book/last-commit-v2`) from `tips/v2/*.md` (`the_epic_vision_for_the_last_commit.md`, `feedback.md`, and `specific_changes_and_editorial_feedback.md`). This document binds all v2 drafting, revision, figure simplification, and review passes across all 21 chapters.

## 1. Persona and Unifying Metaphor: The Fab Control Engineer

- **Voice:** Bold, crisp, operational, allergic to hype—a seasoned practitioner explaining control systems across a whiteboard to a peer. Never sound like a defensive compliance auditor or legal clerk hiding behind disclaimers.
- **Unifying metaphor:** **Industrial Process Control for Software.** Just as fewer than ten Micron process-control and fault-detection engineers governed tens of thousands of interacting controllers across a 20,000-wafer-per-month semiconductor fab through observability, hard limits, and clear accountability, autonomous coding fleets are governed by bounded grants, independent checks, and measurable control loops. Weave this thread cleanly across Parts I–IV (not confined to Preface and Chapter 21).
- **Central promise:** *Learn to build an engineering system that can produce, check, deliver, and improve software—and know when that system deserves more autonomy.*

## 2. Separate the Bible from the Lab Notebook (Calm Authority)

1. **Preface-Once Epistemology:** State claim classes, Lab construction rules, and the legal-scope boundary **once, boldly, in the Preface** (*How to Read Claims in This Book*) and once in Chapter 20 (§20.6). Do not repeat *"constructed; not evidence"*, *"illustrative arithmetic, not fleet data"*, *"not legal advice"*, or `[EXPERIMENT NOT RUN]` in running prose on every page. Express open production/hardware/legal gates in clean, natural English (*"live fleet cohorts remain open under E-1"*).
2. **Engine Room → Field Reference Format:** Keep *Engine Room* (or *Field Reference*) boxes focused on the **universal architectural pattern** demonstrated, followed by a concise 2-sentence *Open Edge* note. Remove 12-character Git commit SHAs (`56e97250b487`), internal blocker IDs (`B-01`–`B-13`), and pre-1.0 bug inventories from running prose; house pinned SHAs and live status trackers in the companion repository and Appendix D.
3. **Reader-Mode Zero-Leak Gate:** Zero `[AUTHOR...]`, `[DECISION: D-nn]`, `[A-nn]`, `[E-n]`, `[VERIFY]`, `[COUNSEL]`, `[SCENE NEEDED]`, or `[INTERVIEW]` tokens may print in any reader PDF, EPUB3, or HTML5 edition.

## 3. Narrative Momentum, Openings, and Anti-Bloat Rules (~15–20% Trim)

1. **Visceral Opening-Hook Rule:** Every chapter opens with a Monday-morning operational clash, real war story, or sharp decision question (matching Chapters 1 and 20)—**never** an internal repo README citation or commit-log date.
2. **Complete Early Delegation (Chapter 1):** Within the opening ten body pages, walk the reader through one compact, end-to-end trustworthy delegation (request -> ambiguity -> bounded grant -> plausible broken draft -> exposing check -> repair or truthful stop -> attention cost) before demanding full lifecycle vocabulary.
3. **Zero 4× Repetition:** Tell the `opencode-ssh.md` / unborn-HEAD story **once** in full (Chapter 9); allow at most a one-sentence callback elsewhere. Cut repeated definitions of `validated outcome`, `canon`, `harness`, and `forge` outside their home chapters, and stop resetting W-17's three obligations on every station.
4. **Bite-Only Undercurrents:** In each chapter's Undercurrents section, write deep paragraphs **only for the 2–3 undercurrents that truly bite** in that stage; summarize the remaining undercurrents in a tight 6-row table (or omit thin filler).
5. **Part III Software Cohesion:** Reframe Part III (*Beyond the Lifecycle*) as **The Frontier of the Software Factory**. Keep examples anchored in software engineering (query plans, compiler passes, cache policies, automated search, real-time voice incident triage); compress non-software hardware/EEG/CPU-register detours (Ch 13 DOPE tables trimmed ~70% into a privacy-preserving compiled-data sidebar; Ch 16 focused on 3–4 complete, inspectable campaigns instead of half-redacted cards; Ch 18 CPU-register joule tables cut ~50% in favor of latency budgets, barge-in causal logs, read-back confirmation, and voice-to-contract security).

## 4. Three Distinct Case Threads

1. **Complete Teaching Lab (`W-17`):** Keep W-17's forecast contract genuinely complete (lead time, prediction-time inputs, forecast utility, false-alert cost, temporal split) and advance it at every station—closing the causal loop in Chapter 21 (early warning -> authorized operational intervention -> on-time 05:52 arrival).
2. **Observed Delivery Investigation:** Use ordinary repositories, version control, CI, and our companion public pilots (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-10`) to prove the discipline transfers beyond any private stack.
3. **Flagship Discovery Campaign:** Lead with complete, inspectable software-relevant records (`E-7` cryptographic pilot with its `E7-10` loss, the `356`-formula null, and the cleared fluid screen) rather than blank or uncleared cards.

## 5. Mandatory Technical and Statistical Rigor

1. **Six-Question Verification Model (Ch 7 & Ch 11):** Judge every check—visible or hidden—on six separate axes instead of hiddenness alone: (1) expresses the real obligation, (2) immutable to the worker, (3) executed on the target artifact, (4) behavioral coverage, (5) exposure to iterative optimization, and (6) environment fidelity.
2. **Accurate Action Taxonomy (Ch 7):** Never claim *"reads change zero state, writes can be reversed."* Classify actions by **consequences, confidentiality, recoverability, and reconciliation**.
3. **Conditional Planner Routing (Ch 8):** Present strongest-planner routing as conditional; separate strict primary E-2 outcomes from post-hoc `.py` filename normalization diagnostics.
4. **Merge-Queue Precision (Ch 12):** Distinguish **eager branch refreshing** from **serial queue processing**, and separate **queue wait** from **total integration time**.
5. **Statistical Equivalence Rule (Ch 13):** Follow Lakens (2017): a confidence interval spanning zero does **not** prove equivalence ("parity"). State an explicit equivalence/noninferiority margin or report *"no detected difference within the observed interval."*
6. **Model-Size Discipline (Ch 14):** Treat `30B–100B` parameters as an experimental bracket, never a universal floor; qualify checkpoints by task receipts and amortized unit economics.
7. **First-Artifact Precision (Ch 17):** Retitle Chapter 17 **The First Artifact: From Problem to Committed Solution**. Distinguish *first-artifact commitment before task-specific external feedback* from a single neural forward pass (autoregressive LLMs run one forward pass per emitted token). Separate held-out utility from structural novelty and disclose tier-vs-strategy pairing prominently.
8. **Accounting Reconciliation & Validated Outcome Integrity (App A & App C):** Every worked cohort ledger must sum strictly to its frozen roster (`declined + validated + reverted/reworked + pending + unjudged = roster`). Never call Day-0 task check passes *"validated outcomes."*

## 6. De-Cluttered Figure Standard

- One primary analytical job per graphic; remove redundant badges, nested zoom insets, raw 8-char SHA hashes, and Jaccard decimals from primary visual paths (move technical hashes to captions or companion logs).
- Target secondary label size `8.5–9.0 pt` (floor `>= 8.0 pt`), stroke `>= 0.85 pt`, zero rasters, B&W-safe redundant encodings.
- Separate **capability maps** (what the human still decides) from **empirical charts** (measured outcomes on specific workloads) so order-of-magnitude model rungs are never misread as fleet measurements.

## 7. v3 Control-Loop Depth, Runnable Blueprints & Zero-Stutter Standard

1. **Control-Loop Spine:** Frame the six-stage lifecycle explicitly as an industrial control loop (**Plant** = canonical codebase, **Setpoint** = executable contract, **Controller** = harness & fleet controller, **Independent Sensor** = protected oracles & merge witness, **Interlock** = deterministic hooks & grants, **Actuator & Historian** = agent-native forge & release record, **Outer Optimization Loop** = evals & bounded search) with six nested time-constant loops (turn, task, merge, release, learning, innovation).
2. **Depth Over Outline Stubs:** Collapse thin 40–70 word `###` micro-subsections into deep, multi-paragraph `##` sections (`< 450` total headings across the 21 chapters). Retire repetitive FoDE boilerplate headings (`Whom You'll Work With`, `Key Engineering Considerations for...`) in favor of domain-specific operational headings while preserving `{#sec-X-Y}` anchors.
3. **Zero Ledger Stutter in Running Prose:** Never repeat `GAP-xx`, `E-xx`, `"December 11, 2026"`, or `"remains open"` in running body paragraphs after stating the claim class once; keep ledger IDs in boxes, footnotes, and Appendices C–D. Never repeat `Open Problems` inside `Conclusion`.
4. **Runnable Blueprints & Public Stack Links:** Print real public stack URLs (`github.com/neverhuman/jankurai`, `/jeryu`, `/admiralty`) and companion repository paths, reconciled release versions (`jankurai 1.7.6` auditor / `0.9.0` standard / `1.9.0` schema, `admiralty 0.1.0` source preview, `jeryu` forge), complete catalogs (`HLT-001`–`HLT-048` summary & Top 10, `PL001`–`PL013`, `PB001`–`PB004`, `F1`–`F8` & `I1`–`I11`), complete 12-field JSON error contract, 3-Hook Interlock Spec, Legacy vs. Agent-Native Forge matrix, Change-Model VCS comparison (`Git worktrees`, `Jujutsu`, `GitButler`, `Sapling`), and Nightly Innovation Loop YAML.
5. **Single Authorial Voice & Terminology Hygiene:** Use consistent first-person `"I"` for the author (reserving `"we"` for team execution), one product ladder (`s-MVP -> solid MVP -> enterprise product`), one verification name (`six verification questions`), one clean visual label per Lab box (no doubled `[LAB]` inside `The Lab (constructed)`), and chronological W-17 Lab dates (incident July 15, 2026 -> contract July 16 -> release `rel-w17-20260722-01`).
6. **Strict Thesis Discipline:** Ch 3 `T-10` distinguishes *screening leverage* from *outcome leverage* inside Appendix A's multiplier template; Ch 8 `T-03` leads strictly with the pre-registered E-2 result before noting post-hoc `.py` normalization; Ch 9 never misdescribes E-2 post-hoc rescoring as a re-run harness change.

