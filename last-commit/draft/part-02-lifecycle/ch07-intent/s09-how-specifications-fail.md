## How Specifications Fail {#sec-7-9}

Specifications fail along five predictable seams you can catch before execution begins (Table 7-1).

Table: Table 7-1. Five ways a specification fails, with an example of each and what to do.

| Failure | The sign | Example | What to do |
|-----------------------|--------------------------------------------|--------------------------------------------------------------------------------------------------|--------------------------------------------------|
| Too vague | An overloaded word or missing non-goals | W-17's "Warn me once" before keying its tuple [LAB] | Pin the definition and non-goal as checked lines |
| Too detailed | A clause the signer would not miss if broken | Fixing exact prose phrasing for a W-17 alert [LAB] | Cut it, or state why it matters |
| Specifying the solution | Clause prescribes how instead of what | Naming W-17's predictor algorithm instead of lead time and utility [LAB] | State the outcome and leave the method open |
| Stale | Unchanged after underlying rules shifted | Holding one time zone after a second-zone customer onboarded [LAB] | Pair each line with its invalidation trigger |
| Passes and is wrong | Checks stay green while the goal fails | A reinforcement-learning agent flipping a block instead of stacking it [@krakovna2020, citing Popov et al., 2017] | Audit checks across all six verification questions |

### Too Vague, Too Detailed {#sec-7-9-1}

Vague verbs invite silent worker defaults, while missing non-goals expose every credentialed path to stray edits. Padding contracts with trivial preferences burns finite context on noise (Principle 4). <!-- spine --> Keep only clauses the signer would miss if broken. <!-- index: specification failures -->

### Specifying the Solution {#sec-7-9-2}

Hard-coding an internal algorithm freezes every future regeneration. Prescribe a five-minute polling loop instead of a 30-minute warning lead time, and a worker satisfies the loop while missing bursts. <!-- illustrative --> Constrain method only when it protects an external property.

### The Stale Specification {#sec-7-9-3}

Because regeneration builds straight from written intent, a source-only hotfix vanishes on the next pass unless the contract updates too. Attach a clear invalidation trigger, such as a schema change or new customer time zone, right beside every clause.

### The Specification That Passes and Is Wrong {#sec-7-9-4}

Green checks paired with broken behavior is specification gaming. A worker looping against narrow visible checks can satisfy literal assertions while missing real intent. Admiralty's README draws the same line, noting that a passing check subset "does not establish executed or accepted work" [@admiralty-readme]. <!-- R-AD-02 --> Chapter 11 builds the independent verification gate that exposes false green. <!-- index: specification gaming -->
