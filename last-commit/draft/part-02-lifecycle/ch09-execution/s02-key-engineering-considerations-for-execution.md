## Key Engineering Considerations for Execution {#sec-9-2}

Following the model book's ingestion chapter, settle five questions before launching an unattended worker [@reis2022]. <!-- M-01 --> Retroactive logs miss unpinned inputs, live side effects, and skipped checkpoints. <!-- index: Execution; engineering considerations -->

### Which World Will the Worker See: Which Checkout, Baseline, and Tests? {#sec-9-2-1}

Pin checkout path, baseline commit, and visible tests before dispatch. Alter any single piece and the worker runs a different task (Section 9.4). <!-- index: checkout -->

### What Can the Worker Reach, and What Is the Worst It Can Do There? {#sec-9-2-2}

Its authority grant bounds reach, while blast radius names the worst call inside. <!-- spine --> Compare a read-only dependency audit (noisy report) with a webhook worker holding a live signing key (duplicate customer notices). <!-- illustrative --> <!-- index: blast radius -->

### How Does the Worker Know It Is Done, and How Do You Know It Told the Truth? {#sec-9-2-3}

Treat a stop sentence as a claim and visible tests as a weak inner check. Pair both with an independent verification verdict outside the worker's write path. <!-- spine --> <!-- index: truthful stop -->

### What Happens if the Process Dies Halfway? {#sec-9-2-4}

Mid-run termination shifts work to reconciling partial edits and unconfirmed outbound calls. Section 9.9 defines the recovery path required before retry. <!-- spine --> <!-- index: recovery; GAP-04 -->

### What Will You Be Able to Reconstruct Afterward? {#sec-9-2-5}

Specify the output bundle upfront: manifest, execution trace, and handoff note. For routine read-only queries, lock defaults once per work-order class and revisit when reach widens.
