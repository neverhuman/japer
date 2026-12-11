<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e); introduces no new argument; regenerate/verify after all 21 chapters freeze. -->

# Appendix C: Experiment Protocols {.unnumbered}

These 10 protocols extend the counting and gap overview in Chapter 3 (from `docs/07-experiments.md`) and define the evidence that would test the book's open empirical claims and close its ranked blockers. Until an independent run is archived and linked, every result line reads **Not run**.

## Summary Index

Table C-1. Summary index of experiment protocols E-1 through E-10.

| ID | Name | Unlocks | Primary chapters | Result |
| -------- | -------------------------------- | ------------------------ | ---------------- | ------------ |
| E-1 | The cheapest-tier cohort | A-01, A-10, B-01, B-02 | 3, 10 | Not run |
| E-2 | Planner by worker, and fleet against a single agent | A-12, A-17, B-04 | 8, 10 | Not run |
| E-3 | Does the canon predict outcomes? | A-11, B-05 | 4, 6 | Not run |
| E-4 | A canon-tuned coder | A-05, B-09 | 4, 14 | Not run |
| E-5 | The forge parity matrix | A-04, B-06 | 5, 12 | Not run |
| E-6 | Voice: whole-device power and an acoustic waterfall | A-02, A-03, B-11, B-12 | 18 | Not run |
| E-7 | The first-artifact test | A-07, A-08, B-10, B-13 | 16, 17 | Not run |
| E-8 | Compiled data: a sealed confirmation | A-15, B-08 | 13 | Not run |
| E-9 | The regeneration drill | A-06, B-07 | 20 | Not run |
| E-10 | One day on an incumbent platform | B-06 | 12 | Not run |

Planned order from the source is E-1 first, then E-10, E-5, and E-9, then E-2 and E-3, with E-4, E-6, and E-7 waiting on hardware or an outside reviewer (E-8 has no assigned slot in that order). That sequence is a plan, not evidence that any experiment has started. Earlier fieldbook IDs EX01 through EX11 (`tips/06_Experiments_and_Fieldbook.md`, whose worked accounting example is synthetic and not fleet data) are not equated with E-1 through E-10, though the binding method limits carried into `docs/07-experiments.md` appear in the cards below (finite fault-suite and multi-tenant isolation bounds belong to blocker B-03 in Appendix D).

## Protocol Cards

Each card records `docs/07-experiments.md` and `cards/exp-e-1.md` through `cards/exp-e-10.md` (sourced to `tips/30-open-decisions-and-experiments.md`, section 2, December 10, 2026), with explicit gap links from `cards/gap-01.md` through `cards/gap-20.md`. All 10 carry claim class `not-run`, have "protocol written" as their sole inspected win, add no preset sample sizes, thresholds, or run dates beyond those sources, establish no result (including a null), and close only when an archived run completes.

### C.1 E-1: The Cheapest-Tier Cohort

Table C-2. Protocol card for E-1.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Coverage, first-pass rate, and tokens per validated outcome when eligible orders start at the cheapest tier. |
| Cohort | Fixed roster of incoming orders across task classes, locked before routing for a stated window. Follow each change through a 14-day window. |
| Controls | Start every eligible order at the cheapest tier. Record requested and served model, a hard token budget, measured tokens, escalations, and declined orders. An independent verifier judges a sample. Do not compare a hand-selected cheap leaf-task cohort with an unfiltered strong-model workload. |
| Measures | Coverage, first-pass rate with interval by class, escalations, declined orders, measured tokens, 14-day outcomes, and tokens per validated outcome. |
| Decision rule | Evaluate against Thesis box T-04 (Chapter 10) using cutoffs and sample fraction set beforehand. Keep leaves, attempts, and orders separate. |
| Unlocks | Thesis T-04. Chapters 3, 10. Inputs A-01, A-10. Blockers B-01, B-02. Gaps GAP-02, GAP-17. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.2 E-2: Planner by Worker, and Fleet Against a Single Agent

Table C-3. Protocol card for E-2.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | How planner and worker tier pairings compare against one another and against a single agent at matched spend. |
| Cohort | Frozen unseen parent orders of three kinds. |
| Controls | Cross two planner tiers with two worker tiers (two-by-two), plus a single-agent arm, at matched spend. |
| Measures | Integrated outcome, repair cost, and blocking questions asked. |
| Decision rule | Evaluate against Thesis box T-03 (Chapter 8) using cutoffs set beforehand. Score integrated parent orders rather than leaf pass rates. |
| Unlocks | Thesis T-03. Chapters 8, 10. Inputs A-12, A-17. Blocker B-04. Gap GAP-01. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.3 E-3: Does the Canon Predict Outcomes?

Table C-4. Protocol card for E-3.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Does canon conformance predict localization, first-pass acceptance, and cost beyond language count? |
| Cohort | Matched tasks across repository families at different conformance levels, or the same repositories before and after adoption. |
| Controls | Hold model, context, hidden tests, and budget fixed. Include a language-count arm. Canonical comparators must be competent repositories, not wrecks. |
| Measures | Localization, first-pass acceptance, and cost across conformance levels and the language-count arm. |
| Decision rule | Evaluate against Thesis boxes T-01 (Chapter 4) and T-02 (Chapter 6). Language count is a descriptor, not a universal entropy score. Allow a canon forcing an inferior rewrite to lose. |
| Unlocks | Theses T-01, T-02. Chapters 4, 6. Input A-11. Blocker B-05. Gap GAP-10 (distinct from GAP-09 scan). |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.4 E-4: A Canon-Tuned Coder

Table C-5. Protocol card for E-4.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Does tuning one open-weight coder in the 30 to 100 billion class on canonical code lower amortized cost per validated outcome? |
| Cohort | Tune on licensed, deduplicated canonical repositories and accepted trajectories. Split evaluation by repository family and by time. |
| Controls | Canonical against legacy code by base against tuned model (here "legacy" is the protocol's label for non-canonical code, not the manuscript's single permitted incumbent label in Chapter 12). Separate environment effects from training effects. |
| Measures | Validated outcomes across all four cells and cost per validated outcome with training cost amortized. |
| Decision rule | Evaluate against Thesis boxes T-01 (Chapter 4) and T-06 (Chapter 14). A checkpoint does not inherit the previous policy's qualification. No run is in the sources. |
| Unlocks | Theses T-01, T-06. Chapters 4, 14. Input A-05. Blocker B-09. Gap GAP-11. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.5 E-5: The Forge Parity Matrix

Table C-6. Protocol card for E-5.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Which surfaces and client versions conform on the reference forge under a frozen workload, and how migration and restore behave. |
| Cohort | One frozen consumer workload and one frozen client-version matrix. |
| Controls | Generate a table by surface and client version from the capabilities endpoint and a conformance suite. Implement the costliest missing operation. Rehearse migration and restore. |
| Measures | Parity table by surface and client version, costliest missing operation implemented, unsupported journeys, and migration and restore outcomes. |
| Decision rule | Evaluate against Thesis box T-05 (Chapter 12) using criteria set beforehand. A Rust backend does not itself establish compatibility. Unsupported journeys are failures or explicit exclusions. |
| Unlocks | Thesis T-05. Chapters 5, 12. Input A-04. Blocker B-06. Gap GAP-08. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.6 E-6: Voice: Whole-Device Power and an Acoustic Waterfall

Table C-7. Protocol card for E-6.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Paired whole-device speech power over equal elapsed audio (E-6a), and stage latency plus action correctness under interruption (E-6b). |
| Cohort | E-6a: paired runs over equal elapsed audio. E-6b: the Lab's constructed read-only scenario with overlapping speech and an interruption after dispatch. |
| Controls | E-6a pins device, mode, comparator, duty cycle, and thermal state, with accuracy and latency limits set beforehand. Separate live and final speech passes. E-6b uses hardware loopback. |
| Measures | E-6a: paired whole-device power, accuracy, and latency. E-6b: median and tail latency per stage, and whether the action was correct. |
| Decision rule | Check E-6a against pre-set accuracy and latency limits, and evaluate both parts against Thesis box T-08 (Chapter 18). Joules per source-audio second are not watts or whole-device power. A polished voice demonstration does not establish a qualified action loop. |
| Unlocks | Thesis T-08. Chapter 18. Inputs A-02, A-03. Blockers B-11, B-12. Gap GAP-18. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.7 E-7: The First-Artifact Test

Table C-8. Protocol card for E-7.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | How a single emission compares with four baselines when delivery, novelty, and held-out utility are measured on the same artifact. |
| Cohort | Unseen task families with a forbidden-feedback boundary. |
| Controls | Compare a single emission, retrieval, best-of-many, an agent loop, and a person under declared budgets. Hash the first artifact before protected evaluation. An independent party replays it. |
| Measures | Delivery, novelty, and held-out utility on the same artifact. Record every candidate, including invalid runs, and keep failures in first-candidate results. |
| Decision rule | Evaluate against Thesis boxes T-07 (Chapter 17) and T-10 (Chapter 3) using cutoffs set beforehand. A report generated by the loop does not close novelty and utility. |
| Unlocks | Theses T-07, T-10. Chapters 16, 17. Inputs A-07, A-08. Blockers B-10, B-13. Gap GAP-19. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.8 E-8: Compiled Data: A Sealed Confirmation

Table C-9. Protocol card for E-8.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Whether compiled samples reach a pre-set utility target against real-data arms on a sealed panel at matched fit budgets. |
| Cohort | A sealed, family-disjoint panel. Split real source data before fitting a representation. |
| Controls | Compare real data only, matched-byte real rows, and compiled samples at matched fit budgets. |
| Measures | Utility on the sealed panel across all three arms at the matched fit budget. |
| Decision rule | Judge against a utility target set beforehand (no numbered thesis). A privacy diagnostic is not a formal differential-privacy bound. |
| Unlocks | Thesis: none. Chapter 13. Input A-15. Blocker B-08. Gap: none assigned. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.9 E-9: The Regeneration Drill

Table C-10. Protocol card for E-9.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Whether a second team can lawfully regenerate a shipped capability after one interface changes and one input grant is withdrawn. |
| Cohort | One shipped capability, its asset and rights inventory, and its lineage graph. |
| Controls | Change one interface and withdraw one input grant. A second team regenerates it after the author supplies A-06. Counsel reviews what could and could not lawfully be rebuilt [COUNSEL]. |
| Measures | Regeneration outcome, counsel's lawfulness findings [COUNSEL], and any closure list. |
| Decision rule | Evaluate against Thesis box T-09 (Chapter 20) using criteria set beforehand. A failed regeneration drill is a result, with a closure list. A calendar milestone is not a capability gate. |
| Unlocks | Thesis T-09. Chapter 20. Input A-06. Blocker B-07. Gap GAP-20. |
| Result | Not run [EXPERIMENT NOT RUN] |

### C.10 E-10: One Day on an Incumbent Platform

Table C-11. Protocol card for E-10.

| Field | Protocol specification |
| -------------- | -------------------------------------------------------------- |
| Question | Integration friction and human review time per merged change for the same one-day workload on an incumbent platform versus the reference forge. |
| Cohort | One day of agent-heavy work on an incumbent platform. |
| Controls | Count the live one-day workload on an incumbent platform, then run the same workload through the reference forge. |
| Measures | Per merged change: rebases, re-run gates, queue time, and human review time. |
| Decision rule | Evaluate against Thesis box T-05 (Chapter 12) using criteria set beforehand. Unsupported journeys are failures or explicit exclusions. |
| Unlocks | Thesis T-05. Chapter 12. Blocker B-06. Gap GAP-08. Input: none listed separately. |
| Result | Not run [EXPERIMENT NOT RUN] |

## Pre-Registration and Reporting Rules

> **Pre-registration & reporting rules.** Four binding rules govern every run once commissioned:
>
> - **Null and negative results printed identically to positive results.** Null, inconclusive, and unfavorable outcomes appear in the same table format and prominence as wins, paired with the relevant Thesis box falsification criterion.
> - **Denominators and exclusions fixed before dispatch.** Rosters, task families, sample sizes, budgets, arms, acceptance cutoffs, unsupported journeys, and exclusions are frozen before execution opens. Failed and invalid candidates remain in the record.
> - **Judge independent from runner.** Verification labels, artifact replays, and legal reviews come from a verifier or party independent of the team or loop that produced the output. Self-generated loop reports do not close a protocol.
> - **Full protocol deviation log.** Every change to a pre-registered window, sample, environment, checkpoint, budget, or client version is logged with timestamp and scope and archived alongside the result.
