## The Campaign Card {#sec-16-2}

Each bounded search run defined in the preceding chapter pairs an objective, an evaluator, an evaluation allowance, a matched control, and an observed outcome. <!-- spine --> Putting runs into one rigid template blocks cherry-picking before a review deck is written, as Table 16-1 shows. <!-- spine -->

### Nine Fields {#sec-16-2-1}

Recording a run requires a *campaign card*{.def}, a fixed nine-field table holding one bounded campaign in standard order, including nulls, holds, and overrides. <!-- spine --> Finished cards cap at ninety words and follow Appendix B's template rather than ad-hoc prose, exposing missing inputs fast like clinical or reproducibility checklists [@pineau2021]. <!-- spine --> Below, four reproducible tracks fill all nine fields (led by Campaign 1's cleared fluid-screen recount and Campaign 7's printed null), while four uncleared tracks keep unverified private scores off printed cards until provenance closes. <!-- spine --> For an end-to-end public card you can rerun verbatim today, see Chapter 17's nine-field E-7 record (`experiments/e07_first_artifact/`), logging both wins and an overfitting loss. <!-- E-7 --> Hurried wiki edits drop fields five and seven first.

Table: Table 16-1. The nine fields of a campaign card and how uncleared or null entries are recorded.

| Field | Name | Entry | If blank or null |
| ------- | --------- | --------------------- | ---------------- |
| 1 | Objective | Goal, chooser | Owner pending |
| 2 | Evaluator | Oracle, tier | Tier cap |
| 3 | Algorithm | Loop, warm start | Leave blank |
| 4 | Budget | Evals, seeds | Unknown |
| 5 | Control | Matched baseline | Absent |
| 6 | Result | Score, interval | Kept baseline |
| 7 | Discards | Rejected count | Log missing |
| 8 | Status | State, noun | Hold or blank |
| 9 | Rights | License, lineage | Open tokens |

### Screen, Report, Physical {#sec-16-2-2}

Field two sorts every judge into screen, report, or physical tier. <!-- spine --> Field eight repeats that tier in plain words, because hurried readers lift headline scores straight from summaries and drop methods tables. <!-- spine --> Compare three battery-electrolyte checks. <!-- illustrative --> A molecular proxy runs at screen tier, a vendor datasheet sits at report tier, and a cycled coin cell hits physical tier. <!-- illustrative --> You move upward only through fresh testing.

### How to Fill in a Null {#sec-16-2-3}

When your search finds zero lift, fill field six completely with the denominator, the zero-crossing interval, and the kept baseline. <!-- spine --> Leaving field six empty or typing zero invites future readers to confuse a finished null with missing work. <!-- spine --> A reported null, like the held feature-search run below, differs from an uncleared blank card holding open review tokens in field nine. <!-- R-OT-06 --> The constructed Lab box right below fills all nine fields on a toy order and stays outside the eight candidate records. <!-- spine --> <!-- index: campaign; campaign card; null result; The Lab (constructed) -->

> **The Lab (constructed).**
>
> Campaign card W-17 converts the preceding chapter's constructed deadline-predictor search into the nine-field schema, staying strictly outside the real campaign roster [DECISION: D-21]. <!-- illustrative -->
>
> - **1. Objective and chooser.** Product owner asked the loop to warn once per late-risk tuple (`export_attempt_id`, `deadline_revision`, `subscribed_recipient`) before 10:00 UTC (06:00 America/New_York), keeping the queue read-only. <!-- illustrative -->
> - **2. Evaluator and tier.** Replay against held-out nightly export logs, strictly at screen tier. <!-- illustrative -->
> - **3. Algorithm and structure.** Rule search over candidate warning-trigger predicates. <!-- illustrative -->
> - **4. Budget and compute.** Fixed cap of 40 candidate triggers, matching the constructed loop. <!-- illustrative -->
> - **5. Equal-budget control.** Random trigger search capped at 40 candidates. <!-- illustrative -->
> - **6. Result and interval.** Marked "illustrative" and excluded from evidence. Nightly CSV bytes stayed unchanged, and the 14-night release window remains pending. <!-- illustrative -->
> - **7. Failures and discards.** One candidate read a post-export timestamp field, triggering discard and immediate evaluator repair. <!-- illustrative -->
> - **8. Status and boundary.** Screen-qualified candidate awaiting standard release gating, stopping short of production test. <!-- illustrative -->
> - **9. Rights and provenance.** Internal synthetic telemetry under a read-only grant, labeled constructed. <!-- illustrative -->
>
> **Artifact.** Campaign card W-17. <!-- illustrative -->
