## Supply Risk and Building to Delete {#sec-14-12}

Specialized checkpoints age under two outside clocks, upstream supply churn and rising base-model capability. Unlike ordinary library dependencies that trigger an API rewrite, losing a base weight wipes out the attached adaptation layer unless your datasets, checks, and scripts outlive any single checkpoint. <!-- index: supply risk; base-model withdrawal; building to delete; bitter lesson -->

### When the Base Model Is Withdrawn {#sec-14-12-1}

Vendors withdraw download mirrors, deprecate serving weights, and amend licenses faster than enterprise hardware cycles turn. Mirror every pinned base-weight digest internally beside its archived license text on download day. Keep trajectory formatting, masking code, tool schemas, and sealed eval splits decoupled from one tokenizer family so you can re-run the pipeline on a successor cleanly.

### Applying the Bitter Lesson to Harness Design {#sec-14-12-2}

Rich Sutton warned in March 2019 against encoding brittle human heuristics instead of scalable computation, arguing that "in the long run it plateaus and even inhibits further progress" [@sutton2019]. <!-- L-101 --> Earlier practitioner essays carried Sutton's essay straight into agent harnesses, and Phil Schmid put it plainly, writing, "New models will replace your logic. You must be ready to rip out code" [@schmid2026]. <!-- L-100 --> Be selective when pruning, because I delete compensating shims like a JSON-repair wrapper once a successor 40B-class base passes schema checks natively, yet I keep every contract validator and security gate intact [AUTHOR: approve]. <!-- illustrative --> <!-- index: Asset Note -->

> **Asset Note.** This stage adds a versioned canonical checkpoint, its training recipe, a rights-cleared trajectory mix, and a model card. Weights tuned on your canon can become the generator's highest-value and most perishable part because they freeze one canon snapshot. The durable asset collected for the inventory is the repeatable recipe and rights ledger.
