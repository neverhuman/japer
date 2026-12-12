## Which World Did the Worker See? {#sec-9-4}

Identical weights running identical prompt text face different tasks whenever checkout state, baseline commit, or visible tests drift.

### The Checkout, the Baseline, and the Visible Tests {#sec-9-4-1}

Here is the complete October 18, 2026 `opencode-ssh` post-mortem, told once in full [@admiralty-opencode-ssh]. <!-- R-AD-09 --> Attempt one launched a self-hosted model against a checkout with an unborn Git `HEAD`, no README contract, no visible tests, and no file-edit scope. <!-- R-AD-09 --> Inside five calls, the worker hit a Git lookup error and a refused external read, stalled on `gaps.py`, and let its wrapper exit 0 at 97.565 seconds [@admiralty-opencode-ssh]. <!-- R-AD-09 -->

Trusting exit 0 would have marked that untouched stub green. <!-- R-AD-09 --> Instead, an external verifier exited 1 and caught the stub. <!-- R-AD-09 --> The log classified it as a blocked workflow, "not successful coding or proof that the model cannot solve the task" [@admiralty-opencode-ssh]. <!-- R-AD-09 --> The operator repaired the world around the model: a baseline commit, README contract, read-only visible tests, and a `gaps.py` edit rule. <!-- R-AD-09 --> Attempt two finished in 30.039 seconds with zero escalation, passing all eight oracle methods, 80 seeded cases, and an owner recheck (Table 9-2) [@admiralty-opencode-ssh]. <!-- R-AD-09 --> <!-- index: S-02; baseline commit; visible tests; Table 9-2 -->

Table: Table 9-2. The October 18, 2026 `opencode-ssh` post-mortem: identical model, repaired world [@admiralty-opencode-ssh]. <!-- R-AD-09 -->

| Dimension | Attempt one | Setup-corrected attempt |
|------------|----------------|---------------------------|
| Checkout setup | Unborn `HEAD`, no contract or tests | Baseline commit, contract, tests, `gaps.py` scope |
| Events | Five calls, Git error, refused read | Clean run, zero escalation |
| Elapsed time | 97.565 s (helper exit) | 30.039 s (completion) |
| Helper / verifier | 0 / 1 (stub untouched) | 0 / 0 (8 methods, 80 cases) |
| Verdict | Setup-blocked | Passed (trusted-local loop) |

Multiple setup inputs changed together and the timers measure different endpoints, so Table 9-2 isolates no speedup ratio and qualifies one trusted-local loop rather than native fleet execution [@admiralty-opencode-ssh]. <!-- R-AD-09 --> The operational rule stands: fix the checkout and harness before blaming the model, and never let exit 0 certify shipped code. <!-- R-AD-09 --> <!-- index: Admiralty; trusted_local -->

### A Context Manifest {#sec-9-4-2}

Saved prompts omit live disk state discovered mid-run: `HEAD`, stubs, fixtures, read boundaries, and tool schemas. A *context manifest*{.def} hashes every input forming one run's world before launch (Figure 9-2, right), logging immutable digests instead of cloning gigabyte trees. <!-- index: context manifest -->

### Reproducing a Run {#sec-9-4-3}

Rebuild the manifest and check its digest before launching a replay. Pinned baseline and lockfile hashes stop fresh `main` commits from masking live harness bugs, separating deterministic world state from stochastic model outputs (Section 9.10). <!-- index: reproducibility -->
