## Cost per Validated Outcome {#sec-10-9}

Token rate cards price one model call, whereas *cost per validated outcome*{.def} prices durable, shipped software.

### Tokens, Quota, Time, and Attention {#sec-10-9-1}

Measure every validated parent order across four meters: model tokens, gate compute, calendar time, and human attention. Cutting token spend alone backfires fast. A cheap tier that saves pennies while costing you an hour of debugging raises unit cost. In wafer fabs, a cheaper chemical bath that drops yield raises cost per good die immediately. Divide total shift spend and attention strictly by validated outcomes. <!-- index: cost per validated outcome; Economics -->

### Unknown Is Not Zero {#sec-10-9-2}

Whenever telemetry drops a meter, print `unknown` beside the missing source instead of zero. Both Admiralty's economics module and Jeryu's scorecard enforce this rule when denominators hit zero or sources vanish [@admiralty-economics; @jeryu-scorecard]. <!-- R-AD-12 R-JY-07 --> On October 18, 2026, Admiralty's yield board covered one host with partial overnight attribution, and only 8 of 1,126 ledger rows carried tokens [@admiralty-history-readme; @admiralty-usage-csv]. <!-- R-AD-18 R-AD-20 --> Empty fields never mean zero cost. <!-- index: unknown is not zero -->

### What the Ladder Buys: More Lanes for the Same Quota {#sec-10-9-3}

Start-cheap routing turns fixed quota into wider parallel capacity. Clearing routine leaves on lower tiers frees quota for extra lanes, provided checks and 14-day survival hold steady. <!-- spine --> Run the Numbers shows the lane math from Admiralty's proxy rates, while Station 10 tracks order W-17. <!-- R-AD-19 spine -->

> **Run the Numbers.** Admiralty's October 17, 2026 playbook lists published credit proxies per million output tokens: cheapest hosted tier at 12.5, mid tier at 250 (20x), and top tier at 1,250 (100x) [@admiralty-playbook]. <!-- R-AD-19 --> The playbook notes the provider publishes no exact Pro-quota ratios and treats these rates as a routing proxy [@admiralty-playbook]. <!-- R-AD-19 -->
>
> - Fixed shift quota: 10,000 credits (illustrative). <!-- illustrative -->
> - All-mid baseline: 40 million output tokens buys 40 lanes at 1 million tokens each. <!-- illustrative -->
> - Ladder capacity: a 20-to-1 ratio funds 20 cheap lanes per mid lane (800 vs. 40). A 100-to-1 ratio funds 100 cheap lanes per top lane (800 vs. 8), before retries and review. <!-- R-AD-19 illustrative --> <!-- index: Run the Numbers -->

> **The Lab (constructed).** Station 10 freezes a cohort record before routing order W-17's seven linted leaves from Station 8: one parent order, seven leaves, a hard token cap, an independent verifier, and fourteen nightly cycles. <!-- lab --> Under one writer per path, the router dispatches eligible leaves at the cheapest tier, where five leaves clear local checks while leaving legacy CSV bytes unchanged and the queue read-only. <!-- lab --> One leaf covering notification deduplication across `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` fails two objective checks on the cheapest tier, logs its failing command and output tail in a handoff note, escalates one rung, and passes. <!-- lab --> The cohort record counts that leaf as a first-judgment non-pass at the cheapest tier. One leaf touches the unowned legacy queue client from Station 6, so the router declines it unjudged to a staff engineer, leaving parent order W-17 `pending` until verification and fourteen nightly cycles close. <!-- lab -->
>
> **Artifact:** the frozen cohort record and illustrative cost-per-validated-outcome sheet for order W-17, logging requested and observed tiers, per-leaf tokens, and triage minutes with post-release survival cells marked `unknown`. <!-- lab --> <!-- index: The Lab; W-17; Station 10 -->
