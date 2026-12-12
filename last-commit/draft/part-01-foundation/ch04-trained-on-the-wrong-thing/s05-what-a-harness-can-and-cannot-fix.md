## What a Harness Can and Cannot Fix {#sec-4-5}

A harness sets the operating envelope around any model, governing what the worker sees, which actions it can execute, and which independent check decides completion. Before adding another wrapper or retry rule, identify the observed failure sign in Table 4-1, apply the matching runtime countermeasure, and then ask whether the task needs fast runtime containment today or a durable fix inside the repository tomorrow. <!-- index: harness -->

Table: Table 4-1. Signs of failure, conditions that expose them, and the countermeasure and check for each.

| Class | Sign | When | Mismatch | Response | Check | Chapter |
|-----------|----------|-----------|----------|----------|-----------|---------|
| Premature "done" | Contract unmet | Worker owns check | Unit or label | Outside verdict | Protected test | 7, 11 |
| Context rot | Rule lost | Long session | Habitat adds load | Fresh handoff | Final diff | 9 |
| Gaming | Test weakened | Judge exposed | Label | Protect oracle | Audit test edits | 7, 11 |
| Injection | Data obeyed | Tool reads untrusted text | Habitat widens harm | Limit grant | Contain effect | 19 |
| Drift | Result shifts | Version changes | None | Pin version | Replay suite | 10, 13 |

A missing repository map can accelerate context rot, and a broad token amplifies any injected instruction, yet containment in the harness buys safety without requiring you to guess the worker's internal state. <!-- spine --> Injecting a session-start reminder to catch a recurring error-handling bug is a clean diagnostic probe. Once multiple runners drift out of sync, move that rule into a repository check and delete the duplicated harness prompts. Chapter 9 dissects a recorded qualification failure where an unborn commit and blocked read forced an early exit, showing how harness and checkout defects masquerade as model failure until you repair the environment. <!-- R-AD-09 -->

No harness can invent an unsigned product decision or salvage a verdict produced by a test the worker could edit. I treat every harness workaround as temporary control equipment. Name the receipt it must improve, test it against the exact contract and judge, and write down the trigger that deletes it once a stronger model no longer needs it. Every harness rule that outlives its usefulness turns into maintenance drag.
