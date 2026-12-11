## Risk-Tiered Review {#sec-11-9}

Giving a docstring fix the scrutiny of a credential parser starves hazardous diffs.

### Classes of Change {#sec-11-9-1}

A *risk-tiered review*{.def} is a pre-diff classification of changes by touched paths, authority, oracle coverage, and blast radius governing witness-only merge, sampled audit, or full human reading. Classification runs strictly before anyone opens the diff, because letting a worker or rushed reviewer downgrade a tier after seeing tidy formatting ruins the control. Table 11-3 lays out an illustrative four-tier policy schema. Your team sets concrete scopes and logs its sampling rate, since no single table fits every repository. <!-- illustrative GAP-03 -->

A pagination-cursor refactor behind a sealed oracle fits Low, a feature-entitlement cache time-to-live edit lands in Standard, and editing merge-policy YAML climbs straight into Policy and oracle. <!-- illustrative --> Pushing 80 of 100 diffs (80%) into High resurrects the original review bottleneck, so review tier boundaries whenever an oracle matures or an escape occurs. <!-- illustrative --> Unlike a human on-call engineer, an agent allowed to edit CI configuration beside application code can shift its own diff downward unless path-mapping rules reside outside its workspace. <!-- index: risk-tiered review; guides -->

Table: Table 11-3. Illustrative risk tiers assigning verification evidence and human reading rules. <!-- illustrative GAP-03 -->

| Tier | Example change scope | Required evidence | Merge authority | Human reading |
| ---- | -------------------- | ----------------- | --------------- | ------------- |
| Low | In-canon leaf, zero new authority | Static audit plus protected oracle | Closed-set merge witness | Recorded periodic sample |
| Standard | Cross-module state or dependency edge | Above plus twin or integration replay | Witness with policy check | Targeted sample on diff boundary |
| High | New external effect, auth, or absent oracle | Full suite plus explicit assumption note | Human plus witness | Mandatory pre-merge read |
| Policy and oracle | Oracle, gate identity, or merge rule | Independent run plus fault-suite recheck | Designated owner sign-off | Mandatory read by second owner |

### Where a Person Still Reads {#sec-11-9-2}

Keep your pre-merge attention focused tightly on the top two tiers: changes adding external side effects or authentication paths, judgment-heavy tasks lacking a clean oracle, and every modification touching gate authority. <!-- GAP-03 --> Admiralty followed that split on October 21, 2026, when a named owner adjusted its merge policy directly instead of delegating policy surgery to a worker [@admiralty-playbook]. <!-- R-AD-21 --> On constructed order W-17, the deduplication patch fits Low or Standard solely while its protected oracle stays sealed. Modifying that oracle or the read-only queue permission routes immediately to Policy and oracle. <!-- spine illustrative -->

### Sampling {#sec-11-9-3}

Witness-merged low-risk work still undergoes periodic human audit through recorded sampling. Random and boundary-focused reads catch silent drift that passing checks miss, including bloated abstractions, duplicated helpers, and stale fixture coverage. <!-- GAP-02 GAP-14 --> Pick a rate, log sampled revisions with notes, and block workers from excluding their branches. An unlogged glance when you're curious isn't a control. Feed recurring surprises back into static rules, oracle cases, or tier promotion. <!-- index: sampling -->

> **Questions to Ask.** Before trusting any green build, run through six checks:
>
> - Which checks could the worker read or edit inside its sandbox?
> - Does every passing check carry a stored receipt bound to this exact head revision?
> - Are skipped checks, missing jobs, and empty test suites forced to block the merge?
> - What separates the continuous static posture score from the binary blocking merge decision?
> - When did the gate last reject an injected offline fault, and which fault classes stay uncovered?
> - Which risk tier applies to this diff, and who reads the recorded sample? <!-- index: Questions to Ask -->
