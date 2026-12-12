## Five Mismatches {#sec-4-3}

> **Thesis.** I believe frontier coding models are trained on the wrong thing for autonomous engineering. The fix is in three places: the code, the platform and the weights. <!-- T-01 -->
>
> **Evidence today.** A proposed mechanism and a public training record. On May 6, 2026, version 0.8.8 of my static auditor for repository rules scored 30 public repositories from 14 to 47 of 100, averaging 33 [@jankurai-paper]. <!-- R-JK-09 T-01 --> This is a posture score, not certification. <!-- R-JK-09 --> These scores do not establish whether conformance improves agent outcomes. <!-- T-01 -->
>
> **Test.** E-3 holds model, context, hidden tests, and budget fixed to test whether tool-enforced canonical standards raise localization, first-pass acceptance, and cost efficiency. E-4 compares a canon-tuned coder against its base weights. Null results in both would overturn this thesis. Appendix C archives a directional localization pilot for E-3 and a verified training harness for E-4, while live migration cohorts and full training runs remain open. <!-- E-3 E-4 -->

A *mismatch*{.def} is a structural gap between the distribution a model learned from and the operational rules a repository enforces. <!-- index: mismatch --> Premature completion and check gaming flow directly from these mismatches, whereas context rot, injected instructions, and version drift arise from runtime mechanics outside training data. Right now, this diagnosis rests on mechanism rather than a controlled production trial, and I've named the exact experiments that would overturn it. Treat each of the five mismatches below as a diagnostic lens. If fixing one would not change how agents behave on Monday morning, ignore it.

Use Figure 4-3 to match a recurring repository symptom to its candidate mismatch and test site.

![Figure 4-3. Five proposed mismatches, the symptom to look for in a repository, and where to try a remedy.](../figures/ch04/fig-04-3-five-mismatches.svg){#fig-4-3 alt="Five proposed diagnoses. Each row gives the training setting, engineering need, possible symptom, remedy and chapter. Distribution. Many people's conventions at once. One convention chosen by the owners. Right code, wrong convention. The code. Chapters 6. Unit. Saved code, one snapshot. A verified change and its record. Work stops at the diff. The platform, then the weights. Chapters 12, 13, 14. Label. Code without a verdict. An independent check accepts the change. Worker says done, check rejects it. The platform, then the weights. Chapters 12, 13, 14. Habitat. Repositories built for people. Written rules an agent can use. The answer lives in a hallway. The code and the platform. Chapters 6, 12. Economics. Breadth paid for on every call. Reliable, affordable narrow work. Top-tier cost for a small change. The weights. Chapters 13, 14."}

<!-- spine -->

### Wrong Distribution: Every Language and Habit at Once {#sec-4-3-1}

Pretraining exposes a model to conventions from unrelated projects across the web, whereas a given repository demands the single convention its owners enforce. Every unresolved choice adds to entropy, the variety an agent must guess through before editing a line. <!-- spine --> Returning a sentinel value fits one codebase and silently swallows critical errors in another whose callers expect exceptions. When a reviewer patches that error by hand, the next fresh worker walks straight into the same trap unless the rule lives inside the repository. <!-- index: entropy -->

Put the rule where workers look and enforce it with a local check at the observable boundary, then compare return rates across matched tasks before and after. Protocol E-3 tests that mechanism under fixed model, context, hidden checks, and budget (Appendix C), with live migration cohorts still open. <!-- E-3 --> If general models performed identically without the rule, maintaining it purely for agents would earn nothing.

### Wrong Unit: Snapshots of Code, Not Verified Changes {#sec-4-3-2}

A unit mismatch surfaces whenever a worker submits a clean-looking patch without binding it to the originating contract, acceptance receipt, and target release. Source code can look spotless while fixing the wrong customer obligation. Ask any reviewer to trace a recent merged diff back to its contract, independent verdict, and running release digest. If answering forces them to dig through chat logs, the platform is still transacting in raw diffs rather than verified changes.

Bind the contract, candidate revision, independent verdict, and release observation into one durable chain so later teams know which changes held in production. Sample incoming agent pull requests before reviewers repair missing metadata to measure whether the harness and forge enforce the link automatically.

### Wrong Label: Plausible, Not Accepted {#sec-4-3-3}

Public code tells a model what looks syntactically plausible, never whether a protected oracle would accept a similar change in production. Watch for confident completion messages immediately contradicted by an independent check. Log those disagreements before anyone patches the branch so the diagnostic signal survives.

Route every candidate revision through a protected judge outside the worker's write path, tabulating self-reported passes, explicit failures, and abstentions against independent verdicts. If a general model's self-reports eventually agree with independent checks as closely as a senior engineer's, extra review layers targeting this mismatch can come off.

### Wrong Habitat: Repositories and Platforms Shaped for People {#sec-4-3-4}

Codebases optimized for hallway memory force fresh workers to guess which files are generated, which runner is authoritative, and who owns a module. Platforms compound the problem when dashboards print green checkmarks without identifying the exact commit tested. The diagnostic sign is a blocking question whose answer sits in a senior engineer's head rather than inside the repository.

Mark generated outputs explicitly in code and expose checked revision digests directly on the platform. Track blocking questions across one week of comparable orders before and after adding those signposts to verify whether workers stop stalling or whether newer models locate the context on their own.

### Wrong Economics: Broad and Costly Where Narrow and Reliable Would Do {#sec-4-3-5}

Calling a broad frontier model for every narrow, recurring edit wastes spend on unused generality. Routing blindly to a cheap model that fails and triggers three human review cycles costs even more once the order closes. Honest routing compares candidate tiers against the same protected check while charging failed retries and human triage into the bill.

At the weights layer, a specialist tuned on accepted recurring changes earns its keep only if it beats general tiers on unseen work under identical acceptance gates and full serving costs. Chapter 10 develops the routing ledger. The rule stays blunt: retire any specialist the moment a cheaper general tier clears the same bar. <!-- spine -->
