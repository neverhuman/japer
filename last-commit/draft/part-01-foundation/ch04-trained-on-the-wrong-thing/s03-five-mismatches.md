## Five Mismatches {#sec-4-3}

> **Thesis.** I believe frontier coding models are trained on the wrong thing for autonomous engineering. The fix is in three places: the code, the platform and the weights. <!-- T-01 -->
>
> **Evidence today.** A proposed mechanism and a public training record. On May 6, 2026, version 0.8.8 of my static auditor for repository rules scored 30 public repositories from 14 to 47 of 100, averaging 33 [@jankurai-paper]. <!-- R-JK-09 T-01 --> This is a posture score, not certification. <!-- R-JK-09 --> These scores do not establish whether conformance improves agent outcomes. <!-- T-01 -->
>
> **Test.** E-3 would hold model, context, hidden tests, and budget fixed and ask whether repositories that follow a tool-enforced code standard get better localization, first-pass acceptance, and lower cost. E-4 would compare a coder tuned on such code and accepted trajectories with its base. Null results in both would overturn the thesis [AUTHOR: approve]. Appendix C reports a localization pilot. Both full protocols remain open [EXPERIMENT NOT RUN]. <!-- E-3 E-4 -->

A *mismatch*{.def} is a difference between the setting a model learned from and the work the repository needs it to do. Look for a sign you can check locally. <!-- index: mismatch --> Premature completion and gaming a check fit the account. The diagnosis assigns no underlying mismatch to context rot, injected instructions or drift. I argue this from mechanism, and the evidence for it is thin [AUTHOR: approve]. Each proposed mismatch is worth keeping only if the reader can identify a task on which the remedy would change what happens.

Use Figure 4-3 to choose a hypothesis and the place to test it.

![Figure 4-3. Five proposed mismatches, the symptom to look for in a repository, and where to try a remedy.](../figures/ch04/fig-04-3-five-mismatches.svg){#fig-4-3 alt="Five proposed diagnoses. Each row gives the training setting, engineering need, possible symptom, remedy and chapter. Distribution. Many people's conventions at once. One convention chosen by the owners. Right code, wrong convention. The code. Chapters 6. Unit. Saved code, one snapshot. A verified change and its record. Work stops at the diff. The platform, then the weights. Chapters 12, 13, 14. Label. Code without a verdict. An independent check accepts the change. Worker says done, check rejects it. The platform, then the weights. Chapters 12, 13, 14. Habitat. Repositories built for people. Written rules an agent can use. The answer lives in a hallway. The code and the platform. Chapters 6, 12. Economics. Breadth paid for on every call. Reliable, affordable narrow work. Top-tier cost for a small change. The weights. Chapters 13, 14."}

<!-- spine -->

### Wrong Distribution: Every Language and Habit at Once {#sec-4-3-1}

A model has encountered conventions from many projects. A particular repository needs the convention its maintainers chose. What the model must settle on every task is *entropy*{.def}, the variety an agent must resolve before it can act, and human entropy is the part that comes from habit, preference, and history. <!-- spine --> Consider error propagation. Returning a distinguished value is sensible in one codebase and can silently lose an error in a codebase whose callers expect an exception. A reviewer who corrects that change has repaired this patch. The next session still needs a way to find the convention. <!-- index: entropy -->

State the rule where the worker will look for it and put a check at the boundary where the wrong convention is observable. Count comparable agent changes before and after, including work returned for repair. A fall in violations could reflect a different mix of tasks. E-3 proposes matched work with model, context, hidden checks and budget held fixed [EXPERIMENT NOT RUN]. <!-- E-3 --> If a general model performed equally well across the matched settings, the proposed distinction would offer little reason to maintain that rule for the model's sake.

### Wrong Unit: Snapshots of Code, Not Verified Changes {#sec-4-3-2}

The conjectured mismatch in unit shows up when a patch arrives as a finished object and the receiver still has to establish which request it answers. An implementation file can be exemplary on inspection while its deployment addresses the wrong customer's problem. Ask a reviewer to identify the contract, accepting receipt and release carrying a particular change. If answering requires reconstructing a chat session, the platform accepted too small a handoff.

Keep the request, patch and actual verdict together and let the release record extend that history into observation. Later, this gives the team examples of changes whose fate it knows. To test the diagnosis, sample incoming agent changes before reviewers add the missing links. Count how many already carry attributable evidence and how they fare after release. If the worker links the right contract and revision without a template, see whether the forge can attach the independent verdict and release record as reliably. Equal coverage weakens the case for requiring the template.

### Wrong Label: Plausible, Not Accepted {#sec-4-3-3}

Code that somebody chose to keep is evidence of that choice. By itself it gives no independent verdict on another change that resembles it. A protected test can reject an implementation whose surface looks exactly like the surrounding work. The symptom to watch is a confident completion report followed by a failed independent check. Keep the report even when a reviewer immediately spots the mistake. Silently fixing the patch first discards the disagreement that would let you test the diagnosis.

Have the platform obtain the verdict on the submitted revision through a check the worker cannot weaken. Build a table from the original reports and their independent verdicts. Include confident passes, explicit failures and cases the worker declined to judge. If on the same task mix a general model's reports agree with the independent checks as often as a careful person's, extra review devoted solely to this proposed mismatch may buy little. The independent check also specifies exactly what “agree” meant.

### Wrong Habitat: Repositories and Platforms Shaped for People {#sec-4-3-4}

A repository can work well for people who know its history while leaving an unfamiliar worker to guess which file is generated or who owns a change [DECISION: D-08]. A platform can do the same thing when it displays a green result without identifying the revision on which the result was obtained. The symptom is a blocking question whose answer is known to someone on the team yet absent from the worker's view. More reading cannot recover a decision nobody recorded.

A repair in the code might label the editable source and its generated copies. A repair on the platform might expose the checked revision directly. During a week of work, keep the blocking questions and record which of those repairs would have supplied their answers. Repeat on comparable orders after the repair. If an updated model consistently finds an existing owner record that earlier workers overlooked, the team has identified a narrower reason to keep it, such as helping a new human maintainer.

### Wrong Economics: Broad and Costly Where Narrow and Reliable Would Do {#sec-4-3-5}

A broad model may have capabilities a repeated, narrow edit never calls on. The symptom is an expensive route that the team cannot justify from the work accepted. Low cost per call can mislead in the opposite direction. A worker that produces cheap attempts but spends reviews and repairs on every delivery may be the expensive route once somebody closes the order. A routing decision needs a check that all candidates face and a record of what happens to the failures.

At the weights, the proposed remedy is a specialist trained on accepted work of the recurring kind. Before paying to serve it, compare it with a general model on unseen examples at the same acceptance boundary, including review time and the cost of work that never passed. If the cheaper general tier already meets that boundary, the specialist has little to earn. Chapter 10 develops the accounting. Retire the specialist when it no longer earns its serving cost. <!-- spine -->
