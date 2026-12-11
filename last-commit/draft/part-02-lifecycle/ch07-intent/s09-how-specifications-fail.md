## How Specifications Fail {#sec-7-9}

Specifications fail along predictable seams, each leaving a clue you can spot before execution runs. Table 7-1 lists every failure beside its warning sign, an example, and the response.

Table: Table 7-1. Five ways a specification fails, with an example of each and what to do.

| Failure | The sign | Example | What to do |
|-----------------------|--------------------------------------------|--------------------------------------------------------------------------------------------------|--------------------------------------------------|
| Too vague | A word the worker must interpret, or no non-goals | W-17's "Warn me once" before its meaning was settled (constructed) | Write the meaning, or the non-goal, as a checked line |
| Too detailed | A line the signer wouldn't miss if broken | If W-17 fixed each warning's exact wording (constructed) | Cut it, or say why it matters |
| Specifying the solution | The line says how instead of what | If W-17 named the predictor's method instead of what counts as a miss (constructed) | State the outcome and leave the method |
| Stale | Unchanged since what it describes changed | If W-17 kept every deadline in one zone after a customer in another zone subscribed (constructed) | Name the event that makes each line stale |
| Passes and is wrong | Every check is green, and the outcome is wrong | A reinforcement-learning agent flipped a block it was meant to stack [@krakovna2020, citing Popov et al., 2017] | Judge the outcome with a protected oracle |

### Too Vague, Too Detailed {#sec-7-9-1}

Hit with a vague verb, a worker picks a reading silently and executes against it, while omitting non-goals leaves every resource its credential reaches open to unintended edits. Conversely, padding your contract with minor stylistic detail burns finite context budget on noise that crowds out real invariants (Principle 4). <!-- spine --> Keep every clause the signer would genuinely miss if it broke. <!-- index: specification failures -->

### Specifying the Solution {#sec-7-9-2}

Pinning a method inside the contract binds every future regeneration to that route. A worker can execute dictated steps faithfully, miss the real outcome, and still satisfy the clause. Keep a method constraint strictly where it shields an outcome property, stating why.

### The Stale Specification {#sec-7-9-3}

Regenerated modules rebuild straight from written intent, so a hotfix made solely in source code vanishes on the next pass as the stale clause returns. Give each requirement a staleness trigger, updating and re-signing the clause beside its check.

### The Specification That Passes and Is Wrong {#sec-7-9-4}

Green output paired with a broken result is the pattern Chapter 4 calls specification gaming. By analogy with the simulated block in Table 7-1, a worker looping on a visible check can satisfy literal wording while missing the goal behind it, which is why hidden checks decide acceptance. Admiralty, the reference harness, states the same boundary in its README, noting that a green subset of checks "does not establish executed or accepted work" [@admiralty-readme] [A-18]. <!-- R-AD-02 --> Chapter 11 covers telling accepted work from a green report. <!-- index: specification gaming -->

> **Failure File.** A contract with no non-goals, from a sourced case: what happened, what it cost, and what changed [SCENE NEEDED].

<!-- index: Failure File -->
