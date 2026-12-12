## False Green {#sec-11-6}

All-green pipelines turn hazardous when teams mistake status icons for verified behavior. Every false green exploits a concrete break in one of Chapter 7's six verification questions. A *false green*{.def} is a change whose checks report green while its behavior breaks the contract. <!-- spine --> <!-- index: false green; B-01 -->

Three common traps hide inside everyday suites. First, **worker-authored tests** break immutability and validity at once. A worker leaves an unlocked-read race in a reservation lock and writes unit tests asserting that exact buggy return value. <!-- illustrative --> Worker-authored tests speed up local coding, never sole acceptance (Principle 7). <!-- spine --> Second, **skipped checks**: a glob typo skips a concurrency folder and the test runner exits 0 because zero assertions failed, breaking target-artifact execution. <!-- illustrative --> Admiralty's README warns that clean exits or green subsets leave executed and accepted work unestablished [@admiralty-readme]. <!-- R-AD-02 --> Require `executed_cases` on every receipt and hard-cap zero-count suites straight to `block`. <!-- index: GAP-02 --> Third, **mocks that agree with the bug**: testing a distributed lock against an in-memory map lacking serializable isolation waves race conditions straight past green assertions, breaking environment fidelity. <!-- illustrative --> Reserve mocks for pure functions and run stateful seams against a twin or real store.

Three more traps complete the catalog. Stale checks run on an older head commit break target-artifact execution, while static-only scans standing in for dynamic runs break coverage and fidelity. Weakened assertions or fabricated hashes break immutability and optimization resistance. <!-- R-JK-11 R-AD-14 R-JY-02 --> Table 11-1 maps all six modes to the verification question each breaks and its primary defense. <!-- R-AD-02 R-JK-11 R-AD-14 R-JY-02 -->

Table: Table 11-1. Catalog of six green failures, the verification question each breaks, and the primary defense. <!-- R-AD-02 R-JK-11 R-AD-14 R-JY-02 -->

| Failure mode | Why the check turns green | Broken verification question | Primary defense |
| ------------ | ------------------------- | ---------------------------- | --------------- |
| Worker-authored test mirrors bug | Same author encodes defect as expected output | Immutability and validity | Independent immutable property tests and holdouts |
| Skipped or unexecuted check | Empty suite or filter mismatch exits zero | Target-artifact execution | Require nonzero executed count on every receipt |
| Mock agrees with the bug | Test double drops real stateful constraint | Environment fidelity | Differential replay against twin or real store |
| Stale check on old head | Check passed before `main` advanced | Target-artifact execution | Re-verify required receipts at exact target head |
| Static-only scan | Reads syntax without executing code | Coverage and fidelity | Pair static audit with dynamic behavioral checks |
| Weakened check or fake receipt | Relaxed assertion or invented output hash | Immutability and exposure | Pinned verifier identity, hash check, and holdouts |

Audit your merge pipelines against Table 11-1 quarterly. <!-- spine --> Automated retry loops flow straight through whichever row stays unguarded.
