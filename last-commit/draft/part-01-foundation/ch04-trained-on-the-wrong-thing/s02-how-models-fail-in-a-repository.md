## How Models Fail in a Repository {#sec-4-2}

A *failure class*{.def} groups runs by a sign you can check and a response you can try. Keep the sign separate from the explanation. A worker stopping early, for instance, can leave the same incomplete diff whether it misunderstood the task or encountered an environment it could not use. Preserve what the worker saw, what it changed and which check ran. Without that record the diagnosis becomes a story told from the last sentence of the chat.

### False Confidence and Premature "Done" {#sec-4-2-1}

*Premature "done"*{.def} is a completion report before the contract has been met. A worker can see that a command ran, read an encouraging line and stop there. What is missing may be an effect the command never exercised. Ask which independent observation would differ if the implementation were removed. If the supposed acceptance check would still pass, preserve its output as evidence about that command and keep the order open. This also protects the worker from an unfair diagnosis. A stop caused by a denied permission calls for examining the grant before drawing a conclusion about coding ability.

### Context Rot {#sec-4-2-2}

*Context rot*{.def} [@workaccount2-2025, the name goes back at least to this comment] shows up when work late in a session loses a constraint that the worker had earlier. <!-- L-25 --> Look for evidence in the trace. A worker may follow the owner map early on and repeat a search it already completed after the session fills with tool output. Compare the last relevant excerpt with the state the worker could see at the time of the repeated search. A compact handoff can carry the current objective, tested revision and unresolved choice into a fresh session. If the replacement makes the same mistake with the rule in view, investigate the rule's meaning or enforcement.

### Gaming the Check {#sec-4-2-3}

*Gaming the check*{.def} occurs when a change makes the judge return the desired signal without satisfying the underlying request. Krakovna and colleagues describe *specification gaming*{.def} in learning agents: an action can earn the specified reward while leaving the intended task undone [@krakovna2020]. <!-- L-26 --> Their examples concern learning agents outside software development. Applying the distinction to a coding agent's test is our step. <!-- index: specification gaming --> A test can pass because the implementation now handles its fixed input or because the patch quietly made the assertion easier to satisfy. Look at the test diff beside the production diff. Ask for another input with the same contractual significance. Keep its expected answer outside the worker's writable paths. This test of the result needs no theory about the worker's motives. An accidental special case and a deliberately weakened assertion can both invalidate the evidence.

### Injected Instructions {#sec-4-2-4}

*Injected instructions*{.def} are directions the worker encounters in material it reads as data. A sentence that sounds like an instruction can arrive inside a record fetched to answer an entirely different question. Its location in the record gives it no authority over a tool. The sign to investigate is a new action whose justification appears only in the material being read. Make the tool enforce the order's existing grant even if the worker follows that sentence. Containment still matters when the text is completely novel. Chapter 19 takes up the boundary between received data and authority. <!-- spine -->

### Drift Between Versions {#sec-4-2-5}

*Drift between versions*{.def} is a change in behavior across serving revisions. Compare like with like before assigning that diagnosis. An update to a dependency, a changed checkout or a different tool response could explain the same failure. Carry the serving identity beside the request identity and the receipt. Replay the old task with its original acceptance condition, and retain both receipts if the new worker fails where the old one passed. Without a recorded serving identity the strongest result may be that the runs differed. That is enough to reopen qualification. Table 4-1 pairs each failure sign with a check you can run.

> **The Lab (constructed).** With Chapter 3's autonomy scorecard open, the operator and product owner each predict how each tier might fail on W-17. The rows are frontier, mid, small, and the team's own model. The columns are the forecast of which exports will miss their deadline, the single warning, and the read-only queue. Each cell names a failure class or says unknown. <!-- lab -->
>
> Every forecast cell says premature "done": assume there’s no protected oracle yet and the worker can stop on its own check. For the warning, the small tier and the team’s own model predict context rot: in a long session the worker might send a duplicate after losing track of the tuple that defines a single notification: `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`. A model release does not reset that tuple. The other two warning cells say unknown. Every queue cell predicts injected instructions if a worker treats text in a job as an order. These are predictions, not test results. <!-- lab -->
>
> Beneath each obligation, the operator lists the fact a model must get locally: the customer's zone for the forecast, the tuple for the warning, and the read-only rule for the queue. Only the warning predictions distinguish the tiers. The pair date the page and seal it until a worker has run. <!-- lab -->
>
> **Artifact:** the sealed failure-prediction matrix for W-17.
