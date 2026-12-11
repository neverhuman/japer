## The Lifecycle and the Undercurrents in the Single Shot {#sec-17-12}

Placing single-shot models back inside the full lifecycle prevents blind spots. Borrowing the lifecycle undercurrents frame from Joe Reis and Matt Housley keeps your operational duties anchored to the shipped artifact instead of emission speed [@reis2022] [DECISION: D-12]. <!-- L-05 spine -->

### Where the Single Shot Sits on the Lifecycle {#sec-17-12-1}

Offline training belongs inside Learning, where historical campaigns, task generators, and evaluators update parameters between releases. <!-- spine --> Online emission sits inside Execution, replacing a multi-step draft loop with one forward pass and deterministic lowering. Verification, Integration, and every return path stay anchored in place. A rejected single-shot candidate bounces back to Execution or escalates to Intent whenever the specification demands something impossible. All six original stages suffice for the job. <!-- spine --> <!-- index: Execution; Learning; Verification; campaign -->

### Accountability for a First Answer {#sec-17-12-2}

*Which person answers for this change?* <!-- spine --> Speed leaves ownership unchanged, because an automated forward pass lacks awareness of business risk and stops on human command alone. Whoever activates the release keeps authority over the stop control and owns incidents caused by the emitted executable, whether a person typed it, a search loop evolved it, or frozen weights emitted it cold. Chapter 19 addresses accountability and containment in full. <!-- spine --> <!-- index: accountability -->

### Provenance of What the Solver Was Trained On {#sec-17-12-3}

*Can we show where every part came from and what we may do with it?* <!-- spine --> Suppose a trained query rewriter emits an idiom restricted by an incompatible source license. Pre-fit corpus lineage linking checkpoints back to training sets and manifests lets operators trace which inputs contributed to that artifact and rebuild cleanly after dropping a tainted batch. Hash receipts and output gates still maintain strong downstream traceability even when weight-level attribution stays coarse. Chapter 20 examines provenance and ownership in depth. <!-- spine --> <!-- index: provenance -->

### Economics: Amortized Training Against Run-Time Search {#sec-17-12-4}

*What did a validated outcome cost in attention, time, tokens, compute, and energy?* <!-- spine --> Following Principle 12, amortize upfront training, failed runs, synthetic data generation, and periodic retraining across validated outcomes instead of raw emissions. <!-- spine --> Cheap drafts rejected by the gate burn compilation cycles and reviewer minutes while stalling delivery. One-pass weights also reshape security around model extraction, observability around drift detection, and entropy inside retraining pipelines, though accountability, provenance, and economics feel the shift first. <!-- spine --> <!-- index: economics -->

> **Questions to Ask.** <!-- index: Questions to Ask -->
>
> - Was the scored artifact the exact first emission, hashed before any verifier ran?
> - Which baseline ruled out selection from a closed library of known recipes?
> - Were delivery, novelty, and held-out utility measured on the exact same committed bytes?
> - What is the full denominator behind every displayed win rate or curated gallery?
> - Are failed training runs and expected retraining cycles counted inside fixed training cost?
> - Who independently replayed the frozen manifest outside the team that trained the solver? <!-- spine E-7 B-10 -->

> **Try It.** Pick one public announcement claiming a model created a complete engineering solution in one pass. Draw a three-row table covering delivery, novelty, and held-out utility. Note which row the announcement's actual report supports, then write down the concrete test and full denominator required to check the remaining two. <!-- spine --> <!-- index: Try It -->
