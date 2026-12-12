## Compatibility and Migration {#sec-12-12}

Evaluating a replacement forge begins with pinned client compatibility and real switching economics, never feature checklists.

Start with a shadow queue. It reads proposed changes and computes decisions alongside the existing forge. Its first useful finding is a disagreement: which tree did each system test?

| Decision | Existing Git workflow | Additional control to trial |
| -------- | -------- | -------- |
| Identify a change | Branch, commit and pull request | Work order bound to the candidate commit |
| Admit it | Required checks and reviews | Receipt for the candidate on the proposed base |
| Combine it | Existing merge queue | Speculative batch with exact combined revision |
| Assign authority | Repository roles and branch rules | Worker proposes; distinct principal authorizes |
| Promote it | Release or deployment approval | Witness binds artifact and configuration |
| Recover | Revert and redeploy | Rehearsed rollback plus a persistent-state check |

A [colocated Jujutsu workspace](https://docs.jj-vcs.dev/latest/git-compatibility/) lets a developer use Git tools in the same working copy. Test conflict handling before relying on that interchange. A [GitHub merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) checks the target together with changes ahead in line. <!-- R-JY-30 --> A team can adopt either capability and still need a record of who authorized deployment.

Keep Git objects underneath. Give a change a stable order ID and record each attempt as a candidate, base, tested tree, judge and verdict. In the lab, B advances A while C still carries approval against A. Refresh C on B. Its fresh check fails, so the base stays at B and D can proceed. If you overwrite the original verdict you lose the explanation for the second test bill.

For each arrival record both decisions, the tested trees, queue seconds, service seconds, reviewer minutes, rollback and attributed incidents after fourteen days. <!-- illustrative --> Pair by order and base. Inspect every disagreement before comparing medians. Stop the trial at the first false acceptance.

Replay an ordinary merge, a stale-base change and a failed batch. Give the new queue authority over one low-risk branch only when its decisions can be explained and the old route can take over. This comparison concerns the controls a team configures. It makes no throughput claim about either host.

### Parity as a Matrix: Surface by Client Version {#sec-12-12-1}

A *compatibility matrix*{.def} crosses platform operations and error contracts against pinned client versions (`supported`, `partial`, `unsupported`, `unknown`, or intentionally different), keeping unsupported rows inside the denominator. Hyrum's Law warns that with enough users, "all observable behaviors of your system will be depended on by somebody" [@winters2020, ch. 1]. <!-- L-84 --> Because agents compose CLI, REST, and GraphQL calls from training habits, explicit `501` refusals with route hints beat silent divergence. <!-- spine --> Freeze 10 to 30 real operations per client version in Table 12-3, leaving cells empty until live parity tests run under E-5. <!-- illustrative E-5 --> <!-- index: compatibility matrix; Hyrum's Law; Winters, Titus; Wright, Hyrum -->

Table: Table 12-3. Blank compatibility matrix: platform operations by pinned client version.

| Surface and operation | Client vA | Client vB | Error contract | Evidence link |
| --------------------------------------- | --------- | --------- | -------------- | ------------- |
| Git push and fetch over HTTPS/SSH | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Create draft pull request | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| View pull request and checks | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Submit review and approval | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Enqueue and execute exact-head merge | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Read GraphQL query set | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Create and upload hosted release | `[ ]` | `[ ]` | `[ ]` | `[ ]` |
| Webhook delivery and downstream mirror | `[ ]` | `[ ]` | `[ ]` | `[ ]` |

> **Failure File.** Two documented refusals in Jeryu's 2026 repository records. <!-- R-JY-04 R-JY-13 --> On November 3, 2026, calling release creation with valid credentials returned `501 Not Implemented`, leaving hosted releases and release assets uncreated while standalone Git tags remained pushable [@jeryu-release]. <!-- R-JY-13 --> On October 30, 2026, the portal README marked downstream mirroring "not yet working," noting no outbound mirror push had yet succeeded while failed mirrors never blocked merges [@jeryu-readme]. <!-- R-JY-04 --> <!-- index: Failure File -->

### Migration and Restore Rehearsal {#sec-12-12-2}

Migrate in four steps: mirror downstream while keeping the incumbent authoritative, run your frozen Table 12-3 workload with zero omitted failures, transfer metadata without copying live secrets, and rehearse cutback before moving authority. Our companion E-5 harness (`experiments/e05_forge_parity/`) validates fail-closed `501` handling and bit-exact bare Git mirror and restore SHA-256 parity locally, while full live forge migration remains open. <!-- E-5 --> <!-- index: migration rehearsal; restore rehearsal -->

### The Case for Staying {#sec-12-12-3}

Staying on an incumbent platform rests on real engineering economics: mature editor plugins, hosted runners, registries, compliance hooks, and active incumbent improvements in merge queues and agent identities. Self-hosting shifts uptime, backups, patching, and abuse control onto your pager, so stay put until measured queue, identity, or control-plane bottlenecks outweigh those costs. <!-- index: incumbent platforms -->

> **Questions to Ask.**
> - Does your forge gate the exact target merge tree, or a stale branch tip?
> - How many wasted re-gates fire daily when concurrent PRs share one base?
> - Does every agent carry a revocable non-approving identity?
> - Which pinned client operations sit in a tested matrix versus unknown?
> - Can an unfamiliar operator roll back cold from the release record alone? <!-- index: Questions to Ask -->
