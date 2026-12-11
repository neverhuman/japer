## What Gets Deleted {#sec-21-6}

Stronger models let you prune temporary workaround glue while keeping every lifecycle invariant intact.

### Harness Code That Better Models Make Unnecessary {#sec-21-6-1}

Zero verified harness deletions sit in the ledger today, so every candidate removal stays conditional and untested [EXPERIMENT NOT RUN]. <!-- spine --> Separate disposable glue, such as prompt-formatting shims, brittle retry loops, and tool-call parser patches, from verification constraints. Suppose a stronger model tier reliably outputs valid schemas across a sealed suite. Dropping a hand-written JSON-brace repair loop makes sense after that paired check passes, while the read-only permission boundary and protected oracle stay active. <!-- illustrative --> Stale shims add entropy, latency, and upkeep tax, and they can choke more capable tiers. Under Principle 11, fix the harness instead of patching the output, and delete glue only after sealed evaluation confirms it stops catching faults. <!-- spine --> <!-- index: harness -->

### What the Lifecycle Keeps {#sec-21-6-2}

As workaround glue shrinks, all six lifecycle stages endure over the substrate, namely Intent, Planning, Execution, Verification, Integration, and Learning. <!-- spine --> Four primitives endure beside them, covering a contract, a protected oracle, a receipt, and one accountable human. Compilers retired manual register allocation decades ago while leaving acceptance tests and release ownership untouched. Model fluency changes drafting speed, yet specification ambiguity and institutional trust stay put. Zero protocols or pilots in E-1 through E-10 retire those invariants [EXPERIMENT NOT RUN]. <!-- E-1 E-10 --> Table 21-2 sets out this teaching contrast, claiming zero observed deletions. <!-- index: Intent, Planning, Execution, Verification, Integration, Learning, substrate, contract, oracle, receipt -->

Table: Table 21-2. Conditional harness elements versus invariants the lifecycle keeps as models improve.

| Lifecycle layer           | Candidate to shrink (untested)      | Invariant the lifecycle keeps        |
| ------------------------- | ----------------------------------- | ------------------------------------ |
| Intent                    | Hand-tuned boilerplate phrasing     | Executable contract and non-goals    |
| Planning                  | Rigid micro-step hints              | Bounded work orders and ownership    |
| Execution                 | Retry and format shims              | Scoped authority, trace, and stop    |
| Verification              | Workaround lint reminders           | Protected oracle and stored receipts |
| Integration and ownership | Manual babysitting of merge steps   | Release gate, rollback, one human    |
