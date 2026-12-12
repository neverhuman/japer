## Supply Risk and Building to Delete {#sec-14-12}

Specialized checkpoints age on two external clocks: upstream supply churn and rising base-model capability. Losing a base weight wipes out attached adapters unless your datasets, checks, and scripts outlive any single checkpoint. <!-- index: supply risk; base-model withdrawal; building to delete; bitter lesson -->

### When the Base Model Is Withdrawn {#sec-14-12-1}

Mirror pinned base-weight digests and archived license text internally on download day. Keep trajectory masking, tool schemas, and sealed eval splits decoupled from one tokenizer family so your pipeline replays cleanly onto a successor base.

### Applying the Bitter Lesson to Harness Design {#sec-14-12-2}

Rich Sutton warned in March 2019 against brittle hand-coded heuristics, arguing that "in the long run it plateaus and even inhibits further progress" [@sutton2019]. <!-- L-101 --> Phil Schmid carried that rule into agent harnesses: "New models will replace your logic. You must be ready to rip out code" [@schmid2026]. <!-- L-100 --> Delete compensating shims like JSON-repair wrappers once a newer base passes schema checks natively, while keeping contract validators and security gates permanent. <!-- illustrative --> <!-- index: Asset Note -->

> **Asset Note.** This stage adds a versioned canonical checkpoint, training recipe, rights-cleared trajectory mix, and model card. Tuned weights are both high-value and perishable because they freeze one canon snapshot, so the durable generator asset entered in Chapter 20 is the repeatable recipe and rights ledger.
