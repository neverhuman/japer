## Agentic Engineering Skills and Activities {#sec-1-6}

Moving the bottleneck onto validation reshapes your daily craft. Each step up the inspection ladder lets one human review govern many generated changes together. <!-- index: skills; validation stack -->

### Maturity and the Engineer (Forward to Chapter 3) {#sec-1-6-1}

As automation matures, what you inspect climbs the validation stack from characters and diffs to task results, plans, checks, evaluators, and objectives. <!-- spine --> The counting chapter organizes that climb into a ladder built as a model rather than a measurement, tagging each rung as evidence or projection. <!-- spine --> We assign no rung and claim no multiplier here. Even so, the stack works immediately as a practical compass when you audit which inspection layer absorbs the largest share of your working week. <!-- index: validation stack; maturity -->

### Skills That Appreciate: Specification, Decomposition, Verification, Systems Thinking, Taste {#sec-1-6-2}

Five skills appreciate in value as each produces an inspectable artifact that steers or stops an agent. *Specification* yields a contract naming outcomes, limits, and non-goals. *Decomposition* yields a workplan split into slices small enough to check cleanly. *Verification* yields protected oracles and witnesses that judge output independently, taught beside contracts and delegation in Chapter 7. <!-- spine --> *Systems thinking* maps blast radius, shared state, and recovery paths ahead of failure. *Taste* captures the unscored constraint where automated checks miss simplicity or coherence.

Replacing hand-coded retries across distributed services makes that shift concrete. Rather than editing retry loops file by file, you author one declarative resilience policy, one fault-injection suite, and one circuit-breaker contract that govern future services automatically. <!-- index: appreciating skills; specification; decomposition; verification; systems thinking; taste; contract; workplan; oracle -->

### Skills That Depreciate {#sec-1-6-3}

Three habits stop setting your ceiling, namely hand-typing speed, boilerplate recall, and manual syntax entry. Raw code fluency still counts, since hunting a subtle concurrency race or a faulty compiler assumption emitted by a worker sends you straight back into source lines. Like a machinist moving from hand-cranked feeds to fixture design, tolerance stackups, and coordinate-measuring inspection, engineering craft outlives manual speed. Figure 1-5 stacks the five appreciating skills and their artifacts above those depreciating bottleneck skills, with the role continuum below. <!-- index: depreciating skills; hand-typing -->

![Figure 1-5. Five appreciating skills paired with inspectable artifacts above the depreciating typing bottleneck and role continuum. <!-- spine -->](../figures/ch01/fig-01-5-skills-shift.svg){#fig-1-5 alt="Vertical shift diagram in three tiers. The top tier shows five equal solid-bordered white cards titled Skills that appreciate and the artifact each produces: Specification linked to Contract, Decomposition linked to Workplan, Verification linked to Oracle and witness, Systems thinking linked to Blast radius, and Taste linked to Unscored constraint. Five upward arrows labeled Validation moves up the stack rise from a shaded dashed horizontal band titled Skills that depreciate as the bottleneck, listing hand-typing speed, boilerplate recall, and manual syntax entry, with a note that the person remains while typing stops being the fastest path. Along the bottom, a double-headed horizontal bar spans from a filled circle labeled Operators run the machine on the left to a filled square labeled Toolmakers build harness, canon, and forge on the right, centered on the tag Same accountable owner."}

### Business Responsibilities and Technical Responsibilities {#sec-1-6-4}

Daily work balances business and technical decisions meeting at the contract. Business duties cover choosing the declared class of work, pairing completion claims with required companions, and declining forecast dates that open gaps can't back. Technical duties cover enforcing the permission grant, preserving execution traces, and isolating checks outside the worker's reach. On order W-17, deciding whether a late-export warning goes out over email or wakes an on-call pager sits on the business side, while enforcing a read-only lock across the export queue remains a technical control enforced in code. <!-- index: responsibilities; permission grant; W-17 -->

### A Continuum of Roles: Operators Who Run the Machine, Toolmakers Who Build It {#sec-1-6-5}

Engineers span one continuum rather than dividing into sealed silos. *Operators* run the machine by writing contracts, reading task evidence, and triaging stalls, while *toolmakers* build and sharpen the harness, canon, and forge so future runs catch defects earlier. Both roles answer to one accountable owner. You'll often play both in the same week when repeated stalls force you to harden a template or repository check before the next run. Apply one rule before approving a new specialist title, checking whether the role owns an inspectable artifact and blocks a defect class rather than adding handoff friction without control. <!-- index: operators and toolmakers; harness; canon; forge -->
