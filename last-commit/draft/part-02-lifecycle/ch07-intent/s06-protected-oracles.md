## Protected Oracles {#sec-7-6}

Hiding a test does not make it trustworthy on its own, and exposing a test does not automatically make it worthless. Judge every check across six separate verification questions rather than treating secrecy as a synonym for authority.

### Visible Checks and Hidden Checks {#sec-7-6-1}

An *oracle*{.def} is whatever decides whether an outcome meets the contract [traced to William Howden in 1978 by @barr2015, 510; see also @howden1978]. <!-- spine --> A *protected oracle*{.def} is held outside the worker's write path and, for holdout acceptance cases, outside its read path. <!-- spine --> Martin Fowler noted long ago that tests "are always going to be incomplete" [@fowler2004], and rapid agent retry loops amplify overfitting whenever exposed fixtures act as the sole judge.

Yet hiddenness alone never certifies correctness. A visible, immutable property test can give stronger evidence than a hidden test that encodes the wrong business rule, and production can stay quiet only because the edge case never fired yet. Evaluate every check, visible or hidden, on six independent dimensions:

1. **Validates the actual requirement.** Does the check measure the real customer obligation rather than a convenient internal proxy?
2. **Immutable to the worker.** Can the executing agent modify, suppress, or weaken the judge or its expected answers?
3. **Executed on the target artifact.** Did the check run against the exact candidate build rather than a stale branch or mock?
4. **Behavior coverage.** Which inputs, time zones, fault paths, and edge transitions does the check exercise?
5. **Optimization exposure.** Has iterative agent feedback turned this fixture into an overfitting target, or do fresh unseen cases backstop it?
6. **Environment fidelity.** Do the test clocks, queues, credentials, and temporal splits match real production conditions?

Visible immutable property tests score high on immutability and coverage while guiding fast local loops. Withheld temporal holdouts close the optimization-exposure gap. Chapter 11 applies this exact six-question model across the full verification gate. <!-- index: oracle; protected oracle -->

### Three Ways Protection Fails {#sec-7-6-2}

Oracle custody still breaks along three concrete seams mapped in Figure 7-3: the worker can read holdout cases, can edit expected results, or authored the checks inside its own session. Closing read access alone fails if the worker drafted the tests first and baked its own misreading into them. Audit read isolation, write isolation, and independent authorship separately.

![Figure 7-3. Three ways a protected oracle stops being protected: the worker can read it, can edit it, or wrote it.](../figures/ch07/fig-07-3-three-ways-protection-fails.svg){#fig-7-3 alt="Three panels side by side labeled the worker can read it, the worker can edit it, and the worker wrote it, each pairing the breach path with its closing boundary: read isolation, write isolation, and independent authorship."}

### Who Holds the Oracle {#sec-7-6-3}

Keep every contract clause public while withholding holdout inputs, adapting Meyer's rule against hidden requirements [@meyer1992, 41–42]. Custody belongs to the signer or an independent delegate, never the executing worker (Principle 7). <!-- spine --> I hold that the evaluator is the hard part: building checks that satisfy all six questions above takes deeper judgment than generating candidate code. <!-- spine -->

### Refreshing an Oracle That Has Leaked {#sec-7-6-4}

Treat a leaked holdout case as routine hygiene. Demote the leaked case into the visible suite, add a fresh holdout case covering the same clause, and log the swap on the contract. When a hidden case itself holds a bug, amend the case openly, re-sign, and rerun affected candidates.

> **Asset Note.** A signed contract and its independent checks are the first pieces of the generator your firm owns. A strong property check or holdout case that catches one bad change protects every future regeneration until requirements shift, compounding alongside the workplans, receipts, and eval suites added in later stages.

<!-- index: Asset Note -->
