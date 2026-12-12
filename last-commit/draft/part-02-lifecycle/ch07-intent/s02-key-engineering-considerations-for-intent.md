## Five Checks Before Signing Intent {#sec-7-2}

Put five operational checks to any request before turning it into a signed contract. Each check catches a failure that otherwise surfaces only after an autonomous run has burned tokens or touched live state.

First, verify who is entitled to state the outcome and whether they signed. Whoever answers for shipped behavior owns the request, regardless of who typed the prompt. A worker treats relayed chat text like an executive order, so pruning feature flags stays a draft until the accountable owner signs.

Second, identify every word in the request that carries more than one meaning. Scan verbs and qualifiers such as "once," "late," and "unused." Because a stateless agent resolves ambiguity silently to keep moving, pin every overloaded term to one concrete definition before dispatch.

Third, bound what the worker may touch, spend, and decide without asking. Without written bounds, the worker's live token becomes its de facto grant. Scope permissions explicitly under Delegated Authority in Section 7.7, routing everything omitted back to a person. <!-- index: delegated authority -->

Fourth, bind every line of the contract to its verifying check and custodian. Any unchecked clause gets decided privately during execution. Naming the custodian matters as much as naming the check, because whoever holds the answer key can rewrite what counts as passing.

Fifth, decide which acceptance cases must stay withheld from the worker. Hold deciding cases outside the workspace when iterative retries can turn exposed fixtures into gaming targets, judged across all six verification questions in Section 7.6. <!-- index: Intent -->
