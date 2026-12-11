## Progressive Delivery for Agent-Made Changes {#sec-12-9}

Protected oracles test finite scenarios while live traffic brings surprises, so you widen exposure in small rings guarded by fail-closed stops.

### Small Exposure First {#sec-12-9-1}

*Progressive delivery*{.def} exposes a deployed release incrementally to bounded subsets of users or traffic with automatic holds that pause widening when guardrail signals degrade. James Governor coined the term on August 6, 2018, though staged rollout, feature flags, and canary releases predate the name [@governor2018; @humble2010, 263]. <!-- L-83 L-82 --> Extending that discipline to agent-made changes replaces human rollout intuition with fail-closed telemetry holds. Order exposure rings from internal or shadow runs through a small live slice and wider cohort to full fleet, ensuring your first slice executes the edited code. Low-volume batch jobs and single-tenant installs lack traffic for a 1% slice (1 of 100 requests), so use pilot tenants, shadow checks, and longer windows. <!-- illustrative --> <!-- index: progressive delivery; Governor, James; blast radius -->

### Automatic Holds {#sec-12-9-2}

Manual dashboard watching breaks once agents ship multiple rollouts concurrently. Record stop rules before activation for error rates, tail latency, invariant breaches like duplicate writes, and telemetry loss. Holds fail closed, so missing telemetry pauses expansion instead of passing as zero errors. When an agent renames a metric label mid-change, alerts go silent. Suppose a rate-limiter update reaches 5% of non-billing traffic (1 of 20 shards) and heartbeats vanish for three minutes. <!-- illustrative --> Your hold freezes at 5% instead of advancing to 100% (all 20 of 20 shards). <!-- illustrative --> Automation triggers holds within seconds, while named humans approve each promotion. Silence one monitored metric during a staging rollout to test your pipeline directly. If the deployer widens traffic anyway, it's failing open. <!-- index: automatic hold -->
