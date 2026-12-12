## Principles of Good Agentic Architecture {#sec-5-2}

A *violation smell*{.def} is something you can observe in a design that points to a broken principle. These twelve principles are this book's own. <!-- spine --> This chapter's title, its numbered principle headings, and its sequence from architectural concepts to technology choices follow the form of the model book [@reis2022]. <!-- L-31 --> Take one change through Figure 5-1. Beside each principle, record the evidence you examined. Mark unobserved behavior under load or after release as unknown. <!-- spine -->

![Figure 5-1. Twelve principles, each beside the smell that gives its violation away.](../figures/ch05/fig-05-1-twelve-principles.svg){#fig-5-1 alt="Twelve numbered rows, each principle beside its violation smell. 1, Autonomy follows verification: a green board on a change nobody independent has scored. 2, Make intent executable: a prompt with no non-goals and no oracle. 3, Decompose until the cheapest capable model can pass the check: a piece with no check, or a piece that still needs the strongest model because the task was not decomposed. 4, Treat context as a budget: a window that holds the repository, the chat, and the oracle the worker should not see. 5, Constrain the action space: a menu no one can name the worst action for. 6, Design for blast radius: a token that can deploy, comment, and merge because one credential was convenient. 7, Separate the doer from the judge: a visible test the author of the patch also authored. 8, One accountable human per change: a shared service account and no person who can say why the grant existed. 9, Reduce variety: a new helper for every task and no map of who owns the old one. 10, Trace everything: a sentence that says done and a tree nobody can rebuild. 11, Fix the harness, not the output: a second sample from the same unchanged checkout. 12, Price every loop: a fleet with no meter and a definition of done that changes between reports."}

<!-- spine -->

### Principle 1: Autonomy Follows Verification {#sec-5-2-1}

Autonomy follows verification. A worker's explanation can account for every edit and still miss the requirement. In the merge configuration, find a path where a worker's change can land unattended. Which failing check would stop it? A test that only posts advice after merge leaves the maintainer to repair a release. Until the check can block that merge, keep a person at the decision. <!-- index: autonomy follows verification -->

### Principle 2: Make Intent Executable {#sec-5-2-2}

Make intent executable. A fresh worker sees the written request and misses the conversation that settled its meaning. In the constructed export-service Lab, "warn me once" leaves the unit open [DECISION: D-21]. <!-- spine --> Suppose two exports for the same owner are late. Should both trigger a warning? Now suppose the warning for a single export is delivered twice. Asking the owner for the expected count in each case gives the judge something it can test. <!-- index: executable intent -->

### Principle 3: Decompose Until the Cheapest Capable Model Can Pass the Check {#sec-5-2-3}

Decompose until the cheapest capable model can pass the check. The *cheapest capable model*{.def} is the lowest-cost tier that passes the piece's own check. Divide a migration by service when each service has a test that decides whether its part works. Splitting a service by file buys little if the files cannot be judged separately, and may cost more once isolated workers reconstruct the same context for each turn. For the most expensive item on a workplan, write the result that would let its reviewer accept half of it. If no such result exists, dividing the hours between more workers leaves the original decision intact. <!-- index: decomposition -->

### Principle 4: Treat Context as a Budget {#sec-5-2-4}

Treat context as a budget. A worker fixing one function needs its caller's contract. Loading the whole repository can bury that contract in unrelated instructions. Loading the protected cases gives the worker the answer key. Reconstruct the input manifest for a failed run. Which entry let the worker understand the request, and which entry let it guess what the judge would accept? Record why a protected input was withheld so a future investigator can distinguish deliberate exclusion from an assembly error. <!-- index: context budget -->

### Principle 5: Constrain the Action Space {#sec-5-2-5}

Constrain the action space. An instruction about acceptable behavior has to survive every document the worker reads. The list of operations a tool exposes can be fixed before any document reaches it. If the work calls for running a known test, grant the test command with a bounded choice of targets. A general command interface makes many unrelated operations available for the price of that one convenience. In a design review, ask the tool owner for the most damaging operation its interface accepts. Compare the answer with the effects that the contract requires. <!-- index: action space -->

### Principle 6: Design for Blast Radius {#sec-5-2-6}

Design for blast radius. The *blast radius*{.def} is how far a mistake reaches before something stops it. A worker that needs to read issues has that modest job even if its credential could also push to the default branch. The permission survives a model change, and a busy reviewer reading the task description alone will miss it. Read the scopes on the issued grant, recording the resources it can affect and which limits still hold if the worker ignores every instruction. If legitimate work later needs broader reach, the person authorized to widen the grant can review the new boundary as a separate decision. <!-- index: blast radius -->

### Principle 7: Separate the Doer from the Judge {#sec-5-2-7}

Separate the doer from the judge. A worker that writes a function and the test that admits it can make the pair agree on the wrong behavior. The fact that a different process runs the test gives little independence if the worker controls the file that process reads. Look up a change to the acceptance suite and identify the person who reviewed it, the person who proposed it, and the suite revision that judged the application. An unattended retry with a shared writable checkout can otherwise inherit the worker's edited judge on its next attempt. A legitimate change to the requirement needs a route to change the oracle. Give that route a separate owner and a record of what changed. <!-- index: independent judgment -->

### Principle 8: One Accountable Human per Change {#sec-5-2-8}

One accountable human per change. An agent identity lets you attribute a tool call. A person who owns the grant can also stop the work and answer for the decision to release it. A shared service account with permission to merge can leave an impeccable sequence of timestamps and no name beside the decision that mattered. Open an accepted change and follow the approval to the person who could have refused it. If the trail ends at a generic workflow, recover the grant under which that workflow acted and the person who could withdraw it, then check whether that person would learn about a failure in time to exercise the authority the procedure assigns them. <!-- index: accountable owner -->

### Principle 9: Reduce Variety {#sec-5-2-9}

Reduce variety. *Entropy*{.def} is the variety an agent must resolve before it can act. <!-- spine --> A repository with several plausible ways to run the same tests asks every incoming worker to work out which set the gate will use. An experienced maintainer might skip that investigation from memory. A new worker only gets the distinctions recorded in its input. Before adding a runner, find the existing runners, their owners, and the consumers that keep them alive. If the new one has a distinct job, record the selection rule where the worker enters the repository rather than leaving the next worker to infer it from whichever configuration file it encounters first. Chapter 6 examines these choices in the codebase. <!-- index: entropy -->

### Principle 10: Trace Everything {#sec-5-2-10}

Trace everything. An account of a failed run has to survive the disappearance of the worker that wrote it. Preserve enough to identify the task manifest, the authority granted, the commands called, the revisions they operated on, and the event that stopped the run. Because a request for a particular model cannot establish which model served it, record the served identity where the platform exposes it and leave it unknown elsewhere. Retention has a cost in privacy and access. Before copying raw material into a trace, ask whether a controlled reference would let the authorized reviewer recover the same fact. <!-- index: trace -->

### Principle 11: Fix the Harness, Not the Output {#sec-5-2-11}

Fix the harness, not the output. Correcting a wrong import in one proposed change can get that change through review. It leaves the next worker with the same menu of wrong imports. Read a recent review log for a correction a person has made before. Trace the repeated choice back to the place where the worker first saw its options. If the repository already has an import check, make it available to the worker before handoff. If a tool consistently presents the wrong path, fix the tool's contract. Test the repair with a fresh run that never saw the reviewer's correction. <!-- index: harness repair -->

### Principle 12: Price Every Loop {#sec-5-2-12}

Price every loop. A retry is a decision to spend more worker time, compute, and often someone's attention. A prompt to keep trying does not say when the evidence warrants that expense. Name the budget and the event that ends the loop while somebody with authority still has time to decide what happens next. Tell the recipient of an exhausted task what has already been tried, which checks failed, and what remains uncertain. If a run has no measured energy or attention figure, mark the field unknown. If a blank becomes zero when the report totals its columns, the team has silently lost the cost it most needs to compare before approving another retry. <!-- index: loop budget -->

> **Failure File.** A sourced production incident belongs here. Its record needs the principle that failed, the cost of discovering the violation, and the design change that followed [SCENE NEEDED]. <!-- index: Failure File -->
