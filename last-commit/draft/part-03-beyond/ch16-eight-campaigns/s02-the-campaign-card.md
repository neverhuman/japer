## The Campaign Card {#sec-16-2}

Every bounded search pairs an objective, an evaluator, a spending cap, a matched control, and an observed outcome. <!-- spine --> Locking runs into one nine-field template blocks cherry-picking before anyone builds a review deck, as Table 16-1 maps out. <!-- spine -->

### Nine Fields {#sec-16-2-1}

A *campaign card*{.def} is a fixed nine-field table recording one bounded search in standard order, including nulls, holds, and overrides. <!-- spine --> Keep finished cards tight (under 90 words, following Appendix B's template) so missing controls or unverified tiers stand out immediately, the same way reproducibility checklists catch omitted baselines [@pineau2021]. <!-- spine --> Hurried summaries drop fields five and seven first. This chapter spotlights four complete, inspectable records: W-17's nine-field template, a paired fluid screen showing external verification outside code, a cache tie, and the open E-7 companion benchmark (`experiments/e07_first_artifact/`). <!-- spine R-OT-05 illustrative E-7 --> Remaining uncleared or held tracks sit in one compact portfolio ledger in Section 16.7 so clearance gates stay visible without drowning the page in redactions.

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
| 9 | Rights | License, lineage | Open clearance |

From the book directory, run `python3 companion/cache-campaign/replay.py`. <!-- illustrative --> Inspect the winning development candidate, the held-out score and the disposition in the companion card. Would you promote it?

Run `python3 trials.py` beside the cache replay. <!-- illustrative --> Each arm buys six trials of 2,000 requests, or 12,000 development requests apiece. <!-- illustrative --> An independent list implementation recounts the winner before it sees the holdout. The frequency search saves fourteen reads against ordinary LRU. <!-- illustrative --> Keep the incumbent until the savings cover upkeep.

Now give the cache a stream with no repeated keys. Both searches choose the smallest set and all three policies miss 2,000 times. <!-- illustrative --> Spend the next hour looking for reuse in the workload. A bigger search cannot create a second visit.

Finally, reverse the counter so it rewards misses. The frequency arm reports 1,397 reads on its chosen candidate. <!-- illustrative --> The recount finds 603. <!-- illustrative --> Together they account for every request. The first score counted hits. Quarantine both arms before opening their test scores and repair the instrument.

### Screen, Report, Physical {#sec-16-2-2}

Field two assigns the judge to screen, report, or physical tier, and field eight repeats that tier in plain English so readers can't lift a headline score free of its boundary. <!-- spine --> A simulation proxy stays at screen tier, a benchmark write-up sits at report tier, and a live shadow run or built hardware trial reaches physical tier. You promote the noun only after promoting the test.

### How to Fill in a Null {#sec-16-2-3}

When a search finishes with zero lift, fill field six completely with the denominator, the zero-crossing interval, and the retained baseline. <!-- spine --> Leaving field six blank or typing zero blurs a completed negative result with missing work. <!-- spine --> The Lab box below formats W-17's predictor search as a complete nine-field card. <!-- spine --> <!-- index: campaign; campaign card; null result; The Lab (constructed) -->

> **The Lab (constructed).**
>
> Campaign card W-17 puts Station 15's deadline-predictor search into all nine fields. <!-- illustrative -->
>
> - **1. Objective.** Warn once per tuple (`export_attempt_id`, `deadline_revision`, `subscribed_recipient`) ahead of the 06:00 New York cutoff (10:00 UTC), keeping the export queue read-only. <!-- illustrative -->
> - **2. Evaluator.** Replay over held-out nightly export logs, screen tier. <!-- illustrative -->
> - **3. Algorithm.** Rule search over candidate trigger predicates. <!-- illustrative -->
> - **4. Budget.** Fixed cap of 40 candidates. <!-- illustrative -->
> - **5. Control.** Random predicate search capped at 40 candidates. <!-- illustrative -->
> - **6. Result.** Screen-qualified candidate selected, legacy CSV bytes unchanged, 14-night release observation pending. <!-- illustrative -->
> - **7. Discards.** One leaked candidate read a post-export timestamp, forcing discard and schema repair. <!-- illustrative -->
> - **8. Status.** Screen-qualified rule entering standard integration gating. <!-- illustrative -->
> - **9. Rights.** Synthetic Lab telemetry under read-only grant. <!-- illustrative -->
>
> **Artifact.** Campaign card W-17. <!-- illustrative -->
