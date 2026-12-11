## The Machine-Readable Repository {#sec-6-5}

A canon governs a worker only where the repository answers its opening questions in structured, tool-checked files.

### The Owner Map; an Ownerless Path Is a Defect {#sec-6-5-1}

Ordinary review-routing files suggest eligible reviewers, diffusing accountability whenever a pull request stalls or breaks downstream. An *owner map*{.def} is a machine-readable file assigning one accountable owner role, backed by a real person, to every directory or path. A contractor finding an orphaned module asks in chat who owns it. An unattended worker has no side channel, so silence forces a blind halt or guess. Treat zero owners and two owners as identical CI failures, and inspect Figure 6-4's owner-map panel for both flagged paths. <!-- index: owner map -->

![Figure 6-4. A constructed owner map, test map, and generated-zone entry, with one ownerless path and one path claimed twice.](../figures/ch06/fig-06-4-owner-and-test-maps.svg){#fig-6-4 alt="Four small panels from a constructed repository. A root file points to three maps. An owner map lists three directories: the first has one owner, the second is flagged as having no owner, and the third as claimed by two owners. A test map routes each directory to a fast lane and a full lane. A generated-zone entry names a directory of generated files, its source, and the command that regenerates it, with the note do not edit by hand."}

### The Test Map and Proof Lanes; the Smallest Lane That Covers the Risk {#sec-6-5-2}

A *test map*{.def} routes every path to its governing checks, and a *proof lane*{.def} is this book's term for a named check bundle sized to risk. Proof denotes the reference coding standard's word for repository-local evidence receipts, not formal proof of program semantics [@jankurai-mission]. <!-- R-JK-03 --> Modifying notification delivery should run notification checks instead of rebuilding unrelated mobile packages. Letting a worker pick its own suite fails both ways, draining compute on full runs or inviting false greens on narrow tests. Keep routing fixed inside the map, outside worker discretion. <!-- index: test map; proof lane -->

### Generated Zones: Change the Source, Regenerate {#sec-6-5-3}

Compiled schemas, client bindings, and rendered artifacts look like hand-written source inside a file-read tool. A *generated zone*{.def} declares an output path alongside its input source and regeneration command. Keep the rule strict by editing the source file, rerunning the generator, and leaving output files untouched. Without a CI check that regenerates the zone and diffs for drift, a goal-seeking worker readily patches generated types to turn a test green, only for the next build to wipe that manual edit clean. <!-- index: generated zone -->

### Errors That Teach: Reason Codes and Ordered Fixes {#sec-6-5-4}

When a test or service call fails mid-run, the returned error payload is the lone colleague beside the worker. Useful boundary errors emit a stable reason code, failure location, candidate fixes ordered safest to heaviest, owning role, and retry safety flag. On W-17, if the notification sink returns an unconfirmed delivery, <!-- spine --> a bare failure invites a retry loop that duplicates the alert, whereas a structured payload marking retries unsafe until ledger reconciliation specifies the next safe step.[^ch06-ch4-err]

### Determinism: One Command, Hermetic Builds, No Flakes {#sec-6-5-5}

One validation command inside a hermetic build, stripped of stray host state, keeps failures reproducible across parallel workers. Flaky suites inflict quieter harm across an entire fleet. You step past tests that intermittently misfire, while a stateless worker starts clean every run and chases order-dependent failures into innocent code or retry-until-green loops across every touching order.

### Size Limits and Locality {#sec-6-5-6}

Grouping files that change together reduces traversal, and capping file and function lengths bounds unrelated logic spilled into context per read. Keep your root instruction file a short pointer to the maps instead of prose layout notes. You skim a sprawling module once, whereas each fresh worker pays input cost to reload that whole oversized file for every small patch.[^ch06-ctx]

> **Failure File.** A sourced case of a hand-edited generated file, overwritten at the next regeneration, belongs here [SCENE NEEDED]. <!-- index: Failure File -->

[^ch06-ch4-err]: Chapter 4 uses a stable-error-code constraint to illustrate how repository rules persist across sessions; here the focus is payload actionability inside one run.
[^ch06-ctx]: Chapter 9 examines how repeated file reads press against the execution context budget.
