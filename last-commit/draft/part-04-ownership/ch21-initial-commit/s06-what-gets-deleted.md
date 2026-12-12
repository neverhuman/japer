## What Gets Deleted {#sec-21-6}

Stronger models let you prune temporary workaround glue while keeping every lifecycle invariant intact.

### Harness Code That Better Models Make Unnecessary {#sec-21-6-1}

Separate disposable glue, such as prompt-formatting shims, brittle retry loops, and tool-call parser patches, from verification constraints. <!-- spine --> When a stronger model tier reliably emits valid schemas across a sealed suite, dropping a hand-written JSON-brace repair loop cuts entropy, latency, and upkeep tax while keeping read-only grants and protected oracles locked in place. <!-- illustrative --> Under Principle 11, fix the harness rather than patching outputs, and delete shims only after sealed evaluation confirms they stop catching faults. <!-- spine --> <!-- index: harness -->

### What the Lifecycle Keeps {#sec-21-6-2}

As workaround glue shrinks, all six lifecycle stages endure over the substrate: Intent, Planning, Execution, Verification, Integration, and Learning. <!-- spine --> Four primitives endure beside them: a contract, a protected oracle, a receipt, and one accountable human. Compilers retired manual register allocation decades ago while leaving acceptance tests and release ownership intact. Model speed shifts drafting effort, yet specification ambiguity and institutional trust remain. Table 21-2 contrasts temporary harness shims with durable invariants. <!-- E-1 E-10 --> <!-- index: Intent, Planning, Execution, Verification, Integration, Learning, substrate, contract, oracle, receipt -->

Table: Table 21-2. Conditional harness elements versus invariants the lifecycle keeps as models improve.

| Lifecycle layer           | Candidate to shrink (untested)      | Invariant the lifecycle keeps        |
| ------------------------- | ----------------------------------- | ------------------------------------ |
| Intent                    | Hand-tuned boilerplate phrasing     | Executable contract and non-goals    |
| Planning                  | Rigid micro-step hints              | Bounded work orders and ownership    |
| Execution                 | Retry and format shims              | Scoped authority, trace, and stop    |
| Verification              | Workaround lint reminders           | Protected oracle and stored receipts |
| Integration and ownership | Manual babysitting of merge steps   | Release gate, rollback, one human    |
