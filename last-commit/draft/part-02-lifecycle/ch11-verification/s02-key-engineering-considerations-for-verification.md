## Key Engineering Considerations for Verification {#sec-11-2}

Five questions turn a vague green status dot into an auditable gate decision across independence, strength, sensitivity, scope, and comprehension.

### Who or What Judges This Change, and Could the Doer Have Influenced It? {#sec-11-2-1}

Check independence before trusting a pass. Following Chapter 7, an automated check loses authority the moment the worker can read holdouts, alter assertions, or author the sole judge. <!-- spine --> On a TLS rotation patch, lock the expiry harness outside worker permissions. <!-- illustrative -->

### What Kind of Evidence Is Each Check: A Claim, an Exit Code, a Visible Test, a Hidden Test, or Production Behavior? {#sec-11-2-2}

Grade every check across Chapter 7's six verification questions rather than lumping worker claims beside immutable property tests and hidden holdouts under one green icon.

### Would the Gate Catch a Seeded Fault? {#sec-11-2-3}

Assume an uncalibrated gate lets defects through silently until a deliberate fault trips it. Admiralty ships eight offline seeded-fault scenarios (`F1` through `F8`) to test gate logic before live deployment. <!-- R-AD-05 -->

### Which Classes of Change Still Need a Person to Read Them? {#sec-11-2-4}

Assign review tier from touched paths, four-axis authority, and oracle strength before opening the diff. Routine formatting runs behind sealed checks, while trust-store or key-loading changes demand pre-merge human eyes. <!-- illustrative GAP-03 -->

### What Is Lost When Nobody Reads the Code? {#sec-11-2-5}

Skipping diff reads saves time today while deferring comprehension cost until an outage hits an unfamiliar module. Price that exposure visibly whenever you widen unattended merge classes. <!-- GAP-14 -->
