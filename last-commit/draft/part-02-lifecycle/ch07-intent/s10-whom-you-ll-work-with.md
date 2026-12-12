## Contract Handoffs Across Roles {#sec-7-10}

Intent crosses several roles before launch, and every handoff either sharpens a clause or drops it. Upstream, customers define outcomes, operators issue daily triggers, domain experts hold contractual edge cases, and product owners settle conflicts and sign. Two upstream seams break routinely: mid-incident operator messages colliding with signed customer rules, and domain caveats left in corridor memory where stateless workers cannot see them. <!-- index: product owner -->

Downstream, planners slice the contract into checkable work orders, verifiers run independent checks against the finished build, and security reviewers audit the four-axis grant before launch. Postponing security review until pull-request time fails once unattended workers already hold live credentials during execution. <!-- index: Planning; Verification -->

> **Questions to Ask.** Before you delegate anything, ask:
>
> - Who could edit the expected result of the check deciding acceptance?
> - Which check would still pass if the worker misread the core obligation?
> - Does the check hold up under all six verification questions, or only hiddenness?
> - Which line would a second model interpret differently?
> - What sensitive data or external effect sits inside this grant?
> - If a call times out, how will the worker reconcile state before retrying?
> - Would the accountable owner sign this contract page as written?

<!-- index: Questions to Ask -->
