## Start Cheap: The Routing Ladder {#sec-10-5}

A *routing ladder*{.def} starts every eligible leaf at the lowest capable model tier and climbs strictly on objective check failure.

### Sizing Work to the Cheapest Capable Model {#sec-10-5-1}

Defaulting every lane to your top model wastes quota on routine changes. Admiralty's October 17, 2026 playbook defines rungs `T0` through `T4` under a simple, medium, and hard rubric [@admiralty-playbook]. <!-- R-AD-06 --> Narrow leaves start low so stronger tiers stay free for plans, hard bugs, and integration seams. Crisp boundaries buy routing leverage. <!-- index: routing ladder; routing -->

### Objective Failure as the Only Reason to Move Up {#sec-10-5-2}

Escalate one tier strictly on objective check failure, such as broken tests, type errors, or witness rejections, and never to bypass a gate [@admiralty-playbook]. <!-- R-AD-06 --> I treat tier upgrades like fab recipe overrides. You adjust parameters only after metrology logs an out-of-spec reading. Unowned or unchecked leaves go straight to a person (Figure 10-3).

### Handoffs That Let a Stronger Model Take Over {#sec-10-5-3}

Escalation wastes tokens when the next rung starts cold. Admiralty requires a lane changelog, a handoff note carrying the last failing command and output tail, and one usage line per attempt, directing escalated models to read first [@admiralty-playbook]. <!-- R-AD-16 --> Reading the failing command turns blind retries into targeted repair.

### Justifying the Top Tier in Writing {#sec-10-5-4}

Reaching the highest rung demands visible friction. Admiralty requires a written justification before tier `T4` naming why the lower tier failed, prior attempts, and the evidence path [@admiralty-playbook]. <!-- R-AD-06 S-13 --> Though enforced by standing order rather than a hard blocker, writing that line verifies lower-rung failures first [@admiralty-playbook]. <!-- R-AD-06 S-13 --> <!-- index: top-tier justification; S-13 -->

> **My Advice.** In December 2026, the strongest case for running frontier models everywhere is calendar time, since fewer retries mean fewer interrupted afternoons while teams still learn tight contracts. <!-- spine --> I still default every leaf to the cheapest capable tier and escalate strictly on failing checks. Spending top-tier tokens on routine patches starves fleet width and hides weak plans. Treat an internal 30 to 100 billion parameter coder as an experimental bracket evaluated on held-out receipts and amortized cost, not as an assumed floor. <!-- spine R-AD-06 --> <!-- index: My Advice -->
