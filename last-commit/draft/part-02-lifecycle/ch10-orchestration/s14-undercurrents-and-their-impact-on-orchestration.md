## How Accountability, Observability, and Economics Govern the Fleet {#sec-10-14}

All six standing undercurrents shape a running fleet, with Accountability, Observability, and Economics biting hardest at orchestration scale (Table 10-4). <!-- spine -->

Table: Table 10-4. How the six standing undercurrents govern fleet orchestration.

| Undercurrent | Fleet pressure | Primary control |
| ---------------- | ---------------------------------------- | ---------------------------------------- |
| Accountability | Diffused ownership across parallel lanes | One named fleet owner and pause switch |
| Security | Multiplied tokens and cross-lane reach | Scoped per-run credentials and guards |
| Provenance | Silent fallback across hosted tiers | Log requested and observed served models |
| Observability | Schema drift and partial cohorts | Immutable event ledger and warnings |
| Economics | Cheap tokens hiding rework and triage | Cost per validated outcome, unknown real |
| Entropy | Overlapping paths and retry thrash | One writer per path and static plan lint |

**Accountability** keeps concurrency from diluting ownership. When teams treat the controller as shared plumbing, nobody halts a noisy shift before weak diffs flood verification. Assign one Owner to hold routing policy, spend caps, cohort freezes, and the global stop switch so every escalation and decline traces cleanly to named authority. <!-- spine --> <!-- index: Accountability -->

**Observability** makes the immutable event ledger the fleet's memory across restarts and schema edits. As the `05:00Z` collector jump on October 18, 2026 showed, unversioned metric changes mimic fleet breakthroughs unless schema tags and dictionary warnings travel with every report [@admiralty-history-readme; @admiralty-metric-dictionary]. <!-- R-AD-07 R-AD-17 --> Keep raw traces queryable so any analyst can recompute your count independently. <!-- index: Observability -->

**Economics** turns on durable yield rather than token discounts. Combine model spend, gate compute, calendar time, and human triage against 14-day validated outcomes, printing `unknown` wherever telemetry drops out [@admiralty-economics]. <!-- R-AD-12 spine --> I judge routing ladders by whether wider lane capacity holds alongside verification quality and production survival. <!-- spine --> <!-- index: Economics -->

> **Try It.** For one working week, log every delegated task before launch: parent order, first tier tried, any objective escalation, who judged the result, and whether the shipped change held in production 14 days later. <!-- spine --> Report all four "completed" counts side by side, mark missing token or survival cells `unknown`, and note which check caught your first silent defect. <!-- spine --> <!-- index: Try It -->
