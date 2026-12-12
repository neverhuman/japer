## The Cost of an Accepted Change {#sec-21-1}

Cheap generation moves software economics onto the cost of verifying, shipping, and keeping a change alive in production.

### When Code Is Nearly Free: Where Value Accrues {#sec-21-1-1}

When drafting code nears zero cost, inspection, production survival, incident attribution, and reviewer attention cap throughput. Picture a high-speed printing press beside a small editorial desk: cheaper ink floods editors with drafts while fact-checking pace holds steady. Chapter 3 locks in that validation bound and the Six Zeros capability model. <!-- spine --> Fast drafts win during throwaway exploration, yet once code serves customers, one validated outcome beats high patch volume that exhausts reviewers. <!-- index: validated outcome, leverage, attention -->

### An Intelligence Profit-and-Loss Statement {#sec-21-1-2}

An *intelligence profit-and-loss statement*{.def} pairs validated outcomes with human attention, cycle time, tokens, compute, and energy, marking missing inputs unknown and holding savings claims pending a fixed cohort. <!-- R-AD-12 R-JY-07 --> Admiralty fixes the cohort because matching two jobs still leaves alternative explanations for the difference [@admiralty-economics]. <!-- R-AD-12 --> Jeryu holds outcomes pending until 14 days pass and incident attribution closes, reports nearest-rank median and p85, and rules that missing data "yields unknown with a reason, not zero" [@jeryu-scorecard]. <!-- R-JY-07 --> Public logs record tokens on 8 of 1,126 event rows [@admiralty-usage-csv]. <!-- R-AD-18 -->

External benchmarks capture delivery slices without token spend: DORA defines five throughput and rework metrics [@dora2026], SLSA v1.2 adds Source Track provenance [@slsa-v1-2], and METR tracks task-horizon benchmarks [@metr2026-q4]. <!-- X-21 X-06 --> Workplace studies pull both ways: a randomized preprint found experienced maintainers slowed down with interactive tools [@becker2025-metr-rct], while pooled trials with vendor-affiliated co-authors measured higher weekly pull-request volume from inline completion [@cui2026]. Table 21-1 lays out the statement's six line items. <!-- index: intelligence profit-and-loss statement -->

Table: Table 21-1. Line items and rules for an intelligence profit-and-loss statement.

| Line item          | What it counts                   | Accounting rule                | Status today     |
| ------------------ | -------------------------------- | ------------------------------ | ---------------- |
| Denominator        | 14-day incident-free outcomes    | Pending window and attribution | Defined          |
| Human attention    | Plan, review, escalation hours   | Included, bounds leverage      | Open (GAP-14)    |
| Cycle time         | Lead time and recovery           | Median and p85, nearest-rank   | Partial          |
| Tokens and compute | Model tokens and compute         | Fixed cohort, unknown kept     | 8 of 1,126 rows  |
| Energy             | Energy at stated boundary        | Device, mode, duty cycle       | Unmeasured (E-6) |
| Savings claim      | Gain over paired baseline        | False until paired test        | Disabled         |

> **Run the Numbers.** Walk a 14-day cohort after incident attribution finishes to see populated and unknown rows side by side [@admiralty-economics; @jeryu-scorecard]. <!-- illustrative R-AD-12 R-JY-07 -->
>
> - Accepted outcomes (denominator): `24` incident-free changes after 14 days <!-- illustrative -->
> - Human attention hours: `38.0` hours (`1.58` hours per accepted change) <!-- illustrative -->
> - Delivery time (nearest-rank): `4.2` hours median, `11.5` hours p85 <!-- illustrative -->
> - Model tokens and compute: `$312` (`$13.00` per outcome, while public logs hold 8 of 1,126 rows) <!-- illustrative R-AD-18 -->
> - Whole-device energy: `unknown` (wall boundary unmeasured, never zero) <!-- illustrative R-JY-07 -->
> - `savings_claim`: `false` (waits on a pre-registered paired E-1 cohort) <!-- illustrative R-AD-12 E-1 --> <!-- index: Run the Numbers -->

### What Stays Scarce: Intent, Taste, Accountability, Attention {#sec-21-1-3}

Four inputs stay scarce as code generation turns cheap: intent defines the outcome worth buying, taste selects what checks admit, accountability names the answering human, and attention sets the fixed weekly denominator where every noisy diff displaces a higher-stakes decision. <!-- spine --> <!-- index: agentic engineer -->
