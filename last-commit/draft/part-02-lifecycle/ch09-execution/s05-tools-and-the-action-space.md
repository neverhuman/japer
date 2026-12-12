## Tools and the Action Space {#sec-9-5}

Every tool you expose expands two edges at once: what the worker can finish and the worst call it can fire. <!-- spine -->

### Fewer, Sharper Tools {#sec-9-5-1}

A worker's *action space*{.def} is the bounded set of callable tools, argument shapes, and reachable host or network surfaces exposed during one run. Fifty binaries on a shell path cost humans nothing, yet fifty JSON tool schemas tax every turn's prefix and widen what hooks must audit. <!-- illustrative --> Wrap a typed `run_unit_suite` helper returning exit code, counts, and a clipped tail instead of exposing unrestricted shell. SWE-agent's interface work states the design rule plainly: "Actions should be simple and easy to understand for agents" [@yang2024-sweagent]. <!-- X-18 --> <!-- index: action space; tools; agent-computer interface; SWE-agent; Yang, John -->

### Protocols and Connectors {#sec-9-5-2}

A protocol sets the call contract while a connector binds one runtime. Admiralty ships probe-based adapters for provider CLIs plus an offline fake agent [@admiralty-harness; @admiralty-release-status]. <!-- R-AD-03 R-AD-22 --> Outside harnesses split by scope: SWE-agent and OpenHands run single workers, whereas Gas Town (launched January 1, 2026) targets multi-agent fleet workspaces [@yang2024-sweagent; @wang2024-openhands; @yegge2026-gastown]. <!-- X-18 --> Adapters alone never certify observed provider identity or native fleet qualification (GAP-05). <!-- R-AD-22 GAP-05 --> <!-- index: protocols; connectors; OpenHands; Gas Town; provider identity -->

### Computer Use as a Last Resort {#sec-9-5-3}

Screen control expands the action space to raw pixels and clicks. Introduced by October 2024, "computer use" means acting "by looking at a screen, moving a cursor, clicking buttons, and typing text" [@anthropic2024]. <!-- L-64 --> Reserve it strictly for legacy software with no CLI or API, isolate the session, and tag every trace. <!-- L-64 --> <!-- index: computer use -->
