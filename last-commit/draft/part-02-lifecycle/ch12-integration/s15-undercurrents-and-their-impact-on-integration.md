## Undercurrents and Their Impact on Integration {#sec-12-15}

Each integration choice answers the six undercurrents, kept under the model book's term, through one concrete mechanism [@reis2022] [DECISION: D-12]. <!-- L-05 spine --> <!-- index: undercurrent -->

### Accountability: Who Approved the Release {#sec-12-15-1}

Agents open candidates and automation triggers exposure holds, yet you can't delegate accountability. One named person holds release-approval and deployment-activation authority, recorded beside approval scope on the release record before traffic moves. Any inherently irreversible external effect carries explicit prior human approval on that record, keeping ownership legible long after the session closes. <!-- index: Accountability -->

### Security: Signing, Verified Installs, Agent Identities {#sec-12-15-2}

Three chokepoint controls guard access and artifact integrity across every deployment. Distinct, revocable, non-approving agent identities confine work inside fail-closed workcells. Build pipelines attach cryptographic signatures away from agent workspaces. Your deployers verify checksums, signatures, and pinned signer identities fail-closed before executing any downloaded byte. <!-- index: Security -->

### Provenance: One Digest from Gate to Production {#sec-12-15-3}

One unbroken chain traces every live process back to authorization. The contract links to source revision, merge witness, and pinned auditor, build outputs connect artifact and configuration hashes, and activation emits one deployed release digest tied to individual runs [@humble2010, 114]. <!-- L-82 --> Drop one link and post-incident auditing stalls. <!-- index: Provenance -->

### Observability: The Observation Window {#sec-12-15-4}

Pre-merge pipeline logs record queue wait, evictions, and replay cycles beside each commit. After activation, your deployed digest joins those records to live telemetry, automatic holds, and an observation window held `pending` until elapsed time and incident attribution both settle. Missing telemetry shows `unknown`, never masquerading as zero errors. <!-- index: Observability -->

### Economics: Gate Capacity and Re-Gates {#sec-12-15-5}

Cheap diff generation shifts delivery cost straight onto exact-head runners, aborted speculative builds, bisected batch retries, and rollback rehearsal hours. Measure cost per validated outcome with discarded re-gates included. Per-agent admission caps and warm-cache dedicated gate hosts operate as direct financial controls on your fleets. <!-- index: Economics -->

### Entropy: One Path to Production {#sec-12-15-6}

One ad-hoc SSH config edit breaks all six undercurrents together, bypassing the sole path, breaking the deployed digest, skipping signing, hiding approver identity, blinding observation, and tangling rollback. Keep one gated route everywhere [@humble2010, 115]. <!-- L-82 --> Reserve true break-glass recovery for dual-party human sign-off with short expiry, session recording, and mandatory reconciliation back to mainline. <!-- index: Entropy -->

> **Asset Note.** A release record turns a passing merge into an inspectable firm asset: what artifact ran, under which configuration, on whose approval, and how to withdraw it. Paired with a rehearsed rollback and observation status, it preserves control after agent sessions end. The dynamic-IP chapter gathers this record into the asset inventory. <!-- index: Asset Note -->

> **Questions to Ask.**
> - Does the forge gate the exact merge target revision, or a stale branch tip?
> - How many re-gates trigger daily when open changes on one base grow tenfold?
> - Does each agent hold a revocable identity barred from approving or merging?
> - Which pinned client operations sit in a tested matrix versus unknown?
> - Can another operator roll back today using only the release record? <!-- index: Questions to Ask -->

> **Try It.** Pick one client your team depends on and pin its exact version. Write the ten platform operations it runs most often. That list is the first column of your compatibility matrix. Mark every cell with untested error behavior as unknown. <!-- index: Try It -->
