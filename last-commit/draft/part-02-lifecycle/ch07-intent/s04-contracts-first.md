## Contracts First {#sec-7-4}

Binding every clause of intent to its verifying check turns a wish list into an enforceable contract.

### Contract Equals Intent Plus Check {#sec-7-4-1}

Write the *contract*{.def} so a stranger can check the outcomes, constraints, non-goals, delegated authority, and how each clause will be verified. <!-- spine --> Intent without a check is a wish. <!-- index: contract -->

Bertrand Meyer's Design by Contract defined "the relationship between the client (the caller) and the supplier (the called routine)" [@meyer1992, 42] using assertions embedded inside source files. When an agent regenerates source files on demand, embedded assertions regenerate with them, so deciding checks must live outside the worker's write path.

Figure 7-2 lays out W-17's contract on one page, pairing each clause with its check and custodian. Alongside the tuple definition and read-only queue rule, every forecasting obligation carries its lead-time, prediction-time input, false-alert cost, and temporal-split gates under product-owner custody.

![Figure 7-2. Constructed contract W-17 on one page, pairing each clause with its check and custodian.](../figures/ch07/fig-07-2-contract-w17.svg){#fig-7-2 alt="A one-page contract in a frame labeled the Lab, constructed, titled contract W-17 and signed by the product owner. A three-column table pairs each line with its check and custodian across Outcomes, Constraints, Non-goals, Authority grant, and Stop-and-ask triggers, with deciding checks held by the product owner outside worker write access."}

### Interfaces, Invariants, and Budgets {#sec-7-4-2}

Interfaces, invariants, and budgets let checks judge behavior without reading implementation internals (Principle 2). <!-- spine --> Enforce spending caps outside the worker's retry loop (Principle 12), because failing runs burn tokens automatically until an external cutoff trips. <!-- spine --> On W-17, the contract pairs duplicate-warning prevention, strict causal prediction-time inputs, a false-alert ceiling, unchanged CSV bytes, and a hard spend cap. <!-- index: invariant -->

### Acceptance Examples a Customer Would Recognize {#sec-7-4-3}

An *acceptance example*{.def} is a concrete case, framed in customer terms, that a submission must pass for a clause to count as met. Anchor meaning in a compact set of cases the signer inspects by eye, written in exports, deadlines, and warning lead times rather than internal function calls. Worker-generated examples steer local coding only. <!-- index: acceptance example -->

### The Contract as the Unit of Change {#sec-7-4-4}

Because regeneration rewrites source files freely, move a clause and its verifying check in the same commit. Changing intent voids prior acceptance and requires a fresh signature, and every downstream workplan flows from that signed revision.
