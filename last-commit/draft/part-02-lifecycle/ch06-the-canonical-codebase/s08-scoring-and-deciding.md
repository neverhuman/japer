## Scoring and Deciding {#sec-6-8}

A posture score tells you where a repository stands today, and a decision witness settles whether one change may merge.

Start with one repository and ask what the score actually saw. The 60-repository scan (companion file `experiments/gap09_public_scan/results.jsonl`) gave `pallets/click` eight points out of ten. Its eight passes covered lockfile, CI, test directory, single-command entry, lint or formatting, type discipline, documentation and test ratio. The two misses concerned bounded file size and a security or ownership file. Even the documentation pass needs a second look: the matching file was a contributor guide. A worker asking which test protects a billing change still needs a specific answer. These ten binary checks belong to the book’s readiness scan. A score from the published auditor uses a different rubric. <!-- GAP-09 -->

A repair queue has to tell the next worker where to start and how to demonstrate a fix. Here is a teaching record for the W-17 linter, written in the shape of the [published repair-queue schema](https://github.com/neverhuman/jankurai-audit/blob/b9d5e05d34b87c491941f309d42b0099b32d32ff/schemas/repair-queue.schema.json). The three required fields fit on a card. The reason is optional and earns its space.

```json
{
  "rule_id": "PL006",
  "path": "workplans/workplan-w17.yaml",
  "reason": "The integration leaf omits an upstream leaf.",
  "rerun_command": "make lint-plan"
}
```

Run the command from the lab directory after repairing the dependency. A clean graph earns admission to execution. The separate export witness still has to show that the customer gets the promised behavior. The W-17 rule and example values here belong to the lab.

### Score Is Posture, Witness Is Decision {#sec-6-8-1}

The heading comes straight from the reference coding standard [@jankurai-mission]. <!-- R-JK-03 --> A score summarizes one repository revision under one auditor version, while a decision settles a single change from its receipts. The 30-repository scan cited in the opening measures posture in that exact sense. <!-- R-JK-09 --> Splitting score from decision blocks a common agent failure: ask a worker to raise the aggregate score and it polishes trivial warnings in untouched files without fixing the pending change. Figure 6-5 shows how both the score floor and a capped finding feed the merge decision defined in Chapter 11. <!-- index: score; decision; merge witness -->

![Figure 6-5. Score and decision side by side, with the score's floor and a capped finding feeding the decision, and run-time behavior beneath both.](../figures/ch06/fig-06-5-score-and-decision.svg){#fig-6-5 alt="Two columns above a horizontal band showing score posture on the left with a ratchet floor and change-level witness decision on the right fed by both the floor and hard caps, over a base band noting that runtime behavior requires a separate behavioral check."}

### Hard Caps and a Closed Decision Enum {#sec-6-8-2}

Hard caps let one severe defect overrule a high average, pairing a score floor with an automatic block on new severe findings so cleanups cannot hide safety regressions. Keep merge outcomes inside a closed enum with no soft approval state, because an automated loop treats "approved with comments" as permission to ship. <!-- index: hard caps; closed decision enum --> Figure 6-6 details our 60-repository public readiness scan (`GAP-09`) across all ten structural checks and six language groups. <!-- GAP-09 -->

![Figure 6-6. Dated public-repository agent-readiness scan (GAP-09, N = 60 open-source repositories across six languages, December 11, 2026), showing ten structural checks (Panel A) and language-level >= 8/10 pass rates with 95% Wilson intervals (Panel B) (experiments/gap09_public_scan/).](../figures/ch06/fig-06-6-public-readiness-scan.svg){#fig-6-6 alt="Two-panel horizontal empirical chart titled Public-repository agent-readiness scan summarizing 60 public open-source repositories across six languages scanned on December 11, 2026. Panel A shows all 10 static structural readiness checks sorted from highest to lowest with 95 percent Wilson confidence intervals: CI workflow config 100.0 percent (60 of 60), Test directory or files 100.0 percent (60 of 60), Single-command entry 96.7 percent (58 of 60), Type discipline 91.7 percent (55 of 60), Test ratio at least 0.25 at 88.3 percent (53 of 60), Lint or format config 81.7 percent (49 of 60), Agent, arch, or contrib doc 78.3 percent (47 of 60), Pinned lockfile 71.7 percent (43 of 60), Security or CODEOWNERS 51.7 percent (31 of 60), and Bounded file size p95 at most 600 lines 41.7 percent (25 of 60). A note highlights that dedicated agent docs appear in 14 of 60 repositories (23.3 percent) and architecture maps in 2 of 60 (3.3 percent). Panel B compares the share scoring at least 8 of 10 by language (n equals 10 each): Python 9 of 10, C++ 9 of 10, TypeScript 8 of 10, Java 8 of 10, Go 6 of 10, and Rust 3 of 10."}

Look closely at Panel B of Figure 6-6 for a warning against blind scoring. Rust scored lowest at 3 of 10 (30.0%) against Python and C++ at 9 of 10 (90.0%) because Rust library crates intentionally omit `Cargo.lock` (3 of 10 pin one), keep cohesive long modules (1 of 10 under 600 lines), and inline unit tests. <!-- GAP-09 --> A raw static score tracks conformance to one rubric, never overall engineering quality. <!-- GAP-09 -->

### What a Static Audit Cannot See {#sec-6-8-3}

Static auditors read files without executing your service, so compliant diffs still break runtime behavior. If a worker edits a billing handler and drops fractional cents inside a short, mapped module with green lint, every static rule passes while payouts drift. <!-- illustrative --> Chapter 11 builds the behavioral checks that test the running system.

The standard and the executable have their own version histories. Figure 6-3 describes the May 2026 standard. The [public auditor release](https://github.com/neverhuman/jankurai-audit/tree/b9d5e05d34b87c491941f309d42b0099b32d32ff) identifies version 1.7.6 and a default score floor of 85. Its linked rule catalog specifies the rules for that build. An organization can choose a different floor; a point lost in either policy still needs a named repair.

> **Engine Room.** Field Reference: Static Canonical Auditing in Practice (Jankurai standard 0.9.0). <!-- R-JK-01 R-JK-11 -->
>
> **What it is.** A universal pattern for machine-checked repository standards: versioned rule IDs, owner and test maps, generated-zone checks, and closed merge decisions evaluated without executing the codebase. <!-- R-JK-01 R-JK-11 --> Its reference stack (Rust, TypeScript, React, Vite, PostgreSQL, exception-only Python) is one profile, not core [@jankurai-mission]. <!-- R-JK-08 -->
>
> **Wins.** Separates posture scores from change decisions, enforces hard caps on severe rules, and compresses layout guidance into machine-readable maps (Figure 6-3). <!-- R-JK-02 R-JK-03 R-JK-04 R-JK-05 -->
>
> **Gaps.** Open Edge: the reference standard remains pre-1.0 with static-only checks, no runtime-authorization inspection, and limited cross-platform binaries. <!-- R-JK-11 R-JK-12 R-JK-14 -->
>
> **Blocker.** Production causal evidence linking higher conformance or lower language count to sustained team outcomes remains open beyond Section 6.11's controlled pilot. <!-- B-05 E-3 -->
>
> **How it closes.** Publish live production migration cohorts under E-3, ship a neutral-steward 1.0 release with a second conformant profile, and track pinned revisions in the companion repository. <!-- spine E-3 GAP-09 --> <!-- index: Engine Room; Jankurai; B-05; E-3 -->
