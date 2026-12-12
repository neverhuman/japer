## One Lifecycle, Three Vocabularies {#sec-2-10}

Three systems built for different layers describe the same sequence of stations in their own words. <!-- R-JK-13 R-AD-03 R-JY-02 --> Mapping any tool's vocabulary onto the six stages reveals immediately which stations it enforces and which ones remain on your desk.

### A Standard's Loop, a Harness's Loop, a Forge's Stations {#sec-2-10-1}

Jankurai, the reference coding standard, defines an operating loop from intent to reusable primitives [@jankurai-moonshot]. <!-- R-JK-13 --> Admiralty, the reference harness, runs each opt-in task inside an isolated worktree under its trusted-local profile and serializes merges through a merge train [@admiralty-harness]. <!-- R-AD-03 --> Jeryu, the reference forge, tracks "verified changes that reach production per unit of time" [@jeryu-readme]. <!-- R-JY-02 --> Table 2-3 places each system's terms against the six stages. <!-- index: Jankurai; Admiralty; Jeryu; operating loop; merge train -->

Table: Table 2-3. Terms from a standard, a harness, and a forge, placed against the six stages.

| Stage | Standard (Jankurai) | Harness (Admiralty) | Forge (Jeryu) |
|--------------|----------------------------|------------------------|----------------------------|
| Intent | intent | order submit, request | deciding what to build *(kept with people)* |
| Planning | kickoff | planner, order plan, order approve | Work is filed as todos |
| Execution | bounded authority | isolated worktree | Agents are accounts, scoped tokens |
| Verification | proof lanes, evidence, repair or exception expiry | clean detached verify lane | One governed auditor identity |
| Integration | merge-time controls *(outside the loop)* | serialized merge train | The forge is the origin, gated merge, merge queue |
| Learning | reusable primitives | *not named* | pipeline event log, Flow, Yield, Scorecard |

Each cell holds the system's own wording [@jankurai-moonshot; @admiralty-harness; @jeryu-readme], where *not named* marks a stage absent from that document rather than absent from the wider stack. <!-- R-JK-13 R-AD-03 R-JY-02 -->

### What the Agreement Suggests {#sec-2-10-2}

The universal pattern here is the station order: clarify intent, partition into isolated work orders, run inside scoped tools, verify independently, gate the merge, and record outcomes for the next cycle. <!-- R-JK-13 R-AD-03 R-JY-02 --> Because I helped build all three reference systems, their shared sequence shows architectural alignment rather than independent industry consensus.

**Open Edge.** Controlled production comparisons linking canon conformance to outcomes (E-3) and replaying one live day of forge traffic against an incumbent platform (E-10) remain open beyond their Appendix C pilots, and the trusted-local harness profile does not claim container or VM isolation. <!-- spine R-AD-03 --> When evaluating any commercial or internal tool, map its documentation onto Table 2-3: every unnamed stage is a gap your team will end up bridging by hand. <!-- index: Jankurai; Admiralty; Jeryu -->

> **Try It.** Take the last agent task that failed on your team. Write one line per stage saying what that stage produced. Circle the first stage whose product was missing. If an earlier stage's product exists but was wrong, circle that one instead. Then mark the stage your team changed. <!-- index: Try It -->
