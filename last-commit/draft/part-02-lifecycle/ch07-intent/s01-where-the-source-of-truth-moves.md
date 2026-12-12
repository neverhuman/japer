## Where the Source of Truth Moves {#sec-7-1}

Once a worker can rebuild modules on demand, source code stops being the durable home of your business decisions.

### From Code as Truth to Intent as Truth {#sec-7-1-1}

Code records which reading of a request got built, while written intent records which reading was authorized. Ask a worker to prune unused feature flags, and the diff shows what vanished without recording whether "unused" meant zero production reads or a disabled toggle. When another session regenerates that service months later, your rule survives only if it lives outside the diff.

Regeneration also states the best case against heavy contracts. For small, reversible explorations, prompting, reading the result, and refining in chat beats writing a formal spec. That informal loop breaks under three conditions: when an action cannot be recalled, when a mistaken reading passes local tests while breaking downstream expectations, or when discarded guesses disappear from chat history so the next regeneration revives a mistake you already rejected. Prototypes keep fast discovery ahead of execution.

### What a Person Can Still Inspect {#sec-7-1-2}

Long after generated diffs outgrow line-by-line review, a contract, its checks, and its grant fit on one inspectable page. At the Delegation rung, you stop watching keystrokes and judge finished behavior against criteria written beforehand. <!-- spine --> Figure 7-2 puts that complete page in front of you before any worker launches.

### Intent That Survives Regeneration {#sec-7-1-3}

Hand another team only the contract, checks, and authority grant, and they should rebuild the intended behavior cleanly. Together they form the opening layer of the generator, and the generator is the lasting asset. <!-- spine --> Chapter 20 tests that bar with a full regeneration drill after a requirement shifts and a credential is pulled. <!-- spine --> <!-- index: intent; contract; protected oracle; authority grant -->
