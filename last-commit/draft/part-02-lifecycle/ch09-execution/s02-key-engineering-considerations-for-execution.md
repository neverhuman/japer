## Key Engineering Considerations for Execution {#sec-9-2}

Following the model book's ingestion chapter, settle five questions before you launch an unattended worker [@reis2022]. <!-- M-01 --> Retroactive logs miss unpinned inputs, live side effects, and skipped checkpoints that vanish while the run executes. <!-- index: Execution; engineering considerations -->

### Which World Will the Worker See: Which Checkout, Baseline, and Tests? {#sec-9-2-1}

Pin the checkout path, baseline commit, and visible tests before dispatch rather than trusting whatever sits on disk. Alter any single piece and the worker runs a different task than the one reviewed (Section 9.4). <!-- index: checkout -->

### What Can the Worker Reach, and What Is the Worst It Can Do There? {#sec-9-2-2}

An authority grant bounds reach, while blast radius names the worst call inside that boundary. <!-- spine --> Compare a read-only dependency audit (a noisy report) with a webhook worker holding a live signing key (duplicate customer notices) in Sections 9.5 through 9.7. <!-- illustrative --> <!-- index: blast radius -->

### How Does the Worker Know It Is Done, and How Do You Know It Told the Truth? {#sec-9-2-3}

Treat a stop sentence as a claim and visible tests as a weak inner check never promoted alone. Pair both with an independent verification verdict outside the worker's write path (Section 9.8). <!-- spine --> <!-- index: truthful stop -->

### What Happens if the Process Dies Halfway? {#sec-9-2-4}

Mid-run termination shifts work to reconciling partial edits and unconfirmed outbound calls. Section 9.9 defines the recovery path required before launching any retry. <!-- spine --> <!-- index: recovery; GAP-04 -->

### What Will You Be Able to Reconstruct Afterward? {#sec-9-2-5}

Specify your output bundle upfront. Every run should yield a context manifest, an execution trace, and a handoff note (Section 9.10). For routine read-only queries, lock lightweight defaults once per work-order class and revisit them when write reach widens.
