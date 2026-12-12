## The Review Bottleneck {#sec-11-1}

Once agent fleets outpace human reading speed, line-by-line review decays into a rubber stamp.

### Reading Does Not Scale {#sec-11-1-1}

Exhaustive diff reading hits Chapter 3's validation bound: with `H` reviewer-hours per day, `t` hours per read, and sampled share `s`, review capacity caps at `H/(s × t)` changes daily. <!-- spine --> If a payroll rollout opens 120 tax-rule patches overnight, reading every diff at 15 minutes (`0.25` h) each burns 30 reviewer-hours before stand-up. <!-- illustrative -->

Figure 11-2 plots daily reviewer hours at 100% (100 of 100 diffs), 10% (10 of 100 diffs), and 1% (1 of 100 diffs) review shares. <!-- spine illustrative --> Full reading (`H = 8` h, `t = 0.25` h) fills one eight-hour day at 32 changes, and even a 1% sample (1 of 100 diffs) hits that ceiling at 3,200 changes per day. <!-- illustrative --> Hiring 100 engineers brings 100 pairs of eyes, whereas launching 100 coding workers floods the queue while reviewer headcount stays flat. <!-- illustrative --> <!-- index: validation bound -->

![Figure 11-2. [MODEL] Reviewer-hours per day against change volume at three human-review fractions, assuming 15 minutes per full diff read.](../figures/ch11/fig-11-2-reviewer-hours-by-rung.svg){#fig-11-2 alt="Log-log line chart plotting reviewer-hours per day against daily change volume for 100 percent, 10 percent, and 1 percent review shares, crossing an 8-hour day at 32, 320, and 3,200 changes per day."}

<!-- spine illustrative -->

> **Run the Numbers.** [MODEL] Assume 15 minutes per diff read plus 2 fixed hours daily maintaining checks and triage rules (omitted from Figure 11-2). <!-- illustrative spine --> Reading 100% (10 of 10 diffs) at 10 changes daily takes 4.5 hours. <!-- illustrative --> Reading every diff takes 27 hours at 100 changes, 252 hours at 1,000 changes, and 2,502 hours at 10,000 changes. <!-- illustrative --> Sampling 1% (1 of 100 diffs) cuts 100 changes to 2.25 hours and 1,000 changes to 4.5 hours, flooring at the 2-hour check-upkeep budget. <!-- illustrative --> Even at high automation, attention moves from reading patches to maintaining the metrology. <!-- index: Run the Numbers -->

### What Review Was For {#sec-11-1-2}

Classic pull-request review bundled three jobs: catching defects, spreading system knowledge, and naming an accountable decider. Studying human review in CodeFlow, Alberto Bacchelli and Christian Bird found that "reviews are less about defects than expected" [@bacchelli2013, 712], noting in their limitations that secondary outcomes rely on participant reports of human authors. <!-- L-75 --> Separating those three jobs prevents high change volume from snapping all three at once.

### What Replaces It and What Does Not {#sec-11-1-3}

Defect filtering migrates well to independent checks, receipts, and fault-seeded gates. <!-- spine --> Risk-tier rules act as guides upfront while auditors, checks, and witnesses act as sensors afterward. <!-- spine --> Shared understanding still fades when humans stop reading diffs, and accountability stays with a named owner. Live fleet validation cohorts remain open under E-1. <!-- GAP-02 E-1 --> <!-- index: guides; sensors; accountability; GAP-02 -->
