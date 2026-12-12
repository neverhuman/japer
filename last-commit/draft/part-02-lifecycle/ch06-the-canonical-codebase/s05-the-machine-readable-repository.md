## The Machine-Readable Repository {#sec-6-5}

A canon governs a worker only when the repository answers its opening questions in structured, tool-checked files.

### The Owner Map: An Ownerless Path Is a Defect {#sec-6-5-1}

Standard reviewer-suggestion files diffuse accountability when a change breaks production. An *owner map*{.def} assigns one accountable owner role, backed by a real person, to every path. An unattended worker cannot message chat for an orphaned module. Treat zero owners and two owners as identical CI failures, as shown in Figure 6-4. <!-- index: owner map -->

![Figure 6-4. [LAB] Constructed owner map, test map, and generated-zone entry highlighting one ownerless path and one path claimed twice.](../figures/ch06/fig-06-4-owner-and-test-maps.svg){#fig-6-4 alt="Four small panels from a constructed repository. A root file points to three maps. An owner map lists three directories: the first has one owner, the second is flagged as having no owner, and the third as claimed by two owners. A test map routes each directory to a fast lane and a full lane. A generated-zone entry names a directory of generated files, its source, and the command that regenerates it, with the note do not edit by hand."}

### The Test Map and Proof Lanes: The Smallest Lane That Covers the Risk {#sec-6-5-2}

A *test map*{.def} routes every path to its governing checks, and a *proof lane*{.def} is a named check bundle sized to risk. Here proof denotes repository-local evidence receipts rather than formal semantics [@jankurai-mission]. <!-- R-JK-03 --> Editing notification delivery should run notification checks, not mobile builds. Letting a worker pick its own suite wastes compute or invites false greens. Pin routing inside the map, outside worker discretion. <!-- index: test map; proof lane -->

### Generated Zones: Change the Source, Regenerate {#sec-6-5-3}

Compiled schemas look like hand-written code to a file-read tool. A *generated zone*{.def} pairs an output directory with its source and regeneration command. Edit the source, regenerate, and fail CI on manual drift so goal-seeking workers cannot patch generated outputs directly. <!-- index: generated zone -->

### Errors That Teach: Reason Codes and Ordered Fixes {#sec-6-5-4}

Mid-run, an error payload is the only colleague beside the worker. Emit a stable reason code, location, ordered candidate fixes, owning role, and retry safety flag. On W-17, if the notification sink returns an unconfirmed delivery, <!-- spine --> a bare failure triggers duplicate-alert retries, while a structured payload marking retries unsafe until ledger reconciliation directs the next valid step.[^ch06-ch4-err]

### Determinism: One Command, Hermetic Builds, No Flakes {#sec-6-5-5}

One validation command in a hermetic build keeps failures reproducible across parallel runs. Humans shrug off intermittent flakes, yet unattended loops treat every red exit as a real regression and chase flakes across innocent modules.

### Size Limits and Locality {#sec-6-5-6}

Colocating files that change together cuts traversal, and capping file length bounds context spill per read. Keep your root agent file a short map pointer. A 1,500-line module charges a recurring tax because every small edit reloads the whole file on every iteration.[^ch06-ctx] <!-- illustrative -->

[^ch06-ch4-err]: Chapter 4 covers stable error codes across sessions, while here the focus is payload actionability inside one run.
[^ch06-ctx]: Chapter 9 examines how repeated file reads consume the execution context budget.
