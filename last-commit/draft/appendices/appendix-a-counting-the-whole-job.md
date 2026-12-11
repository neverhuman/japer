<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e); introduces no new argument; regenerate/verify after all 21 chapters freeze. -->

# Appendix A: Counting the Whole Job {.unnumbered}

This appendix collects the counting worksheets from Chapters 3 and 10 in printable form. Templates appear here once so chapters excerpt them. Each sheet covers one declared class of work over one declared window, from intake through the end of the observation window.

In every blank cell, `unknown` paired with the record that would fill it is always a valid entry. What you cannot reconstruct is `unknown`, not zero. Count each parent order once with one disposition, keeping leaves and attempts in separate diagnostic logs.

## A.1 Autonomy Scorecard (Blank) {.unnumbered}

Fill out Table A-1 before claiming a rung or reporting a speedup (Chapter 3). In column 3, record a dated value with its source, or `unknown` plus the missing record.

<!-- Post-freeze check: Table 3-1 in the Chapter 3 plan combines rung, floor h, and ceiling in row 12 and places the four retained authorities in row 11. Confirm parity once Chapter 3 freezes. -->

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

## A.3 Four Meanings of "Completed" {.unnumbered}

Before quoting a dashboard count, name which event in Table A-3 it tracks, using Chapter 10's four definitions.

Table: Table A-3. Four distinct events often labeled "completed".

| Meaning | Stage | Who judges and limit | Outcome? |
| ------------------------- | ----------------- | ------------------------------------- | --------------------- |
| **Exited.** Worker ended. | Execution | Self-reported exit. Says nothing about correctness. | No. Activity only. |
| **Checked.** Checks passed. | Verification | The check. Tests only its scope, and fails if worker-editable. | No. Gate evidence. |
| **Judged.** Lead passed it. | Verification (fleet) | Assigned lead or reviewer. Only as independent as the judge. | No. Review label. |
| **Validated.** Shipped and stayed. | Integration, window | Production and contract over the declared window. | Yes, once closed. |

Only row 4 enters the numerator of leverage or cost per validated outcome. Rows 1 to 3 track intermediate progress and cost. A merged revision sits between rows 2 or 3 and validation: merging admits code to a branch without establishing that it reached users and stayed intact. Keep shipped revisions `pending` until both conditions hold: the observation window (for example, 14 days in Chapters 3 and 10) has elapsed, and incident records for that period can be traced.

## A.4 Cohort Record (Blank) {.unnumbered}

A completion count describes a cohort only when its order list existed before routing began (Chapter 10). Freeze Table A-4 before dispatch, then log one row per parent order in Table A-5.

Table: Table A-4. Cohort record, part 1: pre-routing declaration (blank).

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

> **Roster frozen here.** Do not add, drop, or reclassify orders in Table A-4 after routing the first order. Append all later observations in Table A-5 with UTC dates.

Table: Table A-5. Cohort record, part 2: disposition log filled after routing (blank).

| Order ID | Tier (req. / served) | Attempts, tokens | Escalation | Judge, sample | Disposition | Close date |
| ----------- | ---------------- | --------------- | -------------- | --------------- | ---------------- | ------------- |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |

Keep one row per parent order and add blank rows as needed. Under `Tier (req. / served)`, record both requested and observed served models (summarized by tier in reports), writing `unknown` if logs record only requests. Under `Escalation`, pair each tier move with its failing check receipt. Under `Disposition`, enter one value: `validated`, `reverted`, `reworked`, `declined`, `abandoned`, `unjudged`, or `pending`. Keep `unjudged` apart from failures and abandonments, keep `pending` open until window and incident trace close, and join human attention logs by `Order ID`.

## A.5 Leverage Worksheet {.unnumbered}

Use Table A-6 to turn logged hours and an estimated serial floor into a ceiling and realized bound for one class and window (Chapter 3). Compute every entry per parent order, not per leaf.

Table: Table A-6. Whole-job leverage worksheet (blank).

| Step | Quantity | Formula or data source | Entry |
| ------- | ---------------------- | ------------------------------------------------- | ---------------------- |
| 1 | Baseline hours (*T*) | Mean whole-job human hours per validated order before agents, same class |  |
| 2 | Total attention (*A*) | Window human hours divided by validated orders (stops, review, rework, operating labor) |  |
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

> **Notice: invalid examples only.** *Every sentence in the left column is an example of an invalid claim, not a claim made by this book.*

Table A-7 maps five failure patterns to the rule or companion broken and shows a valid reportable template for each.

Table: Table A-7. Invalid claim examples and valid reportable templates.

| Invalid claim (example only) | Rule or companion broken | Valid reportable template |
| ----------------------------- | ----------------------------- | ------------------------------------------ |
| "Agents tripled output because merged pull requests tripled." | Multiplier rule and numerator. Counts merged activity, not validated outcomes, and omits attention, baseline, class, window, and judge. | "On [class] during [dates], validated parent outcomes per attention hour moved from [N0 / H0] to [N1 / H1], judged by [judge], [W]-day window." |
| "New checks halved task time and an agent halved it again, a fourfold gain." | Multiplier rule (overlapping gains). Multiplies reductions that may save the same minutes, with no joint baseline, class, window, or judge. | "Together on [class] during [dates], both changes moved attention per validated order from [T] to [A] hours, judged by [judge]." |
| "Our fleet ran 100% autonomously after leads sent hard work to staff." | Five companions and cohort rule. Bare percentage omits coverage, declines, excluded risks, operating labor, and later failures, and filters intake. | "On [class], [dates], [V] of [R] pre-routed orders were validated without hand-typed code: [C] of [arrived] covered, [D] declined, [E] excluded, [L] labor hours, [F] later failures, [P] pending." |
| "Every subtask exited with passing checks, so the batch is completed." | Four meanings of "completed" and parent-order rule. Equates leaf exits and checks with validated parent orders, lacking window, trace, and judge check. | "On [dates], [X] of [Y] leaves across [R] pre-routed orders passed named checks. Order outcomes stay pending until the [W]-day window and incident trace close." |
| "A benchmark search hit 1Mx speedup, so our team ships at 1Mx leverage." | Peak versus average (validation bound). Treats a machine-checkable peak as a job-wide average, ignoring *h*, *o*, and uncheckable work. | "On [search class], [dates], one run screened [K] candidates per attention hour vs. [baseline], judged by [evaluator]. Whole-job leverage on [broader class] is [T / A or unknown]." |

Keep every bracketed slot when reporting from column 3. Replace any missing record with `unknown` and name the record needed.
