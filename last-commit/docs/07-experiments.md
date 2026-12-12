# Experiments

Source: `tips/30-open-decisions-and-experiments.md`, section 2, final edition, 10 December 2026. Protocol color that does not fight those IDs may be read in `tips/06_Experiments_and_Fieldbook.md`. Every result cell below is **not run**. This file does not invent a result, a date, or a mapping the sources do not state.

## Which IDs are in force

The adopted experiments are E-1 through E-10 in the table below. Appendix C, when it is drafted, prints one card each, with the question, the cohort, what is fixed in advance, the measures, and the decision rule.

`tips/06_Experiments_and_Fieldbook.md` numbers a different set, EX01 through EX11, written for an earlier architecture. It refers to a Chapter 24 this book does not have. This file does not assert that EX0n equals E-n. A drafter who wants a method note may read the fieldbook protocol whose question is the same kind of question, and must follow E-1 through E-10 if the two disagree. The fieldbook's worked accounting example is labeled synthetic. It is not Admiralty data and it is not a result.

## E-1 through E-10

| ID | Experiment | Thesis | Unlocks | Design in brief | Chapters | Result |
|---|---|---|---|---|---|---|
| E-1 | The cheapest-tier cohort | T-04 | A-01, A-10; B-01, B-02 | Fix a roster of incoming orders before routing, across task classes, for a stated window. Start every eligible order at the cheapest tier. Record requested and served model, a hard token budget, measured tokens, escalations, and declined orders. An independent verifier judges a sample. Follow each change through a 14-day window. Report coverage, first-pass rate with its interval by class, and tokens per validated outcome. | 3, 10 | Not run |
| E-2 | Planner by worker, and fleet against a single agent | T-03 | A-12, A-17; B-04 | Freeze unseen parent orders of three kinds. Cross two planner tiers with two worker tiers at matched spend, and add a single-agent arm. Measure the integrated outcome, repair cost, and blocking questions asked. | 8, 10 | Not run |
| E-3 | Does the canon predict outcomes? | T-01, T-02 | A-11; B-05 | Matched tasks across repository families at different conformance levels, or the same repositories before and after adoption. Hold model, context, hidden tests, and budget fixed. Measure localization, first-pass acceptance, and cost. Include a language-count arm. | 4, 6 | Not run |
| E-4 | A canon-tuned coder | T-01, T-06 | A-05; B-09 | Tune one open-weight coder in the 30 to 100 billion class on licensed, deduplicated canonical repositories and accepted trajectories. Run canonical against legacy code by base against tuned model, split by repository family and by time. The word is the protocol's. It is not the one permitted use of "legacy" in the manuscript. Amortize training cost into cost per validated outcome. | 4, 14 | Not run |
| E-5 | The forge parity matrix | T-05 | A-04; B-06 | Freeze a consumer workload and a client-version matrix. Generate a table by surface and client version from the capabilities endpoint and a conformance suite. Implement the costliest missing operation. Rehearse migration and restore. | 5, 12 | Not run |
| E-6 | Voice: whole-device power and an acoustic waterfall | T-08 | A-02, A-03; B-11, B-12 | (a) Pin device, mode, comparator, duty cycle, and thermal state. Measure paired whole-device power over equal elapsed audio, with accuracy and latency limits set beforehand. (b) Run the Lab's read-only scenario with hardware loopback, overlapping speech, and an interruption after dispatch. Report median and tail latency per stage, and whether the action was correct. | 18 | Not run |
| E-7 | The first-artifact test | T-07, T-10 | A-07, A-08; B-10, B-13 | Unseen task families and a forbidden-feedback boundary. Compare a single emission with retrieval, best-of-many, an agent loop, and a person, under declared budgets. Measure delivery, novelty, and held-out utility on the same artifact. An independent party replays it. | 16, 17 | Not run |
| E-8 | Compiled data: a sealed confirmation | none | A-15; B-08 | Open a sealed, family-disjoint panel. Compare real data only, matched-byte real rows, and compiled samples at matched fit budgets against a utility target set beforehand. | 13 | Not run |
| E-9 | The regeneration drill | T-09 | A-06; B-07 | Choose one shipped capability. Build its asset and rights inventory and its lineage graph. Change one interface and withdraw one input grant. A second team regenerates it. Counsel reviews what could and could not lawfully be rebuilt. | 20 | Not run |
| E-10 | One day on an incumbent platform | T-05 | B-06 | For one day of agent-heavy work on an incumbent platform, count rebases, re-run gates, queue time, and human review time per merged change. Run the same workload through the reference forge. | 12 | Not run |

The source's suggested order is E-1 first, then E-10, E-5, and E-9, then E-2 and E-3, with E-4, E-6, and E-7 waiting on hardware or an outside reviewer. That order is a plan. It is not evidence that any of them has started.

When an experiment returns a null, print it. The Thesis box already says what result would overturn the thesis.

## Fieldbook limits a drafter must keep

These limits are in the fieldbook protocols. They bind any future run. They are not results.

- A canonical condition is a competent repository, not a wreck. Language count is a descriptor, not a universal entropy score. A canon that forces an inferior rewrite should be allowed to lose (EX01).
- Do not compare a hand-selected cheap leaf-task cohort with an unfiltered strong-model workload (EX02).
- A passing finite fault suite is not a claim of universal exactly-once execution. Trusted-local qualification does not establish multi-tenant isolation (EX03).
- A Rust backend does not itself establish compatibility. Unsupported journeys are failures or explicit exclusions (EX04).
- Split real source data before fitting a representation. A privacy diagnostic is not a formal differential-privacy guarantee (EX05).
- Separate environment effects from training effects. A checkpoint does not inherit the previous policy's qualification (EX06).
- Record every candidate, including invalid runs. A report generated by the loop does not close novelty and utility (EX07).
- Hash the first artifact before protected evaluation. Keep failures in the first-candidate results (EX08).
- Separate live and final speech passes. Joules per source-audio second are not watts and are not whole-device power (EX09).
- A polished voice demonstration does not establish a qualified action loop (EX10).
- A failed regeneration drill is a result, with a closure list. A calendar milestone is not a capability gate (EX11). The fieldbook's Chapter 24 is not a chapter of this book.
- Pre-registered public pilots and local replays live in `experiments/RESULTS_SUMMARY.md` and report Day-0 or local-replay receipts honestly without relabeling them as live 14-day production validated outcomes (EX12).
- Never claim statistical parity solely because a confidence interval crosses zero; declare an explicit equivalence/noninferiority bound (Lakens 2017) or report no detected difference within the observed interval (EX13).
- Separate utility from structural novelty in first-artifact protocols and disclose model-tier versus generation-strategy pairings explicitly (EX14).
