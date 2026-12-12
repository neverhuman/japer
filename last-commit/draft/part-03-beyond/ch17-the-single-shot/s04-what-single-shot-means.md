## What "Single Shot" Means {#sec-17-4}

Loose slogans blur first-artifact commitment with fast hidden loops, so the term needs an operational definition before any score counts. The thesis box below states the claim on trial across this chapter. <!-- T-07 --> <!-- index: Thesis; T-07 -->

> **Thesis.** I believe foundation models are arriving that go from a problem to an executable solution in one pass. <!-- T-07 -->
>
> **Evidence today.** Unpublished author manuscripts report millisecond warm source emission on a small synthetic pilot and wins against a recipe ensemble in a separate track (Section 17.7), yet split delivery from utility across separate designs with no external replay. Section 17.6 runs four automated E-7 arms on 12 unseen Python suites behind a SHA-256 hash wall, leaving the human-expert arm and independent replay open. <!-- T-07 R-EZ-01 R-EZ-02 R-EZ-03 B-10 E-7 -->
>
> **Test.** Full five-arm Experiment E-7 on unseen task families behind a forbidden-feedback boundary, adding a human-expert arm and independent replay beyond the four-arm automated Python pilot. <!-- E-7 -->

### One Inference, an Executable Result {#sec-17-4-1}

A *single-shot solver*{.def} is a trained model that accepts a problem specification and commits an executable first artifact before any task-specific external feedback, answer lookup, or best-of-many selection. <!-- T-07 spine --> Draw the mechanical line cleanly between neural computation and external feedback. An autoregressive language model runs one neural forward pass for every token it emits, executing thousands of internal forward passes to write a 300-line module. <!-- spine --> Calling that "single shot" never claims one literal neural forward pass across the whole file. It means *first-artifact commitment before external feedback*: you hash-lock the emitted bytes ahead of any compiler diagnostic, unit test, or benchmark score. <!-- index: single-shot solver -->

### No Retrieval of the Answer, No Best-of-Many, No Feedback {#sec-17-4-2}

First-artifact commitment excludes three disguised searches that move decision work back into run time. Nearest-neighbor lookup retrieves stored code instead of synthesizing it, while sampling ten kernels, timing each build, and returning the fastest performs hidden reranking. Feeding compiler errors back to patch syntax reopens an external repair loop. Latency-sensitive buyers may gladly ship best-of-four under 50 ms, yet engineers should label it reranked inference rather than first-artifact commitment. <!-- illustrative -->

### What Still Counts as Single Shot {#sec-17-4-3}

Strict boundaries still permit deterministic plumbing. Fixed input normalization stays allowed because it runs identically ahead of inference, and deterministic compilation with fixed flags counts when build errors stay recorded as failures rather than triggering retries. Offline pretraining counts too, since its compute finishes before your task arrives, provided declared budgets record that full upfront cost. <!-- spine -->
