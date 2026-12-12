## One Lifecycle, Three Vocabularies {#sec-2-10}

Three systems built for different jobs describe the same order of work in their own words. <!-- R-JK-13 R-AD-03 R-JY-02 --> Placing their terms on the six stages shows what each document leaves unnamed, outside its loop, or with people.

### A Standard's Loop, a Harness's Loop, a Forge's Stations {#sec-2-10-1}

Jankurai, the reference coding standard, states an operating loop that runs from intent to reusable primitives [@jankurai-moonshot]. <!-- R-JK-13 --> Admiralty, the reference harness, reports in its harness guide that when an operator turns the opt-in harness on under the trusted-local profile, each task executes in an isolated worktree and changes merge through a serialized merge train [@admiralty-harness]. <!-- R-AD-03 --> The README of Jeryu, the reference forge, calls the useful measure "verified changes that reach production per unit of time" [@jeryu-readme]. <!-- R-JY-02 --> Table 2-2 sets their terms against the six stages. <!-- index: Jankurai; Admiralty; Jeryu; operating loop; merge train -->

Table: Table 2-2. Terms from a standard, a harness, and a forge, placed by this book against the six stages.

| Stage | Standard (Jankurai) | Harness (Admiralty) | Forge (Jeryu) |
|--------------|----------------------------|------------------------|----------------------------|
| Intent | intent | order submit; request | deciding what to build *(kept with people)* |
| Planning | kickoff | planner; order plan; order approve | Work is filed as todos |
| Execution | bounded authority | isolated worktree | Agents are accounts; scoped tokens |
| Verification | proof lanes; evidence; repair or exception expiry | clean detached verify lane | One governed auditor identity |
| Integration | merge-time controls *(outside the loop)* | serialized merge train | The forge is the origin; gated merge; merge queue |
| Learning | reusable primitives | *not named* | pipeline event log; Flow; Yield; Scorecard |

Each cell holds the system's own words [@jankurai-moonshot; @admiralty-harness; @jeryu-readme], and the rows are this book's placement. *Not named* means a reading of the whole document found no term for that stage, not that the system has none. <!-- R-JK-13 R-AD-03 R-JY-02 --> The harness guide's seeded-fault benchmark tests the harness itself, so the table does not place it. <!-- R-AD-03 --> The README files its event log, Flow, Yield, and Scorecard under observability, and the table puts them at Learning because they keep the delivery line's record past any one run. <!-- R-JY-02 -->

### What the Agreement Suggests {#sec-2-10-2}

The agreement is in the order, not the coverage. The standard's loop runs from intent to reusable primitives, the guide's commands from submit and plan to execute, then its merge train, and the forge's queue from filed todos through review and the gate. <!-- R-JK-13 R-AD-03 R-JY-02 --> The agreement does not show that the three work together, that their loops run as written, or that following the order improves outcomes. All three are my own systems, so their agreement is weaker evidence than agreement among strangers would be [AUTHOR: approve]. <!-- spine -->

Each system also has an open gap of its own. No study yet relates the standard's conformance to agent outcomes. <!-- spine --> The harness guide does not claim container or VM isolation. <!-- R-AD-03 --> The book's test of the forge against an incumbent platform, one day of agent-heavy work through each, has not been run. <!-- spine --> When you adopt a tool, place its documents' words on the six stages. The stages its documents do not name are the first ones to ask about, and may be the ones you cover yourself. <!-- index: Jankurai; Admiralty; Jeryu -->

> **Try It.** Take the last agent task that failed on your team. Write one line per stage saying what that stage produced. Circle the first stage whose product was missing. If an earlier stage's product exists but was wrong, circle that one instead. Then mark the stage your team changed. <!-- index: Try It -->
