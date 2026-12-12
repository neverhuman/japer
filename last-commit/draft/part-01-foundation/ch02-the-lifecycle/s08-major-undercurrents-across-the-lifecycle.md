## Major Undercurrents Across the Lifecycle {#sec-2-8}

Six concerns run beneath every stage and belong to none of them. <!-- spine --> An *undercurrent*{.def} is a concern that no single stage can settle, carried by one standing question that every stage must answer. Table 2-2 summarizes all six standing questions and measures, while the sections below focus deepest on the three that bite hardest across stage boundaries: Accountability, Economics, and Entropy. Part IV treats accountability, security, and provenance in depth. <!-- spine --> <!-- index: undercurrent -->

Table: Table 2-2. Six lifecycle undercurrents, their standing questions, and what to count.

| Undercurrent | Standing question | Operational count |
| -------------- | ---------------------------------------------------------- | ------------------------------------------------ |
| Accountability | Which person answers for this change? | Changes with one named accountable owner |
| Security | What can this agent reach, and what can reach it? | Permissions granted versus permissions used |
| Provenance | Where did every part come from, and what may we do with it? | Changes carrying a complete origin record |
| Observability | Could someone else reconstruct and recover what happened? | Incidents reconstructed from records alone |
| Economics | What did a validated outcome cost across all inputs? | Attention hours per validated outcome first |
| Entropy | How much variety did the agent have to resolve first? | Competing conventions per concern |

### Accountability {#sec-2-8-1}

Which person answers for this change? <!-- spine --> Accountability bites hardest at the boundary between fast execution and slow consequence. An agent finishes in seconds while the observation window runs for days. Name the accountable owner before merge, and verify that they hold live release activation and stop controls. <!-- spine --> A stop switch nobody has tested is a paper control. Track the share of shipped changes tied to a single accountable owner who can pull the release back. <!-- index: accountability; stop control -->

### Security {#sec-2-8-2}

What can this agent reach, and what can reach it? <!-- spine --> Scope each worker's credentials strictly to its work order, withdraw them at exit, and assume any untrusted text the worker reads can carry injected instructions. Audit permissions granted against permissions used, since every unused privilege widens blast radius without adding output. <!-- index: security -->

### Provenance {#sec-2-8-3}

Can we show where every part came from and what we may do with it? <!-- spine --> Record worker identity, session ID, and input lineage on every commit and kept lesson so any tainted training snippet or disputed dependency can be traced and purged cleanly. <!-- index: provenance -->

### Observability {#sec-2-8-4}

Could someone else reconstruct what happened and recover it? <!-- spine --> A usable trace records what the worker saw, what it ran, and why it stopped, linking that history to the running release digest covered in the next section so an on-call engineer never guesses from a diff alone. <!-- index: observability; trace -->

### Economics: Attention, Time, Tokens, Compute, Energy {#sec-2-8-5}

What did a validated outcome cost in attention, time, tokens, compute, and energy? <!-- spine --> Economics bites because human attention is your scarcest constraint, spent at every station from settling ambiguous clauses to triaging stops and verifying receipts. Always price cost per validated outcome rather than per attempt, because a cheap failing run that forces three retries and a senior review costs more than a pricier first-pass success. Log attention hours first, with time, tokens, compute, and energy recorded beside them. <!-- index: economics; attention -->

### Entropy {#sec-2-8-6}

How much variety did the agent have to resolve first? <!-- spine --> *Entropy*{.def} is the variety an agent must resolve before it can act, and human entropy is the part arising from habit, preference, and history. <!-- spine --> Entropy bites across every stage because each undocumented convention forces fresh workers to guess, multiplying planning ambiguities and review rejections. Remember the second HTTP client from Learning: leaving both clients active turns a local preference into a permanent tax on every future run. Count competing conventions per concern and enforce one standard in the codebase (Chapter 6). <!-- index: entropy; human entropy -->
