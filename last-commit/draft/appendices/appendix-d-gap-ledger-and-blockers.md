# Appendix D: The Gap Ledger and the Ranked Blockers {.unnumbered}

This appendix tracks the 20 open engineering, empirical, and governance gaps named in each chapter's Open Problems closer, followed by the 13 ranked technical blockers that govern wider operating authority and claim closure. A gap closes on verified evidence, never on announcement. Where controlled public pilots, v4 pre-registered upgrades (December 12, 2026; Appendix C, Section C.12), or runnable companion lab suites ran, the table records those verified receipts while keeping all 20 live production, hardware, and legal rows visibly open.

## The 20 Open Gaps {.unnumbered}

<!-- index: Gap Ledger; ranked blockers -->

Table: Table D-1. The 20 open gaps, reconciled with Appendix C public pilots and mapped to stages, chapters, and blockers.

| ID | Gap and current status | Stage | Source, chapters, and blocker |
| -------- | ------------------------------------------------------------ | --------- | ---------------------------------------- |
| GAP-01 | Whether plans need the strongest model. Public 60-run pilot (`E-2`) showed directional planner lift spanning zero against `single-mid`, and live 24-run seam rerun (`E-2v2`) raised `small+small` (`2/12` to `6/12`) while holding `frontier+small` at `5/12` (refuting post-hoc `10/12` rescoring). Production matched-spend test open. | Planning | Harness design (Ch 8, 9, 10). App. C E-2, E-2v2. B-04. |
| GAP-02 | Self-reported success, where passing checks miss changed behavior. Day-0 retrospective pilot (`E-1`) ran on 30 Python tasks. Live independent verification sample open. | Verification | Fleet logs and static auditor (Ch 10, 11). App. C E-1. B-01, B-02. |
| GAP-03 | Work with no oracle: judgment-heavy tasks lag verifiable work. | Verification | METR capability update (Ch 1, 3, 7, 11, 15). Unassigned. |
| GAP-04 | Long-horizon recovery: restart, settlement, and effects whose outcome is unknown. Runnable portable `F1`–`F8` seeded-fault conformance suite (`test_fault_conformance_f1_f8.py`, App. F.3) and `minimal_harness.py` pass offline against `I1`–`I11`. Production recovery unproven. | Execution | Reference harness design (Ch 9, 11, 12). App. F.3. B-03. |
| GAP-05 | Harness components and runnable offline interlocks (`minimal_harness.py`, `F1`–`F8` suite in `companion/w17-lab/`) exist, yet a composed, qualified production path for native coding execution remains open. | Execution | Reference harness audit (Ch 1, 9, 10). App. F.3. B-03. |
| GAP-06 | Agent identity relies on shared or borrowed credentials instead of scoped short-lived grants. | Integration | Reference forge audit (Ch 12, 19). B-03. |
| GAP-07 | Prompt injection remains unsolved, and agents choosing their own dependencies create supply-chain risk. | Integration | Containment literature (Ch 1, 19). Unassigned. |
| GAP-08 | Integration throughput: rebase storms, review queues, and gate capacity. Local 120-PR Git replay (`E-10`) and runnable 20-PR real-Git migration lab (`forge_lab.py` with 14-Day Delivery Scorecard) completed. Live production forge day and client matrix (`E-5`) open. | Integration | Forge architecture (Ch 12). App. C E-5, E-10. B-06. |
| GAP-09 | Whether existing code is agent-ready. Public scan (`N = 60` OSS repos) found 43/60 >= 8/10 hygiene but only 14/60 with `AGENTS.md`, reconciled against the 30-repo `v0.8.8`/`v0.7.0` audit breakdown and live `jankurai 1.7.6` before/after walkthrough (`42` to `55`, vs. `96/100` self-audit). Private enterprise repositories remain open. | Substrate | Public readiness scan (Ch 6). App. C GAP-09. Unassigned. |
| GAP-10 | Whether canon conformance predicts agent outcomes. Initial 12-task pilot (`E-3`) was directional (`12/12` vs. `9/12`), and powered 36-task 3-arm disentanglement (`E-3v2`, `108` live runs) measured `34/36` canonical, `33/36` typed-unmapped, and `29/36` untyped monolith (`+13.89 pp [-1.73, +29.85]`, still crossing zero on ~35 KB trees). Multi-hundred-file production cohort (`n >= 100`) open. | Substrate | Canon audit (Ch 4, 6). App. C E-3, E-3v2. B-05. |
| GAP-11 | Whether a canon-tuned 30B to 100B specialist coder matches a hosted tier. Training harness (`E-4`) unit-tested. Multi-GPU training run open. | Learning | Specialization architecture (Ch 4, 14). App. C E-4. B-09. |
| GAP-12 | Rights and privacy in execution traces, plus the operational half-life of a tuned checkpoint. | Learning | Governance review (Ch 13, 14, 20). B-07. |
| GAP-13 | Evaluator gaming by stronger automated search loops. Controlled software suite `P4-SW` (`SW-3`) caught an `11,616x` leaky gamer (`0/10` after hardening) and verified honest speedup (`7.14x`, `10/10` SHA-256 parity) beside `SW-1` win and `SW-2` null. Live production search gaming remains open. | Learning | Search benchmarks (Ch 13, 15, 16). App. C P4-SW. Unassigned. |
| GAP-14 | Span of human supervision and accumulating comprehension debt. Runnable `attention_governor.py` 9-day replay and outside-organization case-study protocol (`docs/19-external-review-kit.md`) published. Live human-span studies remain open. | Attention | Practitioner reports (Ch 3, 10, 11, 21). Unassigned. |
| GAP-15 | Release approval and deployment activation remain human gates by design on the reference forge. | Integration | Forge policy (Ch 12, 21). Unassigned. |
| GAP-16 | Protectability of machine-written code, inventorship, and institutional liability across jurisdictions. | Firm | Legal governance framework (Ch 19, 20). Counsel open. B-07. |
| GAP-17 | Measuring whole-job leverage and cost per validated outcome across matched baselines and judges. | All stages | Fleet and forge telemetry (Ch 1, 3, 10, 21). App. C E-1. B-02. |
| GAP-18 | End-to-end voice measurement: whole-device power, acoustic turn-taking, interruption, and action correctness. Unit harness (`E-6`) verified. Hardware bench open. | Intent | Speech stack benchmarks (Ch 18). App. C E-6. B-11, B-12. |
| GAP-19 | Independent measurement of a single-shot solver's first commitment, novelty, and held-out utility on one artifact. Both v1 (`E-7`) and matched-tier `E-7v2` (`11/12` vs. `12/12`, capturing `94.3%` of `best_of_4` margin) ran alongside the 30-minute independent replay checklist (`docs/19-external-review-kit.md`). Human 5th arm and external replay open. | Execution | Solver manuscripts (Ch 16, 17). App. C E-7, E-7v2. B-10. |
| GAP-20 | Dynamic IP regeneration drill. Three-attempt technical drill ran on executable W-17 (Attempt 3 `PARTIAL HOLD`, Closure #2). Production field drill and jurisdictional counsel review remain open. | Firm | Dynamic IP protocol (Ch 20, 21). App. C E-9. Counsel open. B-07. |

## The 13 Ranked Technical Blockers {.unnumbered}

Blockers are ordered along the path from an incoming work order to a reversible production outcome. **P0** blocks wider operating authority (3 blockers), **P1** blocks a product or scientific claim (6 blockers), and **P2** qualifies a proposed pilot (4 blockers). None of the 13 production closure tests has cleared yet.

### P0: Blocking Wider Operating Authority {.unnumbered}

**B-01 (P0): Behavioral acceptance**

- **What is blocked:** Every automation rate inherits the quality of its success label. On the reference stack (Chapters 10 and 11), fleet pass labels are self-assigned and the canon's auditor is static.
- **Fix and owner:** Product owner and an independent verifier freeze behavioral acceptance for a sample of orders and hold back hard traces covering duplicates, restarts, timeouts, and races.
- **Closes when:** A held-back replay exposes a seeded defect, the corrected change passes, and a sampled audit of fleet pass labels publishes its agreement rate.
- **Stops promotion:** Any false accept, or any expected test result the worker can edit.

**B-02 (P0): Cohort and cost identity**

- **What is blocked:** A single-day routing count (Chapter 10) is not a rate across all incoming orders, and missing token budgets prevent computing cost per validated outcome.
- **Fix and owner:** Fleet analytics lead locks an intake roster before routing and joins order, task, attempt, requested and served model, hard budget, measured tokens, escalation, human attention, independent acceptance, and shipment.
- **Closes when:** A second analyst reproduces numerator, denominator, and coverage from frozen receipts at both task and parent-order levels.
- **Stops promotion:** Unresolved served-model identity, missing token ceilings, or an unreconciled denominator.

**B-03 (P0): Authority, interruption, and recovery**

- **What is blocked:** Native coding execution remains unqualified in production, isolation is trusted-local, and forge identity relies on one shared account (Chapters 9, 12, and 19), even though `minimal_harness.py` and the portable `F1`–`F8` seeded-fault conformance suite now verify `I1`–`I11` offline (Appendix F, Section F.3).
- **Fix and owner:** Runtime and release owners issue one worker a read-only grant and independent stop control, bind the running digest to a release record, and rehearse worker loss and rollback.
- **Closes when:** A stopped worker cannot start new side effects, a resumed run reconciles uncertain receipts before retrying, and rollback preserves accepted state.
- **Stops promotion:** A missing digest link, a lost receipt, or an unknown active grant.

### P1: Blocking Product or Scientific Claims {.unnumbered}

**B-04 (P1): Planning versus execution**

- **What is blocked:** The thesis that the strongest model belongs in the plan (Chapter 8, T-03) has a public 60-run pilot (`E-2`) and a live 24-run seam rerun (`E-2v2`, Section C.12) showing `frontier+small` trailing `single-mid`, yet no live production matched-spend comparison.
- **Fix and owner:** Harness lead crosses two planner tiers with two worker tiers on unseen production orders at matched spend.
- **Closes when:** Held-out parent-order outcomes clear a pre-registered quality floor and a cost or lead-time gain with confidence intervals.
- **Stops promotion:** Strong leaf pass rates paired with failing integrated parent orders.

**B-05 (P1): A canon that earns its maintenance**

- **What is blocked:** Controlled production evidence linking canon conformance or language count to agent outcomes remains open beyond the 12-task `E-3` pilot and the powered 36-task `E-3v2` disentanglement on small single-prompt repositories (Chapters 4 and 6, Appendix C Section C.12).
- **Fix and owner:** Standards owner applies one canonical profile to matched tasks across several repository families, holding model, context, hidden tests, and budget fixed.
- **Closes when:** Localization and independent acceptance improve net of maintenance cost, with a separate estimate for legacy repositories.
- **Stops promotion:** A static score rise alone, or a repository family that consistently loses.

**B-06 (P1): Forge parity for real clients**

- **What is blocked:** Restricted GraphQL coverage, HTTP 501 responses on hosted releases, a design-stage merge queue, and unverified mirroring leave parity unproven despite local `E-10` replay and the runnable `forge_lab.py` migration lab (Chapter 12, Appendix C E-5 and E-10).
- **Fix and owner:** Compatibility lead freezes a real consumer workload and client-version matrix, implements the costliest missing operation, and rehearses migration and restore.
- **Closes when:** Every required matrix cell matches externally visible state and documented error contracts.
- **Stops promotion:** A critical HTTP 501, silent state loss, or an unsupported client inside the profile.

**B-07 (P1): Rights and lineage for Dynamic IP**

- **What is blocked:** A hash digest establishes identity, not legal permission. Rights to train, retain, transfer, or distribute must be sourced for every artifact and input (Chapter 20, Appendix C E-9).
- **Fix and owner:** IP steward, qualified counsel, and model registry owner pilot one production capability with a lineage graph, rights ledger, retention policy, and stop-use drill.
- **Closes when:** For a sampled release, teams recover digest, parents, terms, and owner, withdraw one grant, enumerate tainted descendants, and confirm lawfulness with counsel.
- **Stops promotion:** Unknown rights on any artifact proposed for external reuse or distribution.

**B-08 (P1): A real downstream test for compiled data**

- **What is blocked:** Private reference-stack results remain development-panel and selection-exposed, while Appendix C E-8 covers open public tabular datasets only (Chapter 13).
- **Fix and owner:** Data lead runs a fresh, family-disjoint private cohort comparing full real data, matched-byte real rows, and compiled samples at matched fit budgets.
- **Closes when:** A pre-registered downstream utility target clears its bound against the matched baseline without leakage.
- **Stops promotion:** Superiority shown only on a selection-exposed split.

**B-09 (P1): The 30B to 100B canonical specialist**

- **What is blocked:** Tuning a compact open-weight coder on canonical repositories (Chapter 14, T-06) has a verified harness (Appendix C E-4) but no executed multi-GPU run.
- **Fix and owner:** Training lead crosses canonical versus non-canonical code against base versus tuned checkpoints, split by repository family and time, with training cost amortized.
- **Closes when:** The tuned checkpoint beats the named baseline on untouched workplans by a pre-specified margin at matched serving limits.
- **Stops promotion:** Split leakage, unauditable training rights, or a gain explained by retrieval alone.

### P2: Qualifying Proposed Pilots {.unnumbered}

**B-10 (P2): One shot versus search**

- **What is blocked:** Reference-stack delivery speed and utility were measured on separate tracks, and both `E-7` and matched-tier `E-7v2` (Appendix C Section C.12) still lack a human-expert fifth arm and independent third-party replay (Chapter 17).
- **Fix and owner:** Research lead freezes unseen task families behind a forbidden-feedback boundary and compares a single emission with retrieval, best-of-k, an agent loop, and a human expert under declared budgets.
- **Closes when:** One artifact emitted before any hidden evaluation clears pre-registered novelty and held-out utility margins on the same bytes under independent replay.
- **Stops promotion:** Any verifier call used to filter or select the first candidate.

**B-11 (P2): Whole-device speech power**

- **What is blocked:** Reported 57% CPU energy reflects one live mode, one comparator, and CPU registers rather than whole-device wall-plug power (Chapter 18, Appendix C E-6).
- **Fix and owner:** Speech benchmarking lead pins device, mode, comparator, duty cycle, and thermal state, running paired whole-device power measurements over equal elapsed audio.
- **Closes when:** A pre-registered power ratio passes alongside accuracy and latency bounds for a named deployment mode.
- **Stops promotion:** Excess word error, wake misses, or unmatched comparator modes.

**B-12 (P2): Reconstructable acoustic voice action**

- **What is blocked:** End-to-end voice demonstrations rely on software timestamps and simulated echo rather than physical acoustic loopback (Chapter 18, Appendix C E-6).
- **Fix and owner:** Voice integration owner runs a read-only action scenario under hardware loopback with overlapping speech and mid-utterance interruption after dispatch.
- **Closes when:** Parsed intent, tool effect, read-only queue integrity, p95 stage latency, and bounded interruption behavior all pass hardware-timestamped logs.
- **Stops promotion:** Any software timestamp offered as acoustic latency evidence.

**B-13 (P2): Production invention field cases**

- **What is blocked:** Public campaign records in Chapter 16, including the seed-replayable `P4-SW` software campaigns (`SW-1`, `SW-2`, `SW-3`; Appendix C Section C.12), remain screen-tier or uncleared, lacking completed production field deployments with full discard logs.
- **Fix and owner:** Engineering leads and the author publish two or three cleared production cases documenting each evolved design's live status.
- **Closes when:** Objective, evaluator tier, budget, equal-budget control result, discard pile, and production failures are all on public record.
- **Stops promotion:** Any fitness curve presented without its discarded candidates or reality-gap status.

## External Review Kit and Quarterly Living-Layer Refresh Schedule {.unnumbered}

Human-external gates in Table D-1 cannot be closed by a single authoring team or synthetic suites alone. Companion document `docs/19-external-review-kit.md` operationalizes external verification through three public packages: (1) five independent specialist reviewer briefs (`R-1` Version Control & Forges, `R-2` Agent Harnesses & Isolation, `R-3` Evaluation, Statistics & Search, `R-4` Application & Agent Security, and `R-5` Software IP & AI Governance Counsel) with explicit falsification prompts; (2) three uniform 6-field outside-organization case-study interview templates covering whole-job Appendix A accounting, concrete deterministic interlocks, audit baselines, and merge-queue telemetry; and (3) a 30-minute zero-API-key independent replay checklist (`make test`, `make lint-plan`, `make witness`, `make drill`, `make conformance`, `make forge-lab`, `make -C experiments test`, and `make check`) so outside engineering teams can submit replication receipts directly.

To keep this ledger honest after print publication without blurring durable principles with perishable versions, the companion repository maintains a **Quarterly Living-Layer Refresh Schedule** during the first business week of **January, April, July, and October**. Each quarterly refresh updates three items under version control: pinned public reference-stack releases (`Jankurai`, `Admiralty`, `Jeryu`) and checksums, living Gap Ledger row transitions (`open -> narrowed -> closed`) backed by public commit SHAs and pre-registered evidence receipts, and newly cleared external case studies and technical reviewer notes ahead of the Second Edition print run.
