<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e); introduces no new argument; regenerate/verify after all 21 chapters freeze. Rebuild: python3 tools/build_appendix_d.py --out draft/appendices/appendix-d-gap-ledger-and-blockers.md -->

# Appendix D: The Gap Ledger and the Ranked Blockers

This appendix compiles the book's 20 open gaps and 14 ranked blockers from the spine gap table (fallback wording, because `records/gap-lines.md` was absent at build time) and Section 8 of the evidence ledger (ledger final edition 10 December 2026, repository facts read 6 December, market and model-book sources read 7 December). A gap closes on evidence, never on announcement.

Closed during this pass: none (20 of 20 gaps remain open as of December 11, 2026 (provisional; regenerate on press date)).

## The 20 open gaps

| ID | Gap | Stage | Evidence | Blocker | Ch. |
| --------- | ----------------------------------- | --------- | -------------- | ----------- | -------- |
| GAP-01 | Plans still need the strongest model and a human review; a plan error is the most expensive error | PLN | R-AD-04, R-AD-06 | B-04 | 8, 10 |
| GAP-02 | Success is often self-reported; passing checks do not always prove the changed behavior | VER | R-AD-02, R-AD-07, R-AD-18 | B-01, B-02 | 10, 11 |
| GAP-03 | Work with no oracle: judgment-heavy tasks lag verifiable ones | VER | X-06 | (unassigned) | 3, 7, 11, 15 |
| GAP-04 | Long-horizon recovery: restart, settlement, effects whose outcome is unknown | EXE | R-AD-10, R-AD-22 | B-03 | 9, 12 |
| GAP-05 | Harness components exist; a composed, qualified production path for native coding execution does not | EXE | R-AD-10 | B-03 | 9, 10 |
| GAP-06 | Agents work under shared or borrowed credentials | ITG | R-JY-09 | B-03 | 12, 19 |
| GAP-07 | Prompt injection is unsolved; agents choose their own dependencies | ITG | carried sources `[VERIFY]` | (unassigned) | 19 |
| GAP-08 | Integration throughput: rebase storms, review queues, gate capacity | ITG | R-JY-06, R-JY-16 | B-06 | 12 |
| GAP-09 | Most existing code is not agent-ready | SUB | R-JK-09 | (unassigned) | 6 |
| GAP-10 | No published evidence that canon conformance predicts agent success | SUB | G-JK | B-05 | 4, 6 |
| GAP-11 | No published evidence that a canon-tuned small coder matches a hosted tier | LRN | G-TN | B-09 | 4, 14 |
| GAP-12 | Rights and privacy in traces; the short half-life of a tune | LRN | (none recorded) | B-07 | 13, 14, 20 |
| GAP-13 | Evaluators get gamed by stronger search | LRN | X-03 | (unassigned) | 13, 15, 16 |
| GAP-14 | Span of supervision and comprehension debt | attention | X-01 | (unassigned) | 3, 11, 21 |
| GAP-15 | Release approval and deployment activation stay human by design | ITG | R-JY-03 | (unassigned) | 12, 21 |
| GAP-16 | Protectability of machine-written code; inventorship; liability | firm | X-22 `[COUNSEL]` | B-07 | 19, 20 |
| GAP-17 | No shared measure of leverage; most teams do not know their cost per validated outcome | all | R-AD-12, R-AD-18, R-JY-07 | B-02 | 3, 10, 21 |
| GAP-18 | Voice: whole-device power, acoustic turn-taking, interruption and action correctness are not measured end to end | INT | G-VX | B-11, B-12 | 18 |
| GAP-19 | Single-shot solvers have no independent measurement of first commitment, novelty and held-out utility on one artifact | EXE | A-07, X-19 | B-10 | 16, 17 |
| GAP-20 | No published regeneration drill | firm | A-06 | B-07 | 20, 21 |

Legend: Stages are INT (Intent), PLN (Planning), EXE (Execution), VER (Verification), ITG (Integration), LRN (Learning), and SUB (Substrate), plus cross-cutting scopes (all, firm, attention). Ch. lists home chapters. Blank spine cells read (none recorded) for evidence (1 gap: GAP-12) and (unassigned) for blocker (6 gaps: GAP-03, GAP-07, GAP-09, GAP-13, GAP-14, GAP-15). Fallback notice: `records/gap-lines.md` was not present, so all 20 rows print verbatim spine wording.

## The 14 ranked blockers

Order follows the path from an order to a reversible production outcome. **P0** blocks wider operating authority (3), **P1** blocks a product or scientific claim (6), **P2** qualifies a proposed pilot (4), and **Editorial** covers author and managing-editor inputs (1). All 14 blocker cards (source date 10 December 2026) record that their closure test has not been met.

| Blocker | Blocked and evidence | Fix and owner | Closes when | Stops promotion |
| ---------------- | ----------------------- | ------------------------ | ---------------------- | --------------- |
| **B-01 · P0 · Behavioral acceptance** | Every automation rate inherits the quality of its success label. The fleet's pass labels are its own. The canon's auditor is static. (R-AD-07, R-JK-11) | Product owner and an independent verifier freeze acceptance for a sample of orders and hold back the hard traces: duplicates, restarts, timeouts, races. | The held-back replay exposes a seeded defect; the corrected change passes; a sample of fleet "pass" labels is re-verified and the agreement rate is published. | A false accept, or an expected result the worker can edit. |
| **B-02 · P0 · Cohort and cost identity** | 216 of 223 is a real count for one day and one routing class. It is not a rate for all orders, and it has no token budget. (R-AD-18) | Fleet analytics lead captures a roster before routing; joins order, task, attempt, requested and served model, hard budget, measured tokens, escalation, human touch, independent acceptance, shipment. | A second analyst reproduces numerator, denominator and coverage from frozen receipts, at task and order level. | Unresolved served-model identity, missing token ceilings, or an unreconciled denominator. |
| **B-03 · P0 · Authority, interruption and recovery** | Native execution is unqualified; isolation is trusted-local; forge identity is one shared account. (R-AD-10, R-AD-22, R-JY-09) | Runtime and release owners give one worker a read-only grant and an independent stop, bind the running digest to a rollout record, and rehearse worker loss and rollback. | A stopped worker cannot start new effects; a resumed run reconciles uncertain receipts; rollback preserves accepted state. | A missing digest link, a lost receipt, or an unknown active grant. |
| **B-04 · P1 · Planning versus execution** | The thesis that the strongest model belongs in the plan has mechanics and no live comparison. (R-AD-04, R-AD-05) | Harness lead crosses two planner tiers with two worker tiers on unseen orders at matched spend. | Held-out order-level results clear a preregistered quality floor and a cost or lead-time gain, with intervals. | Strong leaf pass rates with failing whole orders. |
| **B-05 · P1 · A canon that earns its maintenance** | No causal link from conformance or language count to agent outcomes. (G-JK) | Standards owner applies one profile to matched tasks across several repository families, holding model, context, hidden tests and budget fixed. | Localization and independent acceptance improve after maintenance cost, with a separate estimate for legacy code. | A score rise alone, or a family that consistently loses. |
| **B-06 · P1 · Forge parity for real clients** | Restricted GraphQL; releases 501; queue at design stage; mirror not working. (R-JY-05, R-JY-06, R-JY-13, R-JY-04) | Compatibility lead freezes a consumer workload and client-version matrix, implements the costliest missing operation, and rehearses migration and restore. | Every required cell matches externally visible state and documented errors. | A critical 501, silent state loss, or an unsupported client in the profile. |
| **B-07 · P1 · Rights and lineage for Dynamic IP** | A digest proves identity. Permission to train, retain, transfer or distribute has to be sourced for each artifact and its inputs. | IP steward, counsel and the model registry owner pilot one adaptation with a lineage graph, terms, retention and a stop-use procedure. | For a sampled release, recover digest, parents, terms and owner; withdraw one grant and enumerate what it touches. | Unknown rights on an artifact proposed for outside reuse. |
| **B-08 · P1 · A real downstream test for compiled data** | Results are development-panel and selection-exposed; tabular only. (R-DP-03, R-DP-07) | Data lead runs a fresh, family-disjoint cohort: real only, matched-byte real rows, compiled samples, at matched fit budgets. | A predeclared utility target clears its bound against the matched baseline. | Superiority only on an exposed split. |
| **B-09 · P1 · The 30–100B specialist** | A hypothesis with a mechanism and no run. (G-TN) | Training lead runs canonical versus legacy by base versus tuned, split by repository family and time, with training cost amortized. | The tuned checkpoint beats the named baseline on untouched workplans with a prespecified effect, at matched serving limits. | Leakage, unauditable terms, or a gain explained by retrieval. |
| **B-10 · P2 · One shot versus search** | Delivery speed and utility are measured on separate tracks; nothing is public. (R-EZ-01) | Research lead freezes unseen task families and a forbidden-feedback boundary; compares a single emission with retrieval, best-of-k, an agent loop and a human baseline under declared budgets. | One artifact, emitted before any hidden evaluation, clears a registered novelty test and a held-out utility margin on the same bytes. | Any verifier call used to select the candidate. |
| **B-11 · P2 · The ASR power headline** | 57% is one mode, one comparator, CPU registers. (R-VX-01, R-VX-02) | Speech benchmarking lead pins device, mode, comparator, duty cycle and thermal state; runs paired whole-device power over equal elapsed audio. | A preregistered power ratio passes together with accuracy and latency limits for a named use. | Excess error, wake misses, or unmatched modes. |
| **B-12 · P2 · A voice action that can be reconstructed** | Software timestamps and simulated echo. (R-VX-07, R-VX-08) | Voice integration owner runs the Lab's read-only scenario with hardware loopback, overlapping speech and an interruption after dispatch. | Meaning, tool effect, no queue mutation, p95 latency inside the budget, bounded interruption behavior. | A software timestamp offered as acoustic evidence. |
| **B-13 · P2 · Invention field cases** | No production case with numbers and failures is in the sources. (A-08, A-09) | Author supplies two or three cases and the current status of the evolved design. | Objective, evaluator, budget, result against the incumbent and failures are on record. | A fitness curve without its discarded candidates. |
| **B-14 · Editorial · Scenes and interviews** | No outside teams are on record. Openings are plain by default, so a missing scene no longer blocks a chapter. (A-14) | Author and managing editor. | Scenes supplied; ten to fifteen interviews recorded with permission. | An invented scene. |

Legend: 3 ranked blockers carry no link from the spine gap table above (B-08, B-13, B-14). Bracketed verification and counsel markers inside the evidence column remain open until press checks complete.
