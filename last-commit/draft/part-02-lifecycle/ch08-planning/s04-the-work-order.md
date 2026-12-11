## The Work Order {#sec-8-4}

Every stage leaves an inspectable artifact. Excerpted from Appendix B, the work order is Planning's atomic record before dispatch. <!-- index: work order; stop conditions; tier -->

### One Outcome, One Owner, One Writer per Path, One Check {#sec-8-4-1}

A *work order*{.def} means the smallest unit of delegated work: one outcome, one owner, one writer per path, and one check. <!-- spine --> One outcome keeps verification honest because two bundled goals allow a partial success to disguise a broken requirement. <!-- spine --> One owner names one human role to accept or return the leaf. One writer per path bars concurrent edits to shared files. That blocks stray typo cleanup next door, because separate chore leaves prevent merge collisions. One check pairs the upfront guide with an executable sensor afterward. Figure 8-3 shows the blank form. <!-- spine -->

![Figure 8-3. Anatomy of a blank work order: identity, single-writer scope, verification and tier, and execution bounds.](../figures/ch08/fig-08-3-work-order-anatomy.svg){#fig-8-3 alt="Framed blank work order form labeled as an excerpt of the Appendix B template, organized into four bracketed groups with distinct shape markers and no filled values. The identity group marked with an open square lists order ID, parent contract line, single outcome sentence, and owner role. The single-writer scope group marked with a solid circle lists read paths, owned write paths, a hatched forbidden paths row, and upstream dependency IDs. The verification and tier group marked with a solid diamond lists executable check command, base-failing check flag, starting tier across frontier, mid, small, or your own, and written tier rationale. The execution bounds group marked with an open triangle lists inputs, outputs, context capsule token cap, and stop conditions, above a footer noting that static lint checks structure before execution begins."}

<!-- spine -->

### Inputs, Outputs, Stop Conditions {#sec-8-4-2}

Complete work orders bound runtime motion under Principle 4 and Principle 5. <!-- spine --> Declare typed read inputs, expected output artifacts, and a firm token cap on the context capsule, the focused input packet delivered when the worker starts. Bind explicit stop conditions to the parent contract's signed authority grant so the worker halts cleanly instead of improvising beyond its permissions. Picture a webhook HMAC-signature verifier. It owns one middleware file and its unit test, reads the header schema, emits verified claims, and halts if the key-rotation store lacks a stub. A clinical-trial CSV validator shares that layout.

### Sizing a Leaf to a Tier {#sec-8-4-3}

Good sizing aligns context footprint, specification ambiguity, and blast radius with the cheapest tier whose check reliably exposes errors under Principle 3. <!-- spine --> Pure transformations backed by fixed schemas, tiny directories, and deterministic assertions belong squarely on the small tier. Leaves reconciling interacting state machines, tricky error recovery, or cross-module plumbing warrant starting a tier higher. Whenever a leaf begins above the small tier, require a one-line written rationale explaining what blocks the cheaper lane. Those short notes halt silent tier creep and flag bloated orders that still split cleanly into simpler pieces.
