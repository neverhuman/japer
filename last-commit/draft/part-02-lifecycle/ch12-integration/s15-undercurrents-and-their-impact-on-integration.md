## Undercurrents and Their Impact on Integration {#sec-12-15}

Each integration choice answers the six undercurrents, kept under the model book's term, through one concrete mechanism [@reis2022] [DECISION: D-12]. <!-- L-05 spine --> <!-- index: undercurrent -->

### Accountability: Who Approved the Release {#sec-12-15-1}

Agents open candidates and automation triggers exposure holds, yet accountability never delegates. One named person holds release-approval and deployment-activation authority, recorded beside approval scope before traffic moves so urgent speed never erases ownership. Any inherently irreversible external effect carries explicit prior human approval on that record, keeping responsibility legible long after the session closes. <!-- index: Accountability -->

### Security: Signing, Verified Installs, Agent Identities {#sec-12-15-2}

Three chokepoint controls guard access and artifact integrity across every deployment. Distinct, revocable, non-approving agent identities confine work inside fail-closed workcells. Signing runs inside isolated build pipelines rather than agent workspaces, preventing a poisoned session from forging production bytes. Deployers verify checksums, signatures, and pinned signer identities fail-closed before executing any downloaded artifact. <!-- index: Security -->

### Provenance: One Digest from Gate to Production {#sec-12-15-3}

One unbroken chain traces every live process back to authorization. The contract links to source revision, merge witness, and pinned auditor, build outputs connect artifact and configuration hashes, and activation emits one deployed release digest tied to individual runs [@humble2010, 114]. <!-- L-82 --> Skipping configuration hashing blinds incident correlation across identical binaries. <!-- index: Provenance -->

### Observability: The Observation Window {#sec-12-15-4}

Pre-merge logs record queue wait, evictions, and replay cycles beside each commit. After activation, your deployed digest joins those records to live telemetry, automatic holds, and an observation window held `pending` until elapsed time and incident attribution both settle. Missing telemetry shows `unknown`, never collapsing silence into zero errors. <!-- index: Observability -->

### Economics: Gate Capacity and Re-Gates {#sec-12-15-5}

Cheap diff generation pushes delivery cost straight onto exact-head runners, aborted speculative builds, bisected batch retries, and rollback rehearsal hours. Measure cost per validated outcome with discarded re-gates included, because unpriced retries look free to individual agents while saturating fleet budgets. Per-agent admission caps and warm-cache dedicated gate hosts enforce direct cost discipline. <!-- index: Economics -->

### Entropy: One Path to Production {#sec-12-15-6}

One ad-hoc SSH config edit breaks all six undercurrents together, skipping signing, hiding approver identity, blinding observation, and tangling rollback. Keep one gated route everywhere [@humble2010, 115]. <!-- L-82 --> Reserve true break-glass recovery for dual-party human sign-off with short expiry, session recording, and mandatory reconciliation back to mainline. <!-- index: Entropy -->

> **Asset Note.** A release record turns a passing merge into an inspectable firm asset: what artifact ran, under which configuration, on whose approval, and how to withdraw it. Paired with a rehearsed rollback and observation status, it preserves control after agent sessions end. The dynamic-IP chapter gathers this record into the asset inventory. <!-- index: Asset Note -->

> **Questions to Ask.**
> - Does the forge gate the exact merge target revision, or a stale branch tip?
> - How many re-gates trigger daily when open changes on one base grow tenfold?
> - Does each agent hold a revocable identity barred from approving or merging?
> - Which pinned client operations sit in a tested matrix versus unknown?
> - Can another operator roll back today using only the release record? <!-- index: Questions to Ask -->

> **Try It.** Pick one client your team depends on and pin its exact version. Write the ten platform operations it runs most often as the first column of your compatibility matrix, marking untested error behavior as unknown. Then inspect `companion/w17-lab/integration/` to compute release digest `D1`, step through the 14-night observation window, and execute the rehearsed `D0` rollback without a second merge. <!-- illustrative --> <!-- index: Try It -->
