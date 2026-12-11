## Two Places to Put a Search {#sec-17-1}

Every search spends compute before an artifact ever reaches production. Figure 17-1 highlights Execution and Learning, placing offline search and one-pass emission inside the existing six-stage lifecycle so your mental model stays intact. <!-- spine --> <!-- index: Execution; Learning -->

![Figure 17-1. The agentic engineering lifecycle highlighting Execution and Learning, locating offline search and single-pass emission.](../figures/ch17/fig-17-1-lifecycle.svg){#fig-17-1 alt="Six equal boxes in a row, Intent, Planning, Execution, Verification, Integration, and Learning, joined by solid forward arrows. A solid arrow runs above them from Learning back to Intent, labeled learning feeds the next intent. Below them, two dashed arrows leave Verification: one, labeled failed check, returns to Execution, and the other, labeled impossible objective, returns to Intent. A dotted line leaves Integration and runs back beneath every stage, labeled an escaped defect reopens the stage that let it through. Beneath the stages a band reads substrate, the canonical codebase, and beneath that a band holds the six undercurrents: Accountability, Security, Provenance, Observability, Economics, and Entropy. The Execution and Learning stages are filled and outlined more heavily."}

### In the Loop, at Run Time {#sec-17-1-1}

Inside Chapter 15, exploration runs while the clock ticks directly on your active task. <!-- spine --> The system proposes code, invokes an evaluator, inspects the score, and revises iteratively until a candidate clears the contract or exhausts its budget. Imagine a routing-table compiler executing a fresh greedy search after every link change, adapting closely to tonight's topology while paying the full evaluation bill each time. <!-- spine -->

### In the Weights, at Training Time {#sec-17-1-2}

Training time offers the second location for that exact same optimization work. Compare the two rows of Figure 17-2, where the Verification gate stays fixed on the far right while exploration shifts left behind a dotted offline boundary. <!-- spine --> You run the loop offline across a task family and distill winners into frozen weights, so each fresh arrival emits one candidate straight to the gate. <!-- spine --> Every runtime error then traces back to the task distribution baked in before release.

![Figure 17-2. Two search locations: per task at run time above, or offline in training emitting one gated artifact below.](../figures/ch17/fig-17-2-two-places-search.svg){#fig-17-2 alt="Two stacked flow diagrams sharing a vertically aligned Gate box on the far right. The top row, labeled Run time, leads from Problem into a dashed loop of Propose, Evaluate, and Revise marked k passes per task and cost c_loop each, then to Selected artifact and Gate. The bottom row splits along a dotted vertical line. Left of the line, a light gray Offline training zone leads from Task family through a training search loop marked fixed cost C_train into a dark bold-bordered box labeled Frozen weights. Right of the line, New problem feeds through one thick solid arrow labeled 1 pass and cost c_shot to First artifact and the same Gate box."}

### Amortization {#sec-17-1-3}

Amortization converts variable search expense into a fixed upfront investment, because training pays once across a distribution so inference emits one draft. <!-- spine --> Search relocates instead of vanishing. Across millions of stable arrivals, your per-task cost drops sharply, yet upfront training backfires whenever the task distribution drifts early and strands compute inside obsolete weights. <!-- illustrative --> Rebuilding stale weights turns cheap inference back into an engineering tax. <!-- index: amortization -->
