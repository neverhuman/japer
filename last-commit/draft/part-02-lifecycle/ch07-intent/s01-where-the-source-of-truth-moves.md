## Where the Source of Truth Moves {#sec-7-1}

Once a worker can rebuild code on request, the codebase stops being the durable home of your decisions.

### From Code as Truth to Intent as Truth {#sec-7-1-1}

Source code shows which reading of a request got built, while written intent records which reading was meant. Ask a worker to strip unused feature flags, and the diff lists what vanished, leaving "unused" inferred from zero production reads or a disabled toggle. When a fresh session regenerates that module, your cutoff survives only if someone stored it where the next worker reads it. Keep the definition beside the change, outliving your memory of the diff.

Regeneration itself makes the strongest case against contracts. When rewriting code on demand is cheap, prompting, inspecting, and prompting again can beat writing a contract for small, reversible work. Seeing a wrong version helps you discover what you want. That loop breaks under three conditions. An action may be impossible to retract, as a delivered warning is. A mistaken reading can pass every visible test while breaking downstream expectations. Worst, an iterated diff drops the rejected guesses behind it, so the next stateless regeneration starts blind and may revive a reading you discarded. Prototypes, under Design in the Loop below, keep that look ahead of execution.

### What a Person Can Still Inspect {#sec-7-1-2}

Long after generated code outgrows reading, a contract, its oracle, and its grant stay short enough to inspect end to end. At the Delegation rung, you stop supervising steps and inspect task results. <!-- spine --> That review requires a baseline written beforehand, because bare output flatters whichever behavior looks plausible. Figure 7-2 presents one complete page built for that inspection. Choose the page you'll read before delegating.

### Intent That Survives Regeneration {#sec-7-1-3}

Given only the contract, the oracle, and the grant, a separate team should rebuild the intended service cleanly. Together they form the first piece of what this book calls the generator, and the generator is the asset. <!-- spine --> A regeneration drill exercises that bar across a whole service after one requirement changes and one input grant is withdrawn. <!-- spine --> Ask whether your written records alone could replace a wiped chat history. <!-- index: intent; contract; protected oracle; authority grant -->
