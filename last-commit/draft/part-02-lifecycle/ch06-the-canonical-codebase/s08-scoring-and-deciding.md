## Scoring and Deciding {#sec-6-8}

A posture score tells you where a repository stands today, while a decision witness settles whether one change may merge. Jankurai's mission specification states the rule directly: **score is posture, witness is decision** [@jankurai-mission]. <!-- R-JK-03 --> Separating the two stops workers from gaming aggregate lint scores in untouched folders instead of satisfying the contract. Figure 6-5 shows how the score floor and hard caps feed the closed five-value merge witness built in Chapter 11. <!-- index: score; decision; merge witness; hard caps; closed decision enum -->

![Figure 6-5. Score and decision side by side, with the score's floor and a capped finding feeding the decision, and run-time behavior beneath both.](../figures/ch06/fig-06-5-score-and-decision.svg){#fig-6-5 alt="Two columns above a horizontal band showing score posture on the left with a ratchet floor and change-level witness decision on the right fed by both the floor and hard caps, over a base band noting that runtime behavior requires a separate behavioral check."}

Jankurai sums ten weighted structural dimensions totaling 100 points (`14 + 14 + 14 + 14 + 12 + 8 + 8 + 8 + 4 + 4`) to compute `raw_score`, then clamps `score = min(raw_score, active_caps)` across hard rule caps spanning `60` to `84` (Table 6-4; complete 48-rule catalog in Appendix F, Section F.1) [@jankurai-github]. <!-- R-JK-01 R-JK-03 -->

Table: Table 6-4. Jankurai 10-dimension 100-point scoring weights and representative hard-cap ceilings (caps range 60–84; full 48-rule catalog in Appendix F, Section F.1) [@jankurai-github].

| Scoring dimension | Weight | Representative hard cap (max score) |
| ---- | ----: | ---- |
| Ownership and navigation | 14 | No root instructions (75) |
| Contract and boundary integrity | 14 | Untested contract drift (80) |
| Verification and test routing | 14 | No fast lane (65); no one-command setup (70) |
| Security and supply chain | 14 | Secret sprawl or no security lane (60) |
| Code shape and semantic surface | 12 | Dead markers (64); fallback soup (70) |
| Data truth and workflow safety | 8 | Direct DB access from wrong layer (66) |
| Observability and repair evidence | 8 | No agent-friendly exceptions (76) |
| Context economy and instructions | 8 | Missing agent-readable docs (80) |
| Python and polyglot hygiene | 4 | Python owns product truth (72) |
| Build speed signals | 4 | No CI audit lane (82); missing UX QA (84) |
| **Total weighted sum** | **100** | **Final `score = min(raw_score, active_caps)`** |

Watch one worked score calculation show why hard caps beat averages. Suppose your repository scores `13 + 13 + 10 + 14 + 11 + 7 + 7 + 7 + 3 + 4 = 89` across the ten dimensions (above the `85` pass floor), yet omits a single setup and validation command (`no one-command setup or validation`, cap `70`). <!-- R-JK-03 --> Clamping `min(89, 70)` drops final posture to `70` and blocks merge. <!-- R-JK-03 --> Commit one canonical `make verify` command and verification routing climbs `10` to `12`, `raw_score` reaches `91`, the `70` cap clears, and posture jumps to `91` (`+21` points). <!-- R-JK-03 -->

Figure 6-6 details my 60-repository public readiness scan across ten structural checks and six languages, where Rust scored lowest (`3/10`, `30.0%`) because library crates omit `Cargo.lock` and keep long cohesive modules. <!-- GAP-09 --> A raw score always measures conformance to one profile rather than universal quality, and static tools never run your service. A worker can pass every static check inside a mapped billing file while rounding fractional cents downward, which is why Chapter 11 adds independent behavioral sensors. <!-- illustrative -->

![Figure 6-6. Dated public-repository agent-readiness scan (GAP-09, N = 60 open-source repositories across six languages, December 11, 2026), showing ten structural checks (Panel A) and language-level >= 8/10 pass rates with 95% Wilson intervals (Panel B) (experiments/gap09_public_scan/).](../figures/ch06/fig-06-6-public-readiness-scan.svg){#fig-6-6 alt="Two-panel horizontal empirical chart titled Public-repository agent-readiness scan summarizing 60 public open-source repositories across six languages scanned on December 11, 2026. Panel A shows all 10 static structural readiness checks sorted from highest to lowest with 95 percent Wilson confidence intervals: CI workflow config 100.0 percent (60 of 60), Test directory or files 100.0 percent (60 of 60), Single-command entry 96.7 percent (58 of 60), Type discipline 91.7 percent (55 of 60), Test ratio at least 0.25 at 88.3 percent (53 of 60), Lint or format config 81.7 percent (49 of 60), Agent, arch, or contrib doc 78.3 percent (47 of 60), Pinned lockfile 71.7 percent (43 of 60), Security or CODEOWNERS 51.7 percent (31 of 60), and Bounded file size p95 at most 600 lines 41.7 percent (25 of 60). A note highlights that dedicated agent docs appear in 14 of 60 repositories (23.3 percent) and architecture maps in 2 of 60 (3.3 percent). Panel B compares the share scoring at least 8 of 10 by language (n equals 10 each): Python 9 of 10, C++ 9 of 10, TypeScript 8 of 10, Java 8 of 10, Go 6 of 10, and Rust 3 of 10."}

> **Engine Room.** Field Reference: Static Canonical Auditing in Practice (Jankurai Standard `0.9.0`, Auditor `v1.7.6`, Schema `1.9.0`, reviewed December 2026, `https://github.com/neverhuman/jankurai`) [@jankurai-github]. <!-- R-JK-01 R-JK-11 -->
>
> **What it is.** A Rust static CLI (`jankurai audit`, `diff-audit`) enforcing 48 versioned `HLT` rules, 10-dimension 100-point scoring with hard caps, owner and test maps, 12-field repair queues, and closed merge decisions without executing target code [@jankurai-github]. <!-- R-JK-01 R-JK-11 --> Its reference stack (Rust, TypeScript, React, Vite, PostgreSQL, exception-only Python) is one profile, not the universal core [@jankurai-mission]. <!-- R-JK-08 -->
>
> **Wins.** Separates posture score (default floor 85, `91/100` self-ratchet on revision `fb97e59`, live `v1.7.6` self-audit `96/100` with `0` caps) from merge witnesses, clamps critical regressions via hard caps, and emits actionable repair queues straight to local agents [@jankurai-github]. <!-- R-JK-02 R-JK-03 R-JK-04 R-JK-05 -->
>
> **Gaps.** Standard `0.9.0` stays pre-1.0, checks remain static-only without runtime authorization inspection, and earlier `v0.8.8` field scans predate newer CI-parity rules. <!-- R-JK-11 R-JK-12 R-JK-14 -->
>
> **Blocker.** Causal evidence linking higher conformance to sustained production merge rates rests on Section 6.11's controlled 12-task and 36-task studies rather than multi-hundred-file live migrations. <!-- B-05 E-3 -->
>
> **How it closes.** Publish multi-repository migration cohorts, ship a neutral-steward 1.0 standard with a second conformant profile, and track pinned releases in the companion repository. <!-- spine E-3 GAP-09 --> <!-- index: Engine Room; Jankurai; B-05; E-3 -->
