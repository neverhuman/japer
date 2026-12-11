# *The Last Commit*: Master Multi-Agent Book Blueprint (Edition 4.0)

**Title:** *The Last Commit: Agentic Engineering and the Path to the 1Mx Engineer*  
**Cover Line:** *Plan, Build, and Prove Autonomous Software Systems — and Machines That Invent*  
**Author:** Jepson Taylor  
**Editorial Benchmark:** *Fundamentals of Data Engineering* (Joe Reis & Matt Housley, O'Reilly, 2022)  
**Scope:** **18 Deep Chapters across 4 Parts + 7 Technical Appendices (~500 pages, ~165,000 words)**  
**Purpose:** Single-file canonical specification enabling an autonomous multi-agent harness (with named human admission gates) to plan, draft, verify, and assemble the entire book with zero terminology drift and zero fabricated claims.

---

# SECTION 1: BOOK BIBLE, VISION & ARCHITECTURAL SPINE

## 1.1 The Book on One Page

* **Primary Audience:** Senior and staff software engineers, platform/harness architects, and AI/ML engineers already running coding agents who want verified autonomous delivery and machine-driven invention.
* **Secondary Audience:** CTOs, VPs of Engineering, AI research leads, IP counsel, and founders deciding where to invest compute, standards, and organizational authority.
* **One-Sentence Thesis:** *Engineering leverage is bounded by the cost of verification—not the speed of generation—so every order-of-magnitude leap comes from moving the human one rung higher up the validation stack.*
* **One-Sentence Promise:** *A team that finishes this book can diagnose the exact bottleneck separating it from its next 10x gain, build the substrate, harness, forge, and learning loop that removes it, and state with audited evidence what remains unsolved.*

### The Two Meanings of *The Last Commit*
1. **Operational:** The final patch an engineer types by hand because typing was still faster than specifying, gating, and letting an agent ship it.
2. **Accountability:** Even when agents author 100% of the diff, a named human still **commits** the organization to what the software does in production. Autonomy never erases accountability.

## 1.2 Four Load-Bearing Theses
Every chapter advances at least one of these four claims, stated plainly in first person, labeled with its evidence class, and paired with its falsification test (`Thesis / Evidence / Test` callout):

1. **The Validation Bound ($\text{Leverage} \le 1/h$):** If a fraction $h$ of every unit of work requires serial human attention, steady-state leverage cannot exceed $1/h$. Code generation is abundant; independent verification is the scarce resource. *(Ch 1, 2, 9)*
2. **The Agent-First Thesis ("Trained on the Wrong Thing"):** Foundation models, repositories, and Git platforms were all built for human authors working at human pace. Reaching autonomous delivery requires rebuilding all three: a **canonical substrate** (`jankurai`, Ch 5), an **agent-native forge** (`jeryu`, Ch 10), and **30–100B canonical specialist models** (Ch 11). *(Ch 3, 5, 10, 11)*
3. **Decomposition Economics ("Plan with the Frontier, Build with the Small"):** Expensive frontier reasoning models belong at the top of the DAG—turning ambiguous intent into disjoint, machine-linted work orders. Cheap, fast, specialized models belong in the execution leaves. *(Ch 6, 8, 11)*
4. **Dynamic IP ("Own the Generator, Not the Artifact"):** When code and algorithms regenerate on demand as data, constraints, or hardware shift, static source code depreciates rapidly. The durable enterprise asset is the **generator**—the lawful, provable capability to regenerate validated solutions—verified by a clean-room rebuild drill. *(Ch 15, 17, 18)*

## 1.3 Seven Non-Negotiable Editorial Commitments
1. **Receipts Over Rhetoric:** Every empirical number carries its numerator, denominator, date, version, and Ledger ID.
2. **Unknown Is Never Zero:** Unmeasured telemetry, unverified model identities, and missing tokens are recorded explicitly as `unknown`, never coerced to zero.
3. **Principle First, Reference System Second:** Every chapter teaches durable first principles that outlast any vendor or tool, then presents our reference stack (`jankurai`, `admiralty`, `jeryu`, `dope`, `jsr`/`isr`/`xsr`, `jarambit`, `joil`, `EurekaZero`) as concrete **Engine Room** worked examples.
4. **Every Win Ships With Its Gap:** Whenever a reference system's strength is shown, its real gaps, active blockers (`B-01`–`B-14`), and closure criteria are printed right beside it.
5. **Bold Thesis, Fair Steelman:** Controversial positions are stated with full conviction, accompanied by a steelmanned opposing section and a preregistered falsification test.
6. **The Human Is Always Named:** Every chapter identifies where human authority remains, who signs for risk, and what the stop path is.
7. **Built by Its Own Lifecycle:** This manuscript is produced via work orders, isolated git worktrees, independent adversarial verification, and named human admission receipts—and Appendix G publishes the book's own production telemetry.

## 1.4 The One-Page Lifecycle Spine (Homage to *Fundamentals of Data Engineering*)

```text
  ┌────────────────────────── what the system keeps ──────────────────────────┐
  ▼                                                                           │
INTENT ──► DECOMPOSITION ──► EXECUTION ──► VERIFICATION ──► INTEGRATION ──► LEARNING ┘

▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ SUBSTRATE: THE CANONICAL REPOSITORY ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓

════════════════════════════════ UNDERCURRENTS ════════════════════════════════
 Accountability & Provenance · Security & Containment · Validation
 Observability & Recovery    · Economics (TokenOps/FinOps) · Entropy
```

### The Six Cross-Cutting Undercurrents (Mandatory Closer in Part II)
1. **Accountability & Provenance:** Named human owner, delegated authority, cryptographic lineage from intent to production.
2. **Security & Containment:** Maximum blast radius if a model hallucinates, loops, or suffers prompt injection (least privilege, OS jails, immutable verifiers).
3. **Validation:** Cost of independent proof and denominator of accepted vs. escaped defects.
4. **Observability & Recovery:** Exact world state (revision, data freshness, tool versions, model digest) and data-preserving rollback.
5. **Economics (TokenOps / FinOps):** Full **Cost per Validated Outcome** (human attention, planner tokens, worker tokens, retries, CI compute, energy, opportunity cost).
6. **Entropy:** Accidental human variety (languages, layouts, idioms, tribal conventions) taxing context windows and error rates.

### The Six-Zero Leverage Ladder (1Mx as a Peak, Never a Job Average)
At 1,000,000x peak leverage on searchable, machine-verifiable work, one hour of human attention steers work equivalent to 500 person-years ($1{,}000{,}000 \div 2{,}000\text{ hrs/yr}$).

| Rung | Leverage | Unlock | Bottleneck Removed | What the Human Still Validates | Chapters |
|---|---|---|---|---|---|
| Baseline | 1x | Manual Craft | None | Every line typed | Ch 1 |
| 1st Zero | 10x | Copilots / Assistance | Keystroke speed | Every diff | Ch 1 |
| *Floor* | *(Multiplier Base)* | *Canonical Substrate* | *Repository guesswork* | *Same level, drastically lower failure & token cost* | Ch 5 |
| 2nd Zero | 100x | Single-Agent Harness | Synchronous watching | Task results | Ch 7 |
| 3rd Zero | 1,000x | Orchestrated Fleet & Routing | Serial execution | Plans, merges, escalations | Ch 6, Ch 8 |
| 4th Zero | 10,000x | Self-Verification & Agent Forge | Human diff reading & rebase storms | Protected oracles & policies | Ch 9, Ch 10 |
| 5th Zero | 100,000x | Closed Learning Loop & Specialists | Static model capability | Evals, promotion bars, data rights | Ch 11 |
| 6th Zero | 1,000,000x (peak) | Autonomous Invention & Single-Shot | Human imagination as sole design source | Objectives, physics, taste | Ch 12–15 |
| *Denominator Shield* | *(Protects $h$)* | *Low-Power Real-Time Voice Spine* | *Typing/dashboard friction* | *Spoken intent, read-backs, barge-in stop* | Ch 16 |

## 1.5 Twelve Principles of Good Agentic Architecture (Mirroring FDE Ch 3)
1. **Autonomy Follows Verification:** Never grant more execution freedom than your independent oracle can verify.
2. **Make Intent Executable:** A specification without a machine-checkable acceptance test is a wish, not a contract.
3. **Decompose Until the Cheapest Capable Model Passes:** Spend frontier intelligence on the plan; spend small-model compute on the patch.
4. **Treat Context as a Scarce Budget:** Every token injected into a worker's window must earn its keep or be evicted.
5. **Constrain the Action Space:** Fewer, sharper, typed tools with least-privilege scopes beat open shells.
6. **Design for Blast Radius and Reversibility:** Prefer two-way doors—ephemeral worktrees, OS-enforced workcells, canary rollouts, and data-preserving rollbacks.
7. **Separate the Doer from the Judge:** The worker that edits code must never have write access to its own acceptance oracle or merge policy.
8. **One Named Human Per Commitment:** Every automated merge, release, and model promotion traces to an accountable human owner.
9. **Compress Entropy Ruthlessly:** Fewer languages, strict canonical layouts, and one obvious way beat polyglot individualism.
10. **Trace Everything as Future Training Gold:** Today's verified execution traces are tomorrow's fine-tuning corpus—if you capture provenance and hold the rights.
11. **Fix the Harness, Not the Output:** When an agent fails repeatedly, patch the canonical rule, context map, or linter—not just the single diff.
12. **Build to Delete Scaffolding:** Model capabilities double fast; keep orchestration modular so yesterday's prompt glue can be cleanly deleted when stronger or single-shot models arrive.

## 1.6 Canonical Definitions (Zero Terminology Drift)
* **100% Autonomous Programming:** A scoped, testable claim about a *declared class of work over a declared time window* where zero humans type code, read diffs as a merge prerequisite, or make unplanned interventions between intake and production observation. Always reported with five companions: (1) total demand coverage, (2) safely declined orders, (3) excluded risk classes, (4) human ops/maintenance labor, and (5) post-release observation-window defects.
* **Agent:** A model wrapped in a harness.
* **Agentic Engineering:** The design, operation, and continuous improvement of systems in which AI agents build and evolve software while a named human remains accountable for outcomes.
* **Agentic Maturity Model (Stages 1–3):** *Stage 1 (Assisting with Agents)* → *Stage 2 (Scaling with Fleets)* → *Stage 3 (Leading with Factories & Invention)*.
* **Type A vs. Type B Agentic Engineer:** *Type A (Abstraction)* operates managed models/harnesses/forges; *Type B (Build)* engineers custom canons, harnesses, Rust forges, data codecs, fine-tuned weights, and invention loops.
* **Canon:** A normative, versioned, machine-enforced repository standard (`jankurai`).
* **Canonical Specialist:** A 30–100B open-weight coding model fine-tuned on an organization's canonical coding standards and verified trajectories.
* **Dynamic IP:** An organization's maintained, provable, and lawful capability to regenerate a validated software or algorithmic solution when requirements, data, or constraints change. Operating concept, not a statutory legal category.
* **Forge:** System of record where changes are gated, verified, queued, merged, released, and cryptographically receipted (`jeryu`).
* **Harness:** Everything around the model that constructs context, exposes tools, enforces sandboxes, manages state/retries, and invokes verification (`admiralty`).
* **Legacy (Platform):** Descriptive—a platform whose core architectural assumptions were set for a constraint that has since moved.
* **Merge Witness:** Tamper-evident artifact binding commit SHA, changed paths, owner routes, required checks, observed receipts, missing-evidence decisions, and pinned verifier identity.
* **Protected Oracle:** Behavioral acceptance tests, fixtures, and grading logic stored outside the implementing agent's write permissions.
* **Receipt:** Machine-readable record proving a named check ran on a named commit with a named tool version and produced a named verdict.
* **Single Shot:** A foundation model emitting one committed first candidate solution under a stated inference budget before any hidden test evaluation.
* **Validated Outcome:** A shipped change that survives a declared post-release observation window (e.g., 14 days) without revert, rework, or traced incident.

## 1.7 Running Teaching Case: `[THE LAB · ORDER W-17]`
One small, concrete, explicitly labeled teaching service runs across all 18 chapters (never blurred with production receipts):
> **Operations Lead's Spoken Request:** *"Tell me which nightly export builds will miss their 06:00 deadline. Warn me once. Leave the queue alone."*

It progresses from annotated contract (Ch 1–2) → tier failure matrix (Ch 3) → ADR (Ch 4) → canonical maps (Ch 5) → 6-order DAG & Plan Lint (Ch 6) → sandboxed crash-resume worker (Ch 7) → routing & cost cohort (Ch 8) → **"The Second Warning" false-green race condition caught by a protected oracle (Ch 9)** → exact-head merge & rollback (Ch 10) → evals, 2 KiB packet & 30–100B specialist design (Ch 11) → invention loop, compute-matched research, Campaign Card, & blind First-Artifact Test (Ch 12–15) → **"I meant six in New York" barge-in interruption on The Tape (Ch 16)** → two-generation rights ledger (Ch 17) → **second-team clean-room rebuild & release dossier (Ch 18)**.

---

# SECTION 2: MULTI-AGENT PRODUCTION PROTOCOL & WRITING GUIDE

## 2.1 Four-Stage Production Loop (Per Chapter, Isolated Git Worktree)
1. **Stage 1 — Plan (Frontier Model):** Reads this blueprint + prior admitted chapter summaries. Writes `plans/chNN.plan.md` mapping every subsection to exact Ledger IDs, Claim Classes, word targets, and Order W-17 continuity.
2. **Stage 2 — Draft (Tier per `draft_tier`: `S` = Frontier, `C` = Cheapest Capable):** Writes `manuscript/chNN.md` and `claims/chNN.claims.md` strictly inside owned paths.
3. **Stage 3 — Independent Adversarial Check (Different Model Family, Fresh Context, Read-Only):** Audits every number, denominator, version pin, prohibited claim, and Honesty Rule. Outputs `receipts/chNN.check.md` (`PASS` or itemized `FAIL`).
4. **Stage 4 — Named Human Admission:** Named editor (+ domain specialist where mandated) signs `receipts/chNN.handoff.yaml` (`ADMIT` / `RETURN` / `HOLD`). Any recurring defect becomes a permanent rule in this guide.

## 2.2 Standardized Chapter Anatomy (FDE Parity)
1. **Chapter Header & Sourced Opening Scene** (1–2 pp; from Scene Bank `S-*` or fenced `[AUTHOR SCENE REQUIRED: A-14]`).
2. **Lifecycle Anchor & Chapter Promise** (0.5 pp).
3. **Core Conceptual Sections** (12–18 pp; 3-level hierarchy `##` / `###`; timeless principles & trade-offs first; **Signature Exhibit**; **`Thesis / Evidence / Test`** box; **`My Advice (Late 2026)`**).
4. **The Engine Room** (2–3 pp; reference system architecture + mandatory **Wins / Gaps / Blocker / Closure** table).
5. **The Lab: Order W-17 Station** (1–2 pp; explicitly labeled `[THE LAB · ORDER W-17]`).
6. **Uniform Closers** (2–3 pp): *Where the Human Stays*, *Undercurrents* (mandatory in Part II), *Known Gaps & Active Blockers*, *Monday Exercise*, *What Lasts / What Expires*, *Conclusion* (natural bridge to next chapter), *Additional Resources*.

## 2.3 Six Claim Classes & Twelve Mandatory Honesty Rules
**Claim Classes:** `[MEASURED]` · `[REPORTED]` · `[AUTHOR-REPORTED]` · `[THESIS]` · `[LAB]` · `[PROJECTION]`.

**Twelve Honesty Rules (Zero Tolerance):**
1. **No Unsourced Numbers:** Every number traces to Section 3 of this blueprint or explicit inline arithmetic.
2. **Denominators Are Mandatory:** Never print a percentage without numerator, denominator, cohort rule, and date.
3. **Never Hide Missing Telemetry:** Print `4/683` token rows openly (`unknown != 0`).
4. **Never Claim "100% Parity" or "100% Rust" Without the Component Map:** Always print `jeryu`'s exact parity matrix (`gh 2.45.0` REST, read-only GraphQL subset, `501` releases, design-stage merge queue, mirroring not working, TS web UI).
5. **No Unqualified Superlatives:** Ban "world's most profound," "revolutionary," "unbeatable," "solved," and "drop-in" unless quoting a README immediately followed by measured scope.
6. **Version-Pin Every Benchmark:** Never mix `xsr` v1.1.0 / v4.0.0 / v5.0.0 or `dope` v3.0.0 / v4.0.1 HOLD.
7. **Separate Emission Speed from Verified Utility:** Never conflate `13.26 ms` source emission with compilation, structural novelty, and held-out utility.
8. **Print Negative Results Beside Wins:** Always show `joil` original-lane loss, `Step18` zero test lift, `jsr` `+5.85%` dense-speech energy cost, and `dope` v4 `HOLD`.
9. **Static Conformance $\neq$ Runtime Correctness:** `jankurai` audits repository posture, not behavioral correctness.
10. **Separate Capacity Problems from Trust-Model Problems:** Credit GitHub/GitLab 2026 concurrency rebuilds while isolating their human-reviewer trust model.
11. **Sanitize Internal Identifiers:** Zero raw private hostnames, local `/Users/...` paths, credentials, or unapproved internal codenames.
12. **Flag Legal/Ethical Boundaries:** Mark US/UK/EU IP law `[COUNSEL REVIEW REQUIRED]`; flag `Step18` synthetic-data and ethics boundaries.

## 2.4 Standard Callout Templates & Copy-Paste Dispatch Prompts

**`Thesis / Evidence / Test` Box:**
```markdown
> **THESIS:** [Bold 1–2 sentence author claim in first person.]  
> **EVIDENCE TODAY:** [Exact measured/reported evidence + Ledger IDs, with honest boundaries.]  
> **FALSIFICATION TEST:** [Exact experiment ID `E-*` and condition that would prove this thesis wrong.]
```

**`Campaign Card` (Chapter 14):** Columns = *Campaign & Domain · Algorithm & Search Space · Evaluator & Protected Gates · Compute Budget & Control · Measured Result · Losses & Negative Results · Physical/Prod Status · Dynamic IP Note*.

**Dispatch Prompts:**
* **Planner:** `ROLE: Chapter Planner (Frontier). LOAD: THE_LAST_COMMIT_MASTER_BLUEPRINT.md. OWNED PATH: plans/chNN.plan.md. TASK: Decompose chNN into section-level drafting orders mapping every claim to exact Ledger IDs, Claim Classes, word targets, prohibited claims, and W-17 continuity.`
* **Drafter:** `ROLE: Chapter Drafter. LOAD: THE_LAST_COMMIT_MASTER_BLUEPRINT.md, plans/chNN.plan.md. OWNED PATHS: manuscript/chNN.md, claims/chNN.claims.md. TASK: Write publication-grade FDE-parity prose following all 12 Honesty Rules, logging every claim in claims/chNN.claims.md.`
* **Verifier:** `ROLE: Adversarial Technical Editor (Independent Model Family, Fresh Context). LOAD: THE_LAST_COMMIT_MASTER_BLUEPRINT.md, manuscript/chNN.md, claims/chNN.claims.md. OWNED PATH: receipts/chNN.check.md. TASK: Audit every number, denominator, version pin, prohibited claim, W-17 continuity, and required section. Emit PASS or itemized FAIL.`

---

# SECTION 3: EVIDENCE, REFERENCE SYSTEMS, BLOCKERS & EXPERIMENTS LEDGER

## 3.1 Reference Systems: Wins, Gaps, Blockers & Closure Paths

| System | Verified Wins | Known Gaps | Blocker(s) | Closure Path |
|---|---|---|---|---|
| **`jankurai`** (Canonical Standard) | Normative standard v0.9.0 (`HLT-001`–`048`), closed decision enum (`pass/review/block/ratchet_fail/release_fail`), `HL0–HL5` levels, static auditor v1.7.6, 30-repo field scan (6 May 2026: min 14, max 47, avg 33.0/100; 20,024 findings), stack rubric (Rust+TS+PG 94 / Go 90 / .NET 89 — synthesis scores) | Pre-1.0, no neutral steward, static-only (no runtime contract checks), 10-fixture corpus, Linux x86-64 only, **causal link to agent pass rates unmeasured** | `B-01`, `B-05` | Publish v1.0 under neutral steward; pair with behavioral oracles; run `E-3` |
| **`admiralty`** (Harness & Fleet) | Pure Rust (last Python removed), typed work orders, Plan Lint (`PL001–PL015`), preflight (`PB001–PB004`), 1 worktree/task, detached verification lane, serialized merge train, offline seeded faults (`F1–F8`), 8 KiB delivery cap, T0–T4 routing (1x/20x/100x proxy credits: 12.5/250/1,250 per M output), Oct 18, 2026 Luna ledger (216/223 = 96.9%, Wilson 95% CI 93.7–98.5% across 6 projects) | Native coding execution unqualified (`trusted_local` only), no published binary release, self-reported lead pass labels, 128/351 (36.5%) tasks routed elsewhere, tokens recorded on only **4/683** cheapest-tier rows, live 12-order benchmark unrun | `B-01`, `B-02`, `B-03`, `B-04` | Qualify native loop + isolated runner; run pre-registered cohort with full token telemetry (`E-1`) and 2×2 Planner×Worker matrix (`E-2`) |
| **`jeryu`** (Agent-Native Forge) | Local-first Rust forge (11-repo family), speaks GitHub REST (`gh 2.45.0`), exact-head gated `main`, local CI with pinned auditor, OS workcells (Landlock, `seccomp-bpf`, `no_new_privs`, cgroups v2; no Docker/sudo, fail-closed), cosign-verified installer, 19 ADRs, 14-day outcome scorecard (median/p85) | Read-only GraphQL subset (`GET /api/v1/capabilities`), hosted releases return `501 Not Implemented`, merge queue in design review, GitHub mirroring not working on host, Phase 0 single shared agent account/token, `jeryu-web` is TypeScript/React/Vite, no head-to-head load test | `B-03`, `B-06` | Ship org-owned bot IAM, merge queue, releases & mirror; publish client compatibility matrix (`E-5`) and rebase-day replay (`E-10`) |
| **`dope`** (Real → Synthetic Codec) | Pure-Rust signed `<2,048`-byte artifact; dev splits (4x sampling): DOPE v3 **87.9** (median 1,787 bytes) vs. raw-row byte-matched **2.63** (median 28.5 rows), ARF **77.2**, Gaussian Copula **40.2**, TVAE **−3.9**, CTGAN **−69.2** (uncapped real **96.1**); transparent HOLD discipline | Paired lead over ARF (`+10.8`, 95% CI `[−3.5, +29.5]`) includes zero; `selection_exposed_validation`; engine v4.0.1 on `HOLD`; discriminator AUC 0.967; no formal DP/HIPAA certification; tabular-only | `B-08` | Pass sealed, family-disjoint confirmation panel (`E-8`); formal DP audit |
| **`jsr` / `xsr` / `isr`** (Voice Spine) | `jsr`: bit-exact Rust (18 cross-ISA runs), pinned Zen 2 core live mode **31.5× RT, 0.331 J/audio-sec** (CPU registers, idle-subtracted) = **57% of Zipformer INT8 energy at 2.2× throughput**, 60 MB INT8, 328 MB RAM; v5.0.0 sleep-gating on M4 Max (`−60.0%` silence, `−31.9%` sparse); `xsr`: v1.1.0 77.4× RT / 2.80 ms compute TTFA / 82.9 ms audible TTFA; v4.0.0 Jenny 48 kHz UTMOS22 4.140–4.154 vs. 4.365 recordings; v5.0.0 72.0× RT / 9.78 ms on M3 Ultra; `isr`: full-duplex barge-in, 6-lane hash-chained **Tape** (`heard/known/thought/did/said/meta`), MCP policy gate | CPU-register energy $\neq$ wall power; live WER 5.08% vs. Zipformer 5.25% (unselected delta `+0.09 [−0.12, +0.30] pp`, inconclusive); final pass (2.63% dev-clean vs. 3.03%) uses **more** energy (0.721 vs. 0.593 J/audio-sec); dense speech `+5.85%`; `isr` pins older `xsr` v1.1.0; software timestamps & simulated echo; no human TTS listening panel | `B-11`, `B-12` | Whole-device matched-duty power benchmark (`E-6a`); re-pin components & hardware acoustic loopback (`E-6b`) |
| **30–100B Canonical Specialist** | Configured local tier below cheapest hosted tier; qualified 80-case coding loop; strong external precedents (`SWE-smith` 32B, `SWE-Spot`, Recursive `Flint` 40B/2.5B active MoE) | No internal canonical fine-tuning run, curated dataset, or held-out evaluation completed yet | `B-09` | Execute 2×2 `Canon × Post-Training` trial split by repo family and time (`E-4`) |
| **Invention & Single-Shot** (`VEOX`, `jarambit`, `joil`, `Move42`, `Step18`, `EurekaZero`) | `VEOX`: EEG uncertainty-weighted fusion (+7.0% over 0.9008 XGBoost); `jarambit` v6.1.2: 247 islands × 20 rounds = 296,400 evals, lineage best **63.4 → 75.5** vs. fresh-start **59.6**, report design 74.40 (88.4 g, min load margin 1.094); `joil`: Forge lane beat equal-budget random in **8/8 seeds** ($p=0.0039$); `Move42` *(Author-reported)*: 36 gens, 7 promotions, 375,522 rows, 353/1,649 (21.41%) wins over TabFM; `EurekaZero` *(Author-reported)*: 10-task warm CPU pilot emitting dependency-free Rust in **13.26 ms** median (0.394 s compile, 10/10 build) | `jarambit`/`joil` not physically printed/tested; `joil` Original lane lost to random search; `Step18` (356 formulas on 9,485 synthetic PA STRONG-R rows) yielded zero test lift (`+0.000131`, `+0.000017`, CIs straddling zero); `EurekaZero` unpublished & speed/novelty/utility unjoined | `B-10`, `B-13` | Physically print/test one evolved hardware artifact (`B-13`); run blind First-Artifact Test (`E-7`) |

## 3.2 Ranked Priority Blockers (`B-01`–`B-14`) & Closure Experiments (`E-1`–`E-10`)
* **P0 (Blocks Wider Operating Authority):**
  * `B-01` **Behavioral Acceptance:** Replace self-reported fleet pass labels with worker-uneditable protected oracles.
  * `B-02` **Cohort & Cost Identity (`E-1`):** Freeze pre-routing order rosters with 100% served-model and token-ceiling attribution.
  * `B-03` **Authority, Interruption & Recovery:** Qualify native execution in OS-isolated workcells with org-owned bot IAM and rehearsed rollback.
* **P1 (Blocks Core Product/Scientific Claims):**
  * `B-04` **Planning vs. Execution (`E-2`):** 2×2 Planner × Worker factorial on unseen parent orders at matched spend.
  * `B-05` **Canonical Causality (`E-3`):** Matched tasks across canonical vs. legacy repos holding model, context, and hidden tests fixed.
  * `B-06` **Forge Parity & Load Throughput (`E-5`, `E-10`):** Client compatibility matrix, merge queue implementation, and rebase-day replay vs. incumbent.
  * `B-07` **Dynamic IP Rights & Lineage (`E-9`):** Two-generation rights ledger, stop-use withdrawal test, and second-team Clean-Room Regeneration Drill.
  * `B-08` **Sealed Downstream Codec Test (`E-8`):** Fresh family-disjoint confirmation panel for `dope` against matched-byte baselines.
  * `B-09` **30–100B Canonical Specialist (`E-4`):** Full canonical fine-tuning run with amortized serving cost and untouched workplan holdout.
* **P2 & Editorial:**
  * `B-10` **Single Shot vs. Search (`E-7`):** Blind first-artifact emission before hidden scoring vs. retrieval, best-of-$k$, and agent loops.
  * `B-11` **Whole-Device ASR Power (`E-6a`):** Paired wall-power measurements at matched duty cycles alongside WER and latency.
  * `B-12` **Acoustic Loopback Voice (`E-6b`):** Hardware loudspeaker-to-mic latency waterfall, real echo, and barge-in audit on re-pinned components.
  * `B-13` **Screen-to-World Physical Validation:** Print and physically test at least one evolved `jarambit`/`joil` artifact beside its simulation score.
  * `B-14` **Sourced Scenes & Interviews (`A-14`):** Author bookend scenes + 10–15 outside engineering team interviews.

## 3.3 Key Sourced Scenes (`S-*`) & Open Author Gates (`A-*`)
* `S-01`: Evening of 17 Oct 2026 — ending strong-model-on-every-lane; start cheap, escalate only on objective failure.
* `S-02`: Exit 0, verification 1 — self-hosted model finishes in 97.565 s claiming success with stub untouched; given baseline commit + visible tests + README, passes all 80 oracle cases in 30.039 s.
* `S-03`: Rebase Day (18 Sept 2026) — every merge forces every other open PR into rebase/re-gate/re-review; zero new code shipped all day.
* `S-04`: 30 public repos scanned by `jankurai` auditor 0.8.8 (6 May 2026): avg 33.0/100, 20,024 findings.
* `S-05` / `S-28`: `dope` CI includes zero (`[−3.5, +29.5]`); engine v4.0.1 ships learned weights on `HOLD`.
* `S-09` / `S-26` / `S-39`: Read-only planner; 160 tasks / 34 done / 1 packet accepted; "never loosen a criterion's wording to make it pass."
* `S-10` / `S-21` / `S-37`: 30 quiet minutes (zero idle model calls); model guard process; 8 KiB message cap.
* `S-11` / `S-29`: Zero of four evolved candidates pass 16+10 gates; `joil` two lanes, two answers.
* `S-13`: Written one-sentence justification required before launching a 100x-priced model.
* `S-16` / `S-07`: 216 of 223 Luna cohort + warning label on missing tokens (`4/683`).
* `S-18` / `S-19` / `S-25`: `jsr` inconclusive live WER delta; sleep-gating `−60.0%` silence / `+5.85%` dense; unspoken text preserved on `isr` Tape.
* `S-22`: 21 Oct 2026 — owner removes mandatory second-reviewer human approval: *"never manufacture approval or switch identities to simulate it."*
* `S-32` / `S-33`: GitHub >40% agent-started PRs (Sept 2026 `[VERIFY primary]`); GitLab June 2026 concurrency statement `[VERIFY primary]`.
* `S-36`: Last Python file removed in `admiralty`'s migration to pure Rust.
* **Open Author Gates:** `A-07` (public/cleared `EurekaZero` citation), `A-08`/`A-20` (`Move42` clearance), `A-14` (author opening/closing scenes), `A-21` (`Step18` provenance + ethics review). Fence these cleanly if unresolved during drafting.

---

# SECTION 4: COMPLETE 18-CHAPTER OUTLINE & PER-CHAPTER AGENT WORK ORDERS

## PART I · FOUNDATIONS AND BUILDING BLOCKS (Chapters 1–4 · ~92 pp)

### Chapter 1. Agentic Engineering Described
* **Metadata:** `ch01` · ~22 pp (~7,200 w) · `draft_tier: S` · **Wave 4** · Owned: `manuscript/ch01.md`, `claims/ch01.claims.md`
* **Promise:** Define agentic engineering, distinguish its 3 maturity stages and Type A vs. Type B roles, and derive the validation bound ($\text{Leverage} \le 1/h$) behind 100% autonomy and 1Mx peaks.
* **Opening Scene:** Author's last hand-written commit (`A-14`) + 05:58 green job vs. 06:07 customer delivery clock mismatch.
* **Signature Exhibit:** Agentic Engineering Hierarchy of Needs + Six-Zero Leverage Ladder.
* **Lab (`Order W-17`):** Operations Lead speaks three sentences; team annotates three testable obligations. *Artifact:* Annotated Request Contract v0.
* **3-Level Outline:**
  * **1.1 What Is Agentic Engineering?** — 1.1.1 Two meanings of *The Last Commit*; 1.1.2 Evolution (Hand-craft → Copilots → Harnesses → Factories); 1.1.3 Agentic vs. traditional SWE & MLOps.
  * **1.2 The Validation Bound and the 1Mx Question** — 1.2.1 Why generation is cheap and rejection is scarce; 1.2.2 Deriving $\text{Leverage} \le 1/h$ & 1Mx as peak (500 person-years/hr); 1.2.3 Scoped definition of "100% autonomous programming" (5 mandatory companion metrics).
  * **1.3 Agentic Maturity Model (Stages 1–3)** — 1.3.1 Stage 1 (Assisting); 1.3.2 Stage 2 (Scaling with Fleets); 1.3.3 Stage 3 (Factories & Invention).
  * **1.4 Roles Inside the Organization: Type A vs. Type B** — 1.4.1 Abstraction vs. Build; 1.4.2 Stakeholders (Product, Security, Finance, Legal/IP, Ops).
* **Agent Goals & Prohibited Claims:** Establish sober FDE authority; open Master Gap Ledger (`B-01`–`B-14`). **Prohibited:** Claiming 1Mx is a job average; unqualified "100% autonomous" without the 5 companions.
* **Human Gate:** Author signs off on opening scene, 1Mx peak framing, and autonomy definition.

### Chapter 2. The Agentic Engineering Lifecycle
* **Metadata:** `ch02` · ~24 pp (~7,800 w) · `draft_tier: S` · **Wave 0 (Freeze)** · Owned: `manuscript/ch02.md`, `claims/ch02.claims.md`
* **Promise:** Walk one change cradle-to-grave across the 6 lifecycle stages, canonical substrate, and 6 undercurrents.
* **Opening Scene:** A simple PR that stalls at four hidden seams (ambiguous spec, stale test, rebase storm, unowned rollout).
* **Signature Exhibit:** Master Lifecycle + Canonical Substrate + 6 Undercurrents diagram.
* **Lab (`Order W-17`):** Walk W-17 around all 6 stages on paper; discover "warn me once" is ambiguous across retries/timezones; freeze `Contract W-17`.
* **3-Level Outline:**
  * **2.1 The Six Stages of the Agentic Lifecycle** — 2.1.1 Intent; 2.1.2 Decomposition; 2.1.3 Execution; 2.1.4 Verification; 2.1.5 Integration; 2.1.6 Learning.
  * **2.2 The Foundational Substrate: The Canonical Repository** — 2.2.1 Why the repo underpins every stage; 2.2.2 Explicit return paths (failed check → worker; ambiguous contract → owner; escaped defect → learning corpus).
  * **2.3 Six Undercurrents Across the Lifecycle** — 2.3.1 Accountability & Provenance; 2.3.2 Security & Containment; 2.3.3 Validation; 2.3.4 Observability & Recovery; 2.3.5 Economics (TokenOps/FinOps); 2.3.6 Entropy.
* **Agent Goals & Prohibited Claims:** Lock canonical vocabulary for all 18 chapters. **Prohibited:** Tool-specific vendor pitches before principles.
* **Human Gate:** Lead Architect freezes lifecycle diagram before Wave 1 begins.

### Chapter 3. Why Foundation Models Are Trained on the Wrong Thing
* **Metadata:** `ch03` · ~24 pp (~7,800 w) · `draft_tier: S` · **Wave 0 (Freeze)** · Owned: `manuscript/ch03.md`, `claims/ch03.claims.md`
* **Promise:** Diagnose the 5 structural mismatches between how frontier models are trained and what autonomous production engineering requires—and map the 3-part cure.
* **Opening Scene:** `S-02` (Exit 0, verification 1: 97.565 s stub untouched vs. 30.039 s passing 80 oracle cases with baseline + tests + README).
* **Signature Exhibit:** Five Training-vs-Production Mismatches → Three Remedies (Reshape Code Ch 5; Rebuild Platform Ch 10; Retrain Model Ch 11).
* **Lab (`Order W-17`):** Predict where frontier planner vs. cheap leaf coder will hallucinate on W-17; list repo facts no base model was pretrained on. *Artifact:* Tier Failure Prediction Matrix.
* **3-Level Outline:**
  * **3.1 What We Actually Taught Foundation Models to Predict** — 3.1.1 Next-token imitation of scraped, polyglot, human-vibe GitHub archives; 3.1.2 Human aesthetics vs. runtime invariants.
  * **3.2 Five Structural Mismatches** — 3.2.1 Single-turn completion vs. multi-hour stateful verification; 3.2.2 Polyglot human entropy vs. canonical repos; 3.2.3 Missing negative traces; 3.2.4 Unverified self-reporting vs. cryptographic receipts; 3.2.5 Context sprawl vs. deterministic maps.
  * **3.3 Why Bigger General Models Alone Cannot Fix a Broken Habitat** — 3.3.1 Scaling curves vs. repository entropy taxes; 3.3.2 Anatomy of `S-02`.
  * **3.4 The Three-Part Remedy** — 3.4.1 Canonical substrate (Ch 5); 3.4.2 Agent-native forge (Ch 10); 3.4.3 30–100B canonical specialists (Ch 11).
  * **3.5 Steelman: "Just Wait for the Next Frontier Release"** — 3.5.1 Where bitter-lesson scaling kills scaffolding; 3.5.2 Where verification and invariants never disappear; 3.5.3 `Thesis / Evidence / Test` (`E-3`, `E-4`).
* **Agent Goals & Prohibited Claims:** Intellectual spine of the book; frame causal claims as testable hypotheses (`E-3`, `E-4`). **Prohibited:** Claiming `E-3`/`E-4` are already run.
* **Human Gate:** Author confirms 5 mismatches and steelman fairness.

### Chapter 4. Designing Good Agentic Architecture & Choosing Technologies
* **Metadata:** `ch04` · ~22 pp (~7,200 w) · `draft_tier: S` · **Wave 0 (Freeze)** · Owned: `manuscript/ch04.md`, `claims/ch04.claims.md`
* **Promise:** Separate durable architecture from transitory AI tooling using 12 principles, two-way doors, FinOps/TokenOps, and benchmark skepticism (fusing FDE Ch 3 & 4).
* **Opening Scene:** `S-13` (Written one-sentence justification before launching a 100x-priced model).
* **Signature Exhibit:** Immutable vs. Transitory Technology Matrix on a 2-Year Reevaluation Horizon.
* **Lab (`Order W-17`):** Audit W-17 against all 12 principles; catch shared write token & unpinned verifier; write ADR with review horizons.
* **3-Level Outline:**
  * **4.1 Twelve Principles of Good Agentic Architecture** — 4.1.1 Principles 1–6 (Verification through Blast Radius); 4.1.2 Principles 7–12 (Doer/Judge through Build to Delete).
  * **4.2 Immutable vs. Transitory Technologies** — 4.2.1 Immutables (Git, type systems, OS sandboxes, independent oracles, SQLite/PG); 4.2.2 Transitory layers (prompts, wrappers, leaderboards); 4.2.3 Two-way doors.
  * **4.3 Build vs. Buy, Monolith vs. Modular, Local vs. Cloud** — 4.3.1 Type A vs. Type B decisions; 4.3.2 Avoiding the "distributed prompt monolith"; 4.3.3 Cloud inference vs. local clusters.
  * **4.4 Economics & The Benchmark Wars (Caveat Emptor)** — 4.4.1 TCO, TOCO, TokenOps/FinOps; 4.4.2 Spotting rigged coding benchmarks; 4.4.3 `My Advice (Late 2026)`.
* **Agent Goals & Prohibited Claims:** Channel FDE's pragmatic skepticism. **Prohibited:** Recommending permanent vendor lock-in.
* **Human Gate:** Staff Infrastructure Architect checks ADR and FinOps formulas.

---

## PART II · THE AUTONOMOUS SOFTWARE LIFECYCLE IN DEPTH (Chapters 5–11 · ~200 pp)
*Every Part II chapter MUST include all 6 Undercurrents in its closing section.*

### Chapter 5. The Substrate: Agent-First Canonical Coding Standards & Entropy Reduction
* **Metadata:** `ch05` · ~28 pp (~9,200 w) · `draft_tier: S` · **Wave 1** · Deps: `ch02`, `ch03`, `ch04` · Owned: `manuscript/ch05.md`, `claims/ch05.claims.md`
* **Promise:** Design, score, and enforce an agent-first canonical coding standard, cut language count and human entropy, and migrate brownfield repos safely.
* **Opening Scene:** `S-04` (30 public repos scanned by `jankurai`: avg 33.0/100, 20,024 findings) + `S-36` (last Python file removed in Admiralty).
* **Signature Exhibit:** Five-Level Enforcement Hierarchy + Cross-Tool Adapter Matrix.
* **Engine Room (`jankurai`):** v0.9.0 (`HLT-001`–`048`), static auditor v1.7.6, stack rubric (synthesis scores). Gaps: pre-1.0, static-only, `B-05`/`E-3` causal proof unrun.
* **Lab (`Order W-17`):** Add `AGENTS.md`, `owner-map.json`, `test-map.json`, `generated-zones.toml`; run advisory static audit.
* **3-Level Outline:**
  * **5.1 Code as Habitat** — 5.1.1 "The scarce resource is rejection"; 5.1.2 Human-era habits vs. agent-native replacements.
  * **5.2 Anatomy of a Canonical Standard** — 5.2.1 Normative rules & machine-readable maps; 5.2.2 Agent-friendly exception contracts; 5.2.3 "Score is posture. Witness is decision. Conformance is pass/fail."
  * **5.3 Landscape of Agent-Facing Conventions** — 5.3.1 Open `AGENTS.md` (Linux Foundation AAIF); 5.3.2 `.cursorrules`, `CLAUDE.md`, Copilot instructions; 5.3.3 Single canonical source → tool adapters (*no adapter may grant what the canon denies*).
  * **5.4 Cutting Language Count and Human Entropy** — 5.4.1 Pricing polyglot variety; 5.4.2 Compiler-as-verifier (Rust+TS+PG reference profile; Go/.NET/JVM); 5.4.3 Steelman for polyglot ML ecosystems.
  * **5.5 Brownfield Adoption** — 5.5.1 Strangler-fig seams, advisory start, ratcheting scores, dated exceptions; 5.5.2 `Thesis / Evidence / Test` (`E-3`) & Engine Room.
* **Prohibited Claims:** Claiming `HL0–HL5` measures autonomy; claiming stack rubric is lab-measured; claiming `jankurai` catches runtime bugs.
* **Human Gate:** Standards Maintainer + Language-Reduction Skeptic.

### Chapter 6. Intent & Decomposition: Executable Contracts and Frontier Planning
* **Metadata:** `ch06` · ~26 pp (~8,500 w) · `draft_tier: S` · **Wave 1** · Deps: `ch02`, `ch03`, `ch04` · Owned: `manuscript/ch06.md`, `claims/ch06.claims.md`
* **Promise:** Turn ambiguous goals into executable contracts and show why frontier models belong in workplan decomposition—linted deterministically before coding workers launch.
* **Opening Scene:** `S-09` (read-only planner) + `S-26` (160 tasks / 34 done / 1 accepted) + `S-39` ("never loosen a criterion's wording").
* **Signature Exhibit:** Frontier Planner → Plan Lint (`PL001–PL015`) → Disjoint Work-Order DAG → Leaf Workers.
* **Engine Room (`admiralty` Planner & Plan Lint):** Typed work orders, 1 MiB / 1,000-task preview, `PL001–PL015`, `PB001–PB004`. Gap: `B-04`/`E-2` unrun.
* **Lab (`Order W-17`):** Decompose `Contract W-17` into 6 disjoint orders with base-failing protected tests; Plan Lint rejects overlapping-path draft.
* **3-Level Outline:**
  * **6.1 Intent as Source** — 6.1.1 Outcomes, non-goals, authority, pre-code acceptance tests; 6.1.2 Protecting the oracle.
  * **6.2 Why the Strongest Model Belongs in the Plan** — 6.2.1 Leverage asymmetry; 6.2.2 Global → local bounded leaves; 6.2.3 Read-only planner separation.
  * **6.3 Work Orders & Deterministic Plan Lint** — 6.3.1 Required work-order schema; 6.3.2 `PL001–PL015` and `PB001–PB004`.
  * **6.4 Decomposition Failure Modes & Steelman** — 6.4.1 Over-fragmentation vs. context blowup; 6.4.2 When single-agent iteration beats upfront DAGs; 6.4.3 `Thesis / Evidence / Test` (`E-2`) & Engine Room.
* **Prohibited Claims:** Claiming frontier planning ROI is already causally proven (`E-2` is pending).
* **Human Gate:** Staff Systems Architect reviews DAG lint rules and W-17 decomposition.

### Chapter 7. Execution: The Single-Agent Harness, Context Engineering & Sandboxes
* **Metadata:** `ch07` · ~26 pp (~8,500 w) · `draft_tier: C` · **Wave 1** · Deps: `ch02`, `ch04` · Owned: `manuscript/ch07.md`, `claims/ch07.claims.md`
* **Promise:** Build a single-agent harness safe to leave unattended overnight—strict context budgets, OS-enforced isolation, crash recovery, and idle-cost controls.
* **Opening Scene:** `S-10` (30 quiet minutes: zero idle model calls) + `S-21` (model guard process) + `S-37` (8 KiB cap).
* **Signature Exhibit:** Anatomy of a Single-Agent Harness (Durable State + Context Assembler + Tool Broker + OS Workcell + Crash-Resume).
* **Engine Room (`admiralty` Harness + `jeryu` Workcell):** 1 worktree/task, commit trailers, `F1–F8` faults, Landlock/`seccomp-bpf`/`no_new_privs`/cgroups v2. Gap: `B-03` (`trusted_local` only).
* **Lab (`Order W-17`):** Configure unattended worker with read-only queue grant, 8 KiB capsule, and crash-resume drill.
* **3-Level Outline:**
  * **7.1 Anatomy of a Harness** — 7.1.1 Why harness bugs masquerade as model failures; 7.1.2 SQLite WAL state vs. ephemeral chat; 7.1.3 Landscape (SWE-agent, OpenHands, Claude Code, Codex, Admiralty).
  * **7.2 Context Engineering as a Strict Budget** — 7.2.1 Deterministic assembly from canonical maps; 7.2.2 Attention governors (8 KiB cap, wake caps); 7.2.3 Context poisoning & freshness stamps.
  * **7.3 Tools & OS Sandboxing** — 7.3.1 Typed tools vs. raw bash; 7.3.2 Worktrees, Landlock, `seccomp-bpf`, cgroups v2, ephemeral tokens.
  * **7.4 Long-Horizon Recovery** — 7.4.1 Seeded faults (`F1–F8`); 7.4.2 Checkpointing, idempotent receipts, escalation stops.
* **Prohibited Claims:** Claiming Admiralty native execution is already qualified in isolated containers.
* **Human Gate:** Security/Systems Engineer audits Landlock/seccomp details.

### Chapter 8. Orchestrating the Fleet: Routing Economics and the 97% Question
* **Metadata:** `ch08` · ~28 pp (~9,200 w) · `draft_tier: S` · **Wave 2** · Deps: `ch06`, `ch07` · Owned: `manuscript/ch08.md`, `claims/ch08.claims.md`
* **Promise:** Orchestrate parallel fleets with tiered routing, audit the "97% Luna" finding transparently, and operate on Cost per Validated Outcome.
* **Opening Scene:** `S-01` (17 Oct 2026: start cheap, escalate on objective failure) + `S-16` (216/223) + `S-07` (warning label).
* **Signature Exhibit:** Oct 18, 2026 Admiralty Ledger Cohort Breakdown (351 first-judged → 223 cheapest-tier → 216 pass / 5 fail / 2 escalated = 96.9%, Wilson 95% CI 93.7–98.5% + side panel showing 128 routed elsewhere and 4/683 token rows).
* **Engine Room (`admiralty` Fleet Console):** Owner → Admiral → Commodores → Workers; T0–T4 ladder (1x/20x/100x credits); escalation rules; `savings_claim = false`, `unknown != 0`. Gaps: `B-01`, `B-02`, `B-04`, `E-1`, `E-2`.
* **Lab (`Order W-17`):** Freeze pre-routing cohort for W-17's 6 orders; compute full Cost per Validated Outcome.
* **3-Level Outline:**
  * **8.1 The Mythical Agent-Month & Fleet Coordination** — 8.1.1 Command topology; 8.1.2 Serialized merge trains & disjoint paths.
  * **8.2 The Routing Ladder (T0–T4) & Escalation** — 8.2.1 Cheapest capable start; 8.2.2 Escalation hygiene; 8.2.3 Served vs. requested model.
  * **8.3 Deep Empirical Audit: The 97% Luna Question** — 8.3.1 Reproducing Oct 18 tally (216/223 = 96.9%); 8.3.2 What the count leaves out (36.5% routed elsewhere, self-reported judgments, 4/683 token rows, selection bias); 8.3.3 Causal settlement (`E-1`, `E-2`).
  * **8.4 Fleet Economics: Cost per Validated Outcome** — 8.4.1 Why $/M tokens is a vanity metric; 8.4.2 Full-stack attribution.
* **Prohibited Claims:** Printing "97% of all coding tasks" without cohort/denominator/missing-token caveats.
* **Human Gate:** Statistician verifies Wilson CI and `E-1`/`E-2` design.

### Chapter 9. Verification Without Reading: Evidence, Receipts & Protected Oracles
* **Metadata:** `ch09` · ~26 pp (~8,500 w) · `draft_tier: S` · **Wave 0 (Freeze)** · Deps: `ch02` · Owned: `manuscript/ch09.md`, `claims/ch09.claims.md`
* **Promise:** Replace manual diff reading with a 7-level hierarchy of independent evidence, cryptographic receipts, merge witnesses, and protected behavioral oracles.
* **Opening Scene:** `S-22` (21 Oct 2026: removing mandatory second-reviewer human approval; *"never manufacture approval or switch identities to simulate it"*).
* **Signature Exhibit:** Seven-Level Hierarchy of Evidence (Worker Claim → Exit Code → Visible Checks → Static Audit → Protected Oracle → Merge Witness → 14-Day Production Outcome).
* **Engine Room (`jankurai` Witness + `admiralty` Detached Lane + `jeryu` Scorecard):** Detached verification, pinned auditor, 14-day median/p85 scorecard. Gaps: `B-01`, `B-03`.
* **Lab (`Order W-17` — CENTRAL FAILURE SCENE):** **The Second Warning.** Two concurrent workers race on a lost ack and warn the operator twice while all unit tests and static checks pass; the protected behavioral oracle turns red and blocks merge.
* **3-Level Outline:**
  * **9.1 The Review Bottleneck Is Arithmetic** — 9.1.1 Lines/hour mismatch; 9.1.2 What humans catch vs. what machines catch.
  * **9.2 The Seven-Level Hierarchy of Evidence** — 9.2.1 Why exit 0 proves nothing; 9.2.2 Static posture vs. behavioral proof.
  * **9.3 Receipts, Merge Witnesses & Protected Oracles** — 9.3.1 Tamper-evident receipts; 9.3.2 Merge witness binding; 9.3.3 Designing protected oracles.
  * **9.4 Catching False Greens** — 9.4.1 Full trace of Order W-17's "Second Warning"; 9.4.2 Preserving human comprehension without reading every line.
* **Prohibited Claims:** Conflating static conformance with runtime correctness.
* **Human Gate:** Principal Reliability Engineer validates race-condition trace and witness schema.

### Chapter 10. Why Legacy Git Platforms Break — And the Agent-Native Forge
* **Metadata:** `ch10` · ~32 pp (~10,500 w) · `draft_tier: S` · **Wave 2** · Deps: `ch05`, `ch09` · Owned: `manuscript/ch10.md`, `claims/ch10.claims.md`
* **Promise:** Prove why GitHub/GitLab are legacy platforms for agent-scale concurrency, specify an agent-native forge, and engineer safe unattended shipping and data-preserving rollback.
* **Opening Scene:** `S-03` (Rebase Day, 18 Sept 2026) + `S-32`/`S-33` (GitHub/GitLab 2026 agent concurrency statements `[VERIFY primary]`).
* **Signature Exhibit:** Seven Structural Failures of Human-Speed Forges vs. Agent-Native Forge + Live `jeryu` Parity Matrix.
* **Engine Room (`jeryu`):** Local-first Rust forge (`gh 2.45.0` REST), exact-head gating, local CI, OS workcells, cosign installer. **Mandatory Gaps:** read-only GraphQL subset, `501` releases, design-stage merge queue, mirroring not working, Phase 0 shared account, TS web UI (`B-03`, `B-06`, `E-5`, `E-10`).
* **Lab (`Order W-17`):** Exact-head merge gating, client compatibility matrix, canary rollout, and data-preserving rollback rehearsal.
* **3-Level Outline:**
  * **10.1 Defining "Legacy"** — 10.1.1 Seven human-speed assumptions baked into GitHub/GitLab; 10.1.2 Separating capacity problems from trust-model problems.
  * **10.2 The Incumbents' Case (Steelman)** — 10.2.1 Network effects, compliance, 2026 Git backend rebuilds, when Type A teams should stay.
  * **10.3 Specifying the Agent-Native Forge** — 10.3.1 System-of-record evidence & exact-head merge queues; 10.3.2 First-class agent IAM (*agents never approve merges*); 10.3.3 Local-first execution & supply-chain admission.
  * **10.4 The Engine Room: `jeryu` in Production Reality** — 10.4.1 11-repo Rust family; 10.4.2 Full Parity Matrix, Wins, Gaps & Closure (`E-5`, `E-10`).
  * **10.5 Shipping and Taking It Back** — 10.5.1 Shadow → canary → rollout, automated halt, data-preserving rollback, 14-day retention; 10.5.2 `Thesis / Evidence / Test`.
* **Prohibited Claims:** Printing "100% parity drop-in" or "100% Rust" without the parity matrix and TS web UI note.
* **Human Gate:** Forge Architect + External Platform Skeptic.

### Chapter 11. The Learning Loop: Evals, Compiled Real Data & 30–100B Canonical Specialists
* **Metadata:** `ch11` · ~34 pp (~11,000 w) · `draft_tier: S` · **Wave 2** · Deps: `ch03`, `ch05`, `ch08`, `ch09` · Owned: `manuscript/ch11.md`, `claims/ch11.claims.md`
* **Promise:** Close the learning loop—combining evals, trace capture, real-to-synthetic objective-preserving data compilation (`dope`), and fine-tuning 30–100B coding models on your canonical standard.
* **Opening Scene:** `S-05` (CI includes zero) + `S-28` (`dope` v4.0.1 on `HOLD`) + Recursive 40B MoE Flint precedent.
* **Signature Exhibit:** Closed Learning Loop (Traces → Evals → Data Compilation/Rights → 30–100B SFT/RLVR → Shadow-to-Canary Promotion).
* **Engine Room 1 (`dope`):** `<2 KiB` signed Rust packet; dev splits 87.9 vs. 2.63 byte-matched raw, beating CTGAN/TVAE/Copula; **Gaps:** ARF CI includes zero, selection-exposed, v4.0.1 `HOLD`, AUC 0.967, no DP/HIPAA, tabular-only (`B-08`, `E-8`).
* **Engine Room 2 (30–100B Canonical Specialist):** Payoff of Ch 3 + Ch 5; external precedents (`SWE-smith`, `SWE-Spot`, `Flint`). **Gap:** Internal canonical fine-tuning run pending (`B-09`, `E-4`).
* **Lab (`Order W-17`):** Eval Suite v1, 2 KiB compiled telemetry packet, 2×2 `Canon × Post-Training` design, shadow-to-canary promotion & drift rollback.
* **3-Level Outline:**
  * **11.1 Evals: The Instrument Panel** — 11.1.1 Dev vs. sealed family-disjoint holdouts; 11.1.2 Metric integrity (`unknown != 0`, paired CIs).
  * **11.2 Traces and the Tuning Ladder** — 11.2.1 Replayable repair episodes; 11.2.2 Canon → context → skills → router → LoRA → SFT/RLVR.
  * **11.3 Real-to-Synthetic Data (`dope`)** — 11.3.1 Why generic synthetic generators fail downstream transfer; 11.3.2 Objective-preserving `<2 KiB` encoding; 11.3.3 Engine Room Audit (`HOLD`, `B-08`, tabular boundary).
  * **11.4 Training on the Right Thing: 30–100B Canonical Specialists** — 11.4.1 Economic sweet spot; 11.4.2 Synergy with Ch 5 entropy reduction; 11.4.3 Dataset curation & amortized ROI; 11.4.4 Preregistered 2×2 `E-4`.
  * **11.5 Letting a Better Model Earn Traffic** — 11.5.1 Shadow, canary, drift guard, deleting obsolete adapters; 11.5.2 `Thesis / Evidence / Test` (`E-4`, `E-8`).
* **Prohibited Claims:** Claiming `dope` works on code traces or has DP certification; claiming internal 30–100B canonical fine-tuning is already measured.
* **Human Gate:** ML Research Lead + Statistician.

---

## PART III · AUTONOMOUS INNOVATION — MACHINES THAT INVENT (Chapters 12–15 · ~110 pp)

### Chapter 12. The Algorithms of Autonomous Invention
* **Metadata:** `ch12` · ~26 pp (~8,500 w) · `draft_tier: S` · **Wave 3** · Deps: `ch09`, `ch11` · Owned: `manuscript/ch12.md`, `claims/ch12.claims.md`
* **Promise:** Architect closed-loop invention systems exploring the "Black Space" using evolutionary search, island models, self-play, and LLM-guided synthesis—protected by equal-budget controls and anti-gaming evaluators.
* **Opening Scene:** `S-11` (Zero of four candidates clear 16+10 gates, and the gates do not move).
* **Signature Exhibit:** Problem-Shape Algorithm Selection Matrix.
* **Lab (`Order W-17`):** Specify an invention loop for W-17's deadline-prediction rule against a random-search control.
* **3-Level Outline:**
  * **12.1 From Executing Specs to Exploring Black Space** — 12.1.1 Build $X$ vs. discover $X$ maximizing $f(X)$ under $C$; 12.1.2 Five loop components.
  * **12.2 Validation Economics** — 12.2.1 Microsecond tests vs. FEM/CFD vs. physical prototypes; 12.2.2 Multi-fidelity cascades.
  * **12.3 Core Invention Algorithms** — 12.3.1 Mandatory controls (random, Sobol, Bayesian); 12.3.2 Warm-started island evolution & MAP-Elites; 12.3.3 LLM-guided synthesis (`AlphaEvolve`, `AgentDiscover`); 12.3.4 Algorithmic self-play.
  * **12.4 Goodhart's Law & Anti-Gaming Design** — 12.4.1 Sim exploits & leakage; 12.4.2 Shipping invented code through the Ch 9–10 forge gate.
* **Prohibited Claims:** Presenting fitness curves without equal-budget controls.
* **Human Gate:** Independent ML/Optimization Researcher.

### Chapter 13. Auto-Research: Agents That Run the Scientific Loop
* **Metadata:** `ch13` · ~26 pp (~8,500 w) · `draft_tier: S` · **Wave 3** · Deps: `ch12` · Owned: `manuscript/ch13.md`, `claims/ch13.claims.md`
* **Promise:** Build and govern autonomous research loops—dissecting Karpathy's `autoresearch` and Recursive's **Eureka Machine**—while enforcing compute-matched controls and confronting the research-taste bottleneck.
* **Opening Scene:** Evaluator gaming `[VERIFY primary]` + overnight 126-experiment autonomous research run.
* **Signature Exhibit:** Three-Laboratory Common Exam Table (`autoresearch` vs. Recursive **Eureka Machine**/Flint vs. `AlphaEvolve`).
* **Lab (`Order W-17`):** Compute-matched research ledger comparing agent iteration vs. population search on W-17.
* **3-Level Outline:**
  * **13.1 Six Stations of Autonomous Scientific Loops** — 13.1.1 Hypothesis → edit → bounded run → measure → keep/discard → memory; 13.1.2 AutoML/NAS to coding-agent loops.
  * **13.2 The Smallest Honest Loop: `autoresearch`** — 13.2.1 Protected harness, editable script, 5-min GPU clock (~700 runs / ~20 kept gains `[REPORTED]`); 13.2.2 Why wall-clock budgets force discipline.
  * **13.3 The Agent Approach at Scale: Recursive's Eureka Machine & Flint** — 13.3.1 Co-designing 40B/2.5B MoE + kernels in <4 months `[REPORTED]`; 13.3.2 Published vs. undisclosed compute/guidance; 13.3.3 Online agent search vs. search-in-the-weights (Ch 15).
  * **13.4 Experimental Hygiene, Research Taste & Bounded Self-Improvement** — 13.4.1 Controls agents cannot skip; 13.4.2 The judgment gap; 13.4.3 Bounding self-editing harnesses.
* **Prohibited Claims:** Treating vendor-reported Eureka Machine numbers as independently reproduced.
* **Human Gate:** Independent Researcher verifies third-party primaries.

### Chapter 14. Casebook of Autonomous Innovation: Seven Real Campaigns
* **Metadata:** `ch14` · ~32 pp (~10,500 w) · `draft_tier: S` · **Wave 3** · Deps: `ch12`, `ch13` · Owned: `manuscript/ch14.md`, `claims/ch14.claims.md`
* **Promise:** Audit seven real autonomous invention campaigns on one standardized **Campaign Card**, complete with equations, controls, wins, and negative results.
* **Opening Scene:** `S-29` (`joil`: two lanes, two answers—8/8 seeds win in Forge lane, loss to random in Original lane, both printed).
* **Signature Exhibit:** Seven Standardized Campaign Cards across one comparison spread.
* **Lab (`Order W-17`):** Completed Campaign Card for W-17's deadline-prediction search.
* **3-Level Outline:**
  * **14.1 How to Audit an Invention Claim** — 14.1.1 Standardized Campaign Card & publishing losses.
  * **14.2 Campaign 1 — VEOX *Unnatural Selection* (EEG Fusion):** $u_i = 0.7 H(p_i) + 0.3(0.5 - |p_i - 0.5|)$, $s_i = (1+u_i)^{-1/\tau}$, $w_i = s_i/(s_1+s_2)$; +7.0% over 0.9008 XGBoost; pass-through reproduction gap.
  * **14.3 Campaign 2 — `jarambit` v6.1.2 (Titanium CAD FEM):** 247 islands × 20 rounds = 296,400 evals; 63.4 → 75.5 vs. 59.6 control; report design 74.40; physical gap (`B-13`).
  * **14.4 Campaign 3 — `joil` (Deoiling Cartridges):** Forge lane 8/8 seeds ($p=0.0039$); Original lane lost to random; CI claims-audit; physical gap (`B-13`).
  * **14.5 Campaign 4 — Move42 / InnovationZero *(Author-reported; `A-08`/`A-20`)*:** 36 gens, 7 promotions, 375,522 rows, 353/1,649 wins; separating incumbent vs. producer witnesses.
  * **14.6 Campaign 5 — `dope` v3 → v4:** 2,048-byte budget (87.9 vs. 2.63); v4.0.1 `HOLD`.
  * **14.7 Campaign 6 — Step18 *(Requires `A-21` + ethics review)*:** 356 formulas on 9,485 synthetic PA STRONG-R rows → zero test lift (`+0.000131`, `+0.000017`).
  * **14.8 Campaign 7 — Speech Objective Evolution (`jsr`/`xsr`):** CPU energy budget & differentiable audio loss.
  * **14.9 Five Cross-Campaign Laws.**
* **Prohibited Claims:** Hiding negative results; claiming `jarambit`/`joil` are physically tested; omitting `Author-reported` on Move42 or synthetic/ethics caveat on Step18.
* **Human Gate:** Author (`A-08`, `A-20`, `A-21`) + Statistician + Ethics Reviewer.

### Chapter 15. The Single Shot: From Problem to Solution in One Inference
* **Metadata:** `ch15` · ~26 pp (~8,500 w) · `draft_tier: S` · **Wave 3** *(Evidence-gated for `A-07`)* · Deps: `ch13`, `ch14` · Owned: `manuscript/ch15.md`, `claims/ch15.claims.md`
* **Promise:** Explain foundation models that compile search into weights—going from problem to executable solution in a single forward pass—and build the blind protocol separating genuine invention from retrieval.
* **Opening Scene:** `A-07` (First time a complete, fitted, dependency-free Rust program returned in milliseconds from one forward pass).
* **Signature Exhibit:** Log-Scale Timeline of EurekaZero's 10-Task Warm Pilot (13.26 ms emission vs. 0.394 s compile vs. unmeasured novelty/utility) + Loop vs. Single-Shot Cost Crossover Curve.
* **Lab (`Order W-17`):** Define forbidden-feedback boundary and blind First-Artifact Test for W-17; separate incumbent vs. producer promotion records.
* **3-Level Outline:**
  * **15.1 Two Places to Put Search: Runtime Loop vs. Weights** — 15.1.1 Loop search tax; 15.1.2 Defining "Single Shot."
  * **15.2 Public Precedents by Output Type** — 15.2.1 `TabPFN` (in-context predictions); 15.2.2 `MotherNet` (hypernetwork weights); 15.2.3 **JAIN & EurekaZero** (13.26 ms warm Rust pilot, 0.394 s compile, 10/10 build).
  * **15.3 Three Claims Never to Conflate** — 15.3.1 Emission latency vs. structural novelty vs. held-out utility; 15.3.2 Why adding stage medians fails.
  * **15.4 The Blind First-Artifact Protocol (`E-7`)** — 15.4.1 Unseen families, retrieval control, best-of-$k$, agent loop, human baseline; 15.4.2 Amortized pretraining vs. runtime search crossover.
  * **15.5 Steelman for the Loop & Impact on the Harness** — 15.5.1 Verification never disappears; 15.5.2 Impact on Dynamic IP; 15.5.3 `Thesis / Evidence / Test` (`E-7`, `B-10`).
* **Prohibited Claims:** Conflating 13.26 ms emission with verified held-out accuracy; printing unpublished EurekaZero claims beyond `R-EZ-01` without `A-07`.
* **Human Gate:** Author (`A-07`) + Independent ML Researcher.

---

## PART IV · HUMAN BANDWIDTH, DYNAMIC IP & THE AGENTIC ORGANIZATION (Chapters 16–18 · ~98 pp)

### Chapter 16. The Voice Spine: Steering Six Zeros at Half the Power in Real Time
* **Metadata:** `ch16` · ~34 pp (~11,000 w) · `draft_tier: S` · **Wave 3** · Deps: `ch02`, `ch07`, `ch10` · Owned: `manuscript/ch16.md`, `claims/ch16.claims.md`
* **Promise:** Engineer an always-on, low-power CPU ASR and real-time full-duplex ASR → Reasoning → TTS control plane that protects the human denominator without weakening forge security.
* **Opening Scene:** `S-18` (inconclusive WER delta) + `S-19` (`−60.0%` silence / `+5.85%` dense) + `S-25` (unspoken text preserved on barge-in).
* **Signature Exhibit:** Full-Duplex Turn Waterfall on an Acoustic Loopback Clock.
* **Engine Room (`jsr` + `xsr` + `isr`):** Exact version-pinned metrics from Section 3.1. **Mandatory Gaps:** CPU-register $\neq$ wall power (`B-11`, `E-6a`), software timestamps & simulated echo (`B-12`, `E-6b`), `isr` pins `xsr` v1.1.0, no human TTS panel, no end-to-end voice-to-forge run.
* **Lab (`Order W-17` — INTERRUPTION SET PIECE):** Operator interrupts *"I meant six in New York"*; trace barge-in, zero queue mutation, unspoken text logged on **The Tape**, latency audit.
* **3-Level Outline:**
  * **16.1 Why Voice Protects the Denominator & Why Power Matters** — 16.1.1 Steering fleets without keyboard friction; 16.1.2 Always-on CPU power budgets.
  * **16.2 Engineering Low-Power Streaming ASR (`jsr` / Isosyll)** — 16.2.1 CPU-register J/audio-sec vs. wall power; 16.2.2 160 ms chunking, INT8, bit-exact Rust, sleep-gating; 16.2.3 Live vs. final-pass trade-offs.
  * **16.3 Full-Duplex ASR → Reasoning → TTS (`isr` + `xsr`)** — 16.3.1 Latency waterfall; 16.3.2 Cascade vs. native speech-to-speech + `My Advice (Late 2026)`; 16.3.3 Two-stage barge-in, echo, backchannels.
  * **16.4 Causal Ledgers & Voice-to-Forge Security** — 16.4.1 **The Tape** (6-lane hash-chained log); 16.4.2 Spoken intent never widens authority; 16.4.3 Engine Room Audit.
* **Prohibited Claims:** "World's most profound ASR"; claiming 50% wall-power reduction; mixing `xsr` versions; using third-party character names instead of `jsr`/`xsr`/`isr`.
* **Human Gate:** Speech Systems Engineer + Author.

### Chapter 17. Dynamic IP: Owning the Generator and the Right to Regenerate
* **Metadata:** `ch17` · ~32 pp (~10,500 w) · `draft_tier: S` · **Wave 4** · Deps: `ch11`, `ch14`, `ch15` · Owned: `manuscript/ch17.md`, `claims/ch17.claims.md`
* **Promise:** Redefine IP for regenerable software—inventorying the 9-layer generator asset stack, managing component rights and provenance, and passing a clean-room regeneration drill.
* **Opening Scene:** Author's "deleted-repository thought experiment" (`A-14`).
* **Signature Exhibit:** Two-Generation Lineage & Rights Graph with one withdrawn license highlighting all contaminated descendants.
* **Lab (`Order W-17`):** Build W-17's 2-generation Asset Stack & Rights Ledger; simulate withdrawing one dataset grant and enumerate affected weights/artifacts.
* **3-Level Outline:**
  * **17.1 When Code Becomes Cheap, Static IP Depreciates** — 17.1.1 Four depreciation mechanisms; 17.1.2 Owning the generator vs. the diff.
  * **17.2 Dynamic IP Defined** — 17.2.1 Nine-layer Generator Asset Stack; 17.2.2 Five operational tests.
  * **17.3 Legal Baseline & Component Rights (`[COUNSEL REVIEW REQUIRED]`)** — 17.3.1 Late-2026 US/UK/EU snapshot (Copyright Office, USPTO Nov 2025, trade secrets); 17.3.2 Identity (SLSA/SHA) $\neq$ permission.
  * **17.4 Dynamic IP in Practice** — 17.4.1 Contamination & stop-use workflows; 17.4.2 Open-source strategy; 17.4.3 **Clean-Room Regeneration Drill (`E-9`)**; 17.4.4 Steelman for static patents/moats; 17.4.5 `Thesis / Evidence / Test` (`E-9`, `B-07`).
* **Prohibited Claims:** Giving statutory legal advice; omitting `[COUNSEL REVIEW REQUIRED]`.
* **Human Gate:** IP Counsel (US/UK/EU) + Author.

### Chapter 18. Security, Talent, the Master Gap Ledger, and Initial Commit
* **Metadata:** `ch18` · ~32 pp (~10,500 w) · `draft_tier: S` · **Wave 4** · Deps: `ch01`–`ch17` · Owned: `manuscript/ch18.md`, `claims/ch18.claims.md`
* **Promise:** Harden factories against machine-speed security failures, redesign orgs and junior ladders, read back every blocker in the Master Gap Ledger, and close on what endures.
* **Opening Scene:** `S-08` ("Never invent hashes") + release owner & junior engineer navigating the broken apprenticeship ladder (`A-14`).
* **Signature Exhibit:** Master Gap Ledger Read-Back (`B-01`–`B-14`) + 30/60/90-Day Rung Adoption Map.
* **Lab (`Order W-17` — THE REBUILD SET PIECE):** Second team executes clean-room rebuild of W-17, answers 3 audit questions solely from receipts, and commits the next order. *Artifact:* Clean-Room Release Dossier & Bounded Autonomy Certificate.
* **3-Level Outline:**
  * **18.1 Security and Privacy at Machine Speed (FDE Ch 10 Mirror)** — 18.1.1 People, processes, negative thinking; 18.1.2 Prompt injection, exfiltration, zero-trust agent IAM; 18.1.3 Admission control, signing, human kill switches.
  * **18.2 The Agentic Organization & Junior Ladder** — 18.2.1 What stays scarce (taste, oracles, architecture, accountability); 18.2.2 Rebuilding apprenticeship; 18.2.3 Staged adoption & one-page signed **Pilot Operating Agreement**.
  * **18.3 The Master Gap Ledger, Read Back** — 18.3.1 Honest status of `B-01`–`B-14`; 18.3.2 What gets deleted vs. what never disappears.
  * **18.4 The Future of Agentic Engineering & Initial Commit (FDE Ch 11 Mirror)** — 18.4.1 Labeled speculation (2027–2036); 18.4.2 What the author is still unsure about; 18.4.3 **Initial Commit** (opening an empty repo and committing the first three canonical files).
* **Prohibited Claims:** Pretending P0/P1 blockers are closed without receipts.
* **Human Gate:** Author + Security Lead + People/Org Leader + Counsel.

---

# SECTION 5: FRONT MATTER, APPENDICES & EXECUTION SCHEDULE

## 5.1 Front Matter & Technical Appendices (Wave 5)
* **Front Matter (~14 pp):** Preface (*What This Book Isn't*, *What This Book Is About*, *Who Should Read This Book*, *Prerequisites*, *Navigating This Book*, *How This Book Was Built*), Conventions, Acknowledgments.
* **Appendix A:** Reference Canonical Coding Standard (`jankurai` `HLT-001`–`048`, schemas, cross-tool adapter matrix).
* **Appendix B:** Harness Work Order, Plan Lint (`PL001–PL015`), Preflight (`PB001–PB004`), and Merge Witness Specs.
* **Appendix C:** Agent-Native Forge Compatibility Matrix & Conformance Suite (`jeryu` vs. GitHub/GitLab).
* **Appendix D:** The Ten Preregistered Closure Experiments (`E-1`–`E-10`).
* **Appendix E:** Printable Master Gap & Blocker Ledger (`B-01`–`B-14`).
* **Appendix F:** Master Cross-Chapter Glossary.
* **Appendix G:** Colophon & Multi-Agent Production Receipts (auto-generated from `receipts/chNN.handoff.yaml`).

## 5.2 Parallel Multi-Agent Drafting Waves
* **Wave 0 (Skeleton Freeze — Sequential/Tight Review):** `ch02`, `ch03`, `ch09`, `ch04`.
* **Wave 1 (3 Parallel Worktrees):** `ch05`, `ch06`, `ch07`.
* **Wave 2 (3 Parallel Worktrees):** `ch08`, `ch10`, `ch11`.
* **Wave 3 (5 Parallel Worktrees):** `ch12`, `ch13`, `ch14`, `ch15` *(fence `A-07`)*, `ch16`.
* **Wave 4 (3 Parallel Worktrees):** `ch17`, `ch01`, `ch18`.
* **Wave 5 (Assembly & Continuity Audit):** Front Matter, Appendices A–G, Glossary, Colophon.

## 5.3 Admission Receipt Schema (`receipts/chNN.handoff.yaml`)
```yaml
chapter_id: chNN
wave: 0
git_commit: "<sha>"
planner_model: "<model-id>"
drafter_model: "<model-id>"
verifier_model: "<independent-model-family>"
tokens:
  planner_in: 0
  planner_out: 0
  drafter_in: 0
  drafter_out: 0
  verifier_in: 0
  verifier_out: 0
claims_audited:
  measured: 0
  reported: 0
  author_reported: 0
  thesis: 0
  lab: 0
  projection: 0
honesty_rules_passed: true
w17_continuity_verified: true
open_gates_fenced: []
verifier_verdict: PASS # PASS | FAIL
human_reviewer: "<name-and-role>"
domain_reviewer: "<name-and-role-or-none>"
admission_decision: ADMIT # ADMIT | RETURN | HOLD
rules_added_to_guide: []
```