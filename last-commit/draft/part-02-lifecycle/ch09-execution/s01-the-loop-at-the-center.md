## The Loop at the Center {#sec-9-1}

Try the five decisions in `factory.py`. The controller keeps a manifest containing the base, input digest, permitted output and review allowance. A worker can offer only forecast values. Three available minutes cannot cover a four-minute review. <!-- illustrative --> A queue edit is refused. A forecast based on completion alone goes back for repair. A new base invalidates the receipt. Only the correct proposal against current inputs passes. The exercise admits data, never arbitrary worker code. Run the fault cases in `tests/test_factory.py` against your own adapter before granting it a write.

Stepping away from the terminal ends your job as the model's eyes and brakes. The harness controls what the *agent*{.def} can do outside the token stream. <!-- spine --> Its *harness*{.def} is everything around the model that governs what it sees, what it may invoke, when it stops, and what counts as done. <!-- spine --> <!-- index: agent; harness -->

### Observe, Decide, Act, Check {#sec-9-1-1}

One worker loops through four steps: observe state, decide the next call, act through a tool, and face a check. ReAct formalized prompting a model to "generate both reasoning traces and task-specific actions in an interleaved manner" [@yao2023]. <!-- L-69 --> Owning the final check belongs strictly to the harness, never the worker's exit status. A nightly wrapper that trusts exit code 0 alone closes tickets untouched whenever a CLI prints a retry warning and exits cleanly on an empty diff. <!-- illustrative --> <!-- index: execution loop; ReAct; Yao, Shunyu -->

### What the Harness Is Responsible For {#sec-9-1-2}

Because a model forward pass only reads supplied tokens and proposes next calls, external code must enforce file visibility, revoke tokens, and inspect candidate diffs before, during, and after execution. Figure 9-2 maps all three harness phases beside the pinned context manifest for one work order. <!-- index: work order; Figure 9-2 -->

![Figure 9-2. Harness responsibilities before, during, and after execution beside an illustrative context manifest for one order.](../figures/ch09/fig-09-2-harness-map-manifest.svg){#fig-9-2 alt="Two-panel diagram mapping before, during, and after harness responsibilities beside a seven-row context manifest ending in a SHA-256 digest."}

### The Harness You Are Given and the Harness You Build {#sec-9-1-3}

Audit every hosted runner or CLI wrapper against Figure 9-2 before leaving it unattended, because any guard the runner omits stays manual once you walk away. Thin wrappers fit low-blast-radius reversible work once you log what stays unchecked. The Field Reference box in Section 9.6 audits where one reference harness matches this map and where its open edges sit. <!-- spine --> <!-- index: GAP-05 -->
