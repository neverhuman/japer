## Execution {#sec-2-4}

Execution is where a worker acts, and a new model for that worker changes this stage. It receives a work order and hands Verification a change and a trace. A failure you see here may have begun earlier, because the worker acts on what the contract and the work order gave it.

### The Question, What It Produces, How It Fails {#sec-2-4-1}

Did a worker with the right context do the piece and stop? <!-- spine --> Its product is a change and a trace, and its typical failures are premature "done," wrong world, and no recovery. <!-- spine --> A worker that upgrades a library and reports done before any test runs stopped too early. One that edits a checkout other than the code its work order names is in the wrong world. One restarted midway that repeats an effect it already caused has no recovery. <!-- index: Execution; premature "done"; wrong world; recovery -->

The case for changing the model first is strong. A swap is quick and costs a person almost no attention, where completing a contract and a plan costs minutes, and a stronger model can succeed past an unclear contract or a thin plan. That success fills the gap with a guess nobody checked, and the contract still says nothing, so the next run meets it again. Each wrong guess costs attention again, while a clause with a check is paid for once. When every earlier product is present and right, the harness and the checkout give the worker what its work order names, and the worker still fails, the model is the failing part, and a different model is your fix. The products come first because every model inherits them. That answer rests on mechanism, not on a measured comparison.

### Context, Action, Stopping {#sec-2-4-2}

The *harness*{.def} is everything around the model that decides what it sees, what it may do, when it stops, and what counts as done. <!-- spine --> Context is what the worker sees. Its visible part is the prompt, assembled from the contract and the work order, so when you edit the prompt, you edit them without naming them. Action is what the worker may do, and its tools, writable paths, and effects are all limited to its work order. <!-- index: harness; context -->

Stopping is when the worker stops and what counts as done. The work order's check is the sensor that decides done, and the worker's sense of being finished does not. Take a worker whose check cannot run because a service the tests need is down. Stopping with that reason stated is a valid result, and partial code is not done. When a worker tells you it is done, ask whether its check passed or it only judged itself finished, and what its checkout held. <!-- index: stopping -->
