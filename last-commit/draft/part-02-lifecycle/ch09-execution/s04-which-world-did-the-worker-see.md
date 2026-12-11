## Which World Did the Worker See? {#sec-9-4}

Identical models running identical prompt text face different tasks whenever checkout state, baseline commit, or visible tests diverge.

### The Checkout, the Baseline, and the Visible Tests {#sec-9-4-1}

Table 9-2 compares the opening Admiralty log's two qualification attempts for an installation observed October 18, 2026 [@admiralty-opencode-ssh]. <!-- R-AD-09 --> <!-- index: S-02; baseline commit; visible tests; Table 9-2 -->

Table: Table 9-2. Two qualification attempts recorded for an installation observed October 18, 2026 [@admiralty-opencode-ssh]. <!-- R-AD-09 -->

| Record field | First attempt | Setup-corrected attempt |
| -------- | -------- | -------- |
| Checkout baseline | Unborn Git head (no commits) | Baseline commit added |
| Contract and tests | Absent from checkout | README contract, visible tests |
| Edit condition | Omitted from record | Checkout only, edit `gaps.py` |
| Observed events | Five calls, Git error, external read refused | Completed, zero escalation |
| Duration (s) | 97.565 (helper exit) | 30.039 (attempt completion) |
| Helper / verifier exit | 0 / 1 (stub unchanged) | 0 / 0 (8 methods, 80 cases) |
| Disposition | Setup-blocked, unaccepted | Passed, trusted-local loop only |

Keep the scope tight. That date identifies the observed installation, distinct from separate attempt timestamps. <!-- R-AD-09 --> In attempt one, a refused external read stays scoped strictly as external, and the log recorded it as "not successful coding or proof that the model cannot solve the task" [@admiralty-opencode-ssh]. <!-- R-AD-09 --> Because several setup inputs shifted together, the record isolates zero single cause, and the two durations time different endpoints (helper exit versus completion), ruling out any speedup ratio. <!-- R-AD-09 --> The second attempt carried a recorded condition to read only that checkout and edit `gaps.py` (omitted in attempt one's log, leaving whether it was new unstated), read-only visible tests, and an external oracle running eight unittest methods including an 80-case seeded comparison, followed by an owner recheck. <!-- R-AD-09 --> That oracle used independent local digest checks under the worker's OS account, running a check the worker did not control and qualifying one trusted-local tuple for that installation, short of native fleet execution or adversarial defense. <!-- R-AD-09 --> <!-- index: Admiralty; trusted_local -->

### A Context Manifest {#sec-9-4-2}

Saved prompts omit live state discovered mid-run, including `HEAD`, stubs, visible assertions, read rules, and tool schemas. A *context manifest*{.def} pins and hashes every input forming one run's world before launch (Figure 9-2, right). Record immutable digests (tree SHA, lockfile hash, image digest) instead of copying gigabyte checkouts. The constructed station after Section 9.9 tracks one such manifest. <!-- index: context manifest -->

### Reproducing a Run {#sec-9-4-3}

Reproduction starts when you rebuild the manifest. Verify its digest before launching any worker. If a failing parser task passes after `main` moves, saved baseline and lockfile hashes ensure you won't close a live harness bug masked by fresh fixtures. <!-- illustrative --> Separate world reproducibility (deterministic via digests) from output determinism, which sampling and provider routing still vary (Section 9.10). <!-- index: reproducibility -->
