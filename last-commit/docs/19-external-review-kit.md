# External Technical Review, Outside Case-Study & Living-Layer Refresh Kit

**Purpose:** This document operationalizes the human-external gates listed in *The Last Commit* Appendix D (`GAP-14`, `GAP-15`, `GAP-19`, and `The-Last-Commit-Mission.md` Section 10) that cannot be closed by a single authoring team or local synthetic benchmarks alone. It provides ready-to-send briefs for five independent specialist reviewers, three outside-organization case-study interview templates, a 30-minute independent lab replay checklist, and the quarterly living-layer refresh schedule.

---

## 1. Five Independent Technical Reviewer Briefs

Each reviewer receives the current Full Edition PDF (`last-commit/build/The-Last-Commit-Full-Edition.pdf`), the companion lab (`last-commit/companion/w17-lab/`), and the pre-registered experiments (`last-commit/experiments/`). Reviewers are explicitly invited to record disagreements or falsifications, which will be credited by name (with permission) in the next print revision.

| Seat | Specialty & Target Profile | Primary Chapters to Audit | Core Falsification Prompts |
| --- | --- | --- | --- |
| **R-1** | **Version Control & Forges** (maintainer or architect on Git, Jujutsu, GitButler, Sapling, Bors/Zuul, or large monorepo merge queues) | Ch 12, App. B (`B.6`), App. C (`E-5`, `E-10`) | Where does the `forge now, change model next` sequencing fail at `N >= 50` concurrent agent lanes? Are the comparisons of Git worktrees, Jujutsu, GitButler, Sapling, and Jeryu technically fair and accurate? Does `PL003` disjoint-path planning actually reduce real merge conflicts? |
| **R-2** | **Agent Harnesses & Runtime Isolation** (architect of coding-agent harnesses, microVM sandboxes, durable execution, or MCP runtimes) | Ch 8, Ch 9, Ch 10, Ch 11, App. F (`F1–F8`) | Try to break `companion/w17-lab/harness/minimal_harness.py` and `test_fault_conformance_f1_f8.py`. Which real-world harness failure modes (zombie subprocesses, symlink races, partial side effects, context poisoning, prompt-cache thrashing) escape our three interlocks? |
| **R-3** | **Evaluation, Statistics & Search Loops** (ML evaluation researcher, statistician, or automated-search engineer) | Ch 3, Ch 13, Ch 15, Ch 16, Ch 17, App. A, App. C (`E-1`..`E-10`, `P4-SW`) | Audit our pre-registrations (`PREREGISTRATION.md`, `PREREGISTRATION_V4.md`), McNemar/Newcombe/bootstrap intervals, TOST guidance, and evaluator-gaming defenses (`SW-3`, `E7-10`). Where does any thesis still outrun its interval? |
| **R-4** | **Application & Agent Security** (Staff AppSec / Principal Infrastructure Security engineer) | Ch 19, Ch 11, Ch 12, App. B (`B.2`, `B.5`) | Audit the four containment rings, non-approving agent principals, and the 10-line Code of Practice (Ch 19). Which indirect prompt-injection, supply-chain, or credential-exfiltration vectors survive all four rings? |
| **R-5** | **Software IP & AI Governance Counsel** (IP / technology transactions attorney covering US/UK/EU jurisdictions) | Ch 20, Ch 19 (accountability), App. B (`B.7`) | Audit the five-layer Rights Ledger, lineage taint propagation (`companion/w17-lab/governance/lineage_taint.py`), and the clean-room regeneration boundaries (`E-9`). Which jurisdiction-specific claims require narrowing or relocation? |

---

## 2. Three Outside-Organization Case-Study Interview Templates

To satisfy the external-breadth bar (*three systems the author did not build*), each outside case study follows a uniform 6-field empirical protocol so results can be printed beside the book's own data without cherry-picking:

1. **System & Fleet Profile:** Codebase size (LOC / primary languages), team headcount, agent count/concurrency, model tiers, and forge/CI stack.
2. **Whole-Job Numerator & Denominator (Appendix A Format):** Exact count of merged changes surviving a `14`-day observation window divided by total human attention hours (authoring + plan review + debugging + revert cleanup). Unknown fields printed as `unknown`, never `0`.
3. **One Concrete Failure & Deterministic Fix:** A specific production or pre-merge failure where an agent reported green while an external check or customer outcome failed—and the exact non-prompt interlock (hook, linter rule, sandbox policy, or forge gate) that eliminated recurrence.
4. **Canonical Audit Baseline:** First-run score and top three recurring static/structural bottlenecks (`owner-map`, `test-map`, one-command check, duplication, or false-green tests).
5. **Merge Queue & Re-Gate Telemetry:** Weekly merged PRs, wasted CI re-gates, conflict rate, and median/p95 queue wait before and after adopting exact-head batching or speculation.
6. **Clearance & Attribution:** Named organization/engineer or approved anonymized profile, with explicit permission to publish losses alongside gains.

---

## 3. 30-Minute Independent Replay Checklist (Two Outside Teams)

Any independent engineering team can verify the companion lab and deterministic benchmarks on a standard Linux or macOS laptop (`Python 3.12+`, `git`, `pytest`, zero cloud API keys required):

```bash
# From the book's companion repository checkout (last-commit/):

# 1. Verify the executable W-17 companion lab, minimal harness, F1-F8 fault suite, and forge lab (~15 s)
(cd companion/w17-lab && make test && make lint-plan && make witness && make drill && make conformance && make forge-lab)

# 2. Verify all pre-registered experiment suites, statistical CIs, and Pillar D software campaigns (~30 s)
make -C experiments test

# 3. Verify manuscript integrity, citation/continuity rules, and CI runner hygiene (~15 s)
make check
```

To submit an independent replication receipt (closing `GAP-19` / external replay gates), open a PR or issue against the companion repository attaching: OS/Python versions, exact commit SHA tested, raw `pytest` exit summary, and any discrepancy observed.

---

## 4. Quarterly Living-Layer Refresh Schedule

*The Last Commit* separates its **durable print core** (control-loop theory, whole-job counting, contract/oracle/witness invariants, containment rings, Dynamic IP drills) from its **perishable operational layer** (tool versions, model tier pricing, public scan baselines, and Gap Ledger row closures).

- **Cadence:** Quarterly (first business week of January, April, July, and October), published to the companion repository under `last-commit/experiments/` and `last-commit/draft/appendices/appendix-d-gap-ledger-and-blockers.md`.
- **Each quarterly refresh updates:**
  1. Pinned reference-stack release versions (`Jankurai`, `Admiralty`, `Jeryu`) and installer checksums;
  2. Living Gap Ledger row transitions (`open -> narrowed -> closed`) backed by public commit SHAs and pre-registered evidence receipts;
  3. Newly cleared outside case studies and external technical reviewer notes ahead of the Second Edition print run.
