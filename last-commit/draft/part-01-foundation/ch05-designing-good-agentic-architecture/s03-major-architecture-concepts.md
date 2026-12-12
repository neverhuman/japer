## Major Architecture Concepts {#sec-5-3}

Where a check runs determines what its verdict can authorize. The same test command can guide a worker during editing and gate merges on the forge. Only the run bound to the merge candidate certifies what reaches users.

Six structural concepts keep every agent topology coherent. First, separate the *inner loop*{.def} from the *outer loop*{.def}. The inner loop is one worker acting, checking, and repairing until it passes or hits its cap. The outer loop joins slices, verifies independently, releases, and feeds lessons into the next plan. Chapter 2's control loop spans both scales. Capping retries inside a worker prompt protects nothing if an outer controller restarts the task indefinitely without a parent budget.

Second, enforce a hard wall between the *control plane*{.def} (identity, grants, routing, protected oracles, merge gates, and accountable owners) and the *data plane*{.def} (workers, checkouts, tools, and editable code). Trace every work order across Figure 5-2. Grants, limits, and stop signals flow downward, traces and receipts flow upward, and zero write paths run from the data plane back into control-plane rules. <!-- spine --> <!-- index: control plane; data plane -->

![Figure 5-2. Control plane over data plane, with rules flowing down and evidence flowing up.](../figures/ch05/fig-05-2-control-data-planes.svg){#fig-5-2 alt="Two horizontal bands. The upper band, labeled control plane, holds five boxes: identity, grants, routing, the oracle, and the merge gate, with a box labeled accountable owner beside them. The lower band, labeled data plane, holds four boxes: workers, the checkout, their tools, and the bytes they change. Solid arrows run down, labeled grants, limits, and stop. Dotted arrows run up, labeled traces and receipts. No arrow from the data plane changes a rule."}

<!-- spine -->

Third, guard every *trust boundary*{.def}, the line no untrusted input crosses without validation. An external issue or customer label can describe a request, never confer execution authority. Trace external text from arrival to tool dispatch and verify that every downstream layer preserves the boundary between untrusted data and signed authority grants.

Fourth, treat the forge as the single system of record for evidence. <!-- spine --> Whenever a worker's chat summary claims all tests passed while the forge receipt reports a failed or stale revision, release policy reads the immutable forge receipt every time. <!-- index: forge -->

Fifth, separate reversible doors from irreversible ones. A *one-way door*{.def} is a decision costly or impossible to unwind. Jeff Bezos distinguished irreversible Type 1 decisions ("consequential and irreversible or nearly irreversible") from reversible Type 2 decisions, warning that applying heavy review to two-way doors stalls useful iteration [@bezos2016]. <!-- L-32 --> Reverting a prompt file changes the next run cleanly, whereas sending a false alert to a customer cannot be unsent. Let workers move fast inside reversible grants while pinning human sign-off onto external effects and grant expansions.

Sixth, distinguish brownfield from greenfield codebases. In a brownfield tree, workers inherit existing release history and undocumented dependencies, so inspect a fault your gate caught and verify which dependency it exercised. In a greenfield service, lock down your first protected oracle before granting any worker merge authority. <!-- index: brownfield; greenfield -->
