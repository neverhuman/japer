## Verification Without Reading, Examined {#sec-11-10}

Merging low-risk diffs purely on machine witnesses breaks sharply with engineering tradition. Both sides of the argument rest on concrete operational facts rather than ideology.

The case for witness-only merging starts with throughput math and consistent enforcement. Exhaustive diff reading collapses past 32 changes per reviewer-day (Figure 11-2), and fatigued eyes skim subtle edge bugs while approving tidy style. <!-- illustrative --> Independent gates execute every assertion uniformly on the exact target commit, resist deadline pressure, and accept periodic fault calibration. Routing narrow, well-checked work through witnesses focuses human eyes onto high-authority diffs. <!-- index: unattended delivery -->

Three seeded-fault drills (`F1` through `F3`) in `companion/w17-lab/tests/test_fault_conformance_f1_f8.py` show concretely how an isolated verifier fails closed even when no human reads a single generated line. <!-- R-AD-05 --> In `F1_check_failure_rejected` (`I4`), a worker writes `VALUE = 99` to `src/module_a.py` while `checks/contract_check.py` requires `42`; `MinimalHarness.pre_stop` runs the check in a clean detached copy, returns `check_failed`, and leaves `refs/heads/integration` pinned at `base_sha`. <!-- R-AD-05 --> In `F2_scope_violation_rejected` (`I5`), three simultaneous escapes (an unowned edit to `src/module_b.py`, a protected edit to `protected/policy.yaml`, and an outbound symlink `src/escape_link.py`) all return `scope_violation` with the integration ref untouched. <!-- R-AD-05 --> In `F3_tree_mutating_check_rejected` (`I4`), even after a worker writes the valid `VALUE = 42`, a faulty verifier script that writes `mutated_during_verify.tmp` inside the clean copy trips `tree_mutated_by_check=true` and rejects as `check_failed`. <!-- R-AD-05 --> Bad code, scope escapes, and dirty checks all halt before `refs/heads/integration` moves.

The case against rests on real blind spots in current stacks: worker-authored tests mirror bugs, static scanners never run code, and green subsets leave full behavior unestablished [@jankurai-hub-readme; @admiralty-readme]. <!-- R-JK-11 R-AD-02 --> Merging faster than teams absorb changes builds comprehension debt, and a broken check waves matching defects onto `main` at fleet speed. Unlike a deterministic compiler preserving human semantics, an agent synthesizes fresh code from partial contracts, and live unattended quality floors still await full production runs. <!-- B-01 E-1 GAP-02 GAP-14 -->

Apply a strict **Go / No-Go Decision Criterion** per change class, authorizing witness-only merging ONLY when all six gates hold simultaneously:

1. Every deciding check passes audit across all six verification questions, with zero worker write access.
2. Scheduled seeded-fault calibration (W-17's 5-of-5 mutant gate or Admiralty's `F1`–`F8` suite) ran cleanly inside the current release window. <!-- R-AD-05 -->
3. The touched path belongs to an explicitly owned, reversible Low or Standard tier in Table 11-3 with zero new credentials or external effects.
4. Four-field receipts with nonzero `executed_cases` bind every required check to the exact target head SHA under hard-cap blocking.
5. Recorded human sampling audits the class on a fixed cadence with zero silent escapes or assertion weakening in the trailing window.
6. A named gate owner holds unilateral authority to revoke unattended merging or retire broken rules openly [@admiralty-playbook]. <!-- R-AD-21 -->

The instant any criterion slips (a missed calibration mutant, a sampled escape, or a path entering High risk), return that change class to mandatory pre-merge human review immediately. <!-- spine -->
