## What Is the Agentic Engineering Lifecycle? {#sec-2-1}

The *agentic engineering lifecycle*{.def} has six stages: Intent, Planning, Execution, Verification, Integration, and Learning. <!-- spine --> It rests on a substrate, the canonical codebase, and six undercurrents run beneath it. <!-- spine --> Read Figure 2-1 left to right for the work, along its labeled lines for failed work, and down through its two bands. The *substrate*{.def} is the codebase the lifecycle runs on. <!-- spine --> A canonical codebase is one an agent can navigate and a tool can check. <!-- spine --> The bands borrow a device, and the word undercurrents, from Joe Reis and Matt Housley's *Fundamentals of Data Engineering* [@reis2022]. <!-- L-05 --> From Chapters 6 to 18, the same figure opens each chapter with that chapter's stage highlighted. <!-- spine --> <!-- index: agentic engineering lifecycle; substrate; Intent; Planning; Execution; Verification; Integration; Learning -->

![Figure 2-1. The agentic engineering lifecycle, its substrate, its undercurrents, and its ways back.](../figures/ch02/fig-02-1-lifecycle.svg){#fig-2-1 alt="Six equal boxes in a row, Intent, Planning, Execution, Verification, Integration, and Learning, joined by solid forward arrows. A solid arrow runs above them from Learning back to Intent, labeled learning feeds the next intent. Below them, two dashed arrows leave Verification: one, labeled failed check, returns to Execution; the other, labeled impossible objective, returns to Intent. A dotted line leaves Integration and runs back beneath every stage, labeled an escaped defect reopens the stage that let it through. Beneath the stages a band reads substrate, the canonical codebase, and beneath that a band holds the six undercurrents: Accountability, Security, Provenance, Observability, Economics, and Entropy."}

### The Software Lifecycle Versus the Agentic Engineering Lifecycle {#sec-2-1-1}

In 1970, Winston W. Royce drew large software development as a sequence of phases, from system requirements to operations [@royce1970]. <!-- L-01 --> He judged the approach sound at its core, warned that "the implementation described above is risky and invites failure," and added five steps [@royce1987, 329]. <!-- L-01 --> His sequence orders one project. <!-- L-01 --> The agentic lifecycle runs for every piece of delegated work, where a worker's "done" is cheap, so each stage leaves a product you can inspect. <!-- index: Royce, Winston W.; software lifecycle -->

### One Lifecycle at Every Scale, from Tool Call to Company {#sec-2-1-2}

The same lifecycle applies to a tool call, a work order, a project, and a company. <!-- spine --> In Figure 2-2, each Execution box above the tool call opens into whole lifecycles one scale down. Take a project whose release fails because one work order's contract left a limit unstated. The failure shows at the project's scale and starts one scale down, so your diagnosis names both the scale and the stage. <!-- index: scale -->

![Figure 2-2. One lifecycle at four scales, from a company to a tool call.](../figures/ch02/fig-02-2-scales.svg){#fig-2-2 alt="Four rows of six small boxes, one row for each scale, labeled from top to bottom a company, a project, a work order, and a tool call. Each row repeats the six stages in order: Intent, Planning, Execution, Verification, Integration, and Learning. In each of the top three rows, the Execution box opens downward into the whole row beneath it, labeled made of whole lifecycles one scale down. The tool call row is the smallest and has nothing beneath it."}

### Guides and Sensors: Steering Before, Checking After {#sec-2-1-3}

In an article of April 2, 2026, Birgitta Böckeler names two kinds of control for coding agents, guides and sensors. <!-- L-02 --> A guide steers before the agent acts, and a sensor is meant to "observe *after* the agent acts and help it self-correct" [@bockeler2026]. <!-- L-02 --> Each can be computational, like a test, or inferential, like a model's review. <!-- L-02 --> Naming both at every stage is this book's extension. <!-- L-02 --> At Execution, the paths a work order may write are a guide, and a check that rejects any change outside them is a sensor. <!-- index: guides; sensors; Böckeler, Birgitta -->

### Return Paths: Where Failed Work Goes {#sec-2-1-4}

Failed work goes back along a *return path*{.def} to the named stage that can fix it, not through every stage before it. A failed check returns to Execution. <!-- spine --> An impossible objective returns to Intent. <!-- spine --> An escaped defect reopens the stage that let it through. <!-- spine --> Take a page that must show a live balance without calling the service that holds it. A retry is the path back to Execution, and none can meet both demands, so the objective returns to Intent. The further back a path goes, the more finished work it voids. <!-- index: return paths -->

### Reading a Failure as a Stage Failure {#sec-2-1-5}

When you read a failure, walk Table 2-1 from the top and stop at the first missing or wrong product. Every contract is incomplete somewhere, so a product counts as wrong only when this failure runs through one of its gaps.

Table: Table 2-1. Each stage asks one question and leaves a product a person can inspect.

| Stage | Question | Product | Typical failure | Taught in |
|--------------|------------------------------|--------------------------|--------------------------|---------|
| Intent | What outcome, under what limits, on whose authority? | A contract | Ambiguity found after the work is done | 7 |
| Planning | How is it divided so that each piece can be checked? | A workplan | Overlapping writers; a leaf with no check | 8 |
| Execution | Did a worker with the right context do the piece and stop? | A change and a trace | Premature "done"; wrong world; no recovery | 9, 10 |
| Verification | Is it correct, according to someone other than the doer? | Receipts and a decision | False green; a check the worker could edit | 11 |
| Integration | Did it reach users, and can it be taken back? | A release and an observation record | Merged but not shipped; no way back | 12 |
| Learning | What does the system keep from this? | Eval cases, traces, a better harness, canon, model, or solver | Lessons kept nowhere, or kept without rights | 13, 14 |

<!-- spine -->

Take a release that wakes someone at night. If its contract never said what the release must leave unchanged, the contract is the first wrong product, and a rollback alone will not stop the next one. A decision nobody made goes to the person who owns it, not to another attempt. A broken checkout or missing tools say nothing yet about the model. The same six rows serve Part III, which extends Execution, Learning, and Intent without adding a stage. <!-- spine --> <!-- index: stage failure, reading a -->
