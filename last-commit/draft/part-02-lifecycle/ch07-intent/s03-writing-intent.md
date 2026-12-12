## Writing Intent {#sec-7-3}

Writing intent means pinning down what the requester calls done before anyone selects an architecture or algorithm.

### Outcomes Before Solutions {#sec-7-3-1}

Workers optimize straight toward whichever signal your contract exposes, stopping the instant that signal turns green. Point every outcome at the external event your customer observes rather than an internal job status. On W-17, lateness is judged by when the file reaches the customer, never by when an internal job exits zero. <!-- spine -->

For a forecasting service like W-17, naming "predict misses" is still incomplete. A complete forecast contract requires five explicit operational clauses: minimum useful warning lead time (for W-17, at least 30 minutes before the contractual cutoff so an operator can intervene), the exact information available at prediction time with zero look-ahead leakage, how forecast utility is scored on actionable timely catches, an explicit false-alert cost ceiling so noisy warnings do not exhaust operators, and a strict temporal replay split where past cycles calibrate the rule and unseen future cycles score it. <!-- illustrative --> Choosing the statistical model stays inside execution, while those five bounds belong on the signed contract. <!-- index: outcomes -->

### Constraints and Non-Goals {#sec-7-3-2}

Given live credentials and open scope, a worker treats nearby cleanup as fair game. Constraints bound how the outcome is reached, while non-goals forbid unrequested detours across retries. On W-17, non-goals lock legacy CSV export bytes bit-for-bit unchanged and ban deployment edits. <!-- spine --> Back every non-goal with an automated check or credential refusal so drift stops before landing. <!-- index: constraints; non-goals -->

### Naming the Ambiguity: One Word, Four Meanings {#sec-7-3-3}

Left with an overloaded term, fresh sessions invent competing keys and pass tests written around each guess. Translate every reading into its concrete key. For "once," per export keys on export ID, per night keys on service date, per recipient keys on subscriber, and once ever holds no key. W-17's product owner combined export attempt, genuine deadline revision, and subscribed recipient, explicitly listing which events (re-forecasts, deploys, polls, replayed voice queries) leave that key intact (Figure 7-2). <!-- index: ambiguity -->

### Who Decides, and Recording That They Did {#sec-7-3-4}

An agent may propose candidate readings, yet only the accountable owner chooses among them and signs the decider, rule, and date directly on the contract. Source diffs show what was built without recording who approved that reading, so keep the decision attached to the intent page.

> **My Advice.** Skip a formal contract for reversible single-file explorations and throwaway diagnostics where reading the diff is faster than writing a spec. As of December 2026, I insist on a signed contract the moment work crosses one of three thresholds: an external action with lasting impact, a shared schema or boundary other services rely on, or an unattended multi-turn loop. <!-- spine --> If you catch yourself re-explaining the same edge case in chat twice in one afternoon, stop prompting and lock the term on one signed page. <!-- index: My Advice -->

Give the contract writer a boundary case. A file arriving at exactly the deadline is on time. A millisecond later it is late. If the receipt stores whole seconds, decide which event has to happen first, comparison or rounding. Hand that question to the person writing the independent check. <!-- R-JK-31 -->
