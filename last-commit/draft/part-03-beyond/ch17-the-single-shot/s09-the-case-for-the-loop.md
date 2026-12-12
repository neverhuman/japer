## The Case for the Loop {#sec-17-9}

Three structural arguments keep iterative loops central even as foundation models grow stronger and cheaper.

### Feedback Is Information {#sec-17-9-1}

Executing a candidate against the target environment reveals information absent from your specification. Every compiler rejection, memory profile, latency spike, and counterexample trims the remaining space of viable implementations. Chasing a rare deadlock triggered by a hardware race takes one live execution trace that a million pretraining runs miss. <!-- illustrative --> Forbidding feedback surrenders the cheapest signal engineering owns.

### Problems Outside the Training Families {#sec-17-9-2}

Pretrained weights excel inside past workload shapes and degrade quietly outside them. No-free-lunch bounds rule out a universal shortcut across unstructured objectives because speedups inside one family rest on structural priors that break elsewhere. When product rules shift, memory layouts change, or adversaries reshape traffic, frozen weights guess from yesterday's map while an iterative loop inspects live terrain.

### Verification Does Not Go Away {#sec-17-9-3}

First-artifact commitment shrinks proposal latency while leaving verification unchanged, honoring Principles 1 and 7. <!-- spine --> You still write the contract, guard the protected oracle, and audit the release receipt because unchecked speed multiplies defects faster. Loops stall when evaluators take hours or latency budgets close after one call, keeping both approaches complementary. <!-- spine --> <!-- index: Verification; oracle; validation stack -->
