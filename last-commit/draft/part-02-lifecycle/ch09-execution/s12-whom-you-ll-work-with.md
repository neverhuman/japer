## Execution Handoffs Across Roles {#sec-9-12}

Single-worker execution links six neighboring roles asynchronously through three durable artifacts: context manifest, execution trace, and handoff note. Upstream, planners supply disjoint, base-failing work orders, canon stewards keep owner maps, test maps, and root pointers synchronized with the tree, and tool owners maintain typed wrappers, hooks, and sandbox images while answering for each tool's blast radius. <!-- index: planners; canon stewards; tool owners -->

Downstream, verifiers judge candidate diffs beside their traces outside worker reach, fleet operators schedule parallel leaves on truthful stops and compact handoff notes, and on-call engineers read stop records, grant revocations, and unresolved receipts after a 03:00 UTC crash instead of guessing what a dead process touched. <!-- illustrative --> <!-- index: verifiers; fleet operators; on-call engineers -->
