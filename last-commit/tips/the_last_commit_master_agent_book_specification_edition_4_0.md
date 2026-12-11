# The Last Commit: Agentic Engineering and the Path to the 1Mx Engineer
## Master Self-Contained Agent Production Specification (Edition 4.0)

**Cover Line:** *How to build the software that builds itself.*  
**Author:** Jepson Taylor · **Baseline Date:** 9 December 2026  
**Target Form Factor:** 24 Chapters · 7 Parts · 3 Movements · 6 Runnable Technical Appendices (~490 pages / ~168,000 words)  
**Structural Benchmark:** *Fundamentals of Data Engineering* (Joe Reis & Matt Housley, O'Reilly, 2022)

> **AGENT BOOTSTRAP RULE:** This single file is the complete, authoritative specification for planning, drafting, verifying, and assembling *The Last Commit*. If any downstream prompt conflicts with this document, **this document wins**. Never invent statistics, commit hashes, scenes, or citations; use explicit `[AUTHOR INPUT: A-XX]` or `[VERIFY primary]` tags wherever evidence is pending.

---

# SECTION 1: BOOK BIBLE & ARCHITECTURAL CHARTER

## 1.1 Vision, Spirit, and the Double Meaning of the Title
A team can buy more model capacity in an afternoon. It takes far longer to reshape a codebase so machines can reason over it without entropy, decide what models are allowed to touch, prove independently that a generated change works, recover cleanly when it fails, and turn yesterday's verified traces into tomorrow's competitive advantage.

*The Last Commit* is the engineering bible for teams fighting for **100% autonomous software engineering, algorithmic invention, and machine-speed operations**. Like *Fundamentals of Data Engineering* (FDE), it refuses to be a short-shelf-life tutorial for this quarter's frameworks. It teaches the **immutable lifecycle, canonical substrate, cross-cutting undercurrents, architectural trade-offs, and honest operational blockers** that will outlast today's model leaderboards.

### The Two Meanings of *The Last Commit*
1. **The End of Manual Keystroke Authoring:** Software engineering is crossing a threshold where typing the next patch by hand is no longer the fastest, safest, or cheapest way to ship reliable systems.
2. **The Permanence of Human Commitment:** Even when agents write, test, and integrate 97%+ of code changes, a human still *commits* the organization—owning intent, authority boundaries, verification standards, release activation, and legal/ethical accountability when the system fails.

### Definitions of Headline Phrases
* **"100% Autonomous Programming":** Never means zero human accountability. It means **zero manual keystroke authoring and zero line-by-line code reading on a bounded, explicitly specified class of changes**—from intent intake through decomposition, execution, verification, exact-head merge, canarying, and data-preserving rollback—while humans retain authority over *what to build*, *policy/budget bounds*, *release activation*, and *kill switches*.
* **"1Mx Engineer":** Strictly defined as a **peak leverage multiplier on searchable, machine-checkable workloads** (e.g., evolutionary CAD/algorithm search across 300,000 evaluations, high-volume canonical synthesis, automated research sweeps), never as a blanket average across every hour of a human engineer's job. Every multiplier obeys the **Multiplier Honesty Rule**: name the baseline, the unit, the workload class, and the human denominator $h$.

---

## 1.2 The Validation Law & Four Core Claims

### The Validation Law (One-Sentence Thesis)
$$\text{Leverage} \le \frac{1}{h}$$
Where $h$ is the share of each unit of work requiring human attention. **Leverage is bounded by the cost of validation, so every tenfold gain comes from moving the human one level higher up the validation stack.**

### Four Core Claims Defended Across the Book
1. **The Validation Bound:** Autonomy follows verification, not model IQ. Without independent behavioral proof, faster code generation merely accelerates defect production. *(Ch. 1, 3, 11)*
2. **The Agent-First Thesis (One Diagnosis, Three Structural Remedies):** Codebases, source-control platforms, and foundation models were all shaped for human authors operating at human pace. Frontier models are **trained on the wrong thing** (five structural mismatches: human entropy, static snapshots, plausibility labels, ambiguous habitats, and broad-but-unreliable economics). Fixing autonomous engineering requires **Three Structural Remedies**:
   - **Remedy 1 · Reshape the Code (Substrate):** Agent-first canonical standards (`jankurai`) and language/entropy reduction *(Part II, Ch. 5–6)*.
   - **Remedy 2 · Rebuild the Platform (Forge):** Replacing human-speed PR platforms (GitHub/GitLab) with an exact-head, agent-native Rust forge (`jeryu`) *(Part IV, Ch. 11–13)*.
   - **Remedy 3 · Retrain the Model (Weights):** Fine-tuning compact 30–100B canonical coding specialists on verified traces and objective-preserving compiled data (`dope`) *(Part V, Ch. 14–16)*.
3. **Decomposition Economics:** Frontier reasoning belongs in the **workplan**—breaking ambiguous goals into disjoint, checkable contracts with protected base-failing tests. Compact, low-token-budget models belong in the **patch**. *(Part III, Ch. 8–10)*
4. **Dynamic IP:** As the marginal cost of regenerating source code and algorithms collapses toward zero, static codebases and slow snapshot patents cease to defend the firm. The durable moat is **Dynamic IP**: a firm's maintained, provable, and lawful ability to regenerate a superior, verified solution whenever data, hardware, or constraints shift. *(Part VI–VII, Ch. 20, 22)*

---

## 1.3 The Architectural Spine (Direct Homage to FDE)

### A. The Six-Stage Agentic Engineering Lifecycle Resting on One Canonical Substrate
```text
+-----------------------------------------------------------------------------------+
|                        AGENTIC ENGINEERING LIFECYCLE                              |
|                                                                                   |
|  [1. Intent] -> [2. Decomposition] -> [3. Execution] -> [4. Verification]         |
|       ^                                                        |                  |
|       |--------- [6. Learning & Invention] <--- [5. Integration & Ops] -----------|
|                                                                                   |
|  ===============================================================================  |
|   SUBSTRATE: Agent-First Canonical Codebase (Normative Grammar, Maps, Low Entropy)|
|  ===============================================================================  |
|                                                                                   |
|  UNDERCURRENTS:                                                                   |
|  [Verification & Proof] [Authority & Security] [Entropy & Standards]              |
|  [Observability & Provenance] [Economics / TokenOps] [Human Accountability]       |
+-----------------------------------------------------------------------------------+
```

1. **Intent (`INT`):** Turning human goals (spoken or written) into unambiguous, testable contracts, invariants, and negative boundaries.
2. **Decomposition (`DEC`):** Spending frontier reasoning to break large workplans into disjoint, dependency-ordered, lint-verified task packets.
3. **Execution (`EXE`):** Running bounded, recoverable workers in isolated worktrees/workcells under strict token and tool budgets.
4. **Verification (`VER`):** Proving correctness without human reading via static canonical audits (`jankurai`), protected behavioral oracles, and independent replay.
5. **Integration & Operations (`ITG`):** Merging at exact head on an agent-native forge (`jeryu`), canarying, observing 14-day survival windows, and executing data-preserving rollbacks.
6. **Learning & Invention (`LRN`):** Converting verified traces and compiled locked real data (`dope`) into leak-proof evals, 30–100B canonical specialists, autonomous research loops, and single-shot algorithm synthesis.

### B. Six Cross-Cutting Undercurrents
1. **Verification & Proof:** *"No proof, no merge; no receipt, no trust."* Static posture vs. runtime behavioral witness.
2. **Authority & Security:** Least-privilege tool grants, folder-jailed Linux workcells, admission control, and hard prohibition on agent self-approval.
3. **Entropy & Standardization:** Canonical grammars, reduced language count, bounded file/function sizes, structured 12-field error contracts.
4. **Observability & Provenance:** Every commit, trace, token count, and voice turn bound to immutable digests, commit trailers, and hash-chained causal ledgers.
5. **Economics & Routing (TokenOps):** Fully burdened cost per *independently validated, 14-day surviving production outcome*—never cost per line or raw token.
6. **Human Accountability & Governance:** Explicit escalation gates, release sign-off, kill switches, IP/rights lineage, and non-delegable human commitments.

### C. Six Zeros on One Floor: The Leverage Ladder
* **The Floor (Substrate):** Canonical codebase (`jankurai`) — removes ambiguity before scaling agents.
* **1st Zero ($10^1$, Assumed Baseline):** Interactive copilot / single-turn assistance.
* **2nd Zero ($10^2$, Delegation):** One recoverable worker left unattended in a harness.
* **3rd Zero ($10^3$, Parallelism):** Multi-agent fleet (`admiralty`) with frontier decomposition + cheap tiered execution.
* **4th Zero ($10^4$, Self-Verification):** Protected oracles + agent-native Rust forge (`jeryu`) removing human PR review as the bottleneck.
* **5th Zero ($10^5$, Self-Improvement):** Closed-loop evals, traces, compiled real data (`dope`), and 30–100B canonical specialists.
* **6th Zero ($10^6$, Invention):** Evolutionary search, auto research, and single-shot problem-to-solution foundation models generating Dynamic IP.
* **Denominator Protection (Voice Spine):** Low-power ASR + real-time reasoning + streaming TTS (`jsr`/`xsr`/`isr`) keeps human steering from becoming the final serial constraint.

### D. Twelve Principles of Good Agentic Architecture
1. Collapse entropy before scaling intelligence.
2. Spend frontier reasoning on the plan, not the patch.
3. Never trust a self-reported pass; separate writer from verifier.
4. Make every task recoverable, bounded, and idempotent.
5. Isolate authority by default (fail-closed workcells, read-only grants).
6. Gate the exact head at machine speed (no stale-branch merges).
7. Price outcomes, not tokens (14-day surviving change is the unit).
8. Preserve the downstream objective when real rows cannot move.
9. Build to delete transitory scaffolding (two-way doors for prompts/wrappers).
10. Keep humans at the commitment boundary (intent, release activation, kill switch).
11. Publish the Gap Ledger beside the headline.
12. Own the generator, not the snapshot (Dynamic IP).

---

## 1.4 The Running Teaching Case (`Order W-17`) & Three Set Pieces
Every chapter advances one constructed, clearly labeled teaching case (**`Order W-17`**):
* **The Incident:** An export pipeline owes a customer a daily file by **06:00 `America/New_York`**. At **05:58** (`09:58 UTC` on `2026-07-15`), the internal export job turns green. At **06:07** (`10:07 UTC`), the file reaches the customer—seven minutes late. Every check is green.
* **The Three-Sentence Commissioning Prompt:**
  > *"Tell me which builds will miss their deadline. Warn me once. Leave the queue alone."*
* **Continuity Rules:** Always preserve service date `2026-07-15`, timezone `America/New_York`, and exact UTC instants (`09:40` decision, `09:58` internal finish, `10:00` SLA deadline, `10:07` customer arrival). Never expand `W-17`'s authority beyond read-only queue access.
* **Three Dramatic Set Pieces:**
  1. **Set Piece #1 — The Second Warning (Ch. 11):** `W-17` passes static audit (92/100) and all unit tests, then fires two alerts on a dropped ACK; only the held-back replay oracle catches it.
  2. **Set Piece #2 — The Interruption (Ch. 21):** Operator interrupts mid-readback (*"I meant six in New York—and confirm you left the queue alone"*); two-stage barge-in halts TTS, logs spoken and *unspoken* text to the 6-lane Tape, and proves no queue mutation fired.
  3. **Set Piece #3 — The Clean-Room Rebuild (Ch. 24):** A second team takes an empty repo, `W-17`'s contract, canonical profile, harness invariants, and oracle, loses permission to an old input, and makes their **Initial Commit**.

---

# SECTION 2: MULTI-AGENT WRITING, VERIFICATION & HONESTY PROTOCOL

## 2.1 Standardized 9-Part Chapter Anatomy
Every chapter (1–24) MUST follow this exact skeleton:
1. **Opening Scene & Decision (1 page):** Open on a sourced scene (`S-XX`) or `[AUTHOR INPUT: A-14]`. State the **one concrete engineering decision** the chapter enables. Zero meta-announcements.
2. **Lifecycle, Substrate & Rung Locator (¼ page):** Place the chapter on the 6-Stage Lifecycle + Substrate diagram and Six Zeros ladder.
3. **Core Principles & Architecture First (45–50%):** Teach durable, vendor-neutral systems mechanics before naming tools. Include schemas, state machines, CLI traces, or Mermaid specs.
4. **Bold Claims in `Thesis / Evidence / Test` Form:** State bold claims with explicit scope and falsification tests.
5. **Steelman Opposing Case & Dated `My Advice (Late 2026)` (10–15%):** Argue the strongest counter-case fairly, then give a dated verdict with a 12–24 month re-evaluation horizon.
6. **Engine Room Witness (or Campaign Card) (15–20%):** Ground theory in a real system using the 4-column **Wins | Gaps | Blocker | How It Closes** table (or 9-field Campaign Card in Ch. 19).
7. **Running Case Advancement (`Order W-17`, 1 page):** Produce the exact artifact specified for the chapter.
8. **Whom You'll Work With & Undercurrents (1.5 pages):** Name upstream/downstream stakeholders and analyze the 2–4 most relevant Undercurrents.
9. **Uniform Closers (1 page):** **Failure File** · **Where the Human Stays** · **Known Gaps (`B-XX` / `E-XX`)** · **Reader Acceptance Test** · **Handoff & Additional Resources**.

## 2.2 Reusable Body Templates

### `Thesis / Evidence / Test` Box
```markdown
> **Thesis (Author Position):** [Bold claim in first person.]  
> **Evidence Today:** [Exact measured scope, denominators, CIs, and ledger IDs—or explicit structural hypothesis.]  
> **Falsification Test:** [Exact experiment `E-XX` and stop condition that would overturn the thesis.]
```

### `Engine Room Witness` Table
```markdown
| Verified Wins | Honest Gaps | Primary Blocker | How It Closes |
| :--- | :--- | :--- | :--- |
| ... | ... | `B-XX (P0/P1/P2)` | `E-XX` + concrete engineering condition |
```

### `9-Field Campaign Card` (Mandatory in Ch. 19)
1. **Objective & Chooser** · 2. **Evaluator & Tier** (screen vs. report vs. physical) · 3. **Algorithm & Search Structure** · 4. **Budget & Compute** · 5. **Equal-Budget Control** · 6. **Result (with CI/p-value & denominator)** · 7. **Failures & Discarded Work** · 8. **Current Status & Boundary** · 9. **Rights & Provenance**.

## 2.3 Six Claim Classes & Twelve Hard Red Lines
**Claim Classes:** `[C1 · Measured Internal]` · `[C2 · Measured External]` · `[C3 · Structural Mechanism]` · `[C4 · Scoped Hypothesis]` · `[C5 · Constructed Teaching Case]` · `[C6 · Author Advice]`.

**Twelve Hard Red Lines (Instant `BLOCK` by Verifier Agent):**
1. **Zero Fabrication:** Never invent scenes, numbers, citations, commit hashes, or quotes. Use `[AUTHOR INPUT: A-XX]` or `[VERIFY primary]`.
2. **Zero Denominator Stripping:** Never print a percentage without its numerator, denominator, cohort rule, and CI where known.
3. **Zero Hidden Nulls:** Never omit zero-crossing CIs (`dope` vs. ARF, `Step18`, `jsr` live WER) or `HOLD`/failed-lane verdicts.
4. **Static $\neq$ Behavioral:** Never claim static auditing (`jankurai`) proves runtime behavioral correctness.
5. **Parity Honesty:** Never claim `jeryu` has `"100% GitHub parity"` or is `"100% Rust"` without printing the compatibility matrix (`501` releases, read-only GraphQL subset, design-stage merge queue, stale GitHub mirror, `jeryu-web` TypeScript frontend).
6. **Version Pinning:** Always attach exact version (`xsr` v1.1.0 vs. v4.0.0 vs. v5.0.0; `jsr` live vs. final pass).
7. **Screen $\neq$ Physical:** Never describe computational CAD/fluid screens (`Jarambit`, `Joil`) or software latency timestamps (`isr`) as physically built or acoustically measured results.
8. **No Borrowed IP Names:** Never use `"JARVIS"`; use repository names (`jsr`/Isosyll, `xsr`, `isr`).
9. **No Brochure Tone:** Principles come first; the reader must get 100% value without installing any NeverHuman tool.
10. **Mandatory Steelman:** Every controversial claim MUST include a fair opposing section before `My Advice`.
11. **Sanitization Gate:** Never leak private hostnames, absolute local paths, credentials, or unsanitized account names.
12. **Continuity Gate:** Every chapter MUST advance `Order W-17` consistently and land the exact handoff to the next chapter.

## 2.4 Four-Stage Multi-Agent Loop & Dispatch Prompts
1. **Architect (Frontier Tier):** Reads Sections 1–3 + target chapter in Section 4 → emits `plans/chNN.plan.md`.
2. **Drafter (Tier `S` or `C` per chapter):** Reads `plans/chNN.plan.md` + `receipts/ch(NN-1).handoff.yaml` → writes `manuscript/chNN.md` + `claims/chNN.claims.md`.
3. **Adversarial Verifier (Different Model, Fresh Context):** Audits `manuscript/chNN.md` against the 12 Hard Red Lines and Section 3 Ledger → emits `receipts/chNN.verify.yaml` (`pass` | `block`).
4. **Human Author & Reviewers:** Supply `[AUTHOR INPUT: A-XX]`, run specialist reviews, and sign `receipts/admissions.md`.

```yaml
# Mandatory Handoff Record Schema (receipts/chNN.handoff.yaml)
chapter: "chNN"
title: ""
word_count: 0
model_tier_plan: ""
model_tier_draft: ""
model_tier_verify: ""
evidence_ids_used: []
blockers_cited: []
author_inputs_open: []
verify_primary_pending: []
w17_artifact_produced: ""
w17_state_handoff: ""
red_line_verdict: "pass | block"
defects: []
human_admission: "pending | admitted | returned"
```

---

# SECTION 3: MASTER EVIDENCE, GAP & BLOCKER LEDGER (9 DEC 2026)

## 3.1 Pinned Repositories & Verified Facts (`R-*`)
* **Jankurai (`b9d5e05d34b8`, auditor 1.7.6; standard `c9ad653a1c15`, v0.9.0):**
  - `R-JK-01`–`04`: Thesis *"No proof, no merge; no receipt, no trust"*; 48 stable rule IDs (`HLT-001`–`048`); *"Score is posture. Witness is decision. Conformance is pass/fail"*; closed enum (`pass`, `review`, `block`, `ratchet_fail`, `release_fail`); levels `HL0`–`HL5`.
  - `R-JK-05`–`08`: 5 machine maps (`AGENTS.md` pointer, `owner-map.json`, `test-map.json`, `generated-zones.toml`, `standard-version.toml` + CI `repo-score.json`); hard caps (Rust file 350 lines, fn 70 lines, React 280 lines, agent doc 180 lines); 12-field Agent-Friendly Exception Contract (`name`, `purpose`, `reason_code`, `message`, `common_fixes`, `docs_link`, `owner`, `retryable`, `severity`, `correlation_id`, `source`, `contract_version`); Reference Profile (Rust+TS/React/Vite+PG, exception-only Python) separated from Core.
  - `R-JK-09`–`14`: 30 public repos field scan (6 May 2026): min 14, max 47, avg **33.0/100** (20,024 findings); hub self-score 91/100; stack rubric scores (Rust+TS+PG 94, Go 90, .NET 89, JVM 87) explicitly labeled *synthesis scores, not lab measurements*; static-only (no runtime/cloud IAM); 10 fixture dirs; no-write-first advisory → ratchet rollout; key-signed Linux x86-64 binaries only.
  - `R-JK-15`–`19`: *"The scarce resource is rejection"*; ~40-pattern vibe-coding failure catalog; 5-level enforcement hierarchy (compiler → CI → machine maps → local docs → root prose); Adapter model compiling one canon to `AGENTS.md`/`CLAUDE.md`/`.cursor/rules`/`SKILL.md` (*no adapter may grant what canon denies*).
* **Admiralty (`56e97250b487`, source preview `0.1.0`, MIT):**
  - `R-AD-01`–`05`: Local-first Rust HTTP + SQLite event store + React/TS/Vite console (zero Python, `R-AD-13`). Owner → Admiral → Commodores → workers. Opt-in `trusted_local` harness: isolated Git worktree per task, commit trailers (`Agent-Task`, `Agent-Model`, `Agent-Session`), detached verification lane, serialized merge train, per-run tokens revoked on exit. Deterministic pre-token plan lint `PL001`–`PL015` & preflight `PB001`–`PB004` (`1 MiB` / `1,000 tasks` cap, `R-AD-15`). Offline seeded-fault suite `F1`–`F8` (real Git + SQLite + fake provider). 12-order live comparative benchmark has not run with live providers.
  - `R-AD-06`–`12`: Routing Playbook (17 Oct 2026): start on cheapest tier (`T0`–`T4`), escalate one tier only on objective failure; written justification for top tier; never escalate around a gate. Own-model `Ornith` T0 qualification (18 Oct 2026, `R-AD-09`): Attempt 1 exited `0` in 97.565s leaving stub intact (checkout/contract defect); after fix, 30.039s passing 80/80 cases. General native execution unqualified; container/remote runners are Phase 3 (`R-AD-10`). Attention governors (`R-AD-11`): 12/4/2 wakes per 60 ticks, 8 KiB body cap. Economics (`R-AD-12`): fixed cohorts, `unknown` $\neq$ `0`, `savings_claim` always `false` without causal cohort.
  - `R-AD-14`–`23`: Standing orders (*"Never invent hashes, never loosen criteria"*); per-task handoff (*"Escalated models read first"*); **97% Luna Audit (`R-AD-18`):** 18 Oct 2026 CSV (1,126 rows, 6 project streams): 351 judged tasks; **223 first judged on Luna: 216 pass, 5 fail, 2 escalated = 96.86% (95% Wilson CI: 93.7%–98.5%; 145/149 = 97.3% post-05:00Z collector fix)**. By project: `61/61`, `47/47`, `39/41`, `33/36`, `35/36`, `1/2`. **Caveats:** 128 other judged tasks (36.5%) started on stronger/other tiers; self-reported fleet-lead judgments (`R-AD-07`); token counts on only **4 of 683** cheapest-tier rows (3/223 first-judged). Credit proxies (`R-AD-19`): T1 `12.5`, T2 `250` (20×), T3/T4 `1,250` (100×). Attribution coverage ~57–59% (`R-AD-20`). Model-guard kills rogue provider agents (`R-AD-21`). Rollout/rollback runbooks documented (`R-AD-23`).
* **Jeryu (`ddad62bee9e3`, `v5.0.0-split.0`, Apache-2.0):**
  - `R-JY-01`–`16`: Local-first Rust-core GitHub-dialect forge (`gh` v2.45.0 REST parity) across 11 split repos (`jeryu-web` is Vite/React/TS, `R-JY-11`). Authoritative origin; exact-head gated merge on dedicated gate host; centrally pinned receipt-verified auditor; unprivileged Linux workcell (Landlock, seccomp-bpf, `no_new_privs`, cgroups v2, no Docker/sudo, fail-closed, `R-JY-08`); cosign-verified installer; 19 tested ADRs. Human boundary by design (`R-JY-03`): deciding what to build, approving release, activating deployment. Outcome Scorecard (`R-JY-07`): 14-day survival without revert/rework/incident; median/p85; missing denominator = `unknown`. **Honest Gaps:** GraphQL is small read-only subset (`501` with REST hint, `R-JY-05`); hosted releases return `501` (`R-JY-13`); merge queue is design-review only (`R-JY-06`); GitHub mirror push not yet working (`R-JY-04`); Phase 0 single shared agent account (`R-JY-09`).
* **DOPE (`3808969b45fa`, v3.0.0 / v4.0.1, MIT):**
  - `R-DP-01`–`09`: Pure Rust. Compiles private tabular dataset + target into $\le$ **2,048-byte** synthetic generator without moving raw rows. v3 dev splits (4× sampling): **DOPE 87.94 Transfer Score** (median 1,787B) vs. ARF 77.2, Gaussian copula 40.2, TVAE −3.9, CTGAN −69.2, uncapped real copy 96.1, fixed 2,048B row subsample **2.63**. Paired DOPE − ARF = `+10.8` (**95% CI `[-3.5, +29.5]`**, includes zero). Discriminator AUC `0.967`; ARF wins regression (`92.9` vs. `86.3`) and held-out MLP; no formal DP; **tabular-only**; `STATUS.md` marks v3 `selection_exposed_validation`. v4.0.1 ships learned `SingleEncV8` weights (+0.5 to +3.4 TS on 6 dev panels) yet overall scientific status remains **`HOLD`** under frozen v4 pre-registration bar.
* **Speech Spine (`jsr` `5b69bf1a9250`, `xsr` `491381dfeba2`/`3c16f6c6`/`865ade6`, `isr` `325a57409e15`):**
  - `R-VX-01`–`05`: `jsr` (Isosyll, pure Rust, Apache-2.0, bit-exact across 18 cross-ISA runs): 1 pinned Zen 2 core live mode = **31.5× RT**, **0.331 J/audio-s** (CPU-domain registers, not wall power), 160 ms chunks, 60 MB INT8, 328 MB RAM — **2.2× throughput at 57% CPU energy** of Zipformer INT8 (`0.593 J/audio-s`; Whisper.cpp Tiny `10.216 J/audio-s`). Live WER delta vs. Zipformer **inconclusive** (`+0.09 [-0.12, +0.30] pp`); final pass uses *more* energy (`0.721 J/audio-s`) for `−0.93 pp` better WER; live mode released by owner override after missing registered edit gates (`R-VX-11`). v5.0.0 speech-gated sleep on M4 Max: silence **−60.0%**, sparse **−31.9%**, dense continuous speech **+5.85% (disclosed)**, p95 wake 23.4 ms; 10-burst playback witness under investigation.
  - `R-VX-06`–`10`: `xsr` v1.1.0 (pinned in `isr`): M4 Max 77.4× RT, **82.9 ms True Audible TTFA**, 81.1 MB RAM, 2.48% recognizer WER; Zen 2: 29.4× RT / 87.0 ms TTFA; no human listening panel. `xsr` v4.0.0 (48 kHz) UTMOS22 `4.140–4.154`, 863/1,099 whole-sequence text accuracy; v5.0.0 head 72.0× RT / 9.78 ms compute TTFA on M3 Ultra. `isr` full-duplex runtime: dynamic hangover (160–900 ms), 300 ms merge, backchannel tolerance, echo cancellation, two-stage barge-in, **The Tape** (6-lane hash-chained log: `heard`, `known`, `thought`, `did`, `said`, `meta`, logging spoken + *unspoken* text on interrupt), policy-gated MCP hub, critic + sealed-split adapter tuning. Benchmarks use software milestones & simulated echo (no room acoustic loopback yet).
* **Invention Campaigns (`R-OT-01`–`08`, `R-EZ-01`):**
  - `Jarambit` v6.1.2 (`R-OT-02`, `04`): 247 warm-started islands × 20 rounds = **296,400 evals**; pooled best `63.4 → 75.5` vs. fresh-start `59.6`; design of record `74.40` (88.4 g, min load margin `1.094`, 1 continuous-penalty geometric overrun); earlier `0/4` failed wave; **computational only, not printed/tested**.
  - `Joil` (`R-OT-05`): Forge lane beat equal-budget random **8/8 seeds** ($p = 0.0039$); repaired original lane **did not beat** random; **screen results only, not tested in water**; automated claims audit.
  - `Step18` (`R-OT-06`): 356 candidate formulas on PA STRONG-R synthetic file; test ROC-AUC CIs cross zero; two validation reversals; decision: **keep original baseline**.
  - VEOX *Unnatural Selection* EEG (`R-OT-07`): XGBoost `0.9008`, AutoGluon `+6.3%`, evolved `+7.0%`; adaptive fusion $u_i = 0.7 H(p_i) + 0.3(0.5 - |p_i - 0.5|)$, $s_i = (1+u_i)^{-1/\tau}$, $w_i = s_i/(s_1+s_2)$; published snippet uses pass-through expansion.
  - Move42 / InnovationZero (`R-OT-08` †): 36 gens, 7 promotions, 375,522 rows; **353/1,649 (21.41%)** regression wins vs. TabFM Ensemble (473 canonical recipes); sealed first-proposal rank 14/98 (Elo 1108.8), bounded probe 7/98; private manuscript (`A-08`).
  - `EurekaZero` / `JAIN` (`R-EZ-01` †): Warm 10-task synthetic regression pilot returning complete fitted Rust in **median 13.26 ms** (+ separate **0.394 s** compile, 10/10 built); joint novelty + held-out utility gated on `A-07` / `E-7`.

## 3.2 External Sources (`X-*`)
`X-01` Addy Osmani *Agentic Engineering* (O'Reilly 2027) · `X-02`–`05`, `X-16` Recursive AI *Eureka Machine* & *Flint* (Oct 2026, 40B/2.5B active MoE, <4 months, needs workplan breakdown, Socher talk on ungameable evaluators) · `X-06` METR Q4 2026 (110-day horizon doubling) · `X-07` `karpathy/autoresearch` (Mar 2026, 5-min budget) · `X-08`–`14`, `X-20`, `X-24` Auto-research & Agentic RL (`EurekAgent`, `AgentDiscover`, `SWE-Spot`, `SWE-smith` 32B @ 40.2% SWE-bench Verified, `QLoRA`) · `X-17` DeepMind `AlphaEvolve` · `X-18` `SWE-agent`/`OpenHands`/`Gas Town` · `X-19` `MotherNet` (ICLR 2025) · `X-21` DORA & SLSA v1.2 · `X-22` USCO AI Report, USPTO Nov 2025 inventorship, WIPO trade secrets (`[COUNSEL]`) · `X-23` GitHub cloud agents & GitLab Duo · `X-25` `[VERIFY primary]` Karpathy "agentic engineering" (Feb 2026) · `X-26` GitLab Transcend (June 2026) · `X-27` `[VERIFY primary]` GitHub Octoverse 2026 (>40% PRs by agents) · `X-28` `[VERIFY primaries]` Nov 2026 Git backend rebuilds · `X-29` Agentic AI Foundation (Linux Foundation, `AGENTS.md`).

## 3.3 Ranked Engineering Blockers (`B-01`–`B-14`)
* **P0 (`B-01`):** Behavioral acceptance oracle (static/self-reported passes miss runtime bugs).
* **P0 (`B-02`):** Full-intake cohort & 100% token attribution (`E-1`).
* **P0 (`B-03`):** Authority, isolation & native recovery (native `admiralty` loop + container/workcell runner + per-agent `jeryu` bots + rollback receipt).
* **P1 (`B-04`):** Frontier planner vs. cheap worker causal lift (`E-2`).
* **P1 (`B-05`):** Canonical standard & entropy causal lift (`E-3`).
* **P1 (`B-06`):** `jeryu` parity, merge queue, hosted releases & mirror push (`E-5`, `E-10`).
* **P1 (`B-07`):** Dynamic IP rights lineage & grant-withdrawal drill (`E-9` + Counsel).
* **P1 (`B-08`):** `dope` sealed family-disjoint confirmation panel & formal DP (`E-8`).
* **P1 (`B-09`):** 30–100B canonical coding specialist 2×2 factorial (`E-4`).
* **P2 (`B-10`):** Single-shot vs. search zero-feedback fair race (`E-7`).
* **P2 (`B-11`):** Whole-device ASR wall/battery power proof (`E-6a`).
* **P2 (`B-12`):** Acoustic room loopback + barge-in + forge action (`E-6b`).
* **P2 (`B-13`):** Public clearances for private invention manuscripts (`A-07`, `A-08`, `A-09`, `A-20`, `A-21`).
* **Ed. (`B-14`):** Author opening scenes & 10–15 external team interviews (`A-14`).

## 3.4 Sourced Scene Bank (`S-*`) & Blocking Author Inputs (`A-*`)
* **Scenes:** `S-01` Night default changed (17 Oct) · `S-02` Exit 0, verification 1 · `S-03` Rebase Day (18 Sept) · `S-04` 30 repos avg 33 · `S-05` Interval includes zero · `S-06` "Not yet working" · `S-07` Metric with warning label · `S-08` "Never invent hashes" · `S-09` Planner that must not code · `S-10` 30 quiet minutes · `S-11` Zero of four (`Jarambit`) · `S-12` Evaluator gamed · `S-13` Top-tier justification · `S-14` Author's last hand-written commit (`A-14`) · `S-15` Hour number jumped 11%→90%+ · `S-16` 216 of 223 · `S-17` 501 Not Implemented · `S-18` Inconclusive WER beside 57% energy · `S-19` Dense speech +5.85% · `S-20` Not claimed as soak pass · `S-21` Model guard kills rogue agent · `S-22` Approval removed, not faked · `S-23` "Break the task up" (`Flint`) · `S-24` Selection-exposed · `S-25` Unspoken text on barge-in · `S-26` 160 tasks, 34 done, 1 accepted · `S-29` Two lanes, two answers (`Joil`) · `S-30` Two classifiers disagree (VEOX EEG).
* **Author Inputs (`A-01`–`A-21`):** `A-01` (`E-1`), `A-02` (`E-6a`), `A-03` (`E-6b`/`D-14`), `A-04` (`E-5`), `A-05` (`E-4`), `A-06` (`E-9`/Counsel), `A-07` (*EurekaZero* public artifact), `A-08` (*Move42* clearance), `A-09` (`Jarambit` latest status), `A-10` (full token cost), `A-11` (`E-3`), `A-12` (12-order live harness), `A-13` (fleet scale), `A-14` (personal scenes & 10–15 interviews), `A-15` (`dope` non-tabular), `A-16` (voice names), `A-17` (`E-2`), `A-18` (sanitization), `A-19` (5 mismatches review), `A-20` (campaign currency), `A-21` (`Step18` permission & ethics).

---

# SECTION 4: COMPLETE 24-CHAPTER MASTER BLUEPRINT

## MOVEMENT 1 · THE MAP — PART I: FOUNDATIONS & WHY MODELS ARE TRAINED ON THE WRONG THING

### Chapter 1. The Last Commit: Agentic Engineering Described (~18 pp · Tier `S`)
* **Promise:** Define Agentic Engineering precisely, distinguish manual coding from human-committed autonomous delivery, and place any team on a 3-stage maturity model.
* **Opening Scene:** `S-14` (`[AUTHOR INPUT: A-14]`) + `Order W-17` (05:58 green job / 06:07 customer arrival).
* **Sections:** **1.1** A Green Build Can Deliver the Wrong Outcome · **1.2** Agentic Engineering Defined (the two meanings of *The Last Commit*, `X-01`, `X-25`) · **1.3** How Software Leverage Evolved (history rhymes with FDE Ch. 1; vibe coding = Big Data 2012) · **1.4** Autonomy Maturity (Stages 1–3) & Type A (Adopt) vs. Type B (Build) Continuum · **1.5** Whom You'll Work With (upstream, downstream, C-suite) · **1.6** Closing `W-17` (Annotated Request: 3 obligations + negative boundary), Failure File (`R-AD-02`), Acceptance Test.
* **Agent Goals & Instructions:** Hook staff engineers and CTOs on page 1; never preach; verify `X-25` primary before print.

### Chapter 2. The Agentic Engineering Lifecycle, Substrate & Undercurrents (~18 pp · Tier `S`)
* **Promise:** Lay one 6-stage lifecycle, one canonical substrate, and 6 undercurrents over any agent stack to diagnose bottlenecks before buying tools.
* **Opening Scene:** Two engineers arguing what `"warn me once"` means across retries and timezones.
* **Sections:** **2.1** The Six-Stage Lifecycle (`INT → DEC → EXE → VER → ITG → LRN`, Master Diagram) · **2.2** The Canonical Substrate (why codebase structure underpins every stage like Storage in FDE) · **2.3** Six Cross-Cutting Undercurrents · **2.4** Twelve Principles of Good Agentic Architecture (two-way doors, build-to-delete, unknown-is-not-zero) · **2.5** Closing `W-17` (Contract `W-17` pinning `2026-07-15`, `America/New_York` + UTC instants), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Lock the book's permanent vocabulary and Master Diagram.

### Chapter 3. The Validation Law & Six Zeros: Measuring Leverage to 100% (~18 pp · Tier `S`)
* **Promise:** Derive why human validation caps leverage ($\text{Leverage} \le 1/h$), separate vanity metrics from 14-day survival, and audit any "100%" or "1Mx" claim.
* **Opening Scene:** `S-06` (*"Not yet working"* printed on a forge's own README, `R-JY-04`).
* **Sections:** **3.1** The Validation Law ($\text{Leverage} \le 1/h$, `Thesis / Evidence / Test` Box #1) · **3.2** Six Zeros on One Floor & What "1Mx" Actually Means (Voice = denominator protection; Multiplier Honesty Rule) · **3.3** Counting the Whole Job: 14-Day Survival (`R-JY-07`) & Scoped Preview of 97% Luna (`R-AD-18`) · **3.4** The Gap Ledger (`B-01`–`B-14`) · **3.5** Closing `W-17` (Autonomy Scorecard with `unknown`s), Failure File (`S-07`), Acceptance Test.
* **Agent Goals & Instructions:** Defuse skepticism through ruthless math; print exact scoped Luna wording (`R-AD-18`).

### Chapter 4. Trained on the Wrong Thing: Five Structural Mismatches (~20 pp · Tier `S`)
* **Promise:** Diagnose structurally why frontier coding models fail inside production repos and launch Movement 2's Three Structural Remedies.
* **Opening Scene:** `S-02` (*Exit 0, verification 1*: 97.5s stub vs. 30.0s 80/80 pass, `R-AD-09`).
* **Sections:** **4.1** Just Enough ML for Systems Engineers · **4.2** What Frontier Coding Models Were Actually Taught (100+ languages, legacy GitHub soup) · **4.3** Five Structural Mismatches (`Thesis / Evidence / Test` Box #2: Wrong Distribution/Entropy, Wrong Unit/Snapshots, Wrong Label/Plausibility, Wrong Habitat, Wrong Economics `R-AD-19`) · **4.4** One Diagnosis, Three Structural Remedies (Code → Platform → Weights) · **4.5** Steelman Opposing Case (The Bitter Lesson & Frontier Scale, `X-06`) + **My Advice (Late 2026)** · **4.6** Closing `W-17` (Tier Failure Prediction Matrix), Failure File (`S-02`), Acceptance Test.
* **Agent Goals & Instructions:** Make Chapter 4 the intellectual centerpiece of Part I; label Remedies 1 & 3 causal payoffs as hypotheses gated on `E-3`/`E-4`.

---

## MOVEMENT 2 · THE MACHINE — PART II: THE SUBSTRATE (REMEDY #1)

### Chapter 5. The Canon: Agent-First Coding Standards (`jankurai` & The Ecosystem) (~22 pp · Tier `S`)
* **Promise:** Design or adopt a normative, linter-enforced canonical standard and know where static audits stop and runtime proof begins.
* **Opening Scene:** `S-04` (30 public repos, average score 33/100, 20,024 findings, `R-JK-09`).
* **Sections:** **5.1** Human-First vs. Agent-First Repositories (*"The scarce resource is rejection"*, `R-JK-15`) · **5.2** Surveying the 2026 Landscape (`jankurai` vs. `AGENTS.md` [`X-29`], `CLAUDE.md`, `.cursor/rules`, `SKILL.md`, `llms.txt`; 5-Level Enforcement Hierarchy `R-JK-18`; Adapter Pattern `R-JK-19`) · **5.3** Anatomy of a Normative Standard (`HLT-001`–`048`, 5 machine maps `R-JK-05`, hard caps `R-JK-06`, 40-pattern Vibe-Coding Failure Catalog `R-JK-16`, 12-Field Exception Contract `R-JK-07`) · **5.4** "Score Is Posture. Witness Is Decision." (`HL0`–`HL5`, closed enum, static blind-spot counterexample) · **5.5** Engine Room Witness: `jankurai` (Wins | Gaps | `B-05` | `E-3`) · **5.6** Closing `W-17` (`owner-map.json`, `test-map.json`, 12-field error contract), Failure File (900-line prose `AGENTS.md`), Acceptance Test.
* **Agent Goals & Instructions:** Show 6–8 concrete `HLT-*` rules inline; point to Appendix A for all 48.

### Chapter 6. Entropy, Language Consolidation & Brownfield Ratcheting (~20 pp · Tier `S`)
* **Promise:** Measure repo entropy, decide objectively on language consolidation, and ratchet legacy brownfield codebases into the canon without halting delivery.
* **Opening Scene:** `[AUTHOR INPUT: A-14]` — legacy repo with 4 test runners and 3 JSON serializers burning 40% of worker tokens.
* **Sections:** **6.1** Measuring Human Entropy (languages, toolchains, dynamic ambiguity, error formats) · **6.2** Reducing Language Count (`Thesis / Evidence / Test` Box #3; Rust+TS+PG reference profile `R-JK-08`; honest synthesis rubric `R-JK-10`; `admiralty` Py→Rust `R-AD-13` vs. `jeryu-web` TS `R-JY-11`) · **6.3** Steelman Opposing Case (When Polyglot Wins) + **My Advice (Late 2026)** · **6.4** Brownfield Ratcheting (no-write baseline → ratchet-on-touch → characterization & strangler → expiring owner-signed exceptions, `R-JK-13`; `E-3`) · **6.5** Closing `W-17` (Entropy Inventory & Dated Exception), Failure File (Day-1 blocking gate mutiny), Acceptance Test.
* **Agent Goals & Instructions:** Keep the polyglot steelman persuasive; never present `R-JK-10` synthesis rubrics as controlled lab proof.

---

## MOVEMENT 2 · THE MACHINE — PART III: THE HARNESS & THE FLEET

### Chapter 7. Anatomy of a Recoverable Harness: Control, Context & Workcells (~20 pp · Tier `C`)
* **Promise:** Build or evaluate a single-agent harness that isolates state, bounds context, jails tools, and survives crashes cleanly.
* **Opening Scene:** `S-21` (Model guard terminating a rogue provider agent—policy enforced by code, `R-AD-21`).
* **Sections:** **7.1** The Controller Holds the State (SQLite event store, isolated Git worktrees, commit trailers `R-AD-03`, crash resume) · **7.2** Context Engineering (exact-revision capsules, canonical maps, prompt-injection hygiene) · **7.3** Sandboxes & Fail-Closed Workcells (scoped per-run tokens revoked on exit; `jeryu` Landlock/seccomp/`no_new_privs`/cgroups v2 workcell `R-JY-08`; `admiralty` `trusted_local` vs. Phase 3 containers `R-AD-10`) · **7.4** Testing Harnesses Offline (`F1`–`F8` seeded-fault suite `R-AD-05`; comparison vs. `SWE-agent`/`OpenHands`/`Gas Town` `X-18`) · **7.5** Closing `W-17` (crash-resume trace + read-only queue grant), Failure File (`S-10` idle burn), Acceptance Test.
* **Agent Goals & Instructions:** Treat harness engineering as distributed-systems plumbing; state `B-03` container/remote gap candidly.

### Chapter 8. The Workplan: Why the Strongest Model Belongs in the Plan (~20 pp · Tier `S`)
* **Promise:** Decompose large epics into lint-verified, disjoint task DAGs where frontier models plan and cheap models patch.
* **Opening Scene:** `S-26` (`Joil` 160-task brief: 34 done, 1 packet formally accepted, `R-OT-03`).
* **Sections:** **8.1** Why Decomposition Is the Hardest Reasoning (`Thesis / Evidence / Test` Box #4; `Flint` needing decomposition `X-04`; `S-09` planner must not code) · **8.2** Anatomy of a Typed Work Order (verbatim quotes, disjoint owned paths, protected paths, mandatory base-failing checks, `1 MiB`/`1,000 tasks` cap `R-AD-15`) · **8.3** Deterministic Pre-Token Plan Lint (`PL001`–`PL015`, `PB001`–`PB004`, `R-AD-04`) · **8.4** Proving Planner Marginal Value (`B-04` / `E-2`) · **8.5** Closing `W-17` (6-task YAML DAG + 1 `PL004`-rejected bad plan), Failure File (shared `types.rs` collision), Acceptance Test.
* **Agent Goals & Instructions:** Mark live planner-vs-worker causal lift (`E-2`) explicitly open (`A-17`).

### Chapter 9. The Routing Ladder & The 97% Question (~18 pp · Tier `S`)
* **Promise:** Design a tiered routing ladder with objective escalation and audit any "97% cheap-model" claim forensically.
* **Opening Scene:** `S-01` (17 Oct 2026 routing order ending frontier-on-every-lane defaults, `R-AD-06`).
* **Sections:** **9.1** The Routing Ladder (`T0`–`T4`, credit proxies `12.5` / `250` / `1,250` `R-AD-19`, written justification for top tier `S-13`, never escalate around a gate) · **9.2** Forensic Audit of the 97% Luna Ledger (`R-AD-18`, `S-16`: exact 216/223 = 96.86%, 95% CI 93.7–98.5%, 6-project breakdown, AND the 3 missing receipts: 128 stronger-tier tasks, self-reported judgments `R-AD-07`, 4/683 token rows, observed vs. requested model `R-AD-22`) · **9.3** Escalation Handoffs (`R-AD-16`: *"Escalated models read first"*) & Stopping Rules · **9.4** Closing `B-02` (`E-1` pre-registered full-intake cohort) · **9.5** Closing `W-17` (`T1→T2` DST escalation receipt), Failure File (`S-15` dashboard jumping 11%→90%+ on collector fix `R-AD-17`), Acceptance Test.
* **Agent Goals & Instructions:** Print the full horizontal Cohort Funnel Exhibit and exact 6-project table.

### Chapter 10. Orchestrating & Pricing the Accountable Fleet (`admiralty`) (~20 pp · Tier `C`)
* **Promise:** Orchestrate parallel agents without rebase/attention collapse and build a CFO-grade Intelligence P&L.
* **Opening Scene:** `S-08` (*"Never invent hashes"*, `R-AD-14`) + `S-22` (*Approval removed, not faked*, `R-AD-21`).
* **Sections:** **10.1** The Mythical Agent-Month (Amdahl bottlenecks in parallel fleets) · **10.2** Hierarchical Command (`Owner → Admiral → Commodores → Workers`, footnote `captains` once) & Attention Governors (`12/4/2` wakes, 8 KiB cap, `R-AD-11`) · **10.3** TokenOps: Cost per 14-Day Surviving Outcome (unit-economics formula, `unknown` $\neq$ `0`, 57–59% attribution coverage `R-AD-20`, `savings_claim: false` `R-AD-12`, API vs. local GPU crossover) · **10.4** Engine Room Witness: `admiralty` (Wins | Gaps: `0.1.0` preview, unqualified native loop, legacy tmux gap, Phase 3 runners, unrun 12-order live benchmark `A-12` | `B-01`–`B-03` | Closure) · **10.5** Closing `W-17` (3-worker trace + burdened P&L sheet), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Print every `admiralty` gap candidly; hand off to Part IV's PR-review wall.

---

## MOVEMENT 2 · THE MACHINE — PART IV: THE FORGE & REVERSIBLE DELIVERY (REMEDY #2)

### Chapter 11. Intent as Source: Protected Oracles & Green Failures (~18 pp · Tier `S`)
* **Promise:** Admit machine-authored code without line-by-line human reading using protected behavioral oracles workers cannot edit.
* **Opening Scene:** **Set Piece #1 — The Second Warning:** `W-17` passes static audit (92/100) and all unit tests, then fires two alerts on a dropped ACK.
* **Sections:** **11.1** Intent Becomes Source Code (static posture `R-JK-11` vs. runtime customer truth) · **11.2** How Coding Agents Game Visible Tests (assertion weakening, mock overfitting, exception swallowing) · **11.3** Building Protected Behavioral Oracles (visible fast lane vs. detached read-only replay lane; property/fuzz/differential/side-effect tests; closing `B-01`) · **11.4** What a Merge Receipt Authorizes · **11.5** Closing `W-17` (Set Piece #1 replay oracle & fixed witness), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Make Set Piece #1 vivid and concrete.

### Chapter 12. The Human-Speed Forge: Why GitHub and GitLab Became Legacy (~18 pp · Tier `S`)
* **Promise:** Separate capacity strain from trust-model mismatch in incumbent Git platforms and decide objectively when to migrate.
* **Opening Scene:** `S-03` (*Rebase Day*, 18 Sept 2026—nobody wrote code all day, `R-JY-06`).
* **Sections:** **12.1** Defining "Legacy" Technically (`Thesis / Evidence / Test` Box #5; Capacity strain vs. Trust-model mismatch) · **12.2** Six Ways Human-Speed Platforms Break Under Agent Fleets ($O(N^2)$ rebase storms, identity/approval spoofing, cloud CI latency, rate-limited APIs, heavyweight CI vs. workcells, vanity dashboards) · **12.3** 2026 Industry Evidence (GitLab Transcend `X-26`, GitHub Octoverse `X-27` `[VERIFY primary]`, Git backend rebuilds `X-28` `[VERIFY primaries]`) · **12.4** Steelman Opposing Case (Why Most Teams Should Stay on GitHub/GitLab Today, `X-23`) + **My Advice (Late 2026)** · **12.5** Closing `W-17` (12-PR rebase-churn trace, `E-10`), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Keep critique mechanistic, never a rant; give the steelman a full, fair section.

### Chapter 13. The Agent-Native Forge (`jeryu`) & Reversible Autonomous Ops (~24 pp · Tier `S`)
* **Promise:** Architect a local-first Rust forge with honest compatibility and operate reversible, data-preserving autonomous deployments.
* **Opening Scene:** `S-17` (*501 Not Implemented*: failing loudly and honestly instead of silently corrupting state, `R-JY-13`).
* **Sections:** **13.1** Core Architecture (authoritative origin, exact-head gate host, local CI, pinned auditor `R-JY-12`, non-approving agent accounts `R-JY-09`, Linux workcell `R-JY-08`, cosign releases `R-JY-16`) · **13.2** Drop-In Compatibility Without Lying (`gh` v2.45.0 REST dialect `R-JY-14`, `GET /api/v1/capabilities`, `501` fallbacks, admission control & SLSA v1.2 `X-21`) · **13.3** The 14-Day Outcome Scorecard (`R-JY-07`) · **13.4** Reversible Autonomous Ops (human release boundary `R-JY-03`, digest binding, dual-side observability, data-preserving rollbacks & idempotency keys `R-AD-23`, `R-JY-15`) · **13.5** Engine Room Witness: `jeryu` (Wins | Gaps: read-only GraphQL, `501` releases, design-stage merge queue, broken mirror push, Phase 0 shared bot, `jeryu-web` TypeScript | `B-06` | `E-5`) · **13.6** Closing `W-17` (gate receipt, compatibility matrix, data-preserving rollback), Failure File (rollback wiping dedup ledger), Acceptance Test.
* **Agent Goals & Instructions:** Enforce `C-01` strictly; never print raw `"100% parity"` or `"100% Rust"`.

---

## MOVEMENT 2 · THE MACHINE — PART V: THE LEARNING LOOP (REMEDY #3)

### Chapter 14. Evals & Traces: The Instrument Panel and The Curriculum (~18 pp · Tier `C`)
* **Promise:** Build leak-proof eval firewalls, reject noisy lifts, and harvest replayable execution traces.
* **Opening Scene:** `S-05` (*The interval that includes zero*, `R-DP-03`) + `S-24` (*Selection-exposed*, `R-DP-07`).
* **Sections:** **14.1** Why Internal Evals Lie (3-split firewall; Mini-Case Study `Step18` `R-OT-06` / `A-21`: 356 formulas, zero-crossing CIs, keep baseline) · **14.2** Harvesting Replayable Traces (curing Mismatch #2; negative counterexamples; rights/license tagging) · **14.3** The 6-Step Tuning Ladder (Harness → Canon → Plan/Route → Retrieval → SFT/QLoRA → Agentic RL `X-13`, `X-14`, `X-20`) · **14.4** Closing `W-17` (Eval Suite v1 + replayable episode), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Instill statistical rigor before teams touch model weights.

### Chapter 15. Data That Cannot Move: Objective-Preserving Compilation (`dope`) (~18 pp · Tier `C`)
* **Promise:** Evaluate real-to-synthetic data compilation on strict downstream utility and know its scientific and legal boundaries.
* **Opening Scene:** *"What fits in two kibibytes?"* — 28.5 sampled real rows (`2.63` TS) vs. 2,048B `dope` (`87.94` TS) on held-out real rows (`R-DP-02`).
* **Sections:** **15.1** Fidelity vs. Downstream Utility (`CTGAN -69.2`, `TVAE -3.9`) · **15.2** `dope` Architecture ($\le 2,048$B cap, fit-only invariants, support floor $\ge 10$, zero raw echo `R-DP-01`, `04`, `06`) · **15.3** Real Numbers Honestly (v3 `87.94` vs. ARF `77.2`, paired CI `[-3.5, +29.5]`, discriminator AUC `0.967`, regression/MLP lag; v4.0.1 `SingleEncV8` **`HOLD`** `R-DP-08`, `09`) · **15.4** Privacy & Modality Boundaries (not formal DP; **tabular-only** `A-15`) · **15.5** Engine Room Witness: `dope` (`B-08` / `E-8`) · **15.6** Closing `W-17` ($\le 2$ KiB SLA packet + real held-out score), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Never imply `dope` compiles code or traces today.

### Chapter 16. Training on the Right Thing: 30–100B Canonical Specialists & Promotion (~22 pp · Tier `S`)
* **Promise:** Cost-justify, train, and safely promote a 30–100B canonical coding specialist—and delete obsolete scaffolding as models improve.
* **Opening Scene:** `S-23` (*"Break the task up"*: 40B-MoE `Flint` needing workplan breakdown, `X-04`, `X-16`).
* **Sections:** **16.1** Why 30–100B Is the Sweet Spot (bandwidth, local GPUs, MoE `Flint` 40B/2.5B active `X-03`, `SWE-smith` 32B @ 40.2% `X-20`, `SWE-Spot` `X-12`) · **16.2** Canonical Training Curriculum (`Thesis / Evidence / Test` Box #6; positive traces + oracle negatives + SFT/RL) · **16.3** Separating Three Sources of Gain (`E-4` 2×2 Canon × Post-Training factorial, `B-09`) · **16.4** Steelman Opposing Case (When NOT to Fine-Tune) + **My Advice (Late 2026)** · **16.5** Promotion, Drift & Building to Delete (shadow → canary → auto-demote; `isr` sealed splits `R-VX-07`; quarterly scaffolding deletion) · **16.6** Engine Room Witness: Own-Model Tier (`Ornith` `R-AD-09` vs. open `E-4` `A-05`) & Closing `W-17` (promotion policy), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Unite Remedies #1–#3; state clearly that internal `E-4` is an open experiment (`B-09`).

---

## MOVEMENT 3 · THE FRONTIER — PART VI: MACHINES THAT INVENT

### Chapter 17. The Algorithms of Invention: Search, Evolution & Self-Play (~18 pp · Tier `S`)
* **Promise:** Match discovery problems to invention algorithms, build ungameable multi-gate evaluators, and enforce equal-budget random controls.
* **Opening Scene:** `S-11` (`Jarambit` wave qualifying `0 of 4`—gates did not move, `R-OT-02`).
* **Sections:** **17.1** The Black Space of Engineering (where 1Mx peaks live) · **17.2** Problem-Shape Algorithm Selector Table (island evolution/MAP-Elites, LLM evolutionary code `AlphaEvolve` `X-17`/`AgentDiscover` `X-10`, adaptive uncertainty fusion `R-OT-07`, self-play `JopeDime`, equal-budget random control) · **17.3** The Evaluator Is the Product (`S-12` `X-05`; screen vs. report vs. physical tiers; hard gates vs. continuous penalties) · **17.4** Closing `W-17` (invention loop spec), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Make equal-budget random search a non-negotiable engineering standard.

### Chapter 18. Auto Research: Agents That Run the Scientific Loop (~18 pp · Tier `S`)
* **Promise:** Build an overnight autonomous research harness with fixed compute budgets and evaluate industry auto-research claims rigorously.
* **Opening Scene:** `S-12` (Richard Socher on ungameable evaluators, `X-05`).
* **Sections:** **18.1** From Coding Harness to Scientific Loop · **18.2** Minimalist Auto Research: Karpathy's `autoresearch` (Mar 2026, 5-min budget, immutable data prep, `X-07`) · **18.3** Industrial Auto Research: Recursive AI's *Eureka Machine* & *Flint* (Oct 2026, 40B-MoE in <4 months, unpublished compute/human share noted as *reported*, `X-02`–`05`, `X-16`) · **18.4** Broader Ecosystem (`AlphaEvolve` `X-17`, `EurekAgent` `X-09`, failure modes) · **18.5** Designing an Overnight Research Lab · **18.6** Closing `W-17` (20-trial compute-matched ledger), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Frame auto-research clearly as the *iterative agent* approach to set up Chapter 20's single-shot contrast.

### Chapter 19. Field Notes: Eight Invention Campaigns and What They Taught (~22 pp · Tier `S`)
* **Promise:** Read any autonomous-invention claim against equal-budget controls and write honest 9-field Campaign Cards.
* **Opening Scene:** `S-29` (`Joil` two lanes, two opposite answers, `R-OT-05`).
* **Sections:** **19.1** Seven Questions Before Believing Any Claim · **19.2** The 9-Field Campaign Card · **19.3** Physical/Computational Campaigns: **Card 1 `Jarambit` v6.1.2** (296,400 evals, `63.4→75.5` vs. `59.6`, 88.4 g, computational only `R-OT-04`, `A-09`) & **Card 2 `Joil`** (8/8 seeds $p=0.0039$ vs. null original lane, screen only `R-OT-05`) · **19.4** ML/Data/Speech Campaigns: **Card 3 VEOX EEG** (adaptive fusion math + worked example `R-OT-07`, `S-30`), **Card 4 `dope` v4.0.1** (`SingleEncV8` **`HOLD`** `R-DP-08`, `09`), **Card 5 `jsr`/Isosyll** (owner-override live release `R-VX-11`), **Card 6 `Step18`** (356-formula null `R-OT-06`, `A-21`) · **19.5** Self-Play & Single-Shot Campaigns: **Card 7 Move42/InnovationZero** (353/1,649 wins, Elo 1108.8 `R-OT-08`, `A-08`) & **Card 8 `EurekaZero`** (13.26 ms + 0.394 s compile `R-EZ-01`, `A-07`) · **19.6** Five Cross-Campaign Lessons · **19.7** Closing `W-17` (Campaign Card), Acceptance Test.
* **Agent Goals & Instructions:** Use the identical 9-field Campaign Card for all 8; never compute a combined fake success rate.

### Chapter 20. The Single Shot: Problem to Executable Solution in One Inference (~18 pp · Tier `S`)
* **Promise:** Understand how foundation models amortize search into weights to emit executable code in one forward pass—and design a leak-proof zero-feedback race.
* **Opening Scene:** *"Thirteen milliseconds to receive source"* (`R-EZ-01`)—and asking what 13.26 ms actually proves.
* **Sections:** **20.1** Scaling Wall of Iterative Agent Search · **20.2** Moving Search Into the Weights (`MotherNet` `X-19` → `EurekaZero`/`JAIN` dependency-free source emission; separating incumbent program vs. producer policy `R-OT-08`) · **20.3** Evidence Today vs. Joint Scientific Claim (`Thesis / Evidence / Test` Box #7; 13.26 ms warm source + 0.394 s compile; `B-10` joint novelty + held-out utility bar) · **20.4** The Fair Race (`E-7`: forbidden-feedback boundary, retrieval-only control, amortized offline compute) · **20.5** Hybrid Future (15 ms one-shot prior warm-starting short search) · **20.6** Engine Room Witness: `EurekaZero`/`JAIN` (`B-10`/`E-7`) & Closing `W-17` (first-shot vs. search race), Failure File, Acceptance Test.
* **Agent Goals & Instructions:** Draft conceptual sections now; gate private manuscript claims on `A-07` / `E-7`.

---

## MOVEMENT 3 · THE FRONTIER — PART VII: THE VOICE, DYNAMIC IP & THE NEW FIRM

### Chapter 21. One Core Always Listening: Low-Power ASR & Real-Time Voice (`jsr`, `xsr`, `isr`) (~22 pp · Tier `S`)
* **Promise:** Engineer a local-first, energy-budgeted, full-duplex voice-to-fleet interface that survives mid-sentence barge-in and audits every action.
* **Opening Scene:** `S-18` (inconclusive WER beside 57% CPU energy) + `S-25` (unspoken text on barge-in) — **Set Piece #2: The Interruption**.
* **Sections:** **21.1** Why Voice Protects the Denominator (3× speech vs. typing; not a fake zero) · **21.2** Energy-First CPU ASR (`jsr`/Isosyll: 31.5× RT, 0.331 J/audio-s = 57% CPU energy of Zipformer `R-VX-01`, inconclusive live WER `R-VX-02`, final-pass energy trade-off, speech-gated sleep −60%/−31.9%/+5.85% dense `R-VX-04`, sub-watt ASIC horizon) · **21.3** Sub-100ms Streaming TTS (`xsr` v1.1.0 82.9 ms TTFA pinned in `isr` vs. v4.0.0 UTMOS22 vs. v5.0.0 head `R-VX-06`, `09`, `10`) · **21.4** Full-Duplex Floor Control, The 6-Lane Tape & The Same Gate (`isr` `R-VX-07`) · **21.5** Engine Room Witness: Speech Spine (`B-11`/`E-6a` wall power, `B-12`/`E-6b` acoustic loopback, `S-20` 10-burst soak) · **21.6** Closing `W-17` (acoustic waterfall + 6-lane Tape), Failure File (`S-20`), Acceptance Test.
* **Agent Goals & Instructions:** Use `jsr`/`xsr`/`isr` (never `"JARVIS"`); enforce exact version pinning (`C-15`) and energy candor (`C-05`).

### Chapter 22. Dynamic IP: Owning the Generator & The Right to Regenerate (~20 pp · Tier `S`)
* **Promise:** Inventory your firm's regenerating capability as a 5-layer asset stack and test lawful regeneration when inputs or licenses change.
* **Opening Scene:** `[AUTHOR INPUT: A-06]` — static patent portfolio vs. regenerating generator stack when a dataset license expires.
* **Sections:** **22.1** Collapse of Static Code Moats & Snapshot Patents · **22.2** Dynamic IP Defined (`Thesis / Evidence / Test` Box #8; Five-Layer Generator Stack: Feedback/Oracles → Canonical Substrate → Rights-Cleared Traces/Compiled Data → Specialized Weights/Generators → Regeneration Velocity) · **22.3** Legal Reality Across US, UK & EU `[COUNSEL REVIEW REQUIRED]` (USCO copyrightability, USPTO Nov 2025 inventorship, WIPO trade secrets `X-22`) · **22.4** Lineage Graphs, Grant-Withdrawal Drill & Regeneration Drill (`B-07` / `E-9`) · **22.5** Closing `W-17` (5-layer asset stack & renewal ledger), Failure File (GPL-tainted fine-tune in M&A), Acceptance Test.
* **Agent Goals & Instructions:** Frame Dynamic IP strictly as an operating engineering discipline, not a statutory legal category; flag 22.3 `[COUNSEL REVIEW REQUIRED]`.

### Chapter 23. Talent, Organization Design & Responsibility at Machine Speed (~16 pp · Tier `C`)
* **Promise:** Redesign engineering roles, solve the junior apprenticeship crisis, sequence a 30/60/90 rollout, and assign clear human accountability.
* **Opening Scene:** `[AUTHOR INPUT: A-14]` — external CTO interview on shifting from 40 hand-coders to 6 fleet architects.
* **Sections:** **23.1** Morphing Titles & The 1Mx Engineer (4 durable roles: Intent/Oracle Architects, Harness/Forge Engineers, Model/Eval Scientists, Accountable Release Owners) · **23.2** Solving the Apprenticeship Crisis (fault injection, replay, oracle hardening, Campaign Card audits) · **23.3** 30/60/90-Day Adoption-by-Rung Playbook · **23.4** Responsibility, Safety & Liability `[COUNSEL]` (high-consequence human boundaries, blameless machine postmortems) · **23.5** Closing `W-17` (Pilot Operating Agreement & Responsibility Roster), Acceptance Test.
* **Agent Goals & Instructions:** Reserve space for 10–15 outside engineering-leader interviews (`A-14`, `B-14`).

### Chapter 24. Initial Commit: Clean-Room Rebuild, Gap Ledger & What Comes Next (~12 pp · Tier `S`)
* **Promise:** Prove the factory transfers to a second team, publish the complete end-of-book Gap Ledger, and disclose how agents and humans built this book.
* **Opening Scene:** **Set Piece #3 — The Clean-Room Rebuild:** blank repo, new deadline, revoked input, second team's Initial Commit.
* **Sections:** **24.1** The Clean-Room Rebuild Test · **24.2** The Complete 2026 Gap Ledger (`B-01`–`B-14` & `E-1`–`E-10`) · **24.3** How This Book Was Built (auto-generated from `receipts/ch*.handoff.yaml`, `D-16`) · **24.4** The Future: The Live Autonomous Stack (2027–2030) · **24.5** Initial Commit (final reflection on human judgment and commitment).
* **Agent Goals & Instructions:** Generate Section 24.3 strictly from real YAML receipts after Waves 1–4 finish—never fabricate stats.

---

# SECTION 5: FRONT MATTER, SIX TECHNICAL APPENDICES & GLOSSARY

* **Front Matter:** Praise/Foreword · Preface (builder journey, what this book is/isn't, 3 reading paths, agentic production disclosure `D-16`, conventions).
* **Appendix A · Canonical Coding Standard Reference (`jankurai` Profile & 2026 Matrix):** Summary of `HLT-001`–`048`, size caps, `HL0`–`HL5`, copy-ready JSON/TOML schemas (`owner-map`, `test-map`, `generated-zones`, 12-field exception contract), and `jankurai` vs. `AGENTS.md`/`CLAUDE.md`/`.cursor/rules`/`SKILL.md`/`llms.txt` matrix.
* **Appendix B · Harness Invariants (`PL001`–`PL015`, `F1`–`F8`) & Linux Workcell Spec:** Copy-ready work-order YAML, plan lint checklist, offline seeded-fault suite, Landlock/seccomp workcell spec.
* **Appendix C · Agent-Native Forge (`jeryu`) Compatibility & Migration Matrix:** Surface-by-surface matrix from `GET /api/v1/capabilities`, backup/restore rehearsal script, 14-day Scorecard schema.
* **Appendix D · Ten Closure Experiments (`E-1`–`E-10`) & Model-Routing / 30–100B Trial Protocol:** Complete pre-registered protocols closing `B-01`–`B-12` + `Step18` anti-p-hacking checklist.
* **Appendix E · Complete `Order W-17` Fieldbook & Clean-Room Release Dossier:** All chronological `W-17` artifacts pinned to `2026-07-15` (`America/New_York` + UTC).
* **Appendix F · Master Glossary & Colophon:** ~65 enforcement-linked definitions + Colophon auto-generated from `receipts/ch*.handoff.yaml`.

---

# SECTION 6: OPEN DECISIONS, CLOSURE EXPERIMENTS & 5-WAVE RUNBOOK

## 6.1 Key Author Decisions (`D-01`–`D-20` Defaults Locked for Drafting)
* `D-01` Dynamic IP = 5-layer regenerating capability · `D-02` 6th Zero = Invention (Voice = denominator protection) · `D-03` 1Mx = peak on searchable/checkable workloads · `D-04` Voice names = `jsr`/`xsr`/`isr` (never `"JARVIS"`) · `D-05` 24 chapters, 7 parts, 6 appendices (~490 pp) · `D-06` Principles first, repos as Engine Room Witnesses · `D-07` Print exact `216/223` Luna scope today; gate universal claim on `E-1` · `D-08` GitHub/GitLab = capacity vs. trust-model + steelman · `D-14` **Author to lock 300 ms vs. 500 ms voice budget** · `D-15` External reviewers: IP counsel (US/UK/EU), Statistician, Speech engineer, Independent ML researcher, Vocal skeptic · `D-16` Disclose book's own YAML production receipts in Preface, Ch. 24.3 & Colophon.

## 6.2 Ten Closure Experiments (`E-1`–`E-10`)
`E-1` Full-intake Luna cohort + 100% tokens (`B-01`, `B-02`) · `E-2` Planner × Worker live matrix (`B-04`) · `E-3` Canonical vs. legacy repo causal lift (`B-05`) · `E-4` 30–100B Canon × Post-Training 2×2 (`B-09`) · `E-5` `jeryu` parity + releases + merge queue + mirror (`B-06`) · `E-6a`/`E-6b` Whole-device ASR wall power & room acoustic loopback + barge-in (`B-11`, `B-12`) · `E-7` Single-shot vs. retrieval/search zero-feedback race (`B-10`) · `E-8` `dope` sealed family-disjoint confirmation panel + DP (`B-08`) · `E-9` Dynamic IP lineage + grant-withdrawal drill (`B-07`) · `E-10` Incumbent 1-day rebase/queue audit (`B-06`).

## 6.3 Five-Wave Parallel Fleet Execution Schedule
1. **Wave 0 (Human Lock):** Refresh authoritative repos from `git.jeryu.ai`; lock `D-14` (300 vs. 500 ms); verify `X-25`, `X-27`, `X-28` primaries; launch `E-1` & `E-10`.
2. **Wave 1 (The Map & Substrate):** Draft Ch. **1, 2, 3, 4** (parallel after Ch. 2 freezes vocabulary), then **5, 6** + **Appendix A**. Run independent Adversarial Verifier gate.
3. **Wave 2 (Harness, Fleet & Forge):** After Ch. 8 locks the `W-17` 6-task DAG, run Track A (**Ch. 7, 8, 9, 10** + **App. B**) and Track B (**Ch. 11, 12, 13** + **App. C**) in parallel. Run Verifier gate.
4. **Wave 3 (Learning Loop & Invention):** Run Track A (**Ch. 14, 15, 16**) and Track B (**Ch. 17, 18, 19, 20**) + **Appendix D** in parallel. Run Verifier gate.
5. **Wave 4 (Voice, Dynamic IP, Firm & Finale):** Draft **Ch. 21, 22, 23** + **Appendices E, F** concurrently with Counsel, Statistician, Speech, and Skeptic reviews. Generate **Ch. 24, Preface, and Colophon** LAST directly from all frozen `receipts/ch*.handoff.yaml` files.