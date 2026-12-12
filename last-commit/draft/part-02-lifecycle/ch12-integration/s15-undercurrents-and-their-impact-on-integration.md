## Undercurrents and Their Impact on Integration {#sec-12-15}

Every undercurrent maps onto concrete forge and release controls. Table 12-4 summarizes all six before we examine the three that bite hardest in Integration: Security, Provenance, and Observability. <!-- spine --> <!-- index: undercurrent -->

Table: Table 12-4. How the six undercurrents act on Integration.

| Undercurrent | Stage pressure | Integration control |
| -------------- | ------------------------------------------------- | ---------------------------------------------------------- |
| Accountability | Rapid deploys blur who authorized user exposure | Name one human approver per release and irreversible effect |
| Security | Poisoned workspaces and shared keys threaten prod | Isolate build signing, fail-closed workcells, distinct keys |
| Provenance | Identical binaries behave differently under config | Bind artifact and config into one composite release digest |
| Observability | Missing telemetry and lagging tickets fake passes | Fail-closed holds and explicit pending observation states |
| Economics | Rebase storms quietly multiply runner spend | Track total runs per merge, rate-cap agents, speculate `K=4` |
| Entropy | Ad-hoc SSH hotfixes bypass every gate at once | Enforce one gated route with audited break-glass only |

### Accountability: Who Approved the Release {#sec-12-15-1}

One named person owns release activation and any inherently irreversible external effect, logged permanently on the release record before traffic moves. <!-- index: Accountability -->

### Security: Signing, Verified Installs, Agent Identities {#sec-12-15-2}

Three chokepoints hold the line across every release: distinct revocable non-approving agent accounts inside fail-closed workcells, cryptographic signing isolated inside build hosts off agent workspaces, and fail-closed signature and checksum checks at deploy time. <!-- index: Security -->

### Provenance: One Digest from Gate to Production {#sec-12-15-3}

One unbroken chain links contract, candidate revision, merge witness, artifact hash, and configuration hash into a single deployed release digest joined to every live run [@humble2010, 114]. <!-- L-82 --> Skipping configuration hashing blinds incident correlation across identical binaries. <!-- index: Provenance -->

### Observability: The Observation Window {#sec-12-15-4}

Log queue wait, total integration time, evictions, and replay counts pre-merge, then join live telemetry and fail-closed holds to the deployed digest post-activation. Hold every release explicitly `pending` until both window duration and incident attribution settle, displaying `unknown` whenever telemetry drops instead of zero errors. <!-- index: Observability -->

### Economics: Gate Capacity and Re-Gates {#sec-12-15-5}

Count discarded re-gates, aborted speculative builds, and rollback rehearsal inside cost per validated outcome, backed by per-agent admission caps and dedicated warm-cache gate runners. <!-- index: Economics -->

### Entropy: One Path to Production {#sec-12-15-6}

Keep one gated delivery path everywhere [@humble2010, 115], reserving break-glass access strictly for dual-party signed, session-recorded recovery reconciled back to `main`. <!-- L-82 --> <!-- index: Entropy -->

> **Asset Note.** A release record turns a passing merge into an inspectable firm asset: what binary ran, under which configuration, on whose approval, and how to take it back cold after agent sessions vanish, feeding Chapter 20's inventory. <!-- index: Asset Note -->

> **Try It.** Pin one client version your team relies on and list its ten core forge operations as your compatibility matrix, marking untested error contracts unknown. Then run `companion/w17-lab/integration/` to compute composite digest `D1`, step through the 14-night window, and rehearse rolling back cold to `D0`. <!-- illustrative --> <!-- index: Try It -->
