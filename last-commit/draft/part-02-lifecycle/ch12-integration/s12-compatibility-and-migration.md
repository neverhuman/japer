## Compatibility and Migration {#sec-12-12}

Evaluating a replacement forge begins with pinned client compatibility and measured switching economics rather than feature checklists. Hyrum's Law warns that with enough callers, "all observable behaviors of your system will be depended on by somebody" [@winters2020, ch. 1]. <!-- L-84 --> Because coding agents compose CLI, REST, and GraphQL calls from habit, explicit `501` refusals carrying route hints beat silent divergence. <!-- spine -->

### Tested Compatibility Matrix {#sec-12-12-1}

A *compatibility matrix*{.def} crosses platform operations and error contracts against pinned client versions (`supported`, `partial`, `unsupported`, `unknown`, or intentionally different), keeping unsupported rows inside the denominator. Table 12-3 populates that matrix for the reference forge's currently tested client surface (stock `gh` CLI over REST and standard Git over SSH/HTTPS) instead of leaving blank placeholders [@jeryu-readme; @jeryu-graphql; @jeryu-release; @jeryu-github]. <!-- R-JY-02 R-JY-04 R-JY-05 R-JY-13 R-JY-14 --> <!-- index: compatibility matrix; Hyrum's Law; Winters, Titus; Wright, Hyrum -->

Table: Table 12-3. Tested compatibility matrix for the reference forge across pinned Git and REST CLI operations.

| Surface and operation | Git (SSH/HTTPS) | Pinned `gh` CLI (REST) | Error contract and posture |
| --------------------------------------- | --------------- | ---------------------- | ----------------------------------------------- |
| Git push, fetch, and tag transport | Supported | Not applicable | Standard packfile exit codes |
| Create and view PRs and status checks | Not applicable | Supported | REST JSON status and refusal codes |
| Submit review and approval | Not applicable | Supported | Non-approving agent tokens return `403` |
| Enqueue and run exact-head merge | Not applicable | Supported | Stale base rejected, `main` advances only green |
| GraphQL query surface | Not applicable | Partial | Read-only subset with mutations refused |
| Create and upload hosted release | Tags supported | Unsupported | Explicit `501 Not Implemented` (open gap) |
| Outbound GitHub repository mirror | Unsupported | Unsupported | Non-blocking check-run, mirror push unfinished |

> **Failure File.** Two honest refusals in Jeryu's 2026 records. <!-- R-JY-04 R-JY-13 --> Calling hosted release creation with valid credentials returned `501 Not Implemented`, leaving hosted release assets uncreated while standalone Git tags remained pushable [@jeryu-release]. <!-- R-JY-13 --> Separately, the portal README marked downstream GitHub mirroring "not yet working," noting no outbound push had yet succeeded while failed mirrors never blocked merges [@jeryu-readme; @jeryu-github]. <!-- R-JY-04 --> <!-- index: Failure File -->

### Shadow Forge Strangler Migration {#sec-12-12-2}

Never rip out an incumbent host on the first day of a migration. Adopt a **shadow forge** strangler path you can start Monday morning without moving production merge authority. First, mirror one active repository into a local or dedicated shadow forge host while keeping GitHub or GitLab authoritative for production merges. Second, replay incoming pull requests through exact-head speculative gates and centrally pinned static audits on the shadow host for two weeks, logging real re-gate savings, queue wait times, and client `501` hits side by side against your incumbent CI bills. <!-- illustrative -->

Third, run a clean-room bare-Git bundle and restore check (`experiments/e05_forge_parity/`) verifying bit-exact SHA-256 parity across branches and tags while stripping live credentials so fresh scoped tokens mint on arrival. <!-- E-5 --> Fourth, rehearse full cutback before moving merge authority. Staying on an incumbent remains rational whenever mature plugins, hosted runners, and compliance integrations outweigh self-hosting pager load. Move only when measured shadow telemetry clears your written stop rules. <!-- index: migration rehearsal; restore rehearsal; shadow forge; incumbent platforms -->

> **Questions to Ask.**
> - Does your forge gate the exact target merge tree, or a stale branch tip?
> - How many wasted re-gates fire daily when concurrent PRs share one base?
> - Does every agent carry a revocable non-approving identity?
> - Which pinned client operations sit in a tested matrix versus unknown?
> - Can an unfamiliar operator roll back cold from the release record alone? <!-- index: Questions to Ask -->
