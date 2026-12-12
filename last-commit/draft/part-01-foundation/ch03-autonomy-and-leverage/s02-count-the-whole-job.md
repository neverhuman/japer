## Count the Whole Job {#sec-3-2}

Work on a repair starts the moment someone flags a broken behavior and continues through the post-release window while an owner verifies that the fix held. An editor timer captures only typing in the middle of that span. When I say a software service is never finished, I mean customers keep asking for new capabilities, yet every individual work order still needs a written contract and a closed observation window before you count it done.

### From Intake to Operation {#sec-3-2-1}

Trace a change from intake through operation across the six stages of Chapter 2. <!-- spine --> Before a worker edits a file, someone defines the target environment and acceptance check. After the edit, someone inspects receipts, releases the build, and investigates any regression inside the window. Automating the middle typing while leaving both ends unlogged hides your true cost, so collect time records from everyone touching intake, review, and recovery.

### A Declared Class of Work and a Declared Window {#sec-3-2-2}

Declare the work class and reporting dates before seeing which orders passed. Updates aligning published CLI examples with a shipped release can share one automated test suite, whereas designing a new public interface belongs in its own class. Fix an intake cutoff so late-arriving orders remain in the cohort ledger even when their observation windows close after the reporting date.

### What Counts as a Human Intervention {#sec-3-2-3}

A *human intervention*{.def} is any minute of attention the outcome required, from writing the contract and answering a stop to reading a risky diff or reconciling an uncertain alert. Even a brief check counts when progress depended on it, and time borrowed from an outside maintainer belongs in the same ledger. What you cannot reconstruct is unknown, never zero. <!-- index: human intervention -->

### The Observation Window {#sec-3-2-4}

Keep every shipped change pending until its observation window elapses and incident attribution arrives. If support logs a failure during the window before root cause links it to a specific release, hold the disposition open and record the date attribution closes so an auditor can reproduce what your team knew at each cutoff.

### Five Companions of Any 100% Claim: Coverage, Declined Orders, Excluded Risk Classes, Operating Labor, Later Failures {#sec-3-2-5}

A claim of "100% autonomous programming" never means zero human accountability. <!-- spine --> It means no hand-typed code and no line-by-line reading on one declared class of work over one declared window, from intake to operation, while people choose the work, set its limits, authorize activation, and retain the stop switch. <!-- spine --> Every completion claim carries *five companions*{.def}: coverage, declined orders, excluded risk classes, operating labor, and later failures, each entered as a count or marked unknown with the missing record. <!-- spine --> <!-- index: five companions; completion claim -->

Suppose 20 documentation repairs arrive in a month and agents finish 16 of them. <!-- illustrative --> Decline the 4 hardest at intake and the remaining slice reads 16 of 16, yet coverage of 16 of 20 and 4 declined orders expose the filter immediately. <!-- illustrative --> Chapter 10 applies all five companions to a real fleet ledger. Always verify who held permission to refuse work at intake, since an empty decline column can mean either zero refusals or a missing log.

Each companion in Figure 3-1 attaches to the exact part of the fraction it audits.

![Figure 3-1. A completion claim as a fraction, with each companion attached to the part it corrects.](../figures/ch03/fig-03-1-five-companions.svg){#fig-3-1 alt="A label reads one declared class of work over one declared window, from intake to operation. Beneath it a line reads orders that arrived, and beneath that a fraction framed in a solid double accent border with a dark inverted heading reads validated outcomes over hours of human attention. Five dashed gray companion boxes with diagonally hatched left tabs attach with dashed arrows from the right to the parts they correct: excluded risk classes to the class label, coverage and declined orders to the orders that arrived, later failures to the numerator, and operating labor to the hours. Each box has an empty dashed slot that reads a count, or unknown with its reason. A gray band beneath all of it reads kept by people: what to build, the limits, release activation, and the stop control."}

### Leaf Throughput Versus Whole Orders {#sec-3-2-6}

A leaf can pass its local check while the parent order fails at integration, as when an updated example passes alone yet contradicts the revised CLI reference once merged. Count each parent order once with one disposition, keeping leaves and retries in separate diagnostic logs. <!-- spine -->

Three quick contrast cases show how whole-job attention behaves once code generation turns cheap.

- **When agents save real attention.** A team updates payload validators across a service family backed by a sealed replay suite. One engineer reviews the contract and oracle once, and the fleet clears a dozen conforming orders with minimal intervention.
- **When verification consumes the drafting gain.** Workers rewrite a multi-file API layer in minutes, yet missing integration fixtures leave senior engineers spending hours debugging subtle serialization regressions and reconciling conflicting branches. Generation got faster while total attention per validated outcome stayed flat or rose.
- **When simplifying or using a person wins.** A one-off billing-policy migration carries unwritten customer exceptions and irreversible ledger writes. Specifying a bulletproof automated harness costs more attention than having a staff engineer execute, verify, and sign off the migration directly.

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
