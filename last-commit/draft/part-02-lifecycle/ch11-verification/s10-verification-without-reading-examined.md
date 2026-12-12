## Verification Without Reading, Examined {#sec-11-10}

Merging low-risk diffs purely on machine witnesses breaks sharply with engineering tradition. Both cases rest on concrete operational tradeoffs.

### The Case For {#sec-11-10-1}

Advocates start with throughput math and inspection consistency. Manual reading collapses past team bandwidth, and fatigued eyes skim past real bugs while approving neat style. Pinned gates run every assertion uniformly on the exact target commit, ignore Friday-afternoon pressure, and welcome fault calibration. Routing narrow, well-checked work through witnesses concentrates human judgment on high-authority diffs. <!-- index: unattended delivery -->

### The Case Against {#sec-11-10-2}

Skeptics point to real blind spots in current verification stacks: worker-authored tests mirror bugs, static scanners never run code, and green subsets leave behavior unestablished [@jankurai-hub-readme; @admiralty-readme]. <!-- R-JK-11 R-AD-02 --> Merging faster than teams absorb changes builds comprehension debt, and one faulty check waves matching defects through at fleet speed. Unlike a deterministic compiler preserving human-authored semantics, an agent synthesizes fresh behavior from partial specs, and live unattended quality floors remain open under E-1. <!-- B-01 E-1 GAP-02 GAP-14 -->

### Conditions Under Which It Is Defensible {#sec-11-10-3}

Witness-only merge is defensible only when six controls hold at once: checks validated across all six verification questions, scheduled seeded-fault calibration, an owned low-risk class, logged human sampling, hard-cap blocking on failed receipts, and owner authority to retire broken controls openly [@admiralty-seeded-manifest; @admiralty-playbook]. <!-- R-AD-05 R-AD-21 --> I permit witness-only merges strictly inside narrow classes satisfying all six conditions, and I pull automation back the instant one slips. <!-- spine -->
