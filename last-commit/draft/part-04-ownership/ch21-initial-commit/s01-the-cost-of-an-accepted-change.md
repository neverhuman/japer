## The Cost of an Accepted Change {#sec-21-1}

Cheap generation rearranges software economics around the cost of verifying, shipping, and keeping a change.

### When Code Is Nearly Free: Where Value Accrues {#sec-21-1-1}

Dropping the price of drafting code shifts value toward accepted changes because inspection, production survival, incident attribution, and reviewer attention cap throughput as keystrokes collapse. Consider a printing press beside a small editorial desk. Cheaper ink floods editors with drafts while fact-checking pace holds steady. Chapter 3 sets out that validation bound and the Six Zeros ladder. <!-- spine --> Cheap drafts still pay off during throwaway prototyping before you've locked a contract. Once software serves customers, one validated outcome beats high patch volume that churns reviewers. <!-- index: validated outcome, leverage, attention -->

### An Intelligence Profit-and-Loss Statement {#sec-21-1-2}

An *intelligence profit-and-loss statement*{.def} pairs validated outcomes with attention, cycle time, tokens, compute, and energy, marking missing inputs unknown and holding savings claims pending a fixed cohort [DECISION: D-06] [DECISION: D-24]. <!-- R-AD-12 R-JY-07 --> Admiralty's component-candidate guide enforces fixed cohorts and warns, "Even a comparable pair is not a causal experiment" [@admiralty-economics]. <!-- R-AD-12 --> Jeryu holds outcomes pending until 14 days pass and incident attribution finishes, leaves 12 tiles unknown, prints nearest-rank median and p85, and states missing data "yields unknown with a reason, not zero" [A-18] [@jeryu-scorecard]. <!-- R-JY-07 --> Public logs hold tokens for 8 of 1,126 event rows [A-10] [@admiralty-usage-csv]. <!-- R-AD-18 --> Chapter 10 carries that record's quarantined routing count. <!-- R-AD-18 -->

External frameworks track delivery slices while omitting token spend. Updated January 5, 2026, DORA defines five metrics, with rework rate as a ratio [@dora2026]. <!-- X-21 --> Approved November 24, 2025, SLSA Specification v1.2 introduces the Source Track with v1 predicates recommended [@slsa-v1-2]. <!-- X-21 --> METR's November 20, 2026 update tracks benchmark horizons instead of team output [@metr2026-q4]. <!-- X-06 --> Workplace trials point both ways. A randomized preprint saw experienced maintainers slow down with interactive tools [@becker2025-metr-rct]. Pooled field trials with vendor-affiliated co-authors saw higher weekly pull-request volume from inline completion tools [@cui2026]. <!-- index: intelligence profit-and-loss statement -->

Table: Table 21-1. Line items and rules for an intelligence profit-and-loss statement.

| Line item          | What it counts                   | Accounting rule                | Status today     |
| ------------------ | -------------------------------- | ------------------------------ | ---------------- |
| Denominator        | 14-day incident-free outcomes    | Pending window and attribution | Defined          |
| Human attention    | Plan, review, escalation hours   | Included, bounds leverage      | Open (GAP-14)    |
| Cycle time         | Lead time and recovery           | Median and p85, nearest-rank   | Partial          |
| Tokens and compute | Model tokens and compute         | Fixed cohort, unknown kept     | 8 of 1,126 rows  |
| Energy             | Energy at stated boundary        | Device, mode, duty cycle       | Unmeasured (E-6) |
| Savings claim      | Gain over paired baseline        | False until paired test        | Disabled         |

> **Run the Numbers.** Walk one illustrative 14-day cohort (not measured firm spend) after incident attribution completes to see how the sheet handles both populated and missing rows [@admiralty-economics; @jeryu-scorecard]. <!-- illustrative R-AD-12 R-JY-07 -->
>
> - Accepted outcomes (denominator): `24` incident-free changes after 14 days <!-- illustrative -->
> - Human attention hours: `38.0` hours (`1.58` hours per accepted change) <!-- illustrative -->
> - Delivery time (nearest-rank, omitting mean): `4.2` hours median, `11.5` hours p85 <!-- illustrative -->
> - Model tokens and compute: `$312` (`$13.00` per outcome, while public logs hold 8 of 1,126 rows) <!-- illustrative R-AD-18 -->
> - Whole-device energy: `unknown` (wall boundary unmeasured, never coded zero) <!-- illustrative R-JY-07 -->
> - `savings_claim`: `false` (waits on a preregistered paired cohort) <!-- illustrative R-AD-12 -->
>
> One unknown cell stays visibly unknown while real team receipts await live E-1 cohorts [A-10]. <!-- E-1 R-JY-07 --> <!-- index: Run the Numbers -->

### What Stays Scarce: Intent, Taste, Accountability, Attention {#sec-21-1-3}

Four inputs stay scarce as drafting turns cheap. <!-- spine --> Intent defines the outcome worth buying, while taste picks which results the check admits. Accountability binds each shipped change to one answering person. That's why attention forms the fixed denominator of an agentic engineer's week, and every noisy diff displaces a higher-stakes decision. <!-- spine --> <!-- index: agentic engineer -->
