## Whom You'll Work With {#sec-6-12}

Standardizing a codebase reshapes daily work for the teams choosing stacks upstream and for every worker or reviewer downstream.

### Upstream: Language and Framework Owners, Architects, Security {#sec-6-12-1}

Language and framework owners steward the approved profile, dependency upgrades, and deprecation removals across repositories. Architects hold core interface boundaries cutting across services, while security owns dependency policy and secret checks. With human readers alone, one team's odd library stayed local. Across a fleet, every downstream worker re-resolves that upstream choice on every touching order, turning local taste into organization-wide retry cost across teams.

### Downstream: Every Planner, Worker, and Verifier That Reads the Repository {#sec-6-12-2}

Maps govern work decomposition as tightly as coding. Planners slice orders along owner-map seams, workers run lanes from the test map, and verifiers inspect recorded receipts before merge. Splitting one order across two owners hands a worker conflicting merge reviews, stalled check lanes, and split accountability when a change breaks downstream services, so clean owner boundaries shape clean plans.
