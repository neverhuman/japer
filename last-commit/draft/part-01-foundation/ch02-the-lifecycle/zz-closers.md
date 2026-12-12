## Where the Human Stays {#sec-2-human}

The human stays at both ends of the lifecycle, stating intent and admitting the result. Even when no one types the code, people keep authority over what to build, the limits, release activation, and the stop control. <!-- spine --> A worker can do much of the work inside every stage, and answering for that work stays with a person.

## Open Problems {#sec-2-open}

The weakest joints remain planning (GAP-01) and evidence quality (GAP-02). <!-- GAP-01 GAP-02 --> Complex plans still require frontier reasoning and human review because a plan defect taxes every downstream worker, and E-2's live matched-spend fleet evaluation remains open beyond its public pilot in Appendix C. <!-- GAP-01 E-2 --> Self-reported success and passing checks that miss behavioral defects stay open under GAP-02 until live production cohorts close E-1. <!-- GAP-02 E-1 -->

## Half-Life {#sec-2-halflife}

**Durable.** The six stages, the six undercurrents, and the habit of reading a failure from the top. **Perishable.** The examples, including the three systems' current words for each stage.

## Conclusion {#sec-2-conclusion}

You can now take any failed piece of agent work, at whatever scale it ran, and walk it down six inspectable products, from the contract to what the system kept, until you hit the first one that is missing or wrong. Walked that way, the opening refactor failure points straight to Intent and Verification: the dropped nullable field was never locked into a contract or checked by an independent consumer oracle, so swapping models or rewriting prompts could never prevent it. Every stage leaves an artifact a person can inspect, every failure has a first upstream gap, and the fix belongs at that station. Contract W-17 now pins down what "once" means, and the Lab carries that definition through the rest of the book. You can locate a failure. Chapter 3 gives you the ruler: how to count what agents finish.

## Additional Resources {#sec-2-resources}

- Jeryu's README [@jeryu-readme]: a forge's problems at agent scale and its answer to each, in its own words.
- Royce's 1970 paper [@royce1970]: the phase-by-phase lifecycle, with its author's own warning.
- Böckeler's article [@bockeler2026]: guides and sensors for a coding agent, before it acts and after.
- Forsgren, Humble, and Kim [@forsgren2018]: recovery as a delivery measure, from self-reported surveys.
- Reis and Housley [@reis2022]: a lifecycle drawn with undercurrents, the device this chapter borrows.
