## Verification Without Reading, Examined {#sec-11-10}

Merging low-risk diffs purely on machine witnesses breaks sharply with engineering tradition. Both sides of the argument rest on concrete operational facts rather than ideology.

The case for witness-only merging starts with throughput math and inspection consistency. Exhaustive diff reading collapses past 32 changes per reviewer-day (Figure 11-2), and fatigued eyes skim past subtle edge bugs while approving tidy formatting. <!-- illustrative --> Independent gates run every assertion uniformly on the exact target commit, resist Friday-afternoon schedule pressure, and welcome periodic fault-injection calibration. Routing narrow, well-checked work through witnesses concentrates scarce human eyes onto high-authority diffs. <!-- index: unattended delivery -->

The case against rests on real blind spots in today's verification stacks: worker-authored tests mirror bugs, static scanners never run code, and green subsets leave full behavior unestablished [@jankurai-hub-readme; @admiralty-readme]. <!-- R-JK-11 R-AD-02 --> Merging faster than teams absorb changes builds comprehension debt, and a single broken check waves matching defects onto `main` at fleet speed. Unlike a deterministic compiler preserving human-authored semantics, a coding agent synthesizes fresh behavior from partial contracts, and live unattended quality floors still await full production proof. <!-- B-01 E-1 GAP-02 GAP-14 -->

To turn that debate into an operational rule you can execute Monday morning, apply a strict **Go / No-Go Decision Criterion** per change class. Authorize witness-only merging ONLY when all six gates hold simultaneously:

1. Every deciding check passes audit across all six verification questions, with zero worker write access.
2. Scheduled seeded-fault calibration (such as W-17's 5-of-5 mutant gate or Admiralty's `F1`–`F8` suite) ran cleanly inside the current release window. <!-- R-AD-05 -->
3. The touched path belongs to an explicitly owned, reversible Low or Standard tier in Table 11-3 with zero new credentials or external effects.
4. Four-field receipts with nonzero `executed_cases` bind every required check to the exact target head SHA under hard-cap blocking.
5. Recorded human sampling audits the class on a fixed cadence and reports zero silent escapes or assertion weakening in the trailing window.
6. A named gate owner holds unilateral authority to revoke unattended merging or retire broken rules openly [@admiralty-playbook]. <!-- R-AD-21 -->

The instant any single criterion slips (a missed calibration mutant, a sampled escape, or a path crossing into High risk), pull that change class back to mandatory pre-merge human review immediately. <!-- spine -->
