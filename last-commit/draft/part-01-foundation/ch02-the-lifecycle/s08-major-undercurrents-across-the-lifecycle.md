## Major Undercurrents Across the Lifecycle {#sec-2-8}

Six concerns run beneath every stage and belong to none of them. <!-- spine --> An *undercurrent*{.def} is a concern that no single stage can settle, carried by one standing question that every stage must answer. A weakness that shows at several stages belongs to an undercurrent, so the place to look is the standing question nobody answered. Part IV takes up accountability, security, and provenance in depth. <!-- spine --> <!-- index: undercurrent -->

### Accountability {#sec-2-8-1}

Which person answers for this change? <!-- spine --> At Integration, a person keeps authority over release activation and the stop control. <!-- spine --> A stop control that nobody has tried is a stop control on paper, and you learn that during the incident that needs it. A worker's run ends before its change's window does, so the person who answers for the change has to be named before it ships. Count the changes that have a named person who answers for them. <!-- index: accountability; stop control -->

### Security {#sec-2-8-2}

What can this agent reach, and what can reach it? <!-- spine --> At Execution, the first half of the question is about the worker's own reach, which should be scoped to its work order and withdrawn when the order ends. The second half runs the other way: any text a worker reads, such as a comment in a file you asked it to edit, can carry instructions. Count the permissions granted against the permissions used, because the difference is reach that nobody needed. <!-- index: security -->

### Provenance {#sec-2-8-3}

Can we show where every part came from and what we may do with it? <!-- spine --> At Learning, a lesson drawn from data the team may not reuse has to be found and removed. That is possible only if the system recorded where the lesson came from. At Integration, a commit that records which worker and which session made it lets you trace a later defect to the run that wrote it. Count the changes that carry a complete origin record. <!-- index: provenance -->

### Observability {#sec-2-8-4}

Could someone else reconstruct what happened and recover it? <!-- spine --> At Execution, the trace answers it, and a trace that lets someone else resume the work records what the worker saw, what it did, and why it stopped. A trace that holds only the final change leaves the next person to guess. The two timelines, later in this chapter, carry the question past the merge. Count the incidents someone else could reconstruct from the records alone. <!-- index: observability; trace -->

### Economics: Attention, Time, Tokens, Compute, Energy {#sec-2-8-5}

What did a validated outcome cost in attention, time, tokens, compute, and energy? <!-- spine --> Attention comes first, because a person's minutes are the scarcest input. Every stage spends them, from settling intent and reviewing a plan to reading a receipt and answering for a release. Cost is counted per validated outcome rather than per attempt, so a cheap attempt that fails and is retried costs every attempt, plus the attention you spent judging each one. Count attention per validated outcome first, then time, tokens, compute, and energy. <!-- index: economics; attention -->

### Entropy {#sec-2-8-6}

How much variety did the agent have to resolve first? <!-- spine --> The question measures *entropy*{.def}, the variety an agent must resolve before it can act. <!-- spine --> Human entropy is the part that comes from habit, preference, and history. <!-- spine --> The second HTTP client from Learning, earlier in this chapter, is how entropy grows, because every worker after it must choose between the two. Planning leaves that choice out of the work order, and Execution settles it by guessing. Count the competing conventions per concern. Chapter 6 develops entropy with the substrate. <!-- index: entropy; human entropy -->
