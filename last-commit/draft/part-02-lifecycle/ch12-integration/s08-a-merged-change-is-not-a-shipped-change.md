## A Merged Change Is Not a Shipped Change {#sec-12-8}

A green commit on `main` records repository history, while users run built bytes shaped by live configuration.

### The Release as an Object {#sec-12-8-1}

Merging writes a cheap Git commit, while activating a release commits your organization to live users. A *release record*{.def} is a durable object binding source revision, merge witness, human approval, built artifact, live configuration, deployed release digest, rollout plan, observation status, and rehearsed rollback target (Table 12-1). Bare Git tags and expiring CI logs never qualify. <!-- index: release record -->

Table: Table 12-1. Minimum fields of a release record from admission to recovery.

| Field | Recorded when | What it lets an operator verify |
| -------------------------- | -------------------- | ------------------------------------------ |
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

Sign artifacts inside an isolated build host outside agent workspaces, and verify checksums and pinned signers fail-closed at deploy time. Never rebuild per environment, because drifting transitive dependencies produce bytes matching zero merge witnesses. <!-- index: signing; provenance -->

### The Digest {#sec-12-8-3}

Jez Humble and David Farley stated the build-once rule in 2010: "The binaries that get deployed into production should be exactly the same" across environments [@humble2010, 114]. <!-- L-82 --> Bind artifact and configuration hashes into one composite deployed release digest (`D1`, Figure 12-5) so a config tweak raising timeouts from 200 to 2,000 milliseconds in region B emits a distinct digest immediately. <!-- spine illustrative --> <!-- index: release digest; build once; Humble, Jez; Farley, David -->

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

![Figure 12-5. Path of one change from admission to observation closure, showing revision identity, deployed release digest, refusal exits, and rollback.](../figures/ch12/fig-12-4-change-path-digest.svg){#fig-12-5 alt="Two-tier flow diagram linking source revision R through human activation approval into deployed release digest D1, observation closure, and direct rollback to prior digest D0."}
