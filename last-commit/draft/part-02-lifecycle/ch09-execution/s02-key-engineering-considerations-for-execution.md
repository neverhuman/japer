## Key Engineering Considerations for Execution {#sec-9-2}

Settle five checks before leaving a worker unattended, because post-hoc logs miss unpinned inputs and in-flight side effects. <!-- index: Execution; engineering considerations -->

### Which World Will the Worker See: Which Checkout, Baseline, and Tests? {#sec-9-2-1}

Pin checkout path, baseline commit, and visible tests upfront rather than trusting live disk state. Change any single piece and the worker faces a different task than the one reviewed (Section 9.4). <!-- index: checkout -->

### What Can the Worker Reach, and What Is the Worst It Can Do There? {#sec-9-2-2}

An authority grant bounds reach, while blast radius names the worst misfire inside that fence (Sections 9.5 through 9.7). <!-- spine --> <!-- index: blast radius -->

### How Does the Worker Know It Is Done, and How Do You Know It Told the Truth? {#sec-9-2-3}

Treat a worker's stop claim and local tests as inner-loop hints, never acceptance. Pair both with an independent verdict outside the worker's write path (Section 9.8). <!-- spine --> <!-- index: truthful stop -->

### What Happens if the Process Dies Halfway? {#sec-9-2-4}

Mid-run kills shift the job to reconciling partial edits and unconfirmed external calls before any retry launches (Section 9.9). <!-- spine --> <!-- index: recovery; GAP-04 -->

### What Will You Be Able to Reconstruct Afterward? {#sec-9-2-5}

Define the output bundle upfront: every run should emit a context manifest, an execution trace, and a handoff note (Section 9.10).
