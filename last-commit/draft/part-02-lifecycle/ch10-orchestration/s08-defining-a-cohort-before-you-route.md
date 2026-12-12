## Defining a Cohort Before You Route {#sec-10-8}

A completion count survives an audit only when you freeze the parent-order roster before the router dispatches the first worker.

### Fix the Roster First {#sec-10-8-1}

Declare a *fixed cohort*{.def} before launch. Pin your work class, UTC intake window, exclusions, routing policy, token cap, judge rule, and 14-day window (Appendix A). <!-- spine --> Admiralty's economics module freezes root orders and holds `savings_claim` false, noting "Even a comparable pair is not a causal experiment" [@admiralty-economics]. <!-- R-AD-12 --> Count each parent order once so splitting one task into ten leaves never inflates yield. <!-- spine --> <!-- index: fixed cohort; parent-order rule -->

### Requested Model and Served Model {#sec-10-8-2}

Log both your requested tier and the *served model*{.def} that answered, since hosted routers silently fall back during spikes or checkpoint swaps. Admiralty's release status draws the evidentiary boundary directly: "Provider identity remains unknown unless independently observed" [@admiralty-release-status]. <!-- R-AD-22 --> Whenever your logs capture only requests, mark served identity `unknown`. <!-- index: served model; Provenance -->

### Declined, Escalated, Abandoned {#sec-10-8-3}

Every order in the frozen roster must land in one explicit bucket so hard work never vanishes. Keep declined orders visible to expose intake filtering, and charge escalated orders to their first routed tier beside the failing check receipt. Hold abandoned or unjudged orders apart from failures. Leave shipped work `pending` until the 14-day window closes. <!-- spine -->

### A Reporting Template {#sec-10-8-4}

Figure 10-4 traces an illustrative 30-order cohort reconciled cleanly with Appendix A. <!-- illustrative --> In that shift, 38 routine bugfix orders arrive, 8 fall outside scope, and 30 enter the frozen roster before dispatch. <!-- illustrative --> Inside the roster, 3 are declined, 24 survive 14 days as validated outcomes, 2 revert or rework, 1 stays `pending`, and 0 remain unjudged, summing to 30 exact (Table 10-2). <!-- illustrative --> Print all five companions beside your count: coverage (30 of 38), declined orders (3), excluded risks (auth, billing), labor (14.5 hours), and later failures (2). <!-- illustrative --> <!-- index: Figure 10-4; Table 10-2; five companions -->

![Figure 10-4. Cohort accounting (illustrative reconciled ledger): Panel A traces 38 arriving orders through pre-routing exclusions to a frozen 30-order roster whose dispositions sum strictly to 30, while Panel B separates four events often called completed, showing why only 14-day validated outcomes enter the denominator of cost per validated outcome.](../figures/ch10/fig-10-4-cohort-accounting.svg){#fig-10-4 alt="Two-panel pure-vector diagram titled Cohort accounting and four meanings of completed with a top-right badge reading ILLUSTRATIVE LEDGER. Panel A at the top shows a Frozen 30-order cohort funnel. A top scaled intake bar for 38 arriving orders splits into 30 admitted to the frozen roster (78.9 percent, shaded) and 8 excluded out of scope by pre-routing rule (21.1 percent, diagonally hatched). Two guide lines funnel the 30 admitted orders across a bold Freeze line into a 100-percent reconciled disposition bar totaling 30 exact: 24 validated (80.0 percent, solid teal), 3 declined pre-dispatch (10.0 percent, white with heavy black border), 2 reverted or reworked inside the 14-day window (6.7 percent, diagonally hatched), and 1 pending with window still open (3.3 percent, solid gray). Four aligned summary cards below confirm the exact reconciliation 24 plus 3 plus 2 plus 1 equals 30 frozen roster with 0 unjudged and 0 hidden. Panel B at the bottom stacks four distinct meanings of completed from top to bottom with downward arrows: 1 Worker claims done (process exited, activity only, not an outcome); 2 Self-reported pass (fleet lead or worker label, self-judged only); 3 Independent check pass (protected gate green at Day 0, gate evidence only); and 4 14-day Validated Outcome (shipped, met contract, survived 14-day observation window, highlighted in solid teal with a checkmark and labeled COUNTS: 24). An arrow drops from step 4 into a bordered formula strip stating Cost per Validated Outcome equals total cohort cost (tokens, retries, declined, upkeep, and attention) divided by 24 closed validated outcomes."}

Table: Table 10-2. Reconciled 30-order cohort accounting summary matching Appendix A (illustrative). <!-- illustrative -->

| Cohort stage or disposition | Count | Reconciles to | Reporting rule |
| --------------------------- | -----: | -------------- | ----------------------------------------- |
| Arriving orders in window | 38 | Intake pool | Log all arrivals before scope filtering |
| Out of pre-declared scope | 8 | Excluded | Named by pre-routing rule (auth, billing) |
| Frozen roster (base) | 30 | 38 minus 8 | Immutable once first worker launches |
| Declined before dispatch | 3 | Roster part | Kept in denominator to block filtering |
| Validated (14-day survival) | 24 | Roster part | Only bucket entering validated outcomes |
| Reverted or reworked | 2 | Roster part | Failed inside the 14-day window |
| Pending (window open) | 1 | Roster part | Held apart until incident trace closes |

> **Asset Note.** A routing ledger becomes a firm asset only when you freeze the roster before dispatch. Without that denominator and served-model log, dashboards yield flattering activity counts that cannot guide staffing or spend. With it, every week builds auditable calibration across your task classes. <!-- spine --> <!-- index: Asset Note -->
