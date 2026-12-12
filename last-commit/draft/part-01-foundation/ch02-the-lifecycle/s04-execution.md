## Execution {#sec-2-4}

Execution is where a worker acts, and a new model for that worker changes this stage. It receives a work order and hands Verification a change and a trace. A failure you see here may have begun earlier, because the worker acts on what the contract and the work order gave it.

### The Question, What It Produces, How It Fails {#sec-2-4-1}

Did a worker with the right context do the piece and stop? <!-- spine --> Its product is a change and a trace, and its typical failures are premature "done," wrong world, and no recovery. <!-- spine --> A worker that upgrades a library and reports done before any test runs stopped too early. One that edits a checkout other than the code its work order names is in the wrong world. One restarted midway that repeats an effect it already caused has no recovery. <!-- index: Execution; premature "done"; wrong world; recovery -->

The case for changing the model first is tempting because a swap takes seconds and a stronger model can sometimes guess past an incomplete contract or thin plan. That guess leaves the gap undocumented, so later runs pay the same attention tax again while a written clause with a check is paid for once. I reach for a stronger model only after confirming the contract, workplan, checkout, and harness tools match what the work order requires. When every upstream product is sound and the worker still stalls, the model is the failing component.

### Context, Action, Stopping {#sec-2-4-2}

The harness around the model controls three levers at Execution: context, action, and stopping. <!-- spine --> Context is what the worker sees, assembled from the contract and the work order, so editing a prompt informally mutates both without naming either. Action bounds the worker's tools, writable paths, and side effects to its exact work order. <!-- index: harness; context -->

Stopping defines what counts as done, governed by the work order's check rather than the worker's self-assessment. If a required test dependency is offline, halting cleanly with that blocking reason logged is a valid Execution output, whereas partial unverified code is never done. When a worker reports completion, verify that its check ran against the actual checkout rather than accepting its summary. <!-- index: stopping -->
