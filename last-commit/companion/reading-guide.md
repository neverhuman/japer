<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e); introduces no new argument; verify and freeze after all 21 chapters freeze. -->

# Eight-Session Team Reading Guide

> *Companion material: outside the print book (`docs/12-front-back.md`). This guide accompanies The Last Commit and introduces no new claim or evidence.*

Eight 60-minute sessions cover all 21 chapters of *The Last Commit* for senior engineers, staff engineers, and platform leads shipping production software with daily coding-agent experience (at least one month). Invite signing engineering leaders plus guest partners below.

## Format and Ground Rules

Meet weekly or biweekly with a rotating facilitator and one live repository: 5 minutes on the Lab W-17 station, 25 minutes on three questions, 20 minutes on the repository audit, and 10 minutes assigning an artifact owner.

Three ground rules apply. Lab W-17 is constructed for teaching, never fleet evidence. The ten theses (T-01 through T-10) stay hypotheses pending experiments E-1 through E-10, and no exercise requires running them. Chapters 19 and 20 are not legal advice: route rights, licensing, and liability questions to counsel.

| Session | Chapters | Guest Partners | Artifact |
| -------- | -------- | -------- | -------- |
| 1 | Ch 1–2 | Engineering leader | `lifecycle-failure-map.md` |
| 2 | Ch 3–4 | Engineering leader | `autonomy-baseline.md` |
| 3 | Ch 5–6 | Platform lead | `repo-entropy-snapshot.md` |
| 4 | Ch 7–9 | Product owner | `sample-contract-and-workplan.md` |
| 5 | Ch 10–11 | Release or QA lead | `gate-integrity-check.md` |
| 6 | Ch 12–14 | ML engineer, SRE | `release-and-eval-audit.md` |
| 7 | Ch 15–18 | R&D, ML, voice or product | `candidate-campaign-card.md` |
| 8 | Ch 19–21 | Security, legal, finance | `team-pilot-agreement.md` |

## Session 1: Foundation and Lifecycle (Ch 1–2)

**Focus.** Agentic engineering defined, the case against it, two honest clocks, and the six-stage lifecycle, return paths, timelines, and undercurrents.

**Preparation.** Review constructed Lab W-17's annotated request (Chapter 1) and Contract W-17 (Chapter 2), noting where green job status diverged from customer delivery before one delivery tuple fixed duplicates.

**Questions.**

1. On a recent release where checks passed yet users hit a failure, what were the two clocks, and which declares work done?
2. Which part of Chapter 1's case against agentic engineering hits your hardest service, and what missing boundary gives it force?
3. For the last run aborted this week, before citing wording or tier, which stage failed first and which return path fits?

**Audit (20 minutes).** Pull three reworked changes and two aborted runs from the past 30 days. Tag each with its first failing stage (Intent, Planning, Execution, Verification, Integration, or Learning), undercurrent, return path, and missing artifact. Save `lifecycle-failure-map.md`.

**Trap to avoid.** Rewriting prompts or switching tiers before locating whether failure began in Intent, Verification, or the codebase.

## Session 2: Autonomy, Leverage, and Why Systems Resist It (Ch 3–4)

**Focus.** Whole-job counting (leverage as validated outcomes per attention-hour, the validation bound, the multiplier rule, and the labeled Six Zeros model), five mismatches, and three remedies: code, platform, and model (T-01, GAP-17).

**Preparation.** Review constructed Lab W-17's autonomy scorecard (Chapter 3) and sealed failure-prediction matrix (Chapter 4), noting why opening cells read unknown before definitions exist.

**Questions.**

1. If leadership asked for your team's leverage against a baseline today, which cells come from logs within an hour, and which stay unknown?
2. Under the validation bound, where does your human attention fraction sit on routine work: diff review, context rebuilding, flaky checks, or release approval?
3. For a recent agent defect a senior engineer would avoid, which remedy targets its mismatch cheapest this quarter without relying on a larger tier?

**Audit (20 minutes).** Pick one bounded, recurring work class. Draft a blank scorecard listing class, window, numerator, denominator, baseline, judge, and all five companions (marking gaps unknown), plus three sealed tier-failure predictions for the next order. Save `autonomy-baseline.md`.

**Trap to avoid.** Citing bare rates or multipliers without the five companions (coverage, declined orders, excluded risk classes, operating labor, and later failures), or treating Six Zeros exponents as measurements instead of a model (T-10).

## Session 3: Agentic Architecture and the Canonical Codebase (Ch 5–6)

**Focus.** Twelve architecture principles making wrong code cheap to reject across tool churn, and the canonical codebase cutting entropy via tool-enforced standards (T-02, GAP-09, GAP-10).

**Preparation.** Compare constructed Lab W-17's principle review sheet and decision record (Chapter 5) with its repository map, entropy inventory, and dated exception (Chapter 6).

**Questions.**

1. Which of the twelve principles does your workflow break daily, and is that a documented trade-off or habit?
2. If your coding-agent tool vanished next month, which contracts and checks survive unchanged, and what lives in perishable glue?
3. Which conventions stay trapped in prose docs or memory, and which extra language or unowned directory adds the most entropy?

**Audit (20 minutes).** Inspect one active service directory. Log owner (or unowned), test command, generated zones, prose-only rules, and duplicate helpers. Add one dated exception stating how you will characterize an existing unowned module before editing it. Save `repo-entropy-snapshot.md`.

**Trap to avoid.** Calling an unenforced instruction file canon, or claiming higher static scores raise agent outcomes without controlled evidence (GAP-10).

## Session 4: Intent, Planning, and Execution (Ch 7–9)

**Focus.** Contracts with protected oracles and authority grants, linted single-writer workplans (T-03, GAP-01), and single-worker harnesses for context budgets, truthful stopping, and recovery (GAP-04, GAP-05).

**Preparation.** Trace constructed Lab W-17's executable contract, protected oracle, and read-only grant (Chapter 7), linted seven-leaf workplan (Chapter 8), and trace, context manifest, and handoff note (Chapter 9).

**Questions.**

1. On one task delegated this week, what stayed unstated across outcome, constraints, non-goals, authority, and check, and what did the worker decide silently?
2. On a tangled multi-file run, could plan linting have flagged overlapping writers or an unchecked leaf before edits began?
3. After a crash during an external write, what stored record lets a restarted worker reconcile state without repeating side effects?

**Audit (20 minutes).** Convert one upcoming medium backlog item into a contract naming outcome, non-goals, authority bounds (read-only, writable, forbidden), and two checks outside the worker's write scope. Split into three to five disjoint-path leaves, one check each. Save `sample-contract-and-workplan.md`.

**Trap to avoid.** Letting one agent plan and edit in one pass under an implicit contract, or keeping "protected" checks inside the worker's writable tree.

## Session 5: Orchestration and Verification (Ch 10–11)

**Focus.** Fleets, cheapest-capable-tier routing, the parent-order rule, four completion meanings, and independent verification through receipts, merge witnesses, and gate fault testing (GAP-02, GAP-14, GAP-17).

**Preparation.** Contrast constructed Lab W-17's cohort record and cost-per-outcome sheet (Chapter 10, illustrative only) with its merge witness and gate fault result from Chapter 11's green-failure station.

**Questions.**

1. Which of Chapter 10's four completion meanings blur in your status reports, and does splitting parent orders into leaves inflate pass rates?
2. Where in your repository can a worker pass every visible test while breaking the contract, and why does that false green slip past?
3. Which low-risk changes are still read line by line, and what independent witness would shift review from diffs to checks?

**Audit (20 minutes).** Audit the last 10 candidate merge checks on one repository for judge independence, exact-head pinning, and stored receipts. Spec two seeded faults on paper that the gate must reject. Save `gate-integrity-check.md`.

**Trap to avoid.** Citing pass rates without the five companions, conflating self-judged leaves with parent-order completion, or confusing score posture with a merge decision.

## Session 6: Integration, Learning, and Specialization (Ch 12–14)

**Focus.** Forge duties, exact-head gating, observation windows, and human activation (T-05, GAP-08, GAP-15), trace-to-eval learning with uncertainty (GAP-12), and promotion gates for 30–100B canonical coders (T-06, GAP-11).

**Preparation.** Follow constructed Lab W-17's release record (Chapter 12), eval pack and data decision record (Chapter 13), and model card and promotion record (Chapter 14), checking why the compiled data artifact and specialist both stayed held.

**Questions.**

1. Across branch CI, merge, traffic activation, and completing an observation window revert-free, which handoff has the weakest receipt or rollback?
2. Two weeks after an escaped defect, where does the lesson live: chat logs, prose docs, a static rule, or a versioned eval case?
3. What measured gap in cost, latency, privacy, or held-out accuracy would justify tuning a 30–100B specialist over refining canon, harness, and routing?

**Audit (20 minutes).** Trace your latest automated-change rollback or defect. Log the CI-to-release digest, gated-versus-merged drift, and rollback readiness, then draft three trace-derived eval cases with a privacy or license retention note. Save `release-and-eval-audit.md`.

**Trap to avoid.** Counting a merge as validated before its observation window closes, assuming zero-gap platform swaps (T-05), or tuning without canon, trace rights, and held-out evals (GAP-11, GAP-12).

## Session 7: Search, Field Notes, Single-Shot, and Voice (Ch 15–18)

**Focus.** Lifecycle extensions without new stages: search against equal-budget controls (Ch 15–16, GAP-13), single-shot's three claims on one artifact (Ch 17, T-07, GAP-19), and interruptible voice loops (Ch 18, T-08, GAP-18).

**Preparation.** Review constructed Lab W-17's search record (Chapter 15), campaign card W-17 (Chapter 16), first-artifact test record (Chapter 17), and causal-record turn with latency waterfall (Chapter 18).

**Questions.**

1. Which bounded optimization in your stack has a fast, machine-checkable evaluator, what equal-budget control fits, and how would search game it first?
2. What single-artifact test in your stack would separate a single-shot solver's first commitment, novelty, and held-out utility from one showcase demo?
3. In a voice workflow, which actions stay read-only, what must log on mid-sentence interruption, and which latency or power budget fails first?

**Audit (20 minutes).** Pick one bounded knob (caching, retry backoff, or ranking thresholds). Draft a campaign card with objective, evaluator, budget, equal-budget control, gaming risk, discard log, and stop rule, marking gaps unknown without running search. Save `candidate-campaign-card.md`.

**Trap to avoid.** Reporting search wins without equal-budget controls, nulls, holds, and discards, collapsing single-shot's three claims into one score (GAP-19), or letting voice widen gate authority.

## Session 8: Security, Dynamic IP, and Your Initial Commit (Ch 19–21)

**Focus.** Agent identity, bounded grants, prompt-injection containment, and accountability (GAP-06, GAP-07), Dynamic IP, rights, and regeneration drills (T-09, GAP-16, GAP-20), plus a Gap-Ledger-anchored pilot (GAP-14).

**Preparation.** Review constructed Lab W-17's threat model, ledger entry, and incident review (Chapter 19), asset and rights inventory, lineage graph, and drill report (Chapter 20), and pilot agreement, second scorecard, and initial commit (Chapter 21).

**Questions.**

1. Which credentials do agents inherit across repository, CI, and tracker today, and what widest action could hostile input text trigger?
2. If compiled outputs for one core service vanished, one requirement shifted, and one grant ended, what blocks lawful regeneration by another team?
3. Which single Gap Ledger entry (of 20) caps your next rung, and how will you track comprehension debt if delegated volume doubles?

**Audit (20 minutes).** Draft a 30-day pilot agreement for one repository and work class: accountable human, dedicated identity, deny list, required receipts, observation window, Session 2 baseline with five companions, items queued for security, legal, and finance review, and stop-switch owner. Save `team-pilot-agreement.md`.

**Trap to avoid.** Piloting on borrowed personal credentials (GAP-06), treating machine-written IP or liability as settled without counsel (GAP-16), or omitting an explicit stop control.

## After Session Eight

Store all eight artifacts together and update `autonomy-baseline.md` only after the first observation window yields receipts. Revisit open blockers against the companion Gap Ledger, Appendix A scorecards, and Appendix B templates after all 21 chapters freeze.
