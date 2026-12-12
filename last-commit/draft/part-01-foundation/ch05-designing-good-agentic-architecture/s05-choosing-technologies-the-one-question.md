## Choosing Technologies: The One Question {#sec-5-5}

A choice of tool moves the point at which the team discovers it was wrong. Before comparing feature lists, walk a bad change through each option and find who pays to discover the error.

### Which Choice Makes Wrong Code Cheapest to Reject? {#sec-5-5-1}

To compare technologies, ask how cheaply each can reject wrong code. A type or schema can reject a malformed value before the program runs. A narrow tool can refuse a call while the worker is making it, whereas a gate has to wait for the worker to offer a complete change. A human reader can catch what all of those miss, spending attention on every inspection. I would compare alternatives in that order before ranking their features [AUTHOR: approve]. For your most recent purchase, put a finger on the first rejection it enabled that the team could previously obtain only by reading the work.

### Durable Versus Perishable, and Re-Evaluation Horizons {#sec-5-5-2}

A *re-evaluation horizon*{.def} is the date you choose now for reviewing a decision again. Table 5-1 separates the enduring obligation in a layer from the particular product carrying it. Set a horizon for a model, its prompts, and its price together, because a price reduction only helps if the new combination still passes the check.

Table: Table 5-1. What survives a change of tool at each layer of an agent system.

| Layer | What survives | What may change |
|-----------------------|-----------------------------|------------------------|
| Principles and concepts | The review questions | Their application |
| Contracts and checks | The required outcome | The runner |
| Traces and receipts | Check, revision, and result | The store |
| Forge and gates | Admission at the tested revision | The platform |
| Architecture type | Location of control and judgment | The tools |
| Model and price | The work it must qualify for | The model, prompts, and terms |

> **My Advice.** Waiting has a case. A different kind of tool may change the outcome that a check must recognize. As of December 2026, I would write the contract, check, and trace now [AUTHOR: approve]. <!-- D-17 --> Those records let you try a replacement against the same outcome and see what changed. Set a review date for the runner. Reopen the contract sooner if the new tool changes what a successful result means to its recipient. <!-- index: My Advice -->

### Build Versus Buy {#sec-5-5-3}

Building gives a team direct control of the part that admits work, along with the duty to maintain it. Buying saves implementation work if the product exposes enough of the check for a reviewer to reproduce a refusal. Use a change you expect to fail for the demonstration, then ask how the team could recover evidence of that refusal after canceling the service. For the W-17 notification sink, ask the vendor to show what happens when delivery is uncertain and how the operator can reconcile the record before retrying.

### Cost: Total, Opportunity, per Validated Outcome {#sec-5-5-4}

Count a *validated outcome*{.def} only for a change that reached production, met its contract, and was not reverted or reworked inside its observation window. <!-- index: validated outcome; observation window --> <!-- spine --> Cost the outcome with the work that preceded it, including abandoned attempts and attention spent judging them. List the things the team might otherwise have done with those hours, especially work that would remove a recurring expense from the next release. A cheaper candidate may occupy the person who could have fixed the check that keeps producing candidates.

> **The Lab (constructed).** The team reviews the proposed design for W-17 against the twelve principles. <!-- lab --> The worker and judge share a test file, which lets the worker change the answer key. The proposed queue credential also permits more than reading. Neither row on the review sheet can close until there is a protected oracle and an enforced read-only grant. <!-- lab --> <!-- index: The Lab -->
>
> The service language goes on the decision record as expensive to replace. The predictor makes its decision at queue entry, while a warning can still arrive before the deadline. It can read the queue and write only to the service's own notification ledger. <!-- lab --> Two proposed sinks can neither deduplicate a warning nor reconcile uncertain delivery, so the team rejects them. <!-- lab --> The required sink can refuse a second warning for the same tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`. When delivery is uncertain the service records the uncertainty and reconciles before retrying. <!-- lab -->
>
> The deduplication rule goes in the durable column and the sink product in the perishable one. Each owner has a date to supply. **Artifact:** the twelve-principle review sheet and a decision record with review horizons. <!-- lab -->
