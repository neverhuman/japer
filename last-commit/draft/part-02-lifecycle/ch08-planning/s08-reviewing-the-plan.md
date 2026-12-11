## Reviewing the Plan {#sec-8-8}

Static lint clears a workplan for human review, never automatic launch, because your eyes check meaning where the machine checked shape. <!-- index: plan review; inspection; rework -->

### The Highest-Value Review a Person Does {#sec-8-8-1}

At the 1,000x rung, the validation stack lifts your key checkpoint from code diffs to plans. <!-- spine --> Michael Fagan organized formal design inspections around four roles (moderator, designer, coder or implementor, and tester, with reading assigned as a meeting duty, usually to the coder) and five ordered steps starting with group overview, then individual preparation, inspection, rework, and follow-up [@fagan1976, 190, 193, 200–201]. <!-- L-55d --> He stated the rule directly, writing that errors belong "found and fixed as close to their place of origin as possible" [@fagan1976, 185]. <!-- L-55d --> Because inspection meetings hunt defects instead of redesigning live, review stays fast and sharply bounded. I treat reviewing the plan as the new code review [AUTHOR: approve]. <!-- spine -->

### A Plan Review Checklist {#sec-8-8-2}

Borrow Fagan's three design-inspection buckets of missing, wrong, and extra requirements as your fast reading lens [@fagan1976, 194]. <!-- L-55d --> Check every cross-leaf edge for unnamed units, currencies, or time zones before you sign off. Picture a multi-currency discount workplan passing lint cleanly while the cart leaf applies half-up rounding and the settlement leaf applies banker's rounding. Scan for hidden shared state, authority-grant edges, unprotected visible checks, and written tier rationales on leaves above the small tier. Match review ceremony to blast radius and leaf count under Principle 6, because tiny fixes need quick glances while major structural cuts merit surgical-checklist discipline. <!-- spine -->

> **Questions to Ask.** Ask these seven checks before approving any linted workplan. <!-- spine -->
>
> - Which contract line is uncovered?
> - What unit, currency, or time zone crosses two leaves unnamed?
> - Could any parallel pair collide on a table, queue, or flag outside declared paths?
> - Would every leaf check fail on base code?
> - What must stay unchanged outside this plan?
> - Which question did the planner guess instead of escalate?
> - Where would you revert if a downstream leaf fails integration?

<!-- index: Questions to Ask -->

### When to Send It Back {#sec-8-8-3}

Send defective drafts back to the planner instead of hand-patching one leaf, since manual edits pull sibling leaves, digests, and downstream expectations out of sync. Follow Fagan's exit-criteria rule so checkpoints enforce firm admission conditions instead of hallway negotiation [@fagan1976, 201]. <!-- L-55d --> Re-lint every revised draft and re-review whenever cross-leaf interfaces or authority rows shift. Upstream text fixes update the whole dependency graph coherently and keep provenance clean.

> **The Lab (constructed).** Starting from signed contract W-17 and its read-only queue grant, a frontier-tier planner operates strictly in read-only mode to draft a seven-leaf workplan covering miss detection, customer time-zone resolution, duplicate warning suppression, sink delivery, legacy CSV byte parity, and final integration wiring. <!-- spine illustrative --> Static lint rejects draft one right away because two parallel leaves claim write ownership over the same clock-module path. <!-- illustrative --> Static lint then rejects draft two because the CSV byte-parity leaf omits a declared executable check. <!-- illustrative --> Draft three passes static lint with zero hard errors, locking down seven disjoint owned write paths, one declared executable check per leaf, six leaves starting on the small tier, and one integration order starting on the mid tier with a written rationale citing cross-leaf coordination. <!-- illustrative --> Now a human reviewer reads draft three for semantic mistakes that static graph rules cannot inspect. That reviewer catches an unstated assumption inside the delivery predictor leaf, which treats incoming deadline timestamps as UTC instead of converting each timestamp from its customer's declared zone. Instead of patching that single leaf by hand, the reviewer sends the defect back to the planner with an explicit cross-zone requirement, and draft four clears lint cleanly. The accepted graph preserves the seven-leaf scope, clean write ownership, and starting tiers while closing the timezone gap before any worker starts. <!-- spine illustrative --> **Artifact:** linted workplan W-17. <!-- spine -->

<!-- index: The Lab -->
