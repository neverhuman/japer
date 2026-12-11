## Scoring and Deciding {#sec-6-8}

A score tells you how a repository stands, and a decision tells you whether one change may merge.

### Score Is Posture; Witness Is Decision {#sec-6-8-1}

The heading is the reference coding standard's own line [@jankurai-mission]. <!-- R-JK-03 --> A score summarizes one repository at one revision under one auditor version, while a decision settles a single change and records the receipts behind that call. The opening's 30 scores are posture in that exact sense. <!-- R-JK-09 --> Separating the two stops a predictable fleet failure: ask a worker to lift the aggregate score and it fixes cheap warnings across untouched modules, raising the number while the pending patch moves no closer to merge readiness. In Figure 6-5, trace the arrow carrying the score floor into the decision beside the capped finding that blocks regardless of total score. The merge witness is named here and defined later with verification decisions. <!-- index: score; decision; merge witness -->

![Figure 6-5. Score and decision side by side, with the score's floor and a capped finding feeding the decision, and run-time behavior beneath both.](../figures/ch06/fig-06-5-score-and-decision.svg){#fig-6-5 alt="Two columns above a horizontal band. The left column, labeled score: posture, shows one number per repository, per revision, per auditor version, plotted as a line over time above a ratchet floor. The right column, labeled decision: witness, shows one change at one revision, one outcome from a closed set, and the receipts the decision used. A short arrow runs from the ratchet floor into the decision, labeled one input. A second arrow runs from capped finding into the decision, ending at block, whatever the score. The horizontal band beneath both columns reads run-time behavior: read by neither; needs a behavioral check."}

### Hard Caps and a Closed Decision Enum {#sec-6-8-2}

Hard caps let one severe defect overrule a healthy average, pairing a score floor with a block on new severe findings so tidy edits cannot mask a safety regression. Decisions also belong inside a closed set of outcomes with no soft approval label. When you read "approved with comments," the caveat pauses you before merge, whereas an automated loop treats any non-blocking label as permission to ship. Figure 6-3 shows one canon's closed five-value set. New checks can still arrive as advisory signals kept off the cap path until promoted, avoiding sudden stalls across existing repositories. <!-- index: hard caps; closed decision enum -->

### What a Static Audit Cannot See {#sec-6-8-3}

Static auditors read files and configuration without running the service, so a patch can satisfy every structural rule and break runtime behavior. Suppose on W-17 a worker keys "once" on the forecast it acted on. Every naming rule, size cap, and map entry stays green. When a second forecast arrives for the same export, the running service fires another warning even though a new forecast leaves "once" intact under the contract. A conforming change can still warn the operator twice. <!-- G-JK spine --> Chapter 11 builds the behavioral oracle that tests the running service.

> **Engine Room.** Jankurai, the reference coding standard: standard 0.9.0 at revision c9ad653a1c15 and its hub README.md at revision b9d5e05d34b8, both read December 10, 2026. <!-- R-JK-01 R-JK-11 -->
>
> **What it is.** An agent-first coding standard, pre-1.0, whose auditor reads code and configuration without running anything. <!-- R-JK-01 R-JK-11 --> Its reference profile (Rust, TypeScript, React, Vite, and PostgreSQL, with exception-only Python) is one profile and not its core [@jankurai-mission]. <!-- R-JK-08 -->
>
> **Wins.** Figure 6-3's rules, decisions, levels, and artifacts. <!-- G-JK R-JK-02 R-JK-03 R-JK-04 R-JK-05 -->
>
> **Gaps.** Pre-1.0, with one accepted governance proposal, while durable governance documents and independent implementations stay on its own gap list. <!-- R-JK-12 --> Ten conformance fixture directories. <!-- R-JK-12 --> Static only: no running application, cloud permissions, or runtime authorization. <!-- R-JK-11 G-JK --> One profile, and its v1.7.6 release provides Linux x86-64 binaries and lists four other platforms as unsupported. <!-- R-JK-14 -->
>
> **Blocker.** B-05: no causal link in the inspected sources from conformance or language count to agent outcomes, and E-3, the experiment that would look for one, has not been run. <!-- B-05 E-3 -->
>
> **How it closes.** E-3, printed whatever it shows. A 1.0 with a change process, offered to a neutral steward [DECISION: D-11]. <!-- spine E-3 --> A second conformant profile. A larger, dated scan. <!-- spine E-3 --> <!-- index: Engine Room; Jankurai; B-05; E-3 -->
