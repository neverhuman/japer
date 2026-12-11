## The Machine-Readable Repository {#sec-6-5}

A canon governs an executing worker only where the repository answers its opening questions in structured files a tool can parse and verify automatically.

### The Owner Map; an Ownerless Path Is a Defect {#sec-6-5-1}

Ordinary review-routing files suggest a pool of eligible reviewers, which leaves accountability diffuse whenever a pull request stalls or breaks downstream. An *owner map*{.def} is a machine-readable file assigning one accountable owner role, backed by a real person, to every directory or path. A junior contractor who stumbles across an orphaned module asks in team chat who last modified it. An unattended worker has no side channel, so silence forces a blind halt or an unowned guess. Treat zero owners and two owners as identical build defects that fail CI, and inspect Figure 6-4's owner-map panel for both flagged paths. <!-- index: owner map -->

![Figure 6-4. A constructed owner map, test map, and generated-zone entry, with one ownerless path and one path claimed twice.](../figures/ch06/fig-06-4-owner-and-test-maps.svg){#fig-6-4 alt="Four small panels from a constructed repository. A root file points to three maps. An owner map lists three directories: the first has one owner, the second is flagged as having no owner, and the third as claimed by two owners. A test map routes each directory to a fast lane and a full lane. A generated-zone entry names a directory of generated files, its source, and the command that regenerates it, with the note do not edit by hand."}

### The Test Map and Proof Lanes; the Smallest Lane That Covers the Risk {#sec-6-5-2}

A *test map*{.def} routes every path to its governing validation checks, and a *proof lane*{.def} is this book's term for a named bundle of checks executed together and sized to match a risk. Proof here denotes the reference coding standard's word for repository-local evidence receipts, not formal proof of full program semantics [@jankurai-mission]. <!-- R-JK-03 --> Modifying notification delivery should trigger notification checks and dependent lanes instead of rebuilding unrelated mobile packages. Letting the checked worker pick its own suite fails in both directions, because running every check drains compute while running one narrow unit test invites a false green. Keep suite routing fixed inside the map, outside worker discretion. <!-- index: test map; proof lane -->

### Generated Zones: Change the Source, Regenerate {#sec-6-5-3}

Compiled schemas, client bindings, and rendered artifacts look indistinguishable from hand-written source when fetched through a file-read tool. A *generated zone*{.def} is a declared path written by a generator, listed alongside its input source and regeneration command. The operating rule stays strict: modify the source file, rerun the generator, and leave output files untouched. Without a manifest entry backed by a CI check that regenerates the zone and diffs for drift, a goal-seeking worker readily patches a generated type file to turn a red assertion green. That manual edit holds right until the next regeneration wipes it clean. <!-- index: generated zone -->

### Errors That Teach: Reason Codes and Ordered Fixes {#sec-6-5-4}

When a test or service call fails mid-run, the returned error payload is the lone colleague standing beside the worker. Useful boundary errors emit a stable reason code, the failure location, candidate fixes ordered from safest to heaviest, the owning role, and an explicit flag marking whether retrying is safe. On W-17, suppose the notification sink returns an unconfirmed delivery. <!-- spine --> A bare server failure invites an unattended loop to retry and send a duplicate alert, whereas a structured payload coding delivery as unconfirmed and marking retries unsafe until ledger reconciliation specifies the next safe step.[^ch06-ch4-err]

### Determinism: One Command, Hermetic Builds, No Flakes {#sec-6-5-5}

Exposing a single validation command inside a hermetic build, stripped of stray host state, keeps failures reproducible across parallel workers. Flaky suites inflict quieter harm. You carry a mental list of tests that intermittently misfire and step past them, while a stateless worker starts clean every time. Order-dependent failures pull the run loop into editing innocent code or train retry-until-green behavior across every subsequent order hitting that lane.

### Size Limits and Locality {#sec-6-5-6}

Keeping files that change together in one neighborhood reduces directory traversal, and capping file and function lengths bounds how much unrelated logic spills into context per read. Keep your root instruction file as a short pointer to the maps instead of narrating layouts in prose. You skim a sprawling module once and jump back to the target routine tomorrow, whereas each fresh worker pays per-order input cost to load that whole oversized file for a small patch.[^ch06-ctx]

> **Failure File.** A sourced case of a hand-edited generated file, overwritten at the next regeneration, belongs here [SCENE NEEDED]. <!-- index: Failure File -->

[^ch06-ch4-err]: Chapter 4 uses a stable-error-code constraint to illustrate how repository rules persist across sessions; here the focus is payload actionability inside one run.
[^ch06-ctx]: Chapter 9 examines how repeated file reads press against the execution context budget.
