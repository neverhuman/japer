## The Lifecycle and the Undercurrents in the Single Shot {#sec-17-12}

Placing first-artifact models inside the full lifecycle keeps engineering duties tied to the shipped artifact rather than emission speed [@reis2022]. <!-- L-05 spine --> Three undercurrents bite hardest here: Accountability, Provenance, and Economics.

### Where the Single Shot Sits on the Lifecycle {#sec-17-12-1}

Offline training runs inside Learning, where past campaigns, task generators, and evaluators refresh weights between releases. <!-- spine --> Online emission sits inside Execution, replacing external test-and-repair loops with first-artifact commitment and deterministic lowering. Verification, Integration, and every return path stay untouched: a rejected artifact returns to Execution or escalates to Intent whenever the specification is impossible. <!-- spine --> <!-- index: Execution; Learning; Verification; campaign -->

### Accountability for a First Answer {#sec-17-12-2}

Speed leaves ownership unchanged. Whoever activates a release holds stop authority and answers for production incidents whether a person typed the code, a search loop evolved it, or frozen weights emitted it cold. Chapter 19 addresses accountability and containment in full. <!-- spine --> <!-- index: accountability -->

### Provenance of What the Solver Was Trained On {#sec-17-12-3}

Suppose a trained query rewriter emits an idiom restricted by an incompatible source license. Pre-fit corpus lineage linking checkpoints back to training sets and manifests lets operators trace contributing inputs and retrain cleanly after removing a tainted batch. Hash receipts and output gates preserve downstream traceability even when weight-level attribution remains coarse. Chapter 20 examines provenance and ownership in depth. <!-- spine --> <!-- index: provenance -->

### Economics: Amortized Training Against Run-Time Search {#sec-17-12-4}

Under Principle 12, amortize upfront training, failed runs, synthetic data generation, and periodic retraining across validated outcomes rather than raw emissions. <!-- spine --> Cheap candidates rejected at the gate burn compile cycles and reviewer attention while stalling delivery. Table 17-3 summarizes all six undercurrents, pairing these three deep obligations with Security, Observability, and Entropy. <!-- spine --> <!-- index: economics -->

Table: Table 17-3. How the six undercurrents apply to first-artifact generation.

| Undercurrent | Standing obligation | Primary failure mode |
| -------- | -------- | -------- |
| Accountability | Named human owns release activation and stop control | Orphaned cold-emitted change in production |
| Security | Protect weights against extraction and gate outputs | Unvetted artifact bypasses sandbox checks |
| Provenance | Link checkpoints to training lineage and hash commits | Tainted corpus blocks clean regeneration |
| Observability | Monitor drift and post-release accuracy decay | Silent failure as task families shift |
| Economics | Amortize full training and retraining over outcomes | Phantom savings from hiding upfront compute |
| Entropy | Standardize input specs and target lowering flags | Format drift breaks deterministic builds |

<!-- spine -->

> **Questions to Ask.** <!-- index: Questions to Ask -->
>
> - Was the scored artifact the exact first commitment, hashed before any external verifier ran?
> - Did the report separate held-out utility from AST structural novelty instead of equating catalog lookup with zero value?
> - Were delivery, novelty, and held-out utility measured on the exact same committed bytes?
> - Did the comparison match model tiers across strategies, or did tier and strategy vary together?
> - Are failed training runs and expected retraining cycles priced inside fixed training cost?
> - Who independently replayed the frozen manifest outside the team that trained the solver? <!-- spine E-7 B-10 -->

> **Try It.** Pick one announcement claiming a model built an engineering solution on its first shot. Draw a three-row table covering delivery before external feedback, constructive novelty, and held-out utility. Mark which row the report verifies, then specify the missing test, model-tier control, and full denominator required to judge the remaining two. <!-- spine --> <!-- index: Try It -->
