## Five Checks Before Trusting a Green Build {#sec-11-2}

Five diagnostic checks turn a vague green status dot into an auditable gate decision across independence, evidence strength, calibration, risk scope, and team comprehension.

First, verify who or what judged the change and whether the executing worker could have influenced it. Following Chapter 7, an automated check loses authority the instant a worker can read withheld holdouts, edit assertions, or author the sole judge. <!-- spine --> On a TLS rotation patch, lock the expiry harness outside worker permissions. <!-- illustrative -->

Second, classify the exact evidence behind every green icon: a worker claim, an exit code, an editable visible test, an independent check, or live production behavior. Grade every check across Chapter 7's six verification questions rather than lumping worker claims beside immutable property suites and withheld holdouts.

Third, test whether the gate itself catches a deliberate seeded fault. Assume any uncalibrated gate passes defects silently until an injected bug trips it. Admiralty ships eight offline seeded-fault scenarios (`F1` through `F8`) to verify harness gate logic before live deployment. <!-- R-AD-05 -->

Fourth, assign pre-diff review tiers before anyone opens a patch. Route changes by touched paths, four-axis authority, and check strength so routine formatting runs behind sealed witnesses while trust-store or key-loading changes require mandatory human pre-merge review. <!-- illustrative GAP-03 -->

Fifth, price what your team loses when nobody reads the diff. Skipping code reading saves hours today while accumulating comprehension debt that comes due the night an unfamiliar module fails in production. <!-- GAP-14 -->
