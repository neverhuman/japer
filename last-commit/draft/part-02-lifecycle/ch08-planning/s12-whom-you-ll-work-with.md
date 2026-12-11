## Whom You'll Work With {#sec-8-12}

Planning turns signed intent into dispatchable leaves between upstream deciders and downstream executors. On a two-person team one engineer wears every hat, yet separate recorded decisions preserve accountability. <!-- spine --> <!-- index: contract owner; architect; fleet operator; integrator -->

### Upstream: Contract Owners, Architects {#sec-8-12-1}

Two upstream roles anchor plan validity before any leaf queues for execution. <!-- spine --> The contract owner resolves blocking questions, approves narrowed scope, and signs every authority-grant change. The architect reviews cross-leaf seams against repository canon and lasting invariants. Splitting those two approvals keeps delivery pressure from turning a quiet scope cut into an unreviewed architectural exception. Route any mid-plan cross-service rate-limit conflict upstream to the contract owner instead of inventing a silent retry cap.

### Downstream: Fleet Operators, Workers, Integrators {#sec-8-12-2}

Three downstream roles run the approved graph and protect its boundaries end to end. <!-- spine --> The fleet operator controls queue admission, concurrency caps, and tier routing rules. Each worker finishes one bounded work order without altering sibling contracts. The integrator runs integration orders, guards merge order, and returns cross-leaf seam defects upstream to Planning, mirroring how a pipeline scheduler and consumer analyst split responsibilities. Separating admission from integration stops backlog pressure from waving failing seams past the gate.
