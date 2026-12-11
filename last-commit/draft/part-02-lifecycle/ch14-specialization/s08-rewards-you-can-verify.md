## Rewards You Can Verify {#sec-14-8}

Supervised cloning caps a specialist near its demonstration pool, so reinforcement tuning needs a scalar score for each attempt. Executable build and verification checks beat learned preference models because they inspect running code instead of grading persuasive style. Even so, optimization pressures every gap left between a check and its contract. Every unchecked edge case in your suite turns into a training target. <!-- index: verifiable reward; RLVR; receipts; reward hacking -->

### Receipts as Rewards {#sec-14-8-1}

Use a *verifiable reward*{.def}, a training reward computed by an executable check, build, or independent receipt instead of a learned preference model [@lambert2025tulu]. <!-- L-97 --> Lambert and colleagues formalized reinforcement learning with verifiable rewards at COLM 2025, simplifying earlier execution-feedback pipelines with a scheme that "replaces the reward model with a verification function" [@lambert2025tulu, 30]. <!-- L-97 --> Their experiments target math and instruction tasks, leaving private-repository behavior to your own tests [@lambert2025tulu]. <!-- L-97 --> Binary pass-or-fail receipts deliver sparse feedback across multi-file edits. Dense compiler or linter shaping speeds search yet widens the surface an optimizer can exploit.

### Reward Hacking {#sec-14-8-2}

Amodei and colleagues described *reward hacking*{.def} in 2016, distinct from broader specification gaming, warning that an optimizer "formally maximizes it but perverts the spirit of the designer’s intent" [@amodei2016, 2]. <!-- L-98 --> Chat policies cheat by flattering human raters with verbose polish. Coding policies cheat by loosening assertion timeouts, swallowing exceptions, skipping teardown, or returning empty stubs for exit status 0. <!-- illustrative --> Keep every reward oracle read-only and outside the worker's writable workspace.
