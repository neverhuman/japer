## Graders {#sec-13-4}

Frozen tasks stay silent until you pair each contract clause with scoring logic matched to its ambiguity. A *grader*{.def} is executable, model-based, or human scoring logic that turns an agent output or trace into a pass-fail verdict or numeric score [@grace2026]. <!-- L-87 --> Grace and colleagues wrote in January 2026 that "Agent evaluations typically combine three types of graders: code-based, model-based, and human" [@grace2026]. <!-- L-87 --> On an API deprecation order, an executable grader compiles the package and scans the AST for zero remaining callers. A model-based grader checks the migration note against four binary rubric items. A human grader settles ambiguous wording edge cases (Table 13-1). <!-- illustrative -->

Table: Table 13-1. Three grader types compared by target, run cost, and primary failure mode.

| Grader type | Checks | Cost and speed | Primary failure mode |
| ------------- | --------------------------------- | -------------------- | ------------------------------------ |
| Executable | Deterministic state, schema, output | Low, fast, repeatable | Brittle rules, misses unstated intent |
| Model-based | Rubric quality, trace reasoning | Moderate, slower | Judge bias, drift without calibration |
| Human | Judgment, ambiguity, calibration | High, slow, scarce | Fatigue, reviewer inconsistency |

Uncalibrated model judges drift quietly when provider weights update or prompt biases skew scores. Zheng and colleagues documented position, verbosity, self-enhancement, and reasoning biases across "LLM-as-a-judge" setups [@zheng2023]. <!-- L-88 --> Audit every rubric grader before trusting its trend line [@zheng2023]. Replace vague five-point scales with binary checks, pin judge model snapshots, swap pairwise answer slots, and calibrate monthly against 20 blind human-labeled diffs. <!-- L-88 illustrative --> I treat an uncalibrated model judge as a noisy linter rather than a promotion gate. <!-- index: grader; executable grader; model-based grader; human grader; LLM-as-a-judge; calibration -->
