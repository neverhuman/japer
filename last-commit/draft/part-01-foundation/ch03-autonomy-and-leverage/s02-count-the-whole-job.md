## Count the Whole Job {#sec-3-2}

Work on a change starts the moment someone files a requirement or incident and closes only after the deployed release finishes its observation window. An editor timer captures only typing in the middle of that span. While a live service keeps evolving as customers ask for new features, every individual work order requires a signed contract and a closed window before you count it validated.

Trace every order from intake to operation across Chapter 2's six stages. <!-- spine --> Before a worker opens a file, someone defines the acceptance check and scope. After the worker finishes, someone inspects receipts, activates the release, and investigates regressions inside the window. Automating coding while leaving specification, review, and recovery off the ledger hides your real cost, so declare the work class and reporting dates before seeing which orders passed. Fix an intake cutoff so late-arriving orders stay in the cohort ledger even if their windows close after the reporting date.

A *human intervention*{.def} is any minute of attention the outcome required. That includes writing the contract, settling an ambiguous clause like W-17's "once," triaging a worker stop, or reconciling an uncertain delivery. Even brief sign-offs count when progress depended on them, and borrowed time from platform or security reviewers belongs in the same denominator. What you cannot reconstruct is unknown, never zero. Keep every shipped release pending until its observation window closes and incident attribution arrives. That way an auditor can reproduce what your team knew on each cutoff date. <!-- index: human intervention -->

### Five Companions and Whole-Order Accounting {#sec-3-2-5}

A claim of "100% autonomous programming" never means zero human accountability. <!-- spine --> It means no hand-typed code and no line-by-line reading on one declared class of work over one declared window. <!-- spine --> People still choose what to build, set limits, activate releases, and hold the stop switch. <!-- spine --> Every completion claim carries *five companions*{.def}: coverage, declined orders, excluded risk classes, operating labor, and later failures. Print each as a count or mark it unknown with the missing record. <!-- spine --> Take a month where 20 routine service repairs arrive and agents finish 16 of them. <!-- illustrative --> If leads decline the 4 hardest at intake, the filtered slice reads 16 of 16, while coverage (16 of 20) and 4 declined orders expose the filter immediately. <!-- illustrative --> Chapter 10 applies all five companions to a real fleet ledger. Figure 3-1 attaches each companion to the exact part of the leverage fraction it audits. <!-- index: five companions; completion claim -->

![Figure 3-1. A completion claim as a fraction, with each companion attached to the part it corrects.](../figures/ch03/fig-03-1-five-companions.svg){#fig-3-1 alt="A label reads one declared class of work over one declared window, from intake to operation. Beneath it a line reads orders that arrived, and beneath that a fraction framed in a solid double accent border with a dark inverted heading reads validated outcomes over hours of human attention. Five dashed gray companion boxes with diagonally hatched left tabs attach with dashed arrows from the right to the parts they correct: excluded risk classes to the class label, coverage and declined orders to the orders that arrived, later failures to the numerator, and operating labor to the hours. Each box has an empty dashed slot that reads a count, or unknown with its reason. A gray band beneath all of it reads kept by people: what to build, the limits, release activation, and the stop control."}

### Leaf Throughput Versus Whole Orders {#sec-3-2-6}

A leaf can pass its local check while its parent order breaks at integration. In W-17, the predictor leaf can pass local tests yet break the deduplication key wired in a sibling leaf. Count each parent order once with one disposition, keeping leaf passes and retries in separate diagnostic logs. <!-- spine --> Three quick contrasts show how whole-job attention moves once generation turns cheap:

- **When agents save real attention.** A team updates payload validators across a service family backed by a sealed replay suite. One engineer signs the contract and oracle once, and the fleet clears a dozen conforming orders with minimal triage.
- **When verification consumes the drafting gain.** Workers rewrite a multi-file API layer in minutes, yet missing integration fixtures force senior engineers to spend hours chasing subtle serialization regressions and merge conflicts. Generation accelerated while total attention per validated outcome rose.
- **When a human engineer still wins.** A one-off billing-policy migration carries undocumented customer exceptions and irreversible ledger writes. Building an automated harness takes more attention than having a staff engineer run, verify, and sign off the migration directly.

> **Run the Numbers.** A hypothetical team, one declared class of work, one month. <!-- illustrative --> <!-- index: Run the Numbers -->
>
> - Baseline, same class, counted the same way: one validated outcome per 10 attention-hours. <!-- illustrative -->
> - Attention, logged from intake through the reporting cutoff: 100 hours. <!-- illustrative -->
> - Orders: 50 arrived, split into 200 leaves, and 190 passed their checks. <!-- illustrative -->
> - Judge: a reviewer who did none of the work accepted 40 of the 50. <!-- illustrative -->
> - Window, 14 days: 34 of the 40 survived, 2 were reverted, and 4 are pending. <!-- illustrative -->
>
> Three counts:
>
> - Leaves: 190 passing leaves per 100 hours. <!-- illustrative --> The baseline counts validated outcomes.
> - Accepted orders: 40 per 100 hours, counting acceptance alone. <!-- illustrative -->
> - Validated outcomes: 34 per 100 hours, 3.4 times at the cutoff, 4 still pending. <!-- illustrative -->
>
> Only the third counts what the baseline counted: validated outcomes, judged by someone who did none of the work, after their windows closed.
