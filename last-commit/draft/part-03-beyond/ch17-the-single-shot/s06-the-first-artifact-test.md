## The First-Artifact Test {#sec-17-6}

The *first-artifact test*{.def} is an evaluation protocol that hash-commits a solver's first emitted artifact before protected evaluation on unseen task families, under a forbidden-feedback boundary and declared budgets, scoring delivery, novelty, and held-out utility on the same bytes against named baselines [E-7] [EXPERIMENT NOT RUN]. <!-- E-7 B-10 --> <!-- index: first-artifact test; E-7; B-10 -->

### Unseen Task Families {#sec-17-6-1}

Splits must isolate whole task families instead of shuffling near-identical problem instances. Changing random seeds or rescaling two-dimensional boxes tests interpolation inside familiar territory, whereas true holdout evaluation hands a bin-packing solver irregular three-dimensional containers governed by constraints missing from training. Freeze your manifest before inference begins so every hard instance stays permanently in scope. Even strict manifests face leakage risk, because subtle correlations inside synthetic problem generators can silently cross split lines. <!-- E-7 spine -->

### A Forbidden-Feedback Boundary {#sec-17-6-2}

Commitment happens behind an explicit isolation wall. The *forbidden-feedback boundary*{.def} is the isolation wall that prevents any verifier call, test score, or compiler diagnostic from influencing candidate selection before the first artifact is hash-committed. <!-- E-7 B-10 --> Trace Figure 17-4 left to right and pause at the twin dashed barrier, where the single-shot arm seals a SHA-256 digest before any byte reaches the protected evaluator. <!-- E-7 B-10 --> Every failed build crosses that barrier too, staying permanently inside the denominator. An independent replay stage closes the pipeline at right, rerunning the frozen manifest to confirm every recorded score. <!-- E-7 B-10 --> <!-- index: forbidden-feedback boundary; protected oracle -->

![Figure 17-4. Structure of the first-artifact test, placing hash commitment ahead of the forbidden-feedback boundary, joint scoring, and independent replay.](../figures/ch17/fig-17-4-first-artifact-test.svg){#fig-17-4 alt="Left-to-right protocol diagram. On the left, a box labeled Unseen task families with a frozen manifest and a Declared budgets pill feeds five stacked arms: Single shot first pass at the top in dark bold outline ending in a SHA-256 hash diamond, followed by four thin-bordered arms labeled Retrieval or selection, Best-of-many k, Agent loop, and Person, with the bottom three grouped as declared run-time feedback permitted. A vertical twin dashed wall labeled Forbidden-feedback boundary separates the arms from a shaded Protected evaluator box. A solid arrow carries committed bytes including failures from the hash diamond across the wall, while a return arrow stops at an X on the wall labeled Zero verifier calls back. Inside the evaluator sit Delivery, Novelty, and Held-out utility scored on the same bytes, leading right to a final box labeled Independent replay and E-7 record."}

### Baselines: Retrieval, Best-of-Many, an Agent Loop, a Person {#sec-17-6-3}

Raw scores earn weight only beside controls matched to each competing explanation. Because algorithm selection handles structured families well through catalog choice [@rice1976], a retrieval arm checks for hidden lookup, while three stronger arms reintroduce escalating run-time search feedback as summarized in Table 17-1. <!-- L-63c E-7 B-10 -->

Table: Table 17-1. Five arms of the first-artifact test compared under declared budgets.

| Arm | Calls before commit | Verifier feedback | Controls for | Budget logged |
| ---------------- | ---------------- | ---------------- | ---------------- | ---------------- |
| Single shot | 1 | None | Subject under test | Amortized train + inference |
| Retrieval or selection | 1 lookup | None | Memorization / closed catalog | Index build + query |
| Best-of-many | *k* samples | Gate selects winner | Hidden reranking | *k* inferences + *k* checks |
| Agent loop | *m* steps | Scores steer edits | Iterative refinement | Tokens + eval calls + wall clock |
| Person | Bounded | Normal tooling | Human reference | Attention hours + compute |

### Declared Budgets {#sec-17-6-4}

Every arm declares its full resource bill in advance, preventing a heavily trained offline model from masquerading as a cheap bargain beside a starved search loop. Log pretraining compute, data generation, compilation, retries, wall-clock latency, and human attention hours separately so you can compare totals cleanly. <!-- E-7 --> One author manuscript (`†`) reports fitted source code across ten synthetic regression tasks in a median of about 13 ms, leaving joint novelty, held-out utility, and independent replay open [A-07] [E-7] [VERIFY]. <!-- R-EZ-01 E-7 -->
