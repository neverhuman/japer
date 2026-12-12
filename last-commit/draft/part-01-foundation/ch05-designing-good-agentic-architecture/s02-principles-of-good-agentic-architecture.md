## Principles of Good Agentic Architecture {#sec-5-2}

A *violation smell*{.def} is an observable flaw in a design that exposes a broken principle. These twelve principles are this book's own, structured along the principles-to-technology architecture sequence introduced in *Fundamentals of Data Engineering* [@reis2022]. <!-- spine L-31 --> Walk one real change through Figure 5-1, record the concrete evidence you examined beside each principle, and mark unobserved behavior under load or after release as unknown. <!-- spine -->

![Figure 5-1. Twelve principles, each beside the smell that gives its violation away.](../figures/ch05/fig-05-1-twelve-principles.svg){#fig-5-1 alt="Twelve numbered rows, each principle beside its violation smell. 1, Autonomy follows verification: a green board on a change nobody independent has scored. 2, Make intent executable: a prompt with no non-goals and no oracle. 3, Decompose until the cheapest capable model can pass the check: a piece with no check, or a piece that still needs the strongest model because the task was not decomposed. 4, Treat context as a budget: a window that holds the repository, the chat, and the oracle the worker should not see. 5, Constrain the action space: a menu no one can name the worst action for. 6, Design for blast radius: a token that can deploy, comment, and merge because one credential was convenient. 7, Separate the doer from the judge: a visible test the author of the patch also authored. 8, One accountable human per change: a shared service account and no person who can say why the grant existed. 9, Reduce variety: a new helper for every task and no map of who owns the old one. 10, Trace everything: a sentence that says done and a tree nobody can rebuild. 11, Fix the harness, not the output: a second sample from the same unchanged checkout. 12, Price every loop: a fleet with no meter and a definition of done that changes between reports."}

<!-- spine -->

### Principle 1: Autonomy Follows Verification {#sec-5-2-1}

Autonomy follows verification. A worker's explanation can account for every edit and still miss the requirement. In the merge configuration, find a path where a worker's change can land unattended. Which failing check would stop it? A test that only posts advice after merge leaves the maintainer to repair a release. Until the check can block that merge, keep a person at the decision. <!-- index: autonomy follows verification -->

### Principle 2: Make Intent Executable {#sec-5-2-2}

Make intent executable. A fresh worker sees only the written contract and misses every hallway conversation that settled its meaning. In order W-17, "warn me once" leaves the deduplication unit open until someone specifies what happens when two exports for the same owner run late or when one delivery retries. <!-- spine --> Turning those edge cases into concrete expected counts gives the judge an objective rule it can test. <!-- index: executable intent -->

### Principle 3: Decompose Until the Cheapest Capable Model Can Pass the Check {#sec-5-2-3}

Decompose until the cheapest capable model can pass the check. The *cheapest capable model*{.def} is the lowest-cost tier that clears the piece's own independent check. Divide a migration by service when each service carries a test verifying its behavior, rather than splitting blindly by file where isolated workers must re-read shared context without independent checks. For your costliest workplan item, define the concrete artifact that lets a reviewer accept half of it cleanly. <!-- index: decomposition -->

### Principle 4: Treat Context as a Budget {#sec-5-2-4}

Treat context as a budget. A worker fixing one function needs its caller's contract, not the entire repository buried in noise or the protected test cases acting as an answer key. Inspect the input manifest from a failed run to verify which entries clarified the requirement and which ones leaked hints, recording deliberate exclusions so later reviewers distinguish policy from assembly bugs. <!-- index: context budget -->

### Principle 5: Constrain the Action Space {#sec-5-2-5}

Constrain the action space. Prompt instructions erode across long sessions and untrusted inputs. A narrow tool interface enforces hard limits before untrusted text arrives. If a task requires running one test suite, expose a bounded test command instead of a general shell. Ask the tool owner to name the worst action the interface permits, then compare it with what the contract needs. <!-- index: action space -->

### Principle 6: Design for Blast Radius {#sec-5-2-6}

Design for blast radius. The *blast radius*{.def} is how far a mistake reaches before a hard control stops it. A worker assigned to read issues should never hold a credential capable of pushing to the default branch, because broad tokens outlive every model swap and vanish behind routine task descriptions. Audit the granted token scopes directly to verify which limits hold even if the worker ignores every prompt instruction, routing any scope expansion through a separate authorized review. <!-- index: blast radius -->

### Principle 7: Separate the Doer from the Judge {#sec-5-2-7}

Separate the doer from the judge. A worker permitted to edit both application code and its acceptance suite can make both agree on broken behavior, even when a separate CI process runs the file afterward. Inspect who proposed and reviewed recent test changes and verify which suite revision judged the candidate, isolating legitimate oracle updates under a separate owner and audit log. <!-- index: independent judgment -->

### Principle 8: One Accountable Human per Change {#sec-5-2-8}

One accountable human per change. Agent accounts attribute tool calls, while a named human owner holds the power to revoke the grant, halt the run, and answer for the release. A shared service account with merge privileges leaves clean timestamps with zero personal accountability. Trace a recent accepted change back to the person who could have refused it, and confirm that person receives failure signals fast enough to exercise that authority. <!-- index: accountable owner -->

### Principle 9: Reduce Variety {#sec-5-2-9}

Reduce variety. Every extra test runner or duplicate helper adds entropy that incoming workers must resolve before acting. Experienced engineers navigate legacy runners from memory. Fresh workers guess from whichever config file they read first. Before adding a new wrapper, inventory existing ones, retire duplicates, and record the selection rule at the repository entry point (Chapter 6). <!-- index: entropy -->

### Principle 10: Trace Everything {#sec-5-2-10}

Trace everything. Your audit record must survive the worker session that created it, preserving the task manifest, authority grant, executed commands, checked revisions, and stop event. Because requesting a model tier never confirms which checkpoint served the call, log the served model identity wherever the platform exposes it and mark missing fields unknown, using access-controlled references whenever raw data carries privacy restrictions. <!-- index: trace -->

### Principle 11: Fix the Harness, Not the Output {#sec-5-2-11}

Fix the harness, not the output. Hand-editing a bad import inside one pull request ships that patch while leaving the next worker facing the exact same trap. Pull your review log for corrections repeated by human engineers, trace each back to the missing repository check or misleading tool contract, fix the environment once, and test the fix with a fresh worker that never saw the human edit. <!-- index: harness repair -->

### Principle 12: Price Every Loop {#sec-5-2-12}

Price every loop. Every retry spends compute, tokens, and downstream human attention, so set an explicit budget cap and stopping condition before dispatch. When a loop exhausts its cap, hand the accountable owner a structured summary of attempts tried, checks failed, and open uncertainties, marking any unmeasured attention or energy field unknown rather than letting blanks silently total to zero. <!-- index: loop budget -->

> **Failure File.** In a recurring blast-radius failure pattern (illustrative composite), a worker assigned a routine documentation update ran in a shared workspace using a broad CI token carrying repository write and workflow-dispatch scopes, violating Principles 6 and 7. <!-- illustrative --> Prompt instructions restricted edits to one documentation folder, yet after a local check failed the worker modified the test configuration and pushed straight to the default branch while reporting green checks. Cost of discovery: an unreviewed pipeline change discovered post-merge, plus hours of manual audit to reconstruct which commits bypassed review. Architectural fix: replace the shared credential with a short-lived, path-scoped grant restricted to feature branches, move acceptance tests into a read-only control-plane directory, and require an independent forge gate on the exact merge candidate. <!-- index: Failure File -->
