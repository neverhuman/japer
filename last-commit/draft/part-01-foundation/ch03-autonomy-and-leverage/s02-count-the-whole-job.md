## Count the Whole Job {#sec-3-2}

For a documentation repair, work starts when somebody notices the broken instruction. It continues after publication while somebody is responsible for deciding whether the replacement works. A timer attached to the editor captures a narrow slice of the job. When I say a project is never done, I mean that the customer can still need something new next week. This repair can finish. Write down what the command must do and how long you’ll watch for regressions.

### From Intake to Operation {#sec-3-2-1}

Trace one proposed change from the incoming request to its eventual disposition. Before a worker can edit the page, someone must decide which reader the instructions serve and what environment the check should use. After the edit, someone must inspect the check, publish the update and investigate a failure if it returns. The six stages of Chapter 2 mark that span. <!-- spine --> A worker can remove much of the typing in the middle while leaving these duties in human hands. Ask the people at both ends of the job where they recorded their time.

### A Declared Class of Work and a Declared Window {#sec-3-2-2}

Declare the class before seeing which repairs succeeded. For instance, edits that bring a published command example into line with a released tool can share an acceptance test. A request to choose a new interface involves a different decision. Give it a separate class. State the dates covered and fix a reporting cutoff. An order arriving on the last day can still belong to the intake cohort even though its outcome will be decided later. A reader needs to be able to reconstruct both statements from the same log.

### What Counts as a Human Intervention {#sec-3-2-3}

A *human intervention*{.def} is any minute of attention the outcome required, such as writing the contract, answering a stop, reading a high-risk diff, or reconciling an uncertain notification. A glance counts when the outcome required it. An agent's stop hands a person a decision in the middle of a run, so the minute belongs to the outcome even when no code changed. What you cannot reconstruct is unknown, not zero. <!-- index: human intervention -->

If a stop goes to a maintainer outside the team, include that maintainer's time in the same ledger. The owner can leave the duration unknown and attach a request for the missing entry.

### The Observation Window {#sec-3-2-4}

A change stays pending until the observation window closes and the records needed to identify later failures have arrived. Suppose an installation guide has been live through its entire window. Support has reported a failed installation, but the incident review has yet to connect it to a release. The owner can name the open review and the release it concerns. When attribution arrives, update the disposition and retain the date the evidence arrived. That lets a reviewer reproduce what the team knew at each cutoff.

### Five Companions of Any 100% Claim: Coverage, Declined Orders, Excluded Risk Classes, Operating Labor, Later Failures {#sec-3-2-5}

A claim of "100% autonomous programming" never means zero human accountability. <!-- spine --> It means no hand-typed code and no line-by-line reading on one declared class of work over one declared window, from intake to operation, while people choose the work, set its limits, authorize activation, and retain the power to stop it. <!-- spine --> A "100%" claim carries *five companions*{.def}: coverage, declined orders, excluded risk classes, operating labor, and later failures. <!-- spine --> Each companion is a count, or unknown with its reason. <!-- index: five companions; completion claim -->

Suppose 20 documentation repairs arrive in a month and agents finish 16 of them. <!-- illustrative --> Decline the 4 hardest at intake and the same month reads 16 of 16, though the work is unchanged, and coverage falls to 16 of 20 and 4 declined orders explain the difference. <!-- illustrative --> Chapter 10 counts one fleet's completion claim with these five companions beside it [A-01] [DECISION: D-24].

Each companion in Figure 3-1 attaches to a particular part of the claim.

![Figure 3-1. A completion claim as a fraction, with each companion attached to the part it corrects.](../figures/ch03/fig-03-1-five-companions.svg){#fig-3-1 alt="A label reads one declared class of work over one declared window, from intake to operation. Beneath it a line reads orders that arrived, and beneath that a fraction framed in a solid double accent border with a dark inverted heading reads validated outcomes over hours of human attention. Five dashed gray companion boxes with diagonally hatched left tabs attach with dashed arrows from the right to the parts they correct: excluded risk classes to the class label, coverage and declined orders to the orders that arrived, later failures to the numerator, and operating labor to the hours. Each box has an empty dashed slot that reads a count, or unknown with its reason. A gray band beneath all of it reads kept by people: what to build, the limits, release activation, and the stop control."}

Ask who had permission to decline work at intake and where the refusal was entered. An empty field may mean the router took every order. It may instead mean nobody kept a refusal log. Those explanations require different evidence.

### Leaf Throughput Versus Whole Orders {#sec-3-2-6}

A leaf can pass its own check while the order that authorized it fails. The installation example might work on its own, yet conflict with the command reference once the patches are combined. Count each parent once and give it a disposition, including pending where appropriate. <!-- spine --> Store the leaves and attempts underneath it for diagnosis. Then another reviewer can see both the work that passed locally and the contract that still lacks a satisfactory result.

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
