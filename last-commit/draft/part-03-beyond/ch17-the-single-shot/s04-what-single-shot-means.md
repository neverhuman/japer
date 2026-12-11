## What "Single Shot" Means {#sec-17-4}

Loose slogans blur one-pass generation with fast hidden loops, so the label requires a testable definition before any measurement counts. The thesis box below states the claim on trial across this chapter. <!-- T-07 --> <!-- index: Thesis; T-07 -->

> **Thesis.** I believe foundation models are arriving that go from a problem to an executable solution in one pass. <!-- T-07 -->
>
> **Evidence today.** Unpublished author manuscripts (†) report millisecond warm source emission on a small synthetic pilot and wins against a recipe ensemble in a related track (detailed in Section 17.7), yet split delivery from utility across separate designs with no independent replay [A-07]. Section 17.6 runs four automated E-7 arms on twelve unseen Python suites behind a hash wall, keeping human-expert baselines and outside replay open. <!-- T-07 R-EZ-01 R-EZ-02 R-EZ-03 B-10 E-7 -->
>
> **Test.** Full five-arm Experiment E-7, the first-artifact test on fresh task families behind a forbidden-feedback boundary, adding a human-expert arm and independent replay beyond the four-arm automated Python pilot [E-7] [EXPERIMENT NOT RUN]. <!-- E-7 -->

### One Inference, an Executable Result {#sec-17-4-1}

A *single-shot solver*{.def} is a trained model that takes a problem specification and emits an executable artifact in one forward pass, with no answer retrieval, best-of-many selection, or verifier feedback before commitment. <!-- T-07 spine --> Suppose you feed it an image-resize specification, receive kernel source code on the initial reply, and lock those bytes before running tests. <!-- index: single-shot solver -->

### No Retrieval of the Answer, No Best-of-Many, No Feedback {#sec-17-4-2}

First-emission commitment excludes three disguised searches, because each shifts extra decision work into run time behind a one-pass label. Nearest-neighbor lookup recalls a stored answer instead of building one, while sampling ten kernels, timing each build, and returning the fastest performs hidden reranking. Returning compiler errors to patch syntax reopens a loop. Latency-focused buyers may gladly ship best-of-four under 50 ms, yet engineers should classify it as reranked inference. <!-- illustrative -->

### What Still Counts as Single Shot {#sec-17-4-3}

Tight definitions still permit ordinary deterministic plumbing. Fixed input normalization stays allowed because it applies uniform formatting ahead of inference, and deterministic compilation or lowering with fixed flags counts when build errors record as failures instead of triggering retries. Offline pretraining counts too, because its compute finishes before your task arrives, though declared budgets still track that full upfront bill. <!-- spine -->
