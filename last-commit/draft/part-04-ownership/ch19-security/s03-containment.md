## Containment {#sec-19-3}

Containment starts outside model weights, assuming arbitrary tool calls behind locked external doors.

### Least Privilege for a Non-Human {#sec-19-3-1}

Saltzer and Schroeder stated *least privilege*{.def} in 1975: each program "should operate using the least set of privileges necessary to complete the job" [@saltzer1975]. Withholding surplus rights blocks bugs and injected commands early, so a migration checker holding SQL `EXPLAIN` fails cleanly on `DROP` statements. <!-- illustrative -->

### Network, File System, Secrets {#sec-19-3-2}

Containment outside the model guards network egress, file systems, and secrets. Butler Lampson showed in 1973 that confined programs can leak data across legitimate, storage, or covert channels [@lampson1973]. Across its documentation, Jeryu describes a folder jail (`cgroups` v2, Landlock, `no_new_privs`, `seccomp-bpf`, fail-closed, pull-request-only egress), a Firecracker admission gate, and a hardened container, with those three sandbox specifications still unreconciled [@jeryu-workcell] [@jeryu-readme]. <!-- R-JY-08 --> Denying egress blocks ad-hoc network fetches, though pull-request egress leaves an outbound text channel open.

### Limits That Hold Whatever the Model Decides {#sec-19-3-3}

Figure 19-2 stacks four external barriers around an untrusted model core so limits hold outside the context window. James P. Anderson required a *reference validation mechanism*{.def} to stay tamper proof, always invoked, and small enough to verify [@anderson1972]. A prompt refusal meets none of those criteria because text cannot protect itself or force invocation. Admiralty's opt-in `trusted_local` profile wires serialized merges, detached verification, commit trailers, per-task worktrees, and exit-time tool revocation while excluding hostile hosts and full VM isolation [@admiralty-harness] [@admiralty-release-status]. <!-- R-AD-03 -->

![Figure 19-2. Four nested external containment rings around an untrusted model core, paired with the boundary where a local-host profile stops.](../figures/ch19/fig-19-2-containment-rings.svg){#fig-19-2 alt="Five nested left-aligned rectangles moving from an advisory core outward through four containment rings, with a footer bar below. The innermost dotted white box is tagged 0 Advisory and reads model and prompt text, not a security boundary, arbitrary output assumed. Ring 1 is a light shaded solid box for the tool and grant gate covering allowlisted actions, read-only default, expiry, and hard stop. Ring 2 is a dashed white box for the workspace and process jail covering per-task checkout, non-root execution, and pull-request-only egress. Ring 3 is a medium gray solid box for network, file system, and secrets covering deny-by-default egress, no ambient keys, and overt versus covert exit channels. Ring 4 is a dual-bordered white box for the host or VM isolation boundary noting that a trusted-local profile stops at rings 2 and 3 and leaves a hostile host out of scope. The footer notes that external enforcement holds whatever the model emits and lists three mediator properties: tamper proof, always invoked, and small enough to verify."}

<!-- spine --> <!-- index: containment; least privilege; confinement; reference validation mechanism; Run the Numbers -->

> **Run the Numbers.** Price a standing personal token by reachable targets times active window. <!-- illustrative --> A personal login holding write, merge, and secret access across 40 repositories for 24 hours a day over 90 days exposes 86,400 repo-hours. <!-- illustrative --> Replacing it with a task grant scoped to 1 branch for 0.25 hours (15 minutes), pull-request only with secrets withheld, cuts exposure to 0.25 repo-hours. <!-- illustrative --> Shrink the grant first, then keep verifying every diff, because a hostile edit within authorized scope still lands inside 0.25 repo-hours. <!-- illustrative -->
