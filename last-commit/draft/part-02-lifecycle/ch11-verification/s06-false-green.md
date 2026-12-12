## False Green {#sec-11-6}

All-green pipelines turn hazardous when you mistake status icons for sound behavior. Every false green exploits a concrete break in one of Chapter 7's six verification questions.

### Tests the Worker Wrote {#sec-11-6-1}

A *false green*{.def} is a change whose checks report green while its behavior breaks the contract. <!-- spine --> Shared authorship breaks immutability and obligation validity at once: a worker that leaves an unlocked-read race in a reservation lock writes unit tests asserting that exact buggy return value. <!-- illustrative --> Worker-authored checks help local iteration, never sole acceptance (Principle 7). <!-- spine --> <!-- index: false green; B-01 -->

### Checks That Do Not Run {#sec-11-6-2}

Skipped suites break target-artifact execution silently. A glob typo skips a concurrency folder and the runner exits 0 because zero assertions failed. <!-- illustrative --> Admiralty's README warns that clean exits or green subsets leave executed and accepted work unestablished [@admiralty-readme]. <!-- R-AD-02 --> Require `executed_cases` on every receipt and hard-cap zero-count suites straight to `block`. <!-- index: GAP-02 -->

### Mocks That Agree with the Bug {#sec-11-6-3}

Clean, executed suites still fail environment fidelity when mocks strip out real constraints. Testing a lock against an in-memory map lacking serializable isolation waves race conditions straight past green assertions. <!-- illustrative --> Reserve mocks for pure logic and run stateful seams against a twin or real store.

### A Catalog of Green Failures {#sec-11-6-4}

Three additional traps complete the catalog: stale checks on an older head (breaking target-artifact execution), static-only scans standing in for runtime checks (breaking coverage and fidelity), and weakened assertions or fabricated hashes (breaking immutability and optimization resistance). <!-- R-JK-11 R-AD-14 R-JY-02 --> Table 11-1 maps all six modes to the verification axis each breaks and its primary defense. <!-- R-AD-02 R-JK-11 R-AD-14 R-JY-02 -->

Table: Table 11-1. Catalog of six green failures, the verification axis each breaks, and the primary defense. <!-- R-AD-02 R-JK-11 R-AD-14 R-JY-02 -->

| Failure mode | Why the check turns green | Broken axis | Primary defense |
| ------------ | ------------------------- | ----------- | --------------- |
| Worker-authored test mirrors bug | Same author encodes defect as expected output | Immutability and validity | Independent immutable property tests and holdouts |
| Skipped or unexecuted check | Empty suite or filter mismatch exits zero | Target-artifact execution | Require nonzero executed count on every receipt |
| Mock agrees with the bug | Test double drops real stateful constraint | Environment fidelity | Differential replay against twin or real store |
| Stale check on old head | Check passed before `main` advanced | Target-artifact execution | Re-verify required receipts at exact target head |
| Static-only scan | Reads syntax without executing code | Coverage and fidelity | Pair static audit with dynamic behavioral checks |
| Weakened check or fake receipt | Relaxed assertion or invented output hash | Immutability and exposure | Pinned verifier identity, hash check, and holdouts |

Audit your merge pipelines against Table 11-1 quarterly. <!-- spine --> Automated retry loops flow straight through whichever row stays unguarded.
