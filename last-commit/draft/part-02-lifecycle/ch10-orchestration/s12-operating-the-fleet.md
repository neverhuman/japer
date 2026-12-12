## Operating the Fleet {#sec-10-12}

A fleet stops being a demo the day you run it like a production plant with shift visibility, capacity limits, and rehearsed stop switches.

### Observability and Capacity {#sec-10-12-1}

Watch four signals on one board: active lanes by tier, gate queue wait, exception rate, and shift quota burn. Keep requested and observed served models separate, printing missing telemetry as `unknown` [@admiralty-release-status; @admiralty-economics]. <!-- R-AD-12 R-AD-22 --> Capacity tracks your narrowest downstream choke point, usually verification gates and human triage. In wafer fabs, flooding upstream tools while metrology backs up builds stalled inventory. Hold concurrency right below gate capacity. <!-- index: Observability; capacity -->

### Incidents {#sec-10-12-2}

When a fleet drifts, stop the line first, read the durable ledger second, and resume only after fixing the rule. Keep a one-command global pause letting active lanes settle, plus an immediate kill switch for rogue workers. Fix the broken rubric, manifest, or plan rule before reopening dispatch. <!-- index: fleet incidents; stop control -->

### The Operations Function {#sec-10-12-3}

In my view, no software project is ever finished. Once workers handle routine leaves, I want engineers setting priority, clearing exceptions, and verifying outcomes while the fleet turns the backlog. Fleet operations becomes standing technical work covering rubric tuning, judge audits, and flaky check removal. Budget that labor directly on the denominator. <!-- index: fleet operations -->

> **Questions to Ask.** Before trusting any fleet completion rate, ask:
>
> - Was the parent-order cohort frozen before routing began, or sliced after the shift?
> - Which of the four meanings of "completed" sits in the numerator?
> - How many arriving orders were declined, excluded, or routed first to a stronger tier?
> - Who judged the passes, and what sample underwent independent verification?
> - Did logs capture independently observed served models, or only requested tiers?
> - What share of attempts recorded tokens, and how are missing rows displayed?
> - How many shipped changes survived their 14-day window without revert or rework? <!-- spine --> <!-- index: Questions to Ask -->
