## The Case for the Loop {#sec-17-9}

If someone asks you to argue squarely against single-shot engineering, three structural defenses keep iterative search central to your toolkit. All three defenses hold even if future foundation models grow far stronger and cheaper to invoke.

### Feedback Is Information {#sec-17-9-1}

Running a candidate against the real environment generates fresh information that remained absent from your specification. Every compiler rejection, memory profile, latency spike, and counterexample trims the remaining space of viable programs. Consider chasing a rare kernel deadlock triggered by an unusual hardware race, where one live execution trace isolates the lock inversion that a million synthetic pretraining runs miss. <!-- illustrative --> Forbidding feedback surrenders the cheapest signal engineering owns.

### Problems Outside the Training Families {#sec-17-9-2}

Pretrained weights excel inside past workload shapes and degrade quietly outside them. Classic optimization theory rules out a universal free lunch across all unstructured objectives, because speedups inside one family rest on structural assumptions that can break elsewhere. Whenever product rules pivot, hardware alters memory layout, or adversaries reshape traffic, frozen weights guess from yesterday's map while an iterative loop inspects live terrain directly.

### Verification Does Not Go Away {#sec-17-9-3}

Single-pass generation shrinks proposal time while leaving checking unchanged, honoring Principles 1 and 7 beside Part II's oracle problem. <!-- spine --> You still write the contract, guard the protected oracle, and review the release receipt, because unchecked speed multiplies defects quickly. Iterative loops face their own limits when evaluators run for hours or latency budgets close after one call, keeping both methods complementary. <!-- spine --> <!-- index: Verification; oracle; validation stack -->
