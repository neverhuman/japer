# Appendix A: Counting the Whole Job {.unnumbered}

This appendix collects the counting worksheets from Chapters 3 and 10 in printable form. Templates appear here once so chapters excerpt them. Each sheet covers one declared class of work over one declared window, from intake through the end of the observation window.

In every blank cell, `unknown` paired with the record that would fill it is always a valid entry. What you cannot reconstruct is `unknown`, not zero. Count each parent order once with one disposition, keeping leaves and attempts in separate diagnostic logs.

## A.1 Autonomy Scorecard (Blank) {.unnumbered}

Fill out Table A-1 before claiming a rung or reporting a speedup (Chapter 3). In column 3, record a dated value with its source, or `unknown` plus the missing record. <!-- index: autonomy scorecard (blank); whole-job counting sheet -->

Table: Table A-1. Blank autonomy scorecard for one class of work and window (aligned with Table 3-1).

| Cell | What it records | Team entry (or unknown + record needed) |
| ------------------------ | ------------------------------------------ | ---------------------------------- |
| Class and window | Declared class of work and UTC intake-to-operation dates |  |
| Validated outcomes | Orders shipped, contract met, window survived (pending apart) |  |
| Attention hours | Human attention required by those outcomes, logged by kind |  |
| Baseline | Comparator, counted on the same class the same way |  |
| Judge | Person or protected check deciding each outcome passed |  |
| Coverage | Covered orders out of all arriving orders in the class |  |
| Declined orders | Orders turned away before routing, and by which role |  |
| Excluded risk classes | Order types kept out of the claim, and the rule |  |
| Later failures | Reverts, rework, and incidents inside the window |  |
| Operating labor | Human hours spent running the fleet, harness, and gates |  |
| Claimed rung | Rung named by the object inspected, with evidence status |  |
| Estimated serial floor h | Share of baseline attention not handed off, and ceiling `1 / h` |  |

Track tokens, elapsed time, compute, and energy beside row 3, never in the numerator. Name the rung by what people inspect (characters, diffs, task results, plans and merges, checks, evaluators, or objectives), and list compounding only with a measured gain. Keep row 12 separate from row 3 so you never infer *h* from raw logged hours. Beside Table A-1, confirm people still hold Table 3-1's four authorities: what to build, the limits, release activation, and the stop control.

## A.2 Five Companions of a Completion Claim {.unnumbered}

"100% autonomous programming" never means zero human accountability. It means no hand-typed code and no line-by-line reading on one declared class and window, while people keep authority over what to build, the limits, release activation, and the stop control. Never print a bare percentage. Pair it with all five companions in Table A-2 as counts, or `unknown` with the missing record.

Table: Table A-2. Five companions required beside any completion claim.

| Companion | Distortion corrected | Required evidence record | Done |
| -------------------- | --------------------------------------- | --------------------------------- | -------- |
| Coverage | Prevents quoting a favored slice or dropping unjudged orders | Fixed class intake roster with UTC start and end | [ ] |
| Declined orders | Prevents raising pass rates by refusing hard work at intake | Whole-order dispositions joined to the roster | [ ] |
| Excluded risk classes | Prevents silently removing risky categories before intake | Pre-routing list of excluded classes and rules | [ ] |
| Operating labor | Prevents moving fleet, gate, and harness upkeep off the denominator | Time log by role, activity, and boundary | [ ] |
| Later failures | Prevents counting releases that fail after shipping | Post-release follow-up for each release, gaps marked `unknown` | [ ] |

Compile every companion at the whole-order level (Chapter 3). Counting leaves as orders inflates the denominator and hides parent orders stalled on one failing leaf.

**Worked five-companions cohort ledger (illustrative).** Suppose a service team's merge dashboard claims agents completed 27 of 27 dispatched routine bugfix orders without hand-typed code between April 1 and April 14, 2026. Pairing that claim with all five companions from one reconciled parent-order cohort ledger (Table A-3) exposes the whole job.

Table: Table A-3. Reconciled illustrative parent-order cohort ledger for routine bugfixes (April 1 to April 14, 2026).

| Cohort line item | Count | Share / basis | Rule enforced |
| --------------------------------------- | ----- | ---------------------------- | --------------------------------------------- |
| Arriving bugfix orders | 38 | Intake total | All arriving orders before filtering |
| Excluded before intake (out of scope) | 8 | 8 of 38 arriving | Auth migrations and billing-ledger writes excluded by pre-routing rule |
| **Frozen pre-routed cohort roster** | **30** | **30 of 38 covered (78.9%)** | **Fixed denominator for all dispositions** |
| Declined before dispatch | 3 | 3 of 30 frozen | Turned away by product owner for ambiguous specs |
| Validated after 14-day window | 24 | 24 of 30 frozen (80.0%) | Shipped, met contract, survived 14-day window |
| Later failure: reverted (no rework) | 1 | 1 of 30 frozen (3.3%) | Counted once at parent-order level |
| Later failure: reworked post-release | 1 | 1 of 30 frozen (3.3%) | Counted once at parent-order level |
| Pending (14-day window open) | 1 | 1 of 30 frozen (3.3%) | Kept apart from validated until window closes |
| Abandoned or unjudged | 0 | 0 of 30 frozen | Distinct from failures when non-zero |
| **Reconciliation sum (frozen cohort)** | **30** | **3 + 24 + 1 + 1 + 1 + 0 = 30** | **Every frozen parent order carries one disposition** |

Every rate in the report derives strictly from Table A-3: 27 of 30 frozen orders were dispatched (`30 - 3 = 27`), and all 27 passed checks and merged (`24 + 1 + 1 + 1 = 27`), which is why an unaudited dashboard showed 27 of 27. Once the 14-day observation window runs, 24 of 30 frozen orders are validated (80.0%, or 24 of 29 closed orders at 82.8%), 2 failed after release (1 reverted without rework and 1 reworked), 3 were declined at intake, and 1 stays pending.

**Allocated operating labor and denominator rule.** The team logged 14.5 human hours across the cohort: 4.5 hours on contract writing and intake triage (including the 3 declined orders), 3.5 hours on stop triage and escalation review, 3.0 hours handling the 2 post-release failures, and 3.5 hours of allocated gate, harness, and fleet upkeep (`4.5 + 3.5 + 3.0 + 3.5 = 14.5` hours). Dividing total cohort attention by validated outcomes yields `14.5 / 24 = 0.60` human hours (36.25 minutes) per validated outcome. Declined orders, failed orders, pending orders, and allocated upkeep remain inside the attention denominator so expensive misses never disappear.

## A.3 Four Meanings of "Completed" {.unnumbered}

Before quoting a dashboard count, name which event in Table A-4 it tracks, using Chapter 10's four definitions.

Table: Table A-4. Four distinct events often labeled "completed".

| Meaning | Stage | Who judges and limit | Outcome? |
| ------------------------- | ----------------- | ------------------------------------- | --------------------- |
| **Exited.** Worker ended. | Execution | Self-reported exit. Says nothing about correctness. | No. Activity only. |
| **Checked.** Checks passed. | Verification | The check. Tests only its scope, and fails if worker-editable. | No. Gate evidence. |
| **Judged.** Lead passed it. | Verification (fleet) | Assigned lead or reviewer. Only as independent as the judge. | No. Review label. |
| **Validated.** Shipped and stayed. | Integration, window | Production and contract over the declared window. | Yes, once closed. |

Only row 4 enters the numerator of leverage or cost per validated outcome. Rows 1 to 3 track intermediate progress and cost. A merged revision sits between rows 2 or 3 and validation: merging admits code to a branch without establishing that it reached users and stayed intact. Keep shipped revisions `pending` until both conditions hold: the observation window (for example, 14 days in Chapters 3 and 10) has elapsed, and incident records for that period can be traced.

## A.4 Cohort Record (Blank) {.unnumbered}

A completion count describes a cohort only when its order list existed before routing began (Chapter 10). Freeze Table A-5 before dispatch, then log one row per parent order in Table A-6.

Table: Table A-5. Cohort record, part 1: pre-routing declaration (blank).

| Declaration field | What gets frozen before routing | Team entry |
| -------------------------- | ----------------------------------------- | --------------------------------- |
| Cohort ID | Unique ID, owner role, and UTC freeze timestamp |  |
| Class | Single declared class of parent orders |  |
| Intake window | UTC start and end for admitting arriving orders |  |
| Frozen roster | Path or digest of parent-order IDs, contracts, and checks |  |
| Pre-routing exclusions | Withheld risk classes or order types, and the rule |  |
| Routing policy version | Policy ID, start-tier rule, escalation rule, retry cap |  |
| Hard budget | Token or spend cap per order before halting |  |
| Judge definition | Judge role, check ID, independent verifier, sample rule |  |
| Observation window | Length (for example, 14 days), incident trace, and rule for declined, abandoned, and unjudged orders |  |

> **Roster frozen here.** Do not add, drop, or reclassify orders in Table A-5 after routing the first order. Append all later observations in Table A-6 with UTC dates.

Table: Table A-6. Cohort record, part 2: disposition log filled after routing (blank).

| Order ID | Tier (req / srv) | Attempts & tokens | Escalation & judge | Disposition (UTC close) |
| ----------- | ---------------- | ----------------- | ------------------ | ----------------------- |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

Keep one row per parent order and add blank rows as needed. Under `Tier (req / srv)`, record both requested and observed served models (summarized by tier in reports), writing `unknown` if logs capture only requests. Under `Attempts & tokens`, record total attempts and measured token usage against the hard budget. Under `Escalation & judge`, pair any tier escalation with its failing check receipt and note whether the order entered the independent verification sample. Under `Disposition (UTC close)`, record one value (`validated`, `reverted`, `reworked`, `declined`, `abandoned`, `unjudged`, or `pending`) plus its UTC close date, keeping `unjudged` apart from failures and joining human attention logs by `Order ID`.

## A.5 Leverage Worksheet {.unnumbered}

Use Table A-7 to turn logged hours and an estimated serial floor into a ceiling and realized bound for one class and window (Chapter 3). Compute every entry per parent order, not per leaf.

Table: Table A-7. Whole-job leverage worksheet (blank).

| Step | Quantity | Formula or data source | Entry |
| ------- | ---------------------- | ------------------------------------------------- | ---------------------- |
| 1 | Baseline hours (*T*) | Mean whole-job human hours per validated order before agents, same class |  |
| 2 | Total attention (*A*) | All cohort human hours (validated, declined, failed, pending, and allocated operating labor) divided by validated orders |  |
| 3 | Observed leverage | `T / A`, or `(1 / A) / (1 / T)`. Mark `unknown` if any input is missing |  |
| 4 | Serial fraction (*h*) | Estimated irreducible human hours per order divided by *T*, by attention kind |  |
| 5 | Overhead share (*o*) | `(A - h * T) / T`, covering coordination, extra review, retries, and triage |  |
| 6 | Ceiling (`1 / h`) | Validation bound at this rung. Lowering *o* approaches it without crossing |  |
| 7 | Realized bound | `1 / (h + o)`. Matches `T / A` for measured *o*, or caps any target *o* |  |

Check three caveats before interpreting the result.

- **Hold the validated-outcome quality bar fixed.** Shortening the window, weakening contracts, or rubber-stamping diffs cuts *A* without adding leverage. If logged *A* falls below `h * T`, inspect for unlogged minutes or skipped checks before lowering *h*.
- **Include newly added serial work in *h*.** Writing tighter contracts, maintaining protected checks, triaging stops, and reconciling parallel merges add human work that raises *h*. Intake, planning, and acceptance span the whole order, so per-leaf estimates understate *h*. Re-estimate *h* if cheaper execution alters the mix of arriving orders.
- **Never equate one checked benchmark run with a whole-job average.** A fast, machine-checkable run is a local peak under isolated inputs. Whole-job leverage spans every order in the declared class and window, where serial, uncheckable, or regulated steps anchor the average.

## A.6 Sentences That Fail the Multiplier Rule (Examples of Invalid Claims) {.unnumbered}

> **Notice: invalid examples only.** *Every sentence in the left column is an example of an invalid claim, not a claim made by this book. Every filled example in the right column is illustrative only.*

Table A-8 maps five failure patterns to the rule or companion broken and pairs each reportable template with a concrete filled illustrative example.

Table: Table A-8. Invalid claim examples, broken rules, and valid templates with concrete illustrative examples.

| Invalid claim (example only) | Rule or companion broken | Valid template and concrete illustrative example |
| ----------------------------- | ----------------------------- | -------------------------------------------------- |
| "Agents tripled output because merged pull requests tripled." | Multiplier rule and numerator. Counts merged activity rather than validated outcomes, and omits attention, baseline, class, window, and judge. | **Template:** "On [class] during [dates], validated parent outcomes per attention hour moved from [N0 / H0] to [N1 / H1], judged by [judge], [W]-day window." **Example:** "On schema-migration orders from April 1 to April 30, 2026, validated parent outcomes per attention hour moved from 12 / 48 h to 20 / 40 h, judged by protected replay oracle and release lead, 14-day window." |
| "New checks halved task time and an agent halved it again, a fourfold gain." | Multiplier rule (overlapping gains). Multiplies reductions that may save the same minutes, with no joint baseline, class, window, or judge. | **Template:** "Together on [class] during [dates], both changes moved attention per validated order from [T] to [A] hours, judged by [judge]." **Example:** "Together on API-endpoint orders from May 1 to May 31, 2026, static lint and worker delegation moved attention per validated order from 4.0 to 2.6 hours, judged by independent verifier." |
| "Our fleet ran 100% autonomously after leads sent hard work to staff." | Five companions and cohort rule. Bare percentage omits coverage, declines, excluded risks, operating labor, and later failures, and filters intake. | **Template:** "On [class], [dates], [V] of [R] pre-routed orders were validated without hand-typed code: [C] of [arrived] covered, [D] declined, [E] excluded, [L] labor hours, [F] later failures, [P] pending." **Example:** "On parser bugfixes, June 1 to June 14, 2026, 22 of 25 pre-routed orders were validated without hand-typed code: 25 of 31 arriving covered, 2 declined, auth edits excluded, 11.0 labor hours, 1 later revert, 0 pending." |
| "Every subtask exited with passing checks, so the batch is completed." | Four meanings of "completed" and parent-order rule. Equates leaf exits and checks with validated parent orders, lacking window, trace, and judge check. | **Template:** "On [dates], [X] of [Y] leaves across [R] pre-routed orders passed named checks. Order outcomes stay pending until the [W]-day window and incident trace close." **Example:** "On July 15, 2026, 19 of 21 leaves across 3 pre-routed export orders passed visible and oracle checks. Order outcomes stay pending until the 14-night window and incident trace close." |
| "A benchmark search hit 1Mx speedup, so our team ships at 1Mx leverage." | Peak versus average (validation bound). Treats a machine-checkable peak as a job-wide average, ignoring *h*, *o*, and uncheckable work. | **Template:** "On [search class], [dates], one run screened [K] candidates per attention hour vs. [baseline], judged by [evaluator]. Whole-job leverage on [broader class] is [T / A or unknown]." **Example:** "On rule-search orders, August 4, 2026, one run screened 4,000 candidates per attention hour vs. 40 manual variants, judged by sealed replay. Whole-job leverage across all service orders is unknown (attention log missing)." |

Keep every bracketed slot when reporting from column 3. Replace any missing record with `unknown` and name the record needed.
