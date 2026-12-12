## Environments and Sandboxes {#sec-9-6}

Prompts ask for restraint. Execution environments hold physical boundaries firm when instructions collide.

### One Worktree per Task {#sec-9-6-1}

Per-attempt Git worktrees isolate parallel branches and protect `main`. Admiralty's opt-in `trusted_local` profile pairs isolated worktrees and commit trailers (`Agent-Task`, `Agent-Model`, `Agent-Session`) with detached verification, serialized merges, and exit-revoked tools [@admiralty-harness]. <!-- R-AD-03 --> Worktrees deliver clean Git hygiene while still sharing the host kernel, user ID, environment variables, and sockets with every local process. <!-- R-AD-03 --> <!-- index: Git worktree; trusted_local -->

### Designing for Blast Radius {#sec-9-6-2}

Start from the tightest blast radius the task permits, assuming untrusted issue text or dependencies can steer shell calls. A worktree protects `main`, yet outer rings are what stop host key reads or outbound network egress (Figure 9-3). <!-- index: sandbox; blast radius; Figure 9-3 -->

![Figure 9-3. Nested blast-radius rings separating a task worktree from host and production surfaces.](../figures/ch09/fig-09-3-blast-radius-rings.svg){#fig-9-3 alt="Four nested blast-radius rings from task Git worktree and scoped local tools through process boundary (jail, container, microVM) to network, secrets, and production."}

### Network, Secrets, and Production Access {#sec-9-6-3}

Gate egress, long-lived secrets, and production tokens separately with default-deny egress and local package mirrors. Jeryu's workcell design shows progressive tightening: a folder jail built on Landlock, seccomp-bpf, `no_new_privs`, and cgroups v2 fails closed so "it leaves the cell only as a pull request" [@jeryu-workcell]. <!-- R-JY-08 --> Its admission policy goes further, mandating a verified Firecracker runner and returning `host_launch_denied` for native, Docker, or auto selectors. <!-- R-JY-08 --> <!-- index: network egress; secrets; Jeryu; workcell; Firecracker; Landlock; seccomp-bpf; cgroups v2 -->

### What Isolation the Profile Gives {#sec-9-6-4}

State what an isolation profile enforces right beside what it omits (Table 9-3). Admiralty qualifies `trusted_local` offline and leaves container, microVM, and hostile-host isolation outside its current claim [@admiralty-harness; @admiralty-release-status]. <!-- R-AD-03 R-AD-10 R-AD-22 --> <!-- index: Table 9-3 -->

Table: Table 9-3. Single-worker isolation profiles compared by blast-radius rings, egress control, and reference status.

| Isolation layer | Rings bounded | Host and egress control | Reference status |
|----------------------|-----------------------|--------------------------|--------------------------|
| Shared working checkout | None | Prompt only | Unused by Admiralty |
| Git worktree (`trusted_local`) | Rings 1 to 2 | Shared host kernel | Opt-in, verified offline |
| Folder jail or OCI container | Rings 1 to 3 (design) | Kernel limits, fail closed | Body design or Phase 3 |
| Verified microVM runner | Rings 1 to 3 (gated 4) | Denies unverified selectors | Admission target, pending |

> **Engine Room.** Field Reference: Worktree Isolation and Deterministic Harness Control (Admiralty 0.1.0, worker, December 2026) [@admiralty-readme; @admiralty-harness; @admiralty-release-status; @admiralty-seeded-manifest]. <!-- R-AD-01 spine -->
>
> **What it is.** Isolation uses a universal execution pattern separating workspace isolation (per-task Git worktrees and commit trailers) from detached verification, exit-revoked per-run credentials, and observed provider identity logging [@admiralty-harness]. <!-- R-AD-03 -->
>
> **Wins.** Demonstrates clean single-worker hygiene offline across seeded faults (`F1`–`F8`) on real Git and SQLite paths without letting workers touch shared branches or unverified merges [@admiralty-harness; @admiralty-seeded-manifest]. <!-- R-AD-03 R-AD-05 R-AD-22 -->
>
> **Gaps.** Open Edge: isolation stops at `trusted_local` (Rings 1 to 2) without container or microVM containment, and general native production coding execution remains unqualified [@admiralty-release-status]. <!-- R-AD-03 R-AD-10 R-AD-22 -->
>
> **Blocker.** Authority revocation under hard interruption, uncertain-effect settlement on resume, and shared forge service-account separation remain open ahead of live fleet promotion. <!-- B-03 R-JY-09 -->
>
> **How it closes.** Verify halted workers launch zero late effects, resumed tasks reconcile uncertain receipts, rollbacks preserve accepted state, and publish pinned receipts in the companion repository. <!-- B-03 GAP-04 GAP-05 --> <!-- index: Engine Room; Admiralty; B-03 -->
