## Environments and Sandboxes {#sec-9-6}

Prompts ask for restraint. Execution environments hold boundaries firm when instructions collide.

### One Worktree per Task {#sec-9-6-1}

Per-attempt Git worktrees and branches separate parallel edits and shield the main checkout. Admiralty's opt-in `trusted_local` profile combines isolated worktrees and commit trailers (`Agent-Task`, `Agent-Model`, `Agent-Session`) with detached verification, serialized merges, and exit-revoked per-run tools [@admiralty-harness]. <!-- R-AD-03 --> Worktrees deliver version-control hygiene while still sharing your host kernel, user ID, environment variables, and sockets with every local process on the machine. <!-- R-AD-03 --> <!-- index: Git worktree; trusted_local -->

### Designing for Blast Radius {#sec-9-6-2}

Start from the tightest blast radius your order needs, assuming untrusted text in issues, fixtures, or dependencies may steer shell calls. A CSV-parser worker inside one worktree keeps your main branch clean, yet outer boundaries are what block reading host keys or opening outbound sockets. <!-- illustrative --> Each ring expands what one mistaken call can reach (Figure 9-3). <!-- index: sandbox; blast radius; Figure 9-3 -->

![Figure 9-3. Nested blast-radius rings separating a task worktree from host and production surfaces.](../figures/ch09/fig-09-3-blast-radius-rings.svg){#fig-9-3 alt="Four nested rounded rectangles representing execution blast-radius rings from innermost to outermost. Ring 1, outlined heavily in the accent color, is Task Git worktree, holding one isolated checkout and branch per attempt. Ring 2, with a solid gray border, is Scoped tools and local verification, showing per-run credentials revoked on exit and a detached check lane. A bracket beneath Rings 1 and 2 notes that a worktree-only trusted_local profile stops at Ring 2. Ring 3, shaded light gray with a dashed border, is Process boundary, such as a jail, container, or microVM, bounding the host filesystem, kernel calls, privilege escalation, and resource limits, failing closed on denial. Ring 4, hatched diagonally with a dotted border, is Network, secrets, and production, covering egress, shared credentials, live queues, and deploys, kept outside worker reach unless separately gated. A horizontal arrow along the bottom indicates wider blast radius moving outward."}

### Network, Secrets, and Production Access {#sec-9-6-3}

Gate egress, long-lived secrets, and production tokens separately through default-deny egress and mirrored dependencies. Jeryu, the reference forge, shows tightening layers [@jeryu-workcell]. <!-- R-JY-08 --> Its workcell document's body sketches a folder-jailed editor using Landlock, seccomp-bpf, `no_new_privs`, and cgroups v2 (skipping Docker and `sudo`), failing closed so "it leaves the cell only as a pull request" [@jeryu-workcell]. <!-- R-JY-08 --> That file's governing admission section mandates a verified Firecracker runner, returns `host_launch_denied` for native, Docker, or auto selectors, and suspends earlier execution pending reviewed dispatch. <!-- R-JY-08 --> Separately, Jeryu's portal README carries an unreconciled hardened-container description [@jeryu-workcell] [VERIFY]. <!-- R-JY-08 --> Mirror approved packages locally so fail-closed egress stays usable. <!-- index: network egress; secrets; Jeryu; workcell; Firecracker; Landlock; seccomp-bpf; cgroups v2 -->

### What Isolation the Profile Gives {#sec-9-6-4}

State what an isolation profile enforces beside what it omits (Table 9-3). Admiralty verifies `trusted_local` offline and leaves container, microVM, hostile-host, and multi-tenant isolation outside its claim [@admiralty-harness; @admiralty-release-status]. <!-- R-AD-03 R-AD-10 R-AD-22 --> Production startup leaves general native execution unqualified [@admiralty-release-status]. <!-- R-AD-10 --> Phase 3 leaves container sandboxing, remote fleets, and live runs of the 12-order benchmark still to build and qualify, with zero benchmark output files in this snapshot [@admiralty-release-status]. <!-- R-AD-05 R-AD-22 --> <!-- index: Table 9-3 -->

Table: Table 9-3. Single-worker isolation profiles compared by blast-radius rings, egress control, and reference status.

| Isolation layer | Rings bounded | Host and egress control | Reference status |
| -------- | -------- | -------- | -------- |
| Shared working checkout | None | Prompt only | Unused by Admiralty |
| Git worktree (`trusted_local`) | Rings 1 to 2 | Shared host kernel | Opt-in, verified offline |
| Folder jail or OCI container | Rings 1 to 3 (design) | Kernel limits, fail closed | Body design or Phase 3 |
| Verified microVM runner | Rings 1 to 3 (gated 4) | Denies unverified selectors | Admission target, pending |

> **Engine Room.** Read on December 10 and December 11, 2026 against commit `56e97250b487` of the `0.1.0` Admiralty source preview [@admiralty-readme; @admiralty-harness; @admiralty-release-status; @admiralty-seeded-manifest]. <!-- R-AD-01 spine -->
>
> **What it is.** Reference harness and fleet controller, opt-in under `trusted_local` [DECISION: D-13]. <!-- R-AD-03 -->
>
> **Wins.** Typed work orders with deterministic static plan lint (PL001 to PL013 in code, docs list PL015) before any worker token is spent. <!-- R-AD-04 --> Isolated per-task Git worktrees, commit trailers, a detached verification lane, a serialized merge train, and scoped tools revoked on exit. <!-- R-AD-03 --> Offline seeded-fault suite (F1 to F8) on real Git and SQLite paths. <!-- R-AD-05 --> Separate requested and observed provider identity. <!-- R-AD-22 -->
>
> **Gaps.** Production startup leaves general native execution unqualified. <!-- R-AD-10 --> Isolation covers `trusted_local` only, omitting container or VM containment. <!-- R-AD-03 R-AD-22 --> Phase 3 (isolated OCI container runner, remote fleet execution, and opt-in live-provider runs of the 12-order benchmark) remains to implement and qualify. <!-- R-AD-22 --> The inspected revision holds no benchmark result file. <!-- R-AD-05 R-AD-22 --> Admiralty lacks a published, qualified binary release. <!-- R-AD-01 --> Recorded 2026 fleet work used terminal-multiplexer lanes and lead scripts, alongside additional open release gates. <!-- R-AD-10 -->
>
> **Blocker.** B-03 (P0): authority, interruption, and recovery, including the reference forge's shared service account. <!-- B-03 R-JY-09 -->
>
> **How it closes.** Unmet closure test: halted workers launch zero further effects, resumed tasks settle uncertain receipts, rollbacks keep accepted state, and the composed native path publishes its receipt. <!-- B-03 GAP-04 GAP-05 --> <!-- index: Engine Room; Admiralty; B-03 -->
