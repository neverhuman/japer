## Progressive Delivery for Agent-Made Changes {#sec-12-9}

Pre-release checks test finite scenarios while live traffic brings real timing and partner quirks, so widen traffic in bounded rings guarded by fail-closed holds.

### Small Exposure First {#sec-12-9-1}

*Progressive delivery*{.def} exposes a release incrementally across bounded user subsets with automatic holds when guardrails trip. James Governor coined the term on August 6, 2018, building on staged rollouts and canaries [@governor2018; @humble2010, 263]. <!-- L-83 L-82 --> Like piloting a new wafer-fab recipe on one cassette before full-line release, advance from shadow runs to a small live slice exercising the edited code. Low-volume batch jobs lack traffic for a 1% slice (1 of 100 requests), so rely on pilot tenants, shadow replays, and longer windows. <!-- illustrative --> <!-- index: progressive delivery; Governor, James; blast radius -->

### Automatic Holds {#sec-12-9-2}

Manual dashboard watching breaks once fleets ship concurrent rollouts. Pin stop thresholds before activation for error rate, tail latency, invariant breaches such as duplicate alerts, and telemetry loss. Holds fail closed so missing metrics freeze traffic rather than passing as zero errors. If a rate-limiter patch hits 5% of traffic (1 of 20 shards) and heartbeats drop for three minutes, hold at 5% instead of advancing to 100% (all 20 of 20 shards). <!-- illustrative --> Automation halts within seconds, while named humans approve each expansion step. <!-- index: automatic hold -->
