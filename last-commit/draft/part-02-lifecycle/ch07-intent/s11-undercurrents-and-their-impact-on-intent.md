## Undercurrents and Their Impact on Intent {#sec-7-11}

Every undercurrent writes a concrete field onto the contract while it stays in draft. Table 7-2 summarizes all six before we examine the three that bite hardest at Intent: Accountability, Security, and Economics.

Table: Table 7-2. How the six undercurrents act on Intent.

| Undercurrent | Stage pressure | Contract control |
|--------------|-------------------------------------------------|-------------------------------------------------------------|
| Accountability | Relayed chat prompts hide who owns outcomes | Name one accountable signer in the contract header |
| Security | Broad credentials turn reads and writes into attack surface | Issue a four-axis grant bound to an isolated worker identity |
| Provenance | Regenerations drop why edge rules exist | Record the originating request or ruling beside each clause |
| Observability | Brainstorming threads bury settled wording | Log the settled decision, decider, and date on the contract |
| Economics | Late ambiguity funds automated retry loops | Enforce an external spend cap only the signer can raise |
| Entropy | Ad hoc specs force fresh interpretation each run | Use one standard contract template across the repository |

### Accountability: The Person Who Signs the Contract {#sec-7-11-1}

One named signer answers for every shipped contract (Principle 8). <!-- spine --> Here "commit" holds both meanings: a signature commits an accountable owner to the business obligation before any worker commits a byte of code. Without a named owner in the header, relayed chat messages and agent edits leave nobody answering when alerts misfire. Put the signer and ownership scope on line one. <!-- index: Accountability -->

### Security: Authority Granted Is Attack Surface Granted {#sec-7-11-2}

Every granted read or external call widens attack surface, which is why W-17 replaces broad queue access with a redacted read-only snapshot and a reconciled alert sink. <!-- spine --> Passing a developer's personal token into an agent harness lets prompt-injected customer strings exfiltrate regulated data or trigger unrecoverable external actions before review runs. Bind every four-axis grant to a dedicated, short-lived worker identity isolated from unrelated services. <!-- index: Security -->

### Provenance: Where Each Requirement Came From {#sec-7-11-3}

Tag each clause with its originating request, ruling, or standing order so later regenerations never confuse a signed rule with a forgotten workaround. <!-- index: Provenance -->

### Observability: Recording Decisions and Who Made Them {#sec-7-11-4}

Record the settled wording, decider, and date directly on the contract instead of burying rulings inside chat transcripts. <!-- index: Observability -->

### Economics: The Cost of Ambiguity Found Late {#sec-7-11-5}

Ambiguity discovered after launch wastes both implementation and automated retry spend, because unattended workers keep burning tokens and tool calls chasing a bad reading until stopped (Principle 12). <!-- spine --> Attach an external spending ceiling that only the contract signer can lift, forcing a stop-and-ask pause instead of runaway retries. <!-- index: Economics -->

### Entropy: One Template for Every Contract {#sec-7-11-6}

Pinning one shared contract schema (Appendix B) stops fresh sessions from guessing where constraints end and non-goals begin (Principle 9). <!-- spine --> <!-- index: Entropy -->

> **Try It.** Take one real request from this week and write its executable contract in under 40 lines. <!-- illustrative --> Audit your deciding check against all six verification questions, classify every permission on the four authority axes, and verify your draft against `companion/w17-lab/contracts/contract-w17.yaml`. <!-- illustrative -->

<!-- index: Try It -->
