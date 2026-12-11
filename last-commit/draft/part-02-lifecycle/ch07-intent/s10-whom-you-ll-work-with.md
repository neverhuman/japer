## Whom You'll Work With {#sec-7-10}

Intent crosses several desks before reaching a worker, and each handoff can sharpen a clause or silently drop it.

### Upstream: Customers, Product Owners, Operators, Domain Experts {#sec-7-10-1}

Customers define outcomes, operators issue daily requests, domain experts know contractual terms, and product owners settle conflicts and sign. During a schema migration, customers expect old reports to keep running, the product owner lists qualifying reports, operators schedule rollout, and domain experts verify field definitions. Two breakdown modes recur here. An operator message sent mid-incident can collide with a customer rule unless the contract separates daily triggers from signed amendments. Domain experts also leave edge caveats in corridor memory, and a stateless worker drops every unrecorded nuance on every run. <!-- index: product owner -->

### Downstream: Planners, Verifiers, Security Reviewers {#sec-7-10-2}

Planners divide the contract into independently checkable slices, verifiers execute the hidden oracle against the result, and security reviewers audit the credentialed grant. Each role reads a separate band of the same page, where misaligned slices and late audits break execution quickly. When a planner's local slice checks drift from the verifier's hidden clauses, every slice passes locally while the combined service fails acceptance. Postponing security review until code lands fails when unattended runs already hold live credentials, so send the security reviewer the grant before work begins. <!-- index: Planning; Verification -->

> **Questions to Ask.** Before you delegate anything, ask:
>
> - Who could change the expected result of the check that decides acceptance?
> - Which check would still pass if the worker misread the request?
> - Which written line does each hidden case test?
> - Which line would a different model read differently?
> - What is the costliest thing this grant lets the worker do?
> - Which effect cannot be undone, and who approves it?
> - Would the person who answers for this outcome sign this page as written?

<!-- index: Questions to Ask -->
