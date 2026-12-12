# Evidence rules

Source: `tips/07-evidence-ledger.md` sections 1, 7, and 9, as copied into `docs/05-evidence-ledger.md`, and the claim classes in `docs/02-spine.md`. Final edition, 10 December 2026. This file is how to use the ledger. It is not a second ledger. If a sentence here is narrower or wider than the ledger, the ledger wins.

The repositories were not re-checked for this file. A card may quote a ledger sentence. It may not add a commit hash, a benchmark, or a status the ledger does not contain.

## Classes

| Class | Meaning | How it reads in print |
|---|---|---|
| Measured | Reproduced for this book from primary data | Stated with its boundary |
| Project-reported | A project's own repository says it | "The project reports…" |
| Reported | A third party says it; the method is not published | "…is reported to…" |
| Author thesis | The author asserts it; the receipt is pending | Thesis box only, with evidence today and the test |
| Projection | A model or a forecast | "If… then…", with assumptions |
| Lab | The constructed case | Inside a labeled Lab box, never as evidence |

Outside its box, a thesis is not stated as fact. A missing result narrows the sentence and names the experiment. It does not stop the chapter, and it does not get written as if the experiment had been run.

## What was checked, and what was not

Ledger section 1 records what was read on 6, 7, and 10 December 2026, and which entries are dagger marks carried from earlier packages. Before a manuscript draft prints a dagger entry, the researcher re-verifies it against the primary source or the sentence carries `[VERIFY]`.

The ledger's own instruction, still in force: pull each repository from its authority, not from the public mirror, and update the revisions before drafting facts from them. Jeryu's README, as recorded in the ledger, states that no mirror push has succeeded on the family's host. This authoring pass did not do that pull.

Sanitize before print. Host names, absolute paths, account names, and model product names stay out of running text.

## Rules for every class

1. The count comes before the rate.
2. The judge is named.
3. The boundary is in the same sentence or the next.
4. An interval that includes zero is said to include zero.
5. A comparison names both sides, the measure, and the conditions.
6. "Proves", "solves", "guarantees", and "eliminates" are not used about any system.
7. Every factual sentence in a draft traces to a ledger ID.

## Printable ceiling

Ledger section 9 is the ceiling. The hot claims, as that section allows them today:

The cheapest tier. On 18 October 2026, across five projects, fleet leads recorded a first judgment on the cheapest hosted tier for 223 tasks. 216 were judged a pass. Five of the other seven later passed on the same tier. The leads judged their own fleet's work. In the same hours 128 tasks were first judged on stronger or other models. The export carries token counts for four of the 683 cheapest-tier events, and one of those four fields is zero. 216 of 223 is 96.9%. A 95% interval runs from 93.7% to 98.5%, describes sampling error only, and treats the labels as independent. A sixth pair in the by-project list, 1 of 2, is a fleet lead's own label and not a sixth project. The 145 of 149 figure drops events before 05:00Z and then takes first judgments. It is not the 144 of 148 reading. The 223 are task labels as the leads wrote them: 31 group more than one work item and all 31 passed, and the other 192 passed 185 times. 247 labels were first routed to the cheapest tier. 24 of those were never judged in the export. None of those 247 was first judged on another tier. File order reads 5 fail and 2 escalated. A tied pair can be read as 7 fail and 0 escalated, and that reading is not used here. The larger claim waits on E-1. The bare rate is not a sentence.

The forge. Jeryu gates `main` at the exact head and treats agents as accounts. The documentation supports a named version of the incumbent's command-line client against a REST dialect, a small read-only GraphQL subset, and refuses release creation with a 501. The larger claim waits on E-5. Conflict C-01: print a parity matrix by client version. Do not print "100% parity", "drop-in replacement", or "100% Rust" as the state of the forge. "100% Rust" may be attributed to a README headline only with the component map beside it.

Speech. In the project's paired runs on one desktop CPU core, the live mode used 57% of the CPU energy per audio-second of the nearest efficient streaming baseline, at 2.2 times its throughput. The accuracy difference in that mode was inconclusive. That figure is CPU-register energy, not whole-device power, on one hardware family. The final pass does not hold the 57% claim. "Half the power" and "50% power" are not the printable measurement. The larger claim waits on E-6.

Compiled data. On development splits, the artifact of under 2 KiB scored 87.9 where a copy of the real rows scored 96.1. The lead over the strongest baseline has an interval that includes zero. The project labels the results selection-exposed. There is no formal differential privacy. The work is tabular. Do not call it the best real-data converter, and do not imply it trains coders. Status in the sources is HOLD at v4. The larger claim waits on E-8.

Fine-tuning. The mechanism and experiments E-3 and E-4 are printable. No training run is in the sources. "Huge win" is not a result.

The single shot. An author manuscript reports fitted source for ten synthetic regression tasks in a median of about 13 ms. It does not show that the same first program is novel and useful on held-out tasks. No independent replay. Chapter 17 stands on its conceptual sections until A-07 closes. Do not print a qualified single-shot solution.

Dynamic IP. A firm can inventory and test its ability to regenerate a useful solution when data or constraints change. That is the operating concept, not a legal category. The working definition in the spine stands until A-06. Counsel is not in the sources. The drill waits on E-9.

Admiralty. Print every gap in register G-AD, with the closure test. Do not narrate the gaps as filled. General native coding execution is unqualified. The seeded-fault suite has not been run live.

## Conflicts

Use the resolution column in ledger section 7. Do not reopen these by picking the brief over the source.

| ID | Use this |
|---|---|
| C-01 | Parity matrix by client version. Not the brief's parity sentence. |
| C-02 | The scoped count in section 9. E-1 for anything wider. |
| C-03 | `neverhuman/jeryu` and `neverhuman/jeryu-forge` are the same repository at the same commit, as the ledger stated on 10 December 2026. The Jankurai URL in the brief was a paste error. This pass did not re-inspect the tree and does not add a hash. |
| C-04 | The author sets the voice latency target (D-14). |
| C-05 | The 57% sentence. No superlative. |
| C-06 | README role names. Footnote the other names once. |
| C-07 | JSR (Isosyll), XSR, ISR. No borrowed character name in a title. |
| C-08 | Chapter 13 stays inside the measured DOPE rows. |
| C-09 | Invention is the sixth zero. Voice protects the denominator. |
| C-10 | This edition's shape is the 21-chapter spine. |
| C-11 | Chapter 17 is evidence-gated until A-07. |
| C-12 | Fine-tuning and fewer languages are hypotheses with E-3 and E-4. |
| C-13 | Print the Admiralty gaps. Do not write that they have been filled. |

## What this pass must not produce

A fabricated result, an invented personal scene, an unreviewed legal conclusion, or an older unadopted cohort count from the archive (397 valid groups, 46 unjudged groups, a jsonl path in place of the cited CSV, or a 449-row proposal).

## v2 Statistical and Technical Honesty Rules (Adopted Dec 12, 2026)

- **Equivalence vs. non-significance (Lakens 2017):** A 95% confidence interval spanning zero does not prove equivalence ("parity"). State an explicit pre-registered equivalence or noninferiority margin, or report *"no detected difference within the observed interval."*
- **Day-0 task passes vs. validated outcomes:** Never label Day-0 benchmark passes (such as E-1's 30-task pilot) as *validated outcomes*; reserve *validated outcomes* strictly for changes that shipped and survived a declared post-release observation window.
- **Reconciled cohort arithmetic:** Every worked cohort ledger must sum cleanly to its frozen roster (`declined + validated + reverted/reworked + pending + unjudged = roster`).
- **Strict vs. post-hoc diagnostics:** Separate pre-registered primary outcomes from post-hoc forensic recoveries (such as E-2's `.py` key normalization) in both prose and figures.
- **First-artifact vs. single forward pass:** Never equate one autoregressive API response with a single neural forward pass; define the protocol as first-artifact commitment prior to task-specific external feedback, and separate utility from structural novelty.
