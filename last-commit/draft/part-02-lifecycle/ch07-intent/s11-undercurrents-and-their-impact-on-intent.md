## How Accountability, Security, and Economics Govern the Setpoint {#sec-7-11}

Every undercurrent writes a concrete field onto the contract while it is still in draft. Table 7-2 summarizes all six controls before turning to the three undercurrents that bite hardest at Intent: Accountability, Security, and Economics.

Table: Table 7-2. How the six undercurrents act on Intent.

| Undercurrent | Stage pressure | Contract control |
|--------------|-------------------------------------------------|-------------------------------------------------------------|
| Accountability | Relayed chat prompts hide who owns outcomes | Name one accountable signer in the contract header |
| Security | Broad credentials turn reads and writes into attack surface | Issue a four-axis grant bound to an isolated worker identity |
| Provenance | Regenerations drop why edge rules exist | Record the originating request or ruling beside each clause |
| Observability | Brainstorming threads bury settled wording | Log the settled decision, decider, and date on the contract |
| Economics | Late ambiguity funds automated retry loops | Enforce an external spend cap only the signer can raise |
| Entropy | Ad hoc specs force fresh interpretation each run | Use one standard contract template across the repository |

**Accountability** pins ownership to a named human before code moves (Principle 8). <!-- spine --> Here "commit" holds both meanings: a signature commits an accountable owner to the business obligation before any worker commits a byte of code. Without a named signer in the header, relayed chat messages and agent edits leave nobody answering when alerts misfire. Put the signer and ownership scope on line one. <!-- index: Accountability -->

**Security** treats every granted read or external call as live attack surface. That is why W-17 replaces broad queue access with a redacted read-only snapshot and a reconciled alert sink. <!-- spine --> Passing a developer's personal token into an agent harness lets prompt-injected customer strings exfiltrate regulated data or trigger unrecoverable actions before review runs. Bind every four-axis grant to a dedicated, short-lived worker identity isolated from unrelated services. <!-- index: Security -->

**Economics** prices ambiguity discovered after launch. Once an unattended run starts on an unsettled reading, automated retry loops burn tokens and tool calls chasing a broken target until an external cap trips (Principle 12). <!-- spine --> Attach an external spending ceiling that only the contract signer can lift, turning runaway retries into a bounded stop-and-ask pause. <!-- index: Economics -->

> **Try It.** Take one real request from this week and write its executable contract in under 40 lines. <!-- illustrative --> Audit your deciding check against all six verification questions, classify every permission on the four authority axes, and compare your draft against `companion/w17-lab/contracts/contract-w17.yaml`. <!-- illustrative -->

<!-- index: Try It -->
