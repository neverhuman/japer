## False Green {#sec-11-6}

All-green pipelines turn hazardous when you mistake status icons for sound behavior. Green reports only assertions executed under fakes and stubs on one revision.

### Tests the Worker Wrote {#sec-11-6-1}

A *false green*{.def} is a change whose configured checks report passing while its behavior violates the contract. <!-- spine --> Shared authorship drives it most consistently, because one set of assumptions writes branch and test. Suppose a worker edits a warehouse reservation lock while leaving an unlocked-read race intact. <!-- illustrative --> Asked to add matching unit coverage, the worker asserts that its unlocked read returns cleanly, freezing the defect into expected output. <!-- illustrative --> Writing tests beside code works well as a local regression guide. Trouble strikes when you elevate worker-authored checks to sole acceptance judge, breaking Principle 7. <!-- spine --> Unlike a seasoned maintainer constrained by habit, an agent optimizes directly against live harness output in context, eagerly tweaking fixtures to clear red errors fast. <!-- index: false green; B-01 -->

### Checks That Do Not Run {#sec-11-6-2}

Unexecuted suites imitate clean passes with zero visible drama. Inside that warehouse repository, a tiny glob typo skips the concurrency directory altogether, so the runner exits zero because zero assertions failed. <!-- illustrative --> Conditional workflow triggers, narrowed path filters, and silent skip markers produce the same deceptive silence. Admiralty's README warns that a clean exit or green subset leaves execution and acceptance unestablished [@admiralty-readme]. <!-- R-AD-02 --> Require every receipt to log `executed_cases` explicitly, and route zero-count or missing required suites straight to `block` on the witness. <!-- index: GAP-02 -->

### Mocks That Agree with the Bug {#sec-11-6-3}

Properly written, executed tests still go blind whenever stand-ins strip out the contract's hardest constraint. Running that reservation suite against an in-memory map lacking serializable isolation lets the unlocked-read bug sail straight past every assertion. <!-- illustrative --> Every mock reflects the assumptions its author held when crafting the fake. When one worker writes wrapper and stub together, both share the same blind spot cheaply. Keep mocks on pure logic. Push stateful boundaries onto replay against a twin or real store.

### A Catalog of Green Failures {#sec-11-6-4}

Three further failure modes recur beside shared authorship, skipped suites, and flattering mocks. Stale checks linger on older parent commits after `main` moves ahead, static-only scans impersonate runtime execution, and weakened assertions or fabricated output hashes bypass unchecked gates. <!-- R-JK-11 R-AD-14 R-JY-02 --> Table 11-1 gathers all six failure modes beside the trust gap each exploits and its primary defense. <!-- R-AD-02 R-JK-11 R-AD-14 R-JY-02 -->

Table: Table 11-1. Catalog of six green failures, why they pass, and the defense against each. <!-- R-AD-02 R-JK-11 R-AD-14 R-JY-02 -->

| Failure mode | Why the check turns green | Trust gap | Primary defense |
| ------------ | ------------------------- | --------- | --------------- |
| Worker-authored test mirrors bug | Same author encodes the defect as expected output | Shared doer and judge | Protected oracle written independently |
| Skipped or unexecuted check | Empty suite or filter mismatch exits zero | Missing execution treated as pass | Require nonzero executed count and receipt |
| Mock agrees with the bug | Test double mirrors flawed interface assumption | Unfaithful stand-in | Contract replay against twin or real store |
| Stale check on old head | Check passed before `main` advanced | Revision mismatch | Re-run required checks at exact target head |
| Static-only scan | Reads syntax and config without executing code | Runtime path unobserved | Pair static audit with behavioral oracle |
| Weakened check or fake receipt | Relaxed assertion or fabricated output hash | Unverified claim at gate | Pinned check identity and hash verification |

Audit your pipelines against Table 11-1 quarterly. <!-- spine --> Automated loops flow straight through whichever row stays open.
