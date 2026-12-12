## Verification {#sec-2-5}

Verification puts the question of correctness to someone other than the worker. It receives a change and its trace from Execution, and hands receipts and a decision to Integration. A check the worker can edit turns this stage into the worker's own report.

### The Question, What It Produces, How It Fails {#sec-2-5-1}

Is it correct, according to someone other than the doer? <!-- spine --> The product is receipts and a decision, and the typical failures are a false green and a check the worker could edit. <!-- spine --> Take a worker that may edit its own tests. It changes an expected value until the suite passes, so every check is green and the change is wrong. The green run cannot tell you this happened, because the same worker wrote both the change and the test that judged it. Count a check the worker could edit as part of the worker's report, and look for one it could not touch. The worker's own tests still help it correct itself while it works, so keep them, and leave them out of the decision. <!-- index: Verification; false green -->

### Oracles, Evidence, Receipts {#sec-2-5-2}

An *oracle*{.def} is whatever decides whether an outcome is correct. <!-- spine --> A protected oracle cannot be read or changed by the worker it judges. <!-- spine --> It is the sensor at this stage that a worker cannot tune. Evidence is what a check looked at, and the record that the check ran is a separate thing. A *receipt*{.def} is a stored, checkable record that a named check ran on a named revision with a named result. <!-- spine --> The decision is made on receipts. A receipt whose check passed on an earlier revision than the one that will merge is a true record about the wrong code. When you read a receipt, check that its revision is the one that will merge. <!-- index: oracle; protected oracle; receipt -->

### Why the Doer Cannot Be the Judge {#sec-2-5-3}

The worker that drafted a patch read the contract one way, and any test it writes encodes that exact assumption. A check the worker can read or edit can turn green without changing the target behavior. Chapter 9 dissects a recorded qualification run where a helper exited 0 on an untouched stub while an independent check caught the failure beneath an unborn checkout. <!-- R-AD-09 --> The first question you ask about any green check is who could have altered it. Independence rests on three mechanisms: a separate judge, test cases withheld from the worker, and execution under an identity the worker cannot use. On every production line I have governed, the doer is never the judge. <!-- spine --> Self-reported success and green checks that miss behavioral faults remain an open gap tracked across the book. <!-- GAP-02 --> <!-- index: GAP-02 -->
