## Undercurrents and Their Impact on Architecture and Technology Choice {#sec-5-9}

Each of the six undercurrents changes how a team should judge a proposed technology [DECISION: D-12]. <!-- spine --> For a team considering a code-review tool, each of the following questions sends the reviewer to a different piece of evidence about the same pending adoption.

### Accountability: Who Signs a Choice That Is Expensive to Reverse {#sec-5-9-1}

Who signs for the tool's reach and for continuing to use it after a trial? Put that person on the decision record so the next review starts with someone able to withdraw the grant. If the only available contact manages the vendor contract, find who can also disable the account and take responsibility for work in progress. <!-- index: accountability -->

### Security: What a Vendor or Tool Can Reach {#sec-5-9-2}

List the resources the tool can read or change and the services it can call. A reviewer with write access belongs inside the project's trust boundary. Compare its configured scope with what it needs to inspect a patch and return a review. <!-- index: security -->

### Provenance: License and Terms for Models, Tools and Data {#sec-5-9-3}

Identify who supplied the model and the data used for the evaluation, then ask what terms apply to its inputs, outputs, and stored traces. If retention is unsettled, settle it with the owner before relying on an archive of reviews to explain a decision months later. <!-- index: provenance -->

### Observability: Whether You Can Trace Through the Tool {#sec-5-9-4}

Choose a refusal in a trial run and follow it from the originating revision into the review tool and back to the release decision. A summary that says the check failed leaves your on-call reader looking for the exact input, rule, and result. <!-- index: observability -->

### Economics: Total Cost, and the Cost of Leaving {#sec-5-9-5}

Request an export during the trial so you can estimate the work needed to recover usable records and grants after ending the relationship. A low per-seat charge can still leave a team an expensive migration if the only copy of its acceptance history sits behind that account. <!-- index: economics -->

### Entropy: Every New Tool Is Variety an Agent Must Resolve {#sec-5-9-6}

Name the old review path this tool would retire. Where both paths must coexist, explain which one decides the outcome for each class of work. Include the cost of maintaining that selection rule in the adoption decision, since the next worker will inherit any ambiguity its owner leaves behind. <!-- index: entropy -->

> **Questions to Ask.** Before you approve the design of an agent system: <!-- index: Questions to Ask -->
>
> - Which check decides that a change is done, and could the agent that wrote the change have edited it?
> - What is the worst action each agent's credential allows if the text it reads is hostile?
> - Whose name is on each change, and can that person revoke the grant?
> - Which decisions in this design cannot be taken back, and who signs each one?
> - If tonight's run fails, which record lets someone other than its author rebuild it?
> - For each tool or platform in this design, which choice makes wrong code cheapest to reject, and where does the rejection happen?
> - Which layers of the stack are perishable, and on what date is each one reviewed?
> - What would leaving each platform cost, and who has priced it?

> **Try It.** Choose an agent system you operate and walk its most recent change through the twelve principles. <!-- spine --> Alternatively, review the proposed W-17 design in the Lab. Write down the first violation you can demonstrate. <!-- spine --> Then list the layers of the chosen system, mark each durable or perishable, and set a date to re-evaluate it. For the first broken principle, record the check, grant, or decision you would change and the person who can authorize that change. <!-- index: Try It -->
