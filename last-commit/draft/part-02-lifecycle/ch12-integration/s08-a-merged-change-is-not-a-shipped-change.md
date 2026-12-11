## A Merged Change Is Not a Shipped Change {#sec-12-8}

A green commit on mainline marks repository history, yet your users run built bytes shaped by live configuration.

### The Release as an Object {#sec-12-8-1}

Commit carries two meanings here. Merging writes a cheap Git commit, while releasing builds an immutable object and approving activation enters a commitment to live users. A *release record*{.def} is a durable object binding a verified source revision, merge witness, human approval, built artifact, configuration, deployed release digest, rollout plan, observation status, and rehearsed rollback reference. Neither a bare Git tag nor an expiring CI log qualifies. Each candidate steps through explicit states from `verified` and `built` to `deployed`, `pending`, and `validated`. Table 12-1 defines the minimum fields preserving that chain. <!-- index: release record -->

Table: Table 12-1. Minimum fields of a release record from admission to recovery.

| Field | Recorded when | What it lets an operator verify |
| -------- | -------- | -------- |
| Contract and change ID | Admission | Intent, limits, and scope |
| Base and candidate revision | Exact-head gate | Exact tree tested before merge |
| Merge witness and policy pin | Verification / gate | Receipts and pinned auditor identity |
| Approver identity and scope | Release approval | Named human authorizing activation |
| Artifact and config digests | Release / deploy | Distinct build and configuration inputs |
| Deployed release digest | Activation | Single join to operational logs |
| Rollout plan and stop rules | Before exposure | Traffic steps and automatic holds |
| Observation status | Activation onward | Pending until window and attribution close |
| Rollback target and receipt | Before exposure | Prior good digest and rehearsal check |

### Signing and Provenance {#sec-12-8-2}

Run cryptographic signing inside your isolated build service, off coding-agent workspaces and laptops. Deployers then verify fail-closed, rejecting unsigned files, missing checksums, unconfigured signers, and floating tags like `latest`. Rebuilding per environment breaks traceability because drifting transitive dependencies produce bytes matching zero merge witnesses. Separating build-signing privileges from editing sessions ensures a compromised workspace can supply source text yet remains unable to forge a trusted release artifact. <!-- index: signing; provenance -->

### The Digest {#sec-12-8-3}

Jez Humble and David Farley stated the build-once rule in 2010, writing that "The binaries that get deployed into production should be exactly the same" across environments, verified by hash [@humble2010, 114]. <!-- L-82 --> At agent volume, continuous config edits raise that requirement. Activation binds artifact and configuration together into one deployed release digest (`D1`), never the artifact hash alone. <!-- spine --> If region B raises a search timeout from 200 to 2,000 milliseconds on the same binary, distinct digests pinpoint region B immediately. <!-- illustrative -->

Follow Figure 12-5 as source revision `R`, digest `D1`, and individual runs span refusal stubs, approval, and rollback to `D0`, anchored by a YAML admission record like the one below. <!-- spine illustrative --> Pair the digest with schema epoch to cover external mutable state such as live tables and kernel updates. Pick one production service and verify that its running binary and live configuration resolve to one immutable digest linked back to one commit and approval. <!-- index: release digest; build once; Humble, Jez; Farley, David -->

```yaml
release_id: rel-w17-20260715-01
contract_id: W-17
candidate_revision: <exact-head-commit-sha>
merge_witness_id: wit-w17-002
witness_decision: pass
approver_identity: release-lead-ops
artifact_digest: sha256:<built-artifact-hash>
config_digest: sha256:<live-config-hash>
release_digest: sha256:<d1-composite-hash>
rollback_target: sha256:<d0-prior-good-hash>
observation_status: pending
```

![Figure 12-5. Path of one change from admission to observation closure, showing revision identity, deployed release digest, refusal exits, and rollback.](../figures/ch12/fig-12-4-change-path-digest.svg){#fig-12-5 alt="Two-tier flow diagram tracing one change across Integration with its three identities drawn underneath. The upper tier moves left to right through Admission, Exact-head gate, Merge, and Release build, each with a downward refuse exit stub, underlain by a light shaded bar labeled Identity 1, source revision R. A downward arrow combines the built artifact and configuration into a diamond checkpoint labeled Human activation approval. The lower tier begins there, creating a bold double-ruled bar labeled Identity 2, deployed release digest D1, explicitly noting it is not the artifact hash alone, running beneath Progressive rollout and Observation window from pending to validated, with dotted tick marks labeled Identity 3, individual runs. Below the lower tier, a dashed branch exits on hold or incident to a box labeled Re-activate prior good digest D0, rehearsed with no second merge, and notes that prior emitted records stay for reconciliation."}
