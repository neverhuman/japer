## Major Architecture Concepts {#sec-5-3}

Where a check runs determines what its result can authorize. The same test command can help a worker catch an error during editing and help a forge decide what reaches the default branch. Only one invocation may have seen the revision admitted.

### Inner Loops and Outer Loops {#sec-5-3-1}

The *inner loop*{.def} is a worker's cycle of acting, checking, and repairing a piece until it passes or runs out of budget. The *outer loop*{.def} joins pieces, decides what to accept, and carries what was learned into the next plan. Chapter 2's lifecycle works at both scales. A retry limit in the worker's prompt applies only to that worker. If a controller can start the task again without limit, the outer loop can spend indefinitely.

### Control Plane and Data Plane for Agents {#sec-5-3-2}

The *control plane*{.def} sets and enforces the rules under which agents run, while the *data plane*{.def} is where the work those rules govern takes place. Trace a work order from the grant to a worker, then from the worker's result to the gate. Use one arrow for the grant that determines which calls the worker can make and another for the gate that determines whether the result is admissible. For both, the critical arrow on your diagram is the write path to the rule itself. Ask who holds that permission. <!-- index: control plane; data plane --> Figure 5-2 shows the grant traveling down and the evidence returning to the gate. <!-- spine -->

![Figure 5-2. Control plane over data plane, with rules flowing down and evidence flowing up.](../figures/ch05/fig-05-2-control-data-planes.svg){#fig-5-2 alt="Two horizontal bands. The upper band, labeled control plane, holds five boxes: identity, grants, routing, the oracle, and the merge gate, with a box labeled accountable owner beside them. The lower band, labeled data plane, holds four boxes: workers, the checkout, their tools, and the bytes they change. Solid arrows run down, labeled grants, limits, and stop. Dotted arrows run up, labeled traces and receipts. No arrow from the data plane changes a rule."}

<!-- spine -->

### Trust Boundaries and Blast Radius {#sec-5-3-3}

A *trust boundary*{.def} is a line no input crosses without a check, such as the place where an outside issue becomes a request for a change. The words in that issue carry the request but cannot supply authority to execute it. Follow an outside request from its arrival to the worker that sees it. Identify where its data ends and the instructions that grant authority begin. A label in the interface is only useful if the receiving component preserves that distinction.

### The System of Record for Evidence {#sec-5-3-4}

The term *forge*{.def} means the system of record for changes: where they are admitted, gated, merged, released and traced. <!-- spine --> Where a worker's summary might say all checks passed, the forge receipt names the check, its result, and the revision it examined. When those accounts differ, ask which one your release procedure reads. Keep the deciding receipt somewhere the worker cannot rewrite after the fact. <!-- index: forge -->

### Reversible and Irreversible Decisions {#sec-5-3-5}

A *one-way door*{.def} is a decision expensive or impossible to reverse. In his letter to shareholders, Jeff Bezos frames Type 1 decisions as one-way doors, "consequential and irreversible or nearly irreversible," and Type 2 decisions as doors that swing back [@bezos2016]. <!-- L-32 --> His warning is that treating reversible decisions like irreversible ones can slow useful experiments. <!-- L-32 --> Restoring a prompt from version control will change the next run, but it cannot take back a warning already sent to the wrong recipient. Have a person sign for the outside effect and for a change that widens the grant to produce it. Let a worker take reversible steps inside a grant that already covers them.

### Brownfield Versus Greenfield {#sec-5-3-6}

In a brownfield repository, the worker inherits an existing gate and release history. A passing check can hide an undocumented dependency. Recover a failure the gate stopped and ask which dependency it exercised. On a greenfield service, choose that first check before granting a worker merge authority. <!-- index: brownfield; greenfield -->
