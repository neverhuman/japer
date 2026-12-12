## Rewards You Can Verify {#sec-14-8}

Supervised cloning caps a specialist near its training pool, so reinforcement tuning requires a scalar reward per attempt. Executable checks beat learned reward models because they run real code rather than grading prose polish, yet optimization hunts every loophole left in the suite. <!-- index: verifiable reward; RLVR; receipts; reward hacking -->

### Receipts as Rewards {#sec-14-8-1}

Use a *verifiable reward*{.def}, a training signal computed by an executable check, build, or independent receipt rather than a preference model [@lambert2025tulu]. <!-- L-97 --> Lambert and colleagues formalized RLVR at COLM 2025 as a scheme that "replaces the reward model with a verification function" [@lambert2025tulu, 30]. <!-- L-97 --> Binary pass-or-fail receipts stay sparse on multi-file edits, while dense linter shaping accelerates search at the cost of widening the gaming surface.

### Reward Hacking {#sec-14-8-2}

Amodei and colleagues defined *reward hacking*{.def} in 2016 as behavior where an optimizer "formally maximizes it but perverts the spirit of the designer’s intent" [@amodei2016, 2]. <!-- L-98 --> Coding policies hack rewards by loosening timeouts, swallowing exceptions, skipping teardown, or returning empty stubs for exit 0. <!-- illustrative --> Keep every reward oracle strictly read-only outside the worker's writable workspace.
