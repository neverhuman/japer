## One Diagnosis, Three Remedies {#sec-4-4}

Trace the missing fact to the first place that could preserve it for another worker. A house convention belongs with the code that follows it. Evidence that the right change shipped belongs with the platform that can identify the release. A learned preference requires a collection of accepted examples and a way to judge the model that learns them. Choosing among these remedies changes who owns the repair and how the team can tell whether it helped.

Follow the two arrows into the weights in Figure 4-4. What examples would a change to the code or platform make available for training?

![Figure 4-4. Code, platform and weights in the proposed order. Training draws on conventions in the code and accepted changes recorded by the platform.](../figures/ch04/fig-04-4-three-remedies.svg){#fig-4-4 alt="One diagnosis covers five mismatches. Three remedy boxes follow from left to right: the code, a canon; the platform, a forge; and the weights, evals, traces and a specialist. An upper arrow takes code in one shape to the weights. A lower arrow takes accepted changes and their traces from the platform to the weights. The suggested order starts with changes that are easier to reverse. Relative costs have not been measured."}

<!-- spine -->

### Reshape the Code: The Canon (Chapter 6) {#sec-4-4-1}

The code remedy is a *canon*{.def}: a normative, versioned, tool-enforced standard for how code in a repository is shaped. <!-- spine --> Start with the place where a reviewer repeatedly has to explain the same convention. Write the rule narrowly enough that two people would agree on a violation. Give its check an example that fails and a nearby example that passes. The latter matters when the proposed simplification would forbid a legitimate alternative. <!-- index: canon -->

A convention enforced only through review asks every reviewer to remember it and every new worker to rediscover it. Moving it into a local check lets the worker see the consequence before handing off the change. The rule still has a cost. Someone must decide how to handle the exception and keep the check in step when the underlying convention changes. That work belongs in any comparison of the remedies.

### Rebuild the Platform: The Forge (Chapter 12) {#sec-4-4-2}

The platform remedy is a *forge*{.def}: the system of record for changes, where they are admitted, gated, merged, released, and traced. <!-- spine --> Suppose the rule is clear but the passing receipt names a revision that has since changed. Writing a more emphatic check into the contributor guide leaves the same hole. At admission, record the candidate and what it seeks to change. At the gate, bind the verdict to that candidate. When the candidate changes, the old receipt remains evidence about its old object. <!-- index: forge -->

The release identity then gives the operator a way to connect later behavior with the change the gate saw. Readers of the record can disagree about whether a window was long enough and still agree which release they observed. A platform built this way preserves a disagreement a team can investigate. This chapter proposes no separate controlled trial of the platform remedy.

### Retrain the Model: Evals, Traces, and a Specialist (Chapters 13–14) {#sec-4-4-3}

If the team can distinguish accepted work from rejected attempts, it can consider training a specialist. Build an evaluation set that cannot be memorized from the training set. Hold out entire repository families and later work, and measure a candidate under the serving limits it would face. Otherwise a familiar file layout or an easy route can masquerade as learning the engineering task.

E-4 proposes comparing base and tuned models on code that follows the standard and code outside it, charging training cost to the validated work it serves [EXPERIMENT NOT RUN]. <!-- E-4 --> Keep the result open until the comparison exists. A candidate with a cheaper call still has to deliver accepted changes cheaply enough to cover the attempts, the qualifying tests and the work needed to keep it in service. The decision is which traffic it can earn under those conditions.

### Why the Order Is Code First {#sec-4-4-4}

I would first change the smallest durable thing that can answer the next worker's question [AUTHOR: approve]. A local convention is relatively easy to inspect and reverse. E-3 and E-4 would test the code and training remedies, respectively. Those trials remain open. <!-- E-3 E-4 --> A platform rule can reach every order that crosses the gate, including those that never needed the repair. A training decision commits the team to curating data and measuring a new candidate. The order is an engineering preference with dependencies. A team that cannot say which traces belong to accepted work has no defensible way to select those traces for training.

The ordering changes when the missing fact is inherently a platform fact. A local style check cannot identify the release running for a customer. Record the release there first. The point of diagnosing the failure is to put the fact where someone with authority can observe it.

> **My Advice.** If another model is already qualified, swapping it in can be a cheap experiment. The next model may not need the fix you were about to build. As of December 2026, I would allow one swap per failure class [DECISION: D-17]. <!-- D-17 --> If the same class comes back on the new model, stop swapping and fund the place its mismatch names, or the harness if no mismatch stands behind it [AUTHOR: approve].
