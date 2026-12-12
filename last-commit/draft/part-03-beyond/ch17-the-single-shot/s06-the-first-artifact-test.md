## The First-Artifact Test {#sec-17-6}

The *first-artifact test*{.def} hash-commits a solver's initial candidate before protected evaluation on unseen families under a forbidden-feedback boundary and declared budgets, scoring delivery, novelty, and held-out utility on identical bytes. <!-- E-7 B-10 --> <!-- index: first-artifact test; E-7; B-10 -->

### Unseen Task Families {#sec-17-6-1}

Splits isolate whole task families rather than rescaling familiar inputs: true holdout hands a packing solver irregular 3D containers absent from training rather than resized 2D boxes. <!-- illustrative --> Freeze the manifest beforehand so hard instances stay in scope. <!-- E-7 spine -->

### A Forbidden-Feedback Boundary {#sec-17-6-2}

The *forbidden-feedback boundary*{.def} blocks any external verifier call, score, or compiler diagnostic from steering selection before hash commitment. <!-- E-7 B-10 --> An autoregressive model still runs token-by-token forward passes internally, yet zero external feedback crosses back before the SHA-256 digest locks. <!-- E-7 --> In Figure 17-4, committed bytes cross the twin dashed wall once, failed builds stay in the denominator, and independent replay audits every score. <!-- E-7 B-10 --> <!-- index: forbidden-feedback boundary; protected oracle -->

![Figure 17-4. Structure of the first-artifact test, placing hash commitment ahead of the forbidden-feedback boundary, joint scoring, and independent replay (four-arm pilot in Figure 17-5, human arm and replay open).](../figures/ch17/fig-17-4-first-artifact-test.svg){#fig-17-4 alt="Left-to-right protocol diagram tagged Protocol design. On the left, a box labeled Unseen task families with a frozen manifest and a Declared budgets pill feeds five stacked arms: Single shot first pass at the top in dark bold outline ending in a SHA-256 hash diamond, followed by four thin-bordered arms labeled Retrieval or selection, Best-of-many k, Agent loop, and Person, with the bottom three grouped as declared run-time feedback permitted. A vertical twin dashed wall labeled Forbidden-feedback boundary separates the arms from a shaded Protected evaluator box. A solid arrow carries committed bytes including failures from the hash diamond across the wall, while return arrows for verifier calls, test scores, and compiler errors stop at X emblems on the wall labeled Zero verifier calls back. Inside the evaluator sit Delivery, Novelty, and Held-out utility scored on the same bytes, leading right to a final box labeled Independent replay and E-7 record, Fig. 17-5 pilot, above a scope note stating this is a protocol schematic with a four-arm pilot in Figure 17-5 and the human arm and replay open."}

### Baselines: Retrieval, Best-of-Many, an Agent Loop, a Person {#sec-17-6-3}

Controls isolate competing explanations. Retrieval tests closed-catalog choice [@rice1976], while three arms add escalating external feedback (Table 17-1). <!-- E-7 B-10 -->

Table: Table 17-1. Five arms of the first-artifact test compared under declared budgets.

| Arm | Calls before commit | External feedback | Controls for | Budget logged |
| ---------------- | ---------------- | ---------------- | ---------------- | ---------------- |
| First-artifact | 1 response | None | Subject under test | Amortized train + inference |
| Retrieval or selection | 1 lookup | None | Closed-catalog choice | Index build + query |
| Best-of-many | *k* samples | Gate picks winner | Hidden reranking | *k* inferences + *k* checks |
| Agent loop | *m* turns | Scores steer edits | Iterative repair | Tokens + eval calls + wall clock |
| Person | Bounded | Normal tooling | Human reference | Attention hours + compute |

### Declared Budgets {#sec-17-6-4}

Log pretraining, data synthesis, compilation, retries, wall clock, and human attention upfront so offline spend never poses as free. <!-- E-7 --> Figure 17-5 plots our December 11, 2026 four-arm cryptographic pilot (`experiments/e07_first_artifact/`, 12 unseen Python families x 4 arms = 48 SHA-256 pre-committed evaluations). <!-- E-7 B-10 -->

![Figure 17-5. Four-arm cryptographic first-artifact pilot (E-7, 12 unseen Python algorithmic families x 4 arms = 48 SHA-256 pre-committed evaluations, December 11, 2026), showing joint pass rates (Panel A) and paired held-out margin contrasts with 95% bootstrap intervals (Panel B).](../figures/ch17/fig-17-6-first-artifact-pilot.svg){#fig-17-5 alt="Of 12 families, first submission and best of four pass all joint checks, iterative passes 11 and catalog retrieval passes none. On E7-10 the iterative arm misses the 10 percent utility gate. Tiers and strategies differ."}

Read Figure 17-5 along two separate axes: **held-out utility** and **AST novelty**. <!-- E-7 --> Catalog retrieval delivered 12 of 12 working routines at the `+0.0 pp` reference floor (AST `0.000`), scoring `0 of 12` on the joint novelty gate without implying zero utility. <!-- E-7 --> Never confuse zero AST novelty with useless code when a tested library routine meets the spec. Frontier first-artifact cleared 12 of 12 jointly (`+65.4 pp` margin, AST `0.955`), mid best-of-4 cleared 12 of 12 (`+66.4 pp`, diff `-1.06 pp`, 95% CI `-2.81` to `+0.07 pp`), and mid iterative-4 cleared 11 of 12 (`+65.4 pp`, diff `-0.07 pp`, 95% CI `-2.42` to `+2.24 pp`). <!-- E-7 -->

Note two boundaries directly. First, the pilot pairs a **frontier** tier on first-artifact commitment against a **mid** tier on best-of-4 and iterative-4, confounding model tier with generation strategy until matched-tier runs land. <!-- E-7 --> On `E7-10`, the first submission cleared the utility threshold while the iterative candidate fell short (Figure 17-5). <!-- R-EZ-32 --> The difference between arms cannot tell us whether feedback hurt the same worker. <!-- R-EZ-32 --> The human-expert arm and external replay remain open. <!-- E-7 B-10 -->
