## Risk-Tiered Review {#sec-11-9}

Giving a docstring edit the scrutiny of a credential parser starves hazardous diffs.

### Classes of Change {#sec-11-9-1}

A *risk-tiered review*{.def} classifies changes before anyone opens the diff by touched paths, four-axis authority, six-question check coverage, and blast radius. Pre-diff routing stops rushed reviewers or agents from downgrading a risky patch after seeing tidy formatting. Table 11-3 lays out a four-tier policy schema. <!-- illustrative GAP-03 --> Pushing 80 of 100 diffs (80%) into High resurrects the manual bottleneck, so recalibrate tiers whenever checks mature or an escape lands. <!-- illustrative --> Keep path-mapping rules strictly outside worker write scope. <!-- index: risk-tiered review; guides -->

Table: Table 11-3. [MODEL] Risk tiers assigning verification evidence and human reading rules. <!-- illustrative GAP-03 -->

| Tier | Example change scope | Required evidence | Merge authority | Human reading |
| -------- | -------------------- | ----------------- | --------------- | ------------- |
| Low | In-canon leaf, zero new authority | Static audit plus immutable property and holdout checks | Closed-set merge witness | Recorded periodic sample |
| Standard | Cross-module state or dependency edge | Above plus twin or differential replay | Witness with policy check | Targeted sample on diff seam |
| High | New external effect, auth, or absent oracle | Full suite plus explicit assumption note | Human plus witness | Mandatory pre-merge read |
| Policy and oracle | Checks, gate identity, or merge rule | Independent run plus fault-suite recheck | Designated owner sign-off | Mandatory read by second owner |

### Where a Person Still Reads {#sec-11-9-2}

Focus pre-merge reading strictly on the top two tiers: new external side effects or authentication paths, judgment-heavy work lacking a reliable check, and every edit touching gate rules or holdouts. <!-- GAP-03 --> On W-17, the deduplication fix fits Low or Standard only while its independent checks remain sealed, while editing the oracle or queue grant routes straight to Policy and oracle. <!-- spine illustrative -->

### Sampling {#sec-11-9-3}

Witness-merged low-risk work still undergoes recorded periodic human sampling to catch drift automated checks miss, such as bloated abstractions or stale coverage. <!-- GAP-02 GAP-14 --> Log every sampled revision and feed recurring surprises straight into static rules, check suites, or tier upgrades. <!-- index: sampling -->

> **Questions to Ask.** Before trusting any green build, ask six questions:
>
> - Which of the six verification questions is hardest to answer for your release gate?
> - Could the worker read holdouts or alter assertions inside its sandbox?
> - Does every passing check carry a stored receipt bound to this exact head commit?
> - Are skipped suites and zero-case runs forced to emit `block`?
> - When did the gate last reject an injected calibration fault?
> - Which pre-diff risk tier governs this path, and who logs the sample? <!-- index: Questions to Ask -->
