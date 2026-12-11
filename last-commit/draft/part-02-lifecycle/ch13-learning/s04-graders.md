## Graders {#sec-13-4}

Frozen tasks stay silent until you pair each contract clause with scoring logic matched to its ambiguity.

### Executable, Model-Based, and Human {#sec-13-4-1}

A *grader*{.def} is scoring logic, whether executable, model-based, or human, that turns an agent output or trace into a pass-fail verdict or numeric score [@grace2026]. <!-- L-87 --> In a January 2026 vendor engineering post, Grace and colleagues write that "Agent evaluations typically combine three types of graders: code-based, model-based, and human" [@grace2026]. <!-- L-87 --> Here, executable corresponds to their code-based tier. Their comparison tables present human calibration as a human-grader strength and needing it as a model-based weakness, offered as practitioner judgment instead of empirical measurement [@grace2026]. <!-- L-87 --> Consider an API deprecation refactor. An executable grader compiles the repo, runs contract tests, and scans the syntax tree for zero remaining callers, while a model-based grader checks the migration note against four binary items covering breaking change, replacement, rollback, and invented flags. <!-- illustrative --> Human graders resolve edge cases where brittle regexes reward keyword stuffing. Table 13-1 contrasts the three options.

Table: Table 13-1. Three grader types compared by target, run cost, and primary failure mode.

| Grader type | Checks | Cost and speed | Primary failure mode |
| ------------- | --------------- | ------------ | --------------- |
| Executable | Deterministic state, schema, output | Low, fast, repeatable | Brittle rules, misses unstated intent |
| Model-based | Rubric quality, trace reasoning | Moderate, slower, variable | Judge bias, drift without calibration |
| Human | Judgment, ambiguity, calibration | High, slow, scarce | Fatigue, inconsistency across reviewers |

### Grading the Grader {#sec-13-4-2}

Because a model-based grader is itself a stochastic model with shared pretraining biases, uncalibrated scores rise even when output quality falls. Silent judge-model upgrades also bend trend lines independently of the worker under test. Zheng and colleagues studied "LLM-as-a-judge" on open-ended chat assistants, testing mainly one commercial model, and documented position, verbosity, self-enhancement, and limited-reasoning biases [@zheng2023] [DECISION: D-24]. <!-- L-88 --> Because their study examined open-ended chat rather than executable code or agents, I port those bias audits directly onto every rubric grader before trusting its trend line [@zheng2023]. <!-- L-88 --> Replace vague five-point prompts with binary rubrics, pin the judge-model snapshot, swap slot order on pairwise checks, and audit scores monthly against 20 blind human-labeled diffs. <!-- illustrative --> <!-- index: grader; executable grader; model-based grader; human grader; LLM-as-a-judge; calibration -->
