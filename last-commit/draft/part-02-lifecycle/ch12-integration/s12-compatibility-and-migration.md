## Compatibility and Migration {#sec-12-12}

Evaluating a replacement forge starts by pinning exact client behavior and weighing switching costs against your measured bottlenecks.

### Parity as a Matrix: Surface by Client Version {#sec-12-12-1}

A *compatibility matrix*{.def} crosses platform operations and error contracts against pinned client versions, labeling each cell `supported`, `partial`, `unsupported`, `unknown`, or intentionally different while keeping unsupported cells in the denominator. Hyrum's Law, named for Hyrum Wright and published in March 2020 by Titus Winters, Tom Manshreck, and Wright, observes that with a sufficient number of API users, "all observable behaviors of your system will be depended on by somebody" [@winters2020, ch. 1]. <!-- L-84 --> That rule never calls parity unreachable. Because agents compose CLI, REST, GraphQL, and Git calls from training conventions, broad summaries break at cutover, while explicit `501` refusals with route hints stop automated retry loops from spiraling across silent divergences. <!-- spine --> When a packaging script expects `422` on duplicate tags and hits `409` or `501`, nightly builds fail after `git push` looked green. <!-- illustrative --> Bound Table 12-3 to your frozen workload (typically 10 to 30 calls per client version), paired with Figure 12-5 as the companion compatibility check. <!-- illustrative --> Every cell stays empty until live experiment E-5 runs [A-04] [E-5] [EXPERIMENT NOT RUN]. <!-- E-5 --> <!-- index: compatibility matrix; Hyrum's Law; Winters, Titus; Wright, Hyrum -->

Table: Table 12-3. Blank compatibility matrix: platform operations by pinned client version.

| Surface and operation | Client vA | Client vB | Error contract | Evidence link |
| -------- | -------- | -------- | -------- | -------- |
| Git push and fetch over HTTPS/SSH | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Create draft pull request | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| View pull request and checks | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Submit review and approval | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Enqueue and execute exact-head merge | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Read GraphQL query set | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Create and upload hosted release | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Webhook delivery and downstream mirror | `[ ]` | `[ ]` | `[ ]` | `[ ]` |

> **Failure File.** Two documented refusals on Jeryu across pinned 2026 repository snapshots. <!-- R-JY-04 R-JY-13 --> At its November 3, 2026 commit, the deployment repository records that calling the release-creation endpoint with valid repository credentials returns `501 Not Implemented`, leaving both releases and Git tags uncreated [@jeryu-release]. <!-- R-JY-13 --> Storing hosted releases and uploaded release assets remains unimplemented there, keeping the compatibility list blank while standalone Git tags stay pushable [@jeryu-release]. <!-- R-JY-13 --> At its October 30, 2026 commit, the portal README marked downstream mirroring "not yet working," noting no outbound mirror push had succeeded yet, leaving mirrored copies stale while failed pushes never block merges [@jeryu-readme]. <!-- R-JY-04 --> <!-- index: Failure File -->

### Migration and Restore Rehearsal {#sec-12-12-2}

Move live teams in four steps. First, mirror downstream, track lag, pin each check's revision and date read, and keep the incumbent authoritative. Second, freeze a real workload from Table 12-3, keeping unsupported journeys as failures or explicit exclusions. Third, transfer repository, webhook, and app metadata without copying live secrets, minting fresh scoped credentials on arrival. Fourth, rehearse cutback before moving authority. I keep production forge migration marked [EXPERIMENT NOT RUN], while the companion E-5 validation harness (`experiments/e05_forge_parity/`) checks fail-closed HTTP `501` handling and bit-exact bare Git mirror, bundle, and restore SHA-256 parity locally. <!-- E-5 --> Ask whether CI runs the pinned client binary on every commit and retains unsupported rows. <!-- index: migration rehearsal; restore rehearsal -->

### The Case for Staying {#sec-12-12-3}

The case for staying on an incumbent platform rests on engineering economics, not habit [DECISION: D-08]. Ecosystem gravity removes daily friction because editor plugins, hosted runners, compliance hooks, registries, and engineer habits already work. Incumbents also evolve actively, shipping agent identities, approval bars, merge queues, and automated pipeline repair. Switching burns months moving histories, permissions, webhooks, release assets, and audits that often pay off faster inside stronger contracts and protected oracles. Self-hosting shifts uptime, backups, patching, runner isolation, and abuse control onto your pager. I stay put until measured queue, identity, or control-plane limits outweigh all four costs. <!-- index: incumbent platforms -->

> **Questions to Ask.**
> - Does the forge gate the exact merge target revision, or a stale branch tip?
> - How many re-gates trigger daily when open changes on one base multiply?
> - Does each agent hold a revocable identity barred from approving or merging?
> - Which pinned client operations sit in a tested matrix versus unknown?
> - Can another operator roll back today using only the release record? <!-- index: Questions to Ask -->
