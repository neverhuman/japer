## The Work Order {#sec-8-4}

Excerpted from Appendix B, the work order is Planning's atomic dispatch record. <!-- index: work order; stop conditions; tier --> A *work order*{.def} is the smallest unit of delegated work: one outcome, one owner, one writer per path, and one check. <!-- spine --> One outcome keeps verification honest because bundled goals let partial progress hide a broken clause. <!-- spine --> One owner names the accountable human reviewer. One writer per path bars concurrent edits to shared files, blocking drive-by cleanups that collide at merge. One check binds the leaf to an executable pass criterion. Figure 8-3 shows the blank form. <!-- spine -->

![Figure 8-3. Anatomy of a blank work order: identity, single-writer scope, verification and tier, and execution bounds.](../figures/ch08/fig-08-3-work-order-anatomy.svg){#fig-8-3 alt="Framed blank work order form excerpted from Appendix B organized into four groups: identity, single-writer scope, verification and tier, and execution bounds, above a note that static lint validates structure prior to execution."}

<!-- spine -->

Complete work orders bound runtime motion under Principles 4 and 5. <!-- spine --> Declare typed read inputs, expected output artifacts, a token ceiling on the starting context capsule, and explicit stop conditions tied to the parent contract's four-axis authority grant so the worker halts cleanly rather than improvising past its permissions.

Size every leaf to the cheapest tier whose check reliably catches errors (Principle 3). <!-- spine --> Pure transforms behind pinned schemas and deterministic test suites belong on the small tier, while interacting state machines or failure recovery warrant starting higher with a one-line written rationale. That written rationale stops silent tier creep and flags oversized leaves that split cleanly into simpler work.
