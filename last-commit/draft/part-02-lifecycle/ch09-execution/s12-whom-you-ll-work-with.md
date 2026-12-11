## Whom You’ll Work With {#sec-9-12}

Single-worker execution touches six neighboring roles asynchronously. Three artifacts carry that seam (context manifest, execution trace, and handoff note) instead of a morning status call.

### Upstream: Planners, Canon Stewards, and Tool Owners {#sec-9-12-1}

Planners deliver scoped work orders with disjoint owned paths and a failing baseline check verified at handoff. Canon stewards keep owner maps, test maps, and short root pointers synchronized with the repository tree so workers stop guessing paths. Tool owners maintain typed wrappers, hooks, and sandbox images, answering directly for each tool's blast radius. <!-- index: planners; canon stewards; tool owners -->

### Downstream: Verifiers, Fleet Operators, and On-Call Engineers {#sec-9-12-2}

Verifiers pair each candidate change with its execution trace and run independent checks outside the worker's reach. Fleet operators schedule concurrent leaves and rely on truthful stops, idle quiescence, and compact handoff notes. On-call engineers read the stop record, grant revocation, and any unresolved receipts after a 03:00 UTC crash instead of paging a vanished process. <!-- illustrative --> Even on a three-person team where one engineer plays all six roles, preserving those three artifacts stops duplicate webhook incidents from bouncing across boundaries. <!-- illustrative --> <!-- index: verifiers; fleet operators; on-call engineers -->
