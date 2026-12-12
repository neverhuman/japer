## Six Undercurrents Across the Control Loop {#sec-2-8}

Six cross-cutting concerns run beneath every stage and belong to none of them. <!-- spine --> An *undercurrent*{.def} is a concern that no single stage can settle, governed by one standing question answered across every stage. Table 2-3 summarizes all six questions and operational counts, while the paragraphs below focus on the three that bite hardest across stage boundaries: Accountability, Economics, and Entropy. Part IV examines Accountability, Security, and Provenance in depth. <!-- spine --> <!-- index: undercurrent -->

Table: Table 2-3. Six lifecycle undercurrents, their standing questions, and what to count.

| Undercurrent | Standing question | Operational count |
| -------------- | ---------------------------------------------------------- | ------------------------------------------------ |
| Accountability | Which person answers for this change? | Changes with one named accountable owner |
| Security | What can this agent reach, and what can reach it? | Permissions granted versus permissions used |
| Provenance | Where did every part come from, and what may we do with it? | Changes carrying a complete origin record |
| Observability | Could someone else reconstruct and recover what happened? | Incidents reconstructed from records alone |
| Economics | What did a validated outcome cost across all inputs? | Attention hours per validated outcome first |
| Entropy | How much variety did the agent have to resolve first? | Competing conventions per concern |

**Accountability** bites at the gap between fast execution and slow consequence. An agent finishes in seconds while the observation window runs for days, so every merge names one accountable human owner holding live release activation and stop controls. <!-- spine --> A stop switch nobody has tested is a paper control. Track the share of shipped changes tied to a single accountable owner who can pull the release back. <!-- index: accountability; stop control -->

**Economics** bites because human attention is the control loop's scarcest resource, spent from clarifying clauses to triaging stops and verifying receipts. Always price cost per validated outcome rather than per attempt: a cheap failing run that triggers three retries and a senior review costs more than a pricier first-pass success. Log human attention hours first, recording elapsed time, tokens, compute, and energy beside them. <!-- index: economics; attention -->

**Entropy** bites across every stage whenever undocumented conventions force fresh workers to guess. *Entropy*{.def} is the variety an agent must resolve before it can act, and human entropy is the part arising from habit, preference, and history. <!-- spine --> Leaving two competing HTTP clients active in one service taxes every future plan and review. Count competing conventions per concern and enforce one standard inside the codebase (Chapter 6). <!-- index: entropy; human entropy -->

**Security, Provenance, and Observability** enforce the remaining three boundary guarantees across every loop. Scope each worker's credentials strictly to its work order, revoke them on exit, and assume any untrusted text read as data can carry injected instructions, auditing permissions granted against permissions used. Record worker identity, session ID, and input lineage on every commit and kept lesson so disputed dependencies or tainted training snippets can be traced and purged cleanly. Finally, log what the worker saw, ran, and stopped on against the running release digest so an on-call engineer can reconstruct and recover any incident from records alone. <!-- index: security; provenance; observability; trace -->
