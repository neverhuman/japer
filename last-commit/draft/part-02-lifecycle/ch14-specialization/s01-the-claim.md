## The Claim {#sec-14-1}

> **Thesis.** I believe fine-tuning a 30–100B coding model on canonical code is a large win. <!-- T-06 -->
>
> **Evidence today.** This book's sources contain a configured tier slot and a qualification procedure, alongside external research near 32B parameters, with no training run, dataset, or evaluation [A-05] [DECISION: D-34]. <!-- R-AD-08 R-AD-09 -->
>
> **Test.** Experiment E-4 crosses canonical against legacy code by base against tuned model on held-out family and time splits, amortizing training cost [E-4] [EXPERIMENT NOT RUN]. <!-- E-4 -->

### Smaller Model, Narrower World {#sec-14-1-1}

General coding models reserve vast capacity for frameworks your repositories reject. A *canonical specialist*{.def} is an open-weight coding model in a compact class (here 30 to 100 billion total parameters) post-trained on one organization's canonical repositories and accepted trajectories. <!-- T-06 --> That wager completes the third of three remedies introduced in Chapter 4, pairing a tight standard with tailored weights. <!-- spine --> Humans onboard to repository conventions once, while stateless workers repay ambiguity on every turn. Shrinking code variety lets smaller weights emit your billing-event retry contract reliably instead of guessing across twelve competing styles. <!-- illustrative --> <!-- index: canonical specialist; T-06; E-4; Thesis -->

### What Would Make It True {#sec-14-1-2}

Clean demos on familiar folders establish nothing about generalization. On unseen repository families from a later time window, a tuned checkpoint must beat its base on canonical tasks because tuning cut per-leaf inference entropy instead of memorizing filenames. <!-- E-4 B-09 --> Those gains must also clear a named hosted baseline once compute, evaluation, and failed runs enter amortized cost per validated outcome. <!-- E-4 B-09 -->

### What Would Make It False {#sec-14-1-3}

Four outcomes overturn the thesis, and I treat a null result as useful because it steers budget toward sharper contracts and checks [AUTHOR: approve]. First, generic-trajectory tuning could match canonical tuning at equal spend. <!-- B-09 --> Second, gains could collapse on untouched families or newer snapshots. <!-- E-4 --> Third, retrieval alone might explain the jump. <!-- B-09 --> Fourth, your canon could let the untuned base pass E-3, winning operationally without training. <!-- E-3 B-09 -->
