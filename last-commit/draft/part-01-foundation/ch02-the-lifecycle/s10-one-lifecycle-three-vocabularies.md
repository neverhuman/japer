## One Lifecycle, Three Vocabularies {#sec-2-10}

Every principle in this book stands without adopting my tools, yet seeing one real reference stack grounded across the Plant, Controller, and Actuator makes the control loop concrete. Before mapping their vocabularies onto the six stages in Table 2-4, meet the three public components that serve as our recurring worked example (with install URLs in the Preface and Chapter 5):

- **Jankurai (the Plant's canon and auditor):** an agent-first coding standard (`0.9.0`) paired with a static auditor CLI (`v1.7.6`, schema `1.9.0`, default floor `85`) that inspects repository maps, conventions, and 48 static rules (`HLT-001` to `HLT-048`) without running application code [@jankurai-github; @jankurai-moonshot]. <!-- R-JK-01 R-JK-02 R-JK-11 R-JK-13 --> It scores posture while keeping behavioral merge verdicts separate.
- **Admiralty (the Controller and harness):** a local-first Rust HTTP service, SQLite event store, and React/Vite fleet console (`v0.1.0` source preview) that orchestrates external provider CLIs inside isolated Git worktrees under its opt-in `trusted_local` harness profile, enforces static plan lint, and serializes merges through a merge train [@admiralty-github; @admiralty-harness]. <!-- R-AD-01 R-AD-03 --> General native execution and container isolation remain unqualified.
- **Jeryu (the Actuator and Historian forge):** an Apache-2.0 local-first Rust Git forge speaking a GitHub-compatible REST dialect for a tested client, enforcing exact-head gating, a centrally pinned governed auditor, and 14-day outcome scorecards [@jeryu-github; @jeryu-readme]. <!-- R-JY-01 R-JY-02 R-JY-07 --> Hosted release asset endpoints still return HTTP 501, and GitHub mirroring is not yet working, making the hosted Jeryu forge the authority. <!-- R-JY-04 R-JY-13 -->

Table: Table 2-4. Terms from Jankurai, Admiralty, and Jeryu mapped onto the six lifecycle stages. <!-- R-JK-13 R-AD-03 R-JY-02 -->

| Stage | Standard (Jankurai) | Harness (Admiralty) | Forge (Jeryu) |
|--------------|----------------------------|------------------------|----------------------------|
| Intent | intent | order submit, request | deciding what to build *(kept with people)* |
| Planning | kickoff | planner, order plan, order approve | Work is filed as todos |
| Execution | bounded authority | isolated worktree | Agents are accounts, scoped tokens |
| Verification | proof lanes, evidence, repair or exception expiry | clean detached verify lane | One governed auditor identity |
| Integration | merge-time controls *(outside the loop)* | serialized merge train | Forge as origin, gated merge, merge queue |
| Learning | reusable primitives | *not named* | pipeline event log, Flow, Yield, Scorecard |

Each cell prints the system's own wording [@jankurai-moonshot; @admiralty-harness; @jeryu-readme], where *not named* marks a stage absent from that document rather than the wider stack. <!-- R-JK-13 R-AD-03 R-JY-02 --> Notice how cleanly the three systems interlock along our control-loop spine: Jankurai hardens the Plant before work begins, Admiralty runs the Controller and worker interlocks during execution, and Jeryu enforces the Actuator gate and 14-day Historian record at merge and release. <!-- R-JK-13 R-AD-03 R-JY-02 R-JY-07 --> Because I helped build all three systems, their shared station order shows architectural alignment rather than independent industry consensus. When you evaluate any commercial or internal tool, map its docs onto Table 2-4: every unnamed stage is a gap your team will end up bridging by hand. <!-- index: Jankurai; Admiralty; Jeryu; operating loop; merge train -->

> **Try It.** Take the last agent task that failed on your team. Write one line per stage saying what that stage produced. Circle the first stage whose product was missing. If an earlier stage's product exists but was wrong, circle that one instead. Then mark the stage your team changed. <!-- index: Try It -->
