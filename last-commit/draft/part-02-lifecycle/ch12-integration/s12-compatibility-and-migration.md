## Compatibility and Migration {#sec-12-12}

Evaluating a replacement forge begins with pinned client compatibility and measured switching economics rather than feature checklists. Hyrum's Law warns that with enough callers, "all observable behaviors of your system will be depended on by somebody" [@winters2020, ch. 1]. <!-- L-84 --> Because coding agents compose CLI, REST, and GraphQL calls from habit, explicit `501` refusals carrying route hints beat silent divergence. <!-- spine -->

### Tested Compatibility Matrix {#sec-12-12-1}

A *compatibility matrix*{.def} crosses platform operations and error contracts against pinned client versions (`supported`, `partial`, `unsupported`, `unknown`, or intentionally different), keeping unsupported rows inside the denominator. Table 12-3 populates that matrix for the reference forge's currently tested client surface (stock `gh` CLI over REST and standard Git over SSH/HTTPS) instead of leaving blank placeholders [@jeryu-readme; @jeryu-graphql; @jeryu-release; @jeryu-github]. <!-- R-JY-02 R-JY-04 R-JY-05 R-JY-13 R-JY-14 --> <!-- index: compatibility matrix; Hyrum's Law; Winters, Titus; Wright, Hyrum -->

Table: Table 12-3. Tested compatibility matrix for the reference forge across pinned Git and REST CLI operations.

| Surface and operation | Git (SSH/HTTPS) | Pinned `gh` CLI (REST) | Error contract and posture |
| ---------------------------------- | -------------------- | ---------------------- | ----------------------------------------------- |
| Git push, fetch, and tag transport | Supported | Not applicable | Standard packfile exit codes |
| Create and view PRs and status checks | Not applicable | Supported | REST JSON status and refusal codes |
| Submit review and approval | Not applicable | Supported | Non-approving agent tokens return `403` |
| Enqueue and run exact-head merge | Not applicable | Supported | Stale base rejected, `main` advances only green |
| GraphQL query surface | Not applicable | Partial | Read-only subset with mutations refused |
| Create and upload hosted release | Tags supported | Unsupported | Explicit `501 Not Implemented` (open gap) |
| Outbound GitHub repository mirror | Unsupported | Unsupported | Non-blocking check-run, mirror push unfinished |

> **Failure File.** Two honest refusals in Jeryu's 2026 records. <!-- R-JY-04 R-JY-13 --> Calling hosted release creation with valid credentials returned `501 Not Implemented`, leaving hosted release assets uncreated while standalone Git tags remained pushable [@jeryu-release]. <!-- R-JY-13 --> Separately, the portal README marked downstream GitHub mirroring "not yet working," noting no outbound push had yet succeeded while failed mirrors never blocked merges [@jeryu-readme; @jeryu-github]. <!-- R-JY-04 --> <!-- index: Failure File -->

### Shadow Forge Strangler Migration {#sec-12-12-2}

Never rip out an incumbent host on day one. Before standing up a shadow server, run the 30-minute local migration lab via `(cd companion/w17-lab && make forge-lab)`. <!-- illustrative --> That script initializes a bare Git origin mirror in a temporary directory, pushes 20 agent branches across 5 waves of 4, replays naive client rebasing beside a speculative `K = 4` exact-head queue over real Git subprocesses, verifies non-approving agent blocks, self-approval blocks, and exact-head HMAC receipts, and outputs Listing 12-1. <!-- illustrative -->

Next, run a **shadow forge** strangler pilot without moving production merge authority. First, mirror one active repository into a shadow host while keeping GitHub or GitLab authoritative for production merges. Second, replay incoming pull requests through exact-head speculative gates and centrally pinned audits for two weeks, logging re-gate savings, queue waits, and `501` hits beside incumbent CI bills. <!-- illustrative --> Third, verify bit-exact SHA-256 branch and tag parity with a bare-Git bundle restore (`experiments/e05_forge_parity/`) while stripping live tokens, and rehearse cutback before migrating. <!-- E-5 --> Move only once shadow telemetry clears your stop rules. <!-- index: migration rehearsal; restore rehearsal; shadow forge; incumbent platforms -->

> **Questions to Ask.**
> - Does your forge gate the exact target merge tree, or a stale branch tip?
> - How many wasted re-gates fire daily when concurrent PRs share one base?
> - Does every agent carry a revocable non-approving identity?
> - Which pinned client operations sit in a tested matrix versus unknown?
> - Can an unfamiliar operator roll back cold from the release record alone? <!-- index: Questions to Ask -->
