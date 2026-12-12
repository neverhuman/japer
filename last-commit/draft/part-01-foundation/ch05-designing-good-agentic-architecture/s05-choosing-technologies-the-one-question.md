## Choosing Technologies: The One Question {#sec-5-5}

Every tool decision shifts where your team discovers a mistake. Before comparing feature grids, walk one deliberately broken change through each option and ask **which choice makes wrong code cheapest to reject**. A static type or schema refuses malformed data before code runs. A narrow tool blocks an unauthorized call mid-session. A merge gate catches regressions at submission, while human review pays your scarcest attention for everything that slips past. I rank candidate tools in that exact order. For the last tool your team adopted, name the first defect class it blocked automatically that previously required a human reader.

Separate what endures from what rotates out by assigning a *re-evaluation horizon*{.def}, the calendar date you choose today to revisit a perishable layer. Table 5-1 divides each stack layer into what survives a vendor swap and what changes on schedule. Review models, prompts, and pricing together on that date, since a cheaper checkpoint helps only if the full bundle clears your protected check.

Table: Table 5-1. What survives a change of tool at each layer of an agent system.

| Layer | What survives | What may change |
|-----------------------|-----------------------------|------------------------|
| Principles and concepts | The review questions | Their application |
| Contracts and checks | The required outcome | The runner |
| Traces and receipts | Check, revision, and result | The store |
| Forge and gates | Admission at the tested revision | The platform |
| Architecture type | Location of control and judgment | The tools |
| Model and price | The work it must qualify for | The model, prompts, and terms |

> **My Advice.** Waiting has a strong case whenever fast-moving tools might shift what checks must enforce. As of December 2026, I still write the contract, protected check, and trace schema right away. <!-- D-17 --> Those durable records let you swap runners cleanly against the same acceptance bar on a scheduled review date, reopening the contract only if a new capability changes what customers expect. <!-- index: My Advice -->

Apply the same refusal test to build-versus-buy and cost accounting. Building gives direct control over admission gates plus ongoing upkeep, while buying saves engineering hours whenever a vendor exposes verifiable, exportable refusal receipts. Test any vendor with an intentionally broken patch and verify how you export those logs if you leave. On order W-17's notification sink, require the vendor to show how unconfirmed deliveries are logged and reconciled before retrying. Price every option per validated outcome, folding abandoned attempts, gate upkeep, human review minutes, and opportunity cost into one honest total. <!-- index: validated outcome; observation window --> <!-- spine -->

> **The Lab (constructed).** The team reviews the proposed design for W-17 against the twelve principles. <!-- lab --> The worker and judge share a test file, which lets the worker change the answer key. The proposed queue credential also permits more than reading. Neither row on the review sheet can close until there is a protected oracle and an enforced read-only grant. <!-- lab --> <!-- index: The Lab -->
>
> The service language goes on the decision record as expensive to replace. The predictor makes its decision at queue entry, while a warning can still arrive before the deadline. It can read the queue and write only to the service's own notification ledger. <!-- lab --> Two proposed sinks can neither deduplicate a warning nor reconcile uncertain delivery, so the team rejects them. <!-- lab --> The required sink can refuse a second warning for the same tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`. When delivery is uncertain the service records the uncertainty and reconciles before retrying. <!-- lab -->
>
> The deduplication rule goes in the durable column and the sink product in the perishable one. Each owner has a date to supply. **Artifact:** the twelve-principle review sheet and a decision record with review horizons. <!-- lab -->
