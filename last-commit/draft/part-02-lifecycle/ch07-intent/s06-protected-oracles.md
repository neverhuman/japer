## Protected Oracles {#sec-7-6}

Hiding a test does not make it trustworthy on its own, and exposing a test does not make it worthless. Judge every check across the **six verification questions** rather than treating secrecy as a synonym for authority.

An *oracle*{.def} is whatever decides whether an outcome meets the contract [traced to William Howden in 1978 by @barr2015, 510; see also @howden1978]. <!-- spine --> A *protected oracle*{.def} lives outside the worker's write path and, for holdout acceptance cases, outside its read path. <!-- spine --> Martin Fowler noted long ago that tests "are always going to be incomplete" [@fowler2004], and rapid agent retry loops amplify overfitting whenever exposed fixtures act as the sole judge.

Yet hiddenness alone never certifies correctness. A visible, immutable property test delivers stronger evidence than a hidden test encoding the wrong business rule, and production can stay quiet only because an edge case has not fired yet. Evaluate every check, visible or hidden, against these six verification questions:

1. **Validates the actual requirement.** Does the check measure the real customer obligation rather than an internal proxy?
2. **Immutable to the worker.** Can the executing agent modify, suppress, or weaken the judge or its expected answers?
3. **Executed on the target artifact.** Did the check run against the exact candidate build rather than a stale branch or mock?
4. **Behavior coverage.** Which inputs, time zones, fault paths, and edge transitions does the check exercise?
5. **Optimization exposure.** Has iterative agent feedback turned this fixture into an overfitting target, or do unseen cases backstop it?
6. **Environment fidelity.** Do the test clocks, queues, credentials, and temporal splits match real production conditions?

Visible immutable property tests score high on immutability and coverage while guiding fast local loops. Withheld temporal holdouts close the optimization-exposure gap. Chapter 11 applies these exact six verification questions across the full verification gate. <!-- index: oracle; protected oracle -->

Oracle custody still breaks along three concrete seams (Figure 7-3): the worker can read holdout cases, edit expected results, or author the checks inside its own session. Closing read access alone fails if the worker drafted the tests first and baked its own misreading into them. Audit read isolation, write isolation, and independent authorship separately.

![Figure 7-3. Three ways a protected oracle stops being protected: the worker can read it, can edit it, or wrote it.](../figures/ch07/fig-07-3-three-ways-protection-fails.svg){#fig-7-3 alt="Three panels side by side labeled the worker can read it, the worker can edit it, and the worker wrote it, each pairing the breach path with its closing boundary: read isolation, write isolation, and independent authorship."}

Keep every contract clause public while withholding holdout inputs, adapting Meyer's rule against hidden requirements [@meyer1992, 41–42]. Custody belongs to the signer or an independent delegate, never the executing worker (Principle 7). <!-- spine --> I hold that the evaluator is the hard part: building checks that satisfy all six verification questions takes deeper judgment than generating candidate code. <!-- spine --> Treat a leaked holdout case as routine hygiene. Demote the leaked case into the visible suite, add a fresh holdout case covering the same clause, and log the swap on the contract. When a hidden case holds a bug, amend it openly, re-sign, and rerun affected candidates.

> **Asset Note.** A signed contract and its independent checks are the first pieces of the generator your firm owns. A strong property check or holdout case that catches one bad change protects every future regeneration until requirements shift, compounding alongside the workplans, receipts, and eval suites added in later stages.

<!-- index: Asset Note -->
