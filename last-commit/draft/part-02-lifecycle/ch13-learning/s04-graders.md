## Graders {#sec-13-4}

Frozen tasks stay silent until you pair each contract clause with scoring logic matched to its ambiguity.

### Executable, Model-Based, and Human {#sec-13-4-1}

A *grader*{.def} is scoring logic, whether executable, model-based, or human, converting an agent output or trace into a pass-fail verdict or numeric score [@grace2026]. <!-- L-87 --> Grace and colleagues note in January 2026 that "Agent evaluations typically combine three types of graders: code-based, model-based, and human" [@grace2026]. <!-- L-87 --> On an API deprecation task, an executable grader compiles and scans the AST for zero remaining callers, a model-based grader checks the migration note against four binary rubric items, and a human grader settles subtle edge wording (Table 13-1). <!-- illustrative -->

Table: Table 13-1. Three grader types compared by target, run cost, and primary failure mode.

| Grader type | Checks | Cost and speed | Primary failure mode |
| ------------- | --------------------------------- | -------------------- | ------------------------------------ |
| Executable | Deterministic state, schema, output | Low, fast, repeatable | Brittle rules, misses unstated intent |
| Model-based | Rubric quality, trace reasoning | Moderate, slower | Judge bias, drift without calibration |
| Human | Judgment, ambiguity, calibration | High, slow, scarce | Fatigue, reviewer inconsistency |

### Grading the Grader {#sec-13-4-2}

Uncalibrated model judges drift when weights update silently or biases distort scores. Zheng and colleagues documented position, verbosity, self-enhancement, and reasoning biases in "LLM-as-a-judge" evaluations [@zheng2023]. <!-- L-88 --> Port those audits onto every rubric grader before trusting its trend line [@zheng2023]: replace fuzzy five-point scales with binary checks, pin judge snapshots, swap pairwise slots, and calibrate monthly against 20 blind human-labeled diffs. <!-- L-88 illustrative --> <!-- index: grader; executable grader; model-based grader; human grader; LLM-as-a-judge; calibration -->
