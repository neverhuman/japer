## Undercurrents and Their Impact on Orchestration {#sec-10-14}

All six standing undercurrents shape a running fleet, with Accountability, Observability, and Economics biting hardest at orchestration scale (Table 10-3). <!-- spine -->

Table: Table 10-3. How the six standing undercurrents govern fleet orchestration.

| Undercurrent | Fleet pressure | Primary control |
| ---------------- | ---------------------------------------- | ---------------------------------------- |
| Accountability | Diffused ownership across parallel lanes | One named fleet owner and pause switch |
| Security | Multiplied tokens and cross-lane reach | Scoped per-run credentials and guards |
| Provenance | Silent fallback across hosted tiers | Log requested and observed served models |
| Observability | Schema drift and partial cohorts | Immutable event ledger and warnings |
| Economics | Cheap tokens hiding rework and triage | Cost per validated outcome, unknown real |
| Entropy | Overlapping paths and retry thrash | One writer per path and static plan lint |

### Accountability: One Owner for the Fleet {#sec-10-14-1}

Concurrency dilutes ownership fast when teams treat the controller as shared plumbing. Assign one engineer to own routing policy, spend caps, cohort freezes, and the global stop switch. Every escalation and decline traces back to that authority. Without single ownership, nobody halts a noisy shift before weak diffs flood verification. <!-- spine --> <!-- index: Accountability -->

### Security: Many Agents, Many Credentials {#sec-10-14-2}

Parallel workers multiply active credentials across checkouts and providers. Issue narrow per-lane grants and enforce provider limits in runtime guards rather than prose (Part IV builds the threat model). <!-- spine --> <!-- index: Security -->

### Provenance: Requested Model and Served Model {#sec-10-14-3}

Routing logs preserve auditability only when they separate requested tiers from observed served models. Marking unobserved provider identity `unknown` blocks silent vendor fallback drift. <!-- R-AD-22 spine --> <!-- index: Provenance -->

### Observability: The Ledger as the Fleet's Memory {#sec-10-14-4}

An immutable ledger is your fleet's memory across restarts and schema edits. As the 05:00Z jump on October 18, 2026 showed, unversioned metric edits mimic fleet breakthroughs unless schema tags and dictionary warnings stay attached [@admiralty-history-readme; @admiralty-metric-dictionary]. <!-- R-AD-07 R-AD-17 --> Keep raw traces queryable so any analyst can recompute your count. <!-- index: Observability -->

### Economics: Cost per Validated Outcome {#sec-10-14-5}

Fleet economics turns on yield rather than token discounts. Combine model spend, gate compute, calendar time, and triage against 14-day validated outcomes, printing `unknown` wherever telemetry drops out [@admiralty-economics]. <!-- R-AD-12 spine --> I judge routing ladders by whether wider capacity holds alongside verification quality and survival. <!-- spine --> <!-- index: Economics -->

### Entropy: Duplicate Work and Thrash {#sec-10-14-6}

Unchecked concurrency amplifies codebase variety into duplicate helpers and retry loops. Static plan lint, disjoint file ownership, and retry caps keep variety low for smaller tiers. <!-- spine --> <!-- index: Entropy -->

> **Try It.** For one working week, log every delegated task before launch: parent order, first tier tried, any objective escalation, who judged the result, and whether the shipped change held in production 14 days later. <!-- spine --> Report all four "completed" counts side by side, mark missing token or survival cells `unknown`, and note which check caught your first silent defect. <!-- spine --> <!-- index: Try It -->
