## What First-Artifact Commitment Means {#sec-17-4}

Loose slogans blur first-artifact commitment with fast hidden loops, so the mechanism needs an operational definition before any score counts. The thesis box below states the claim on trial across this chapter. <!-- T-07 --> <!-- index: Thesis; T-07 -->

> **Thesis.** I believe foundation models are arriving that go from a problem to an executable solution in one pass. <!-- T-07 -->
>
> **Evidence today.** Unpublished author manuscripts report millisecond warm source emission on a small synthetic pilot and wins against a recipe ensemble in a separate track (Section 17.7), yet split delivery from utility across separate designs with no external replay. Section 17.6 runs four automated E-7 arms on 12 unseen Python suites behind a SHA-256 hash wall, leaving matched-tier runs, the human-expert arm, and independent replay open. <!-- T-07 R-EZ-01 R-EZ-02 R-EZ-03 B-10 E-7 -->
>
> **Test.** Full five-arm Experiment E-7 on unseen task families behind a forbidden-feedback boundary, adding matched-tier controls, a human-expert arm, and independent replay beyond the four-arm automated Python pilot. <!-- E-7 -->

I retire the popular phrase "single-shot" across this book because it misleads engineers into imagining one literal neural forward pass across a whole file. An autoregressive model runs one forward pass per emitted token, executing thousands of internal passes to emit a 300-line module. <!-- spine --> The exact engineering property is *first-artifact commitment*{.def}: a trained solver accepts a problem specification and hash-locks an executable first artifact before any task-specific external feedback, answer lookup, compiler diagnostic, or best-of-many selection runs. <!-- T-07 spine --> <!-- index: first-artifact commitment -->

That boundary excludes three disguised run-time searches. Nearest-neighbor lookup retrieves stored code instead of synthesizing it, while sampling ten kernels, timing each build, and returning the fastest performs hidden reranking. Feeding compiler errors back to patch syntax reopens an external repair loop. Latency-sensitive teams may gladly ship best-of-four under 50 ms, yet engineers should label it reranked inference rather than first-artifact commitment. <!-- illustrative --> Fixed input normalization, deterministic compilation with fixed flags (recording build errors as failures), and offline pretraining all stay allowed provided declared budgets include upfront training cost. <!-- spine -->
