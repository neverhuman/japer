## How Security, Provenance, and Observability Anchor Integration {#sec-12-15}

Every undercurrent binds directly onto concrete forge and release controls. Table 12-5 summarizes all six before I examine the three that bite hardest in Integration: Security, Provenance, and Observability. <!-- spine --> <!-- index: undercurrent; Accountability; Security; Provenance; Observability; Economics; Entropy -->

Table: Table 12-5. How the six undercurrents act on Integration.

| Undercurrent | Stage pressure | Integration control |
| -------------- | ------------------------------------------------- | ---------------------------------------------------------- |
| Accountability | Rapid deploys blur who authorized user exposure | Name one human approver per release and irreversible effect |
| Security | Poisoned workspaces and shared keys threaten prod | Isolate build signing, fail-closed workcells, distinct keys |
| Provenance | Identical binaries behave differently under config | Bind artifact and config into one composite release digest |
| Observability | Missing telemetry and lagging tickets fake passes | Fail-closed holds and explicit pending observation states |
| Economics | Rebase storms quietly multiply runner spend | Track total runs per merge, rate-cap agents, speculate `K=4` |
| Entropy | Ad-hoc SSH hotfixes bypass every gate at once | Enforce one gated route with audited break-glass only |

**Security** bites first at the boundary between untrusted editing and production deployment. Three chokepoints hold that boundary across every release: distinct revocable non-approving agent accounts inside fail-closed workcells, cryptographic build signing isolated on dedicated build hosts outside worker reach, and fail-closed signature plus checksum verification at deploy time. Without all three, one prompt-injected dependency update turns an integration pipeline into a software supply-chain compromise.

**Provenance** bites next because shipping identical binaries under drifting configuration hides root causes during outages. One unbroken chain links contract, candidate revision, merge witness, built artifact hash, and live configuration hash into a single composite release digest joined to every operational log [@humble2010, 114]. <!-- L-82 --> Keeping that chain on one gated path everywhere [@humble2010, 115] ensures break-glass hotfixes stay rare, dual-party signed, and reconciled back to `main`. <!-- L-82 -->

**Observability** bites last because silent failures masquerade as clean deploys. Log queue wait, total integration time, evictions, and replay counts before merge, then join live error telemetry and fail-closed holds to the deployed digest after activation. Hold every release explicitly `pending` until both the declared observation window and incident attribution settle, displaying `unknown` whenever telemetry drops rather than zero errors.

> **Asset Note.** A release record turns a passing merge into an inspectable firm asset: what binary ran, under which configuration, on whose approval, and how to take it back cold after agent sessions vanish, feeding Chapter 20's inventory. <!-- index: Asset Note -->

> **Try It.** Pin one client version your team relies on and list its ten core forge operations in a compatibility matrix, marking untested error contracts `unknown`. Then run `(cd companion/w17-lab && make forge-lab)` to replay 20 agent PRs across naive rebasing and speculative `K = 4` gating, compute composite digest `D1`, step through the 14-night observation window, and rehearse rolling back cold to `D0`. <!-- illustrative --> <!-- index: Try It -->
