## Four Things Called "Completed" {#sec-10-7}

Dashboards fold four separate operational events into one word, inflating apparent yield faster than engineering improves it.

Generalizing Goodhart's law, Marilyn Strathern wrote, "When a measure becomes a target, it ceases to be a good measure" [@strathern1997, 308]. <!-- L-09 --> Donald Campbell sharpened the control warning: the more a quantitative metric steers operational decisions, the harder pressure distorts the process behind it [@campbell1979; @campbell2011, 34]. <!-- L-11 --> Table 10-1 separates each meaning of completed so every report keeps its real boundary. <!-- spine --> <!-- index: four meanings of completed; Table 10-1; Goodhart's law -->

Table: Table 10-1. Four distinct events commonly labeled "completed" across a fleet lifecycle. <!-- spine -->

| Meaning of completed | Lifecycle stage | Who judges and limit | Validated outcome? |
| ---------------------- | -------------------- | ------------------------------------------ | ----------------------- |
| The process exited | Execution | Worker exit code. Says nothing about behavior. | No. Activity only. |
| The checks passed | Verification | Check suite. Bounded by scope and immutability. | No. Gate evidence only. |
| A lead judged it passed | Verification (fleet) | Assigned lead. Only as independent as the judge. | No. Review label only. |
| Reached production and stayed | Integration, window | Production behavior over the declared window. | Yes, once window closes. |

### The Process Exited {#sec-10-7-1}

A zero exit code confirms only that a worker stopped without crashing, as Chapter 9 showed when the helper returned success even though the stub was unchanged. <!-- R-AD-09 --> Admiralty's README draws the floor plainly, noting that finishing a process or passing a check subset does not establish accepted work [@admiralty-readme]. <!-- R-AD-02 -->

### The Checks Passed {#sec-10-7-2}

Green unit tests confirm a diff satisfied assertions inside its runner. That green tick carries no assurance if tests missed edge behavior or sat where the worker could edit them. Even independent checks remain gate evidence rather than live production behavior.

### A Lead Judged It Passed {#sec-10-7-3}

Having a lead review criteria catches bugs unit tests miss, yet when fleet leads grade their own runs, shared context and delivery pressure tint the label [@admiralty-metric-dictionary]. <!-- R-AD-07 --> I use lead judgments for shift pacing while reserving acceptance for an independent judge.

### It Reached Production and Stayed {#sec-10-7-4}

Only a shipped change meeting its contract and holding in live operation enters your leverage numerator. Jeryu's scorecard marks a change successful only after 14 days with zero revert, rework, or traced incident, holding younger changes `pending` until window and incident attribution close [@jeryu-scorecard]. <!-- R-JY-07 --> That matches DORA's change fail rate ("The ratio of deployments that require immediate intervention following a deployment") extended with an explicit survival window [@dora2026]. <!-- L-12 --> <!-- index: validated outcome; observation window -->

> **Failure File.** In Admiralty's October 18, 2026 export, the live dashboard showed a first-pass rate whose dictionary labeled the source a self-reported selected cohort and warned against presenting it as independently verified acceptance [@admiralty-metric-dictionary]. <!-- R-AD-07 S-07 --> Reading the tile alone masked lead-judged passes, 128 of 351 tasks routed elsewhere first, and an early collector rule depressing pre-05:00Z numbers [@admiralty-history-readme; @admiralty-usage-csv]. <!-- R-AD-17 R-AD-18 S-07 --> Maintainers documented the warning and added an economics module freezing cohorts and blocking automatic savings claims [@admiralty-economics]. <!-- R-AD-12 --> <!-- index: Failure File; S-07 -->
