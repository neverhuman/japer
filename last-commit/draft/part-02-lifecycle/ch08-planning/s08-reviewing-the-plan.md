## Reviewing the Plan {#sec-8-8}

Static lint clears a workplan for human inspection, never automatic dispatch, because your eyes check meaning where the linter checked wiring. <!-- index: plan review; inspection; rework -->

### The Highest-Value Review a Person Does {#sec-8-8-1}

At the 1,000x rung, the validation stack lifts your highest-leverage review from code diffs to task graphs. <!-- spine --> Michael Fagan built formal design inspections around four roles and five ordered steps [@fagan1976, 190, 193, 200–201], <!-- L-55d --> stating the core economics plainly: errors belong "found and fixed as close to their place of origin as possible" [@fagan1976, 185]. <!-- L-55d --> Reviewing the plan is the new code review. <!-- spine -->

### A Plan Review Checklist {#sec-8-8-2}

Borrow Fagan's three buckets of missing, wrong, and extra requirements as a fast reading lens [@fagan1976, 194]. <!-- L-55d --> Audit every cross-leaf seam for unnamed units, currencies, rounding rules, time zones, or exact output-schema contracts (such as whether filename keys include extensions like `.py`, a real failure mode dissected in Section 8.11). Scan for hidden shared tables, authority-grant edges, and written tier rationales, scaling ceremony to blast radius (Principle 6). <!-- spine -->

> **Questions to Ask.** Run these seven checks before signing off on any linted workplan. <!-- spine -->
>
> - Which contract line is uncovered?
> - What unit, currency, schema key, or time zone crosses two leaves unnamed?
> - Could parallel leaves collide on a table, queue, or flag outside declared paths?
> - Would every leaf check fail on base code?
> - What must stay unchanged outside this plan?
> - Which question did the planner guess instead of escalate?
> - Where would you revert if a downstream leaf fails integration?

<!-- index: Questions to Ask -->

### When to Send It Back {#sec-8-8-3}

Return defective drafts to the planner instead of hand-patching one leaf, because manual tweaks pull sibling contracts and content digests out of sync. Enforce Fagan's firm exit criteria [@fagan1976, 201], <!-- L-55d --> re-lint every revision, and re-review whenever cross-leaf interfaces or authority bounds move.

> **The Lab (constructed).** [LAB] Starting from signed contract W-17 and its four-axis grant, a read-only frontier planner drafts a seven-leaf workplan covering queue reading, time-zone resolution, delivery prediction, duplicate suppression, sink delivery, CSV byte parity, and integration wiring. <!-- spine illustrative -->
>
> Static lint rejects draft one when two parallel leaves claim the same clock module, then rejects draft two when the CSV leaf omits an executable check. <!-- illustrative --> Draft three passes static lint (`PL001`–`PL013`) with seven disjoint write paths, seven checks, six small-tier leaves, and one mid-tier integration order with a written rationale. <!-- illustrative -->
>
> Human review of draft three catches an unstated assumption in the predictor leaf treating customer deadlines as UTC rather than local time, returning the draft to close the seam before any worker starts. <!-- spine illustrative --> Running `make lint-plan` inside `companion/w17-lab/` verifies `workplans/workplan-w17.yaml` locally. <!-- lab -->
>
> **Artifact:** linted workplan W-17. <!-- spine -->

<!-- index: The Lab -->
