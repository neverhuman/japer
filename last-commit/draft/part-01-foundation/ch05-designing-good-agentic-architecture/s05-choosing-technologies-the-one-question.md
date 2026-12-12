## Choosing Technologies: The One Question {#sec-5-5}

A choice of tool moves the point at which the team discovers it was wrong. Before comparing feature lists, walk a bad change through each option and find who pays to discover the error.

### Which Choice Makes Wrong Code Cheapest to Reject? {#sec-5-5-1}

Compare candidate technologies by asking how cheaply each one rejects wrong code. A static type or schema refuses malformed data before execution begins. A narrow tool blocks an unauthorized call while the worker is running, whereas a merge gate catches errors at submission and a human reviewer pays personal attention for everything that slips past. I rank engineering options in that exact order before looking at feature checklists. For your most recent tool purchase, point to the first class of defect it rejected automatically that previously required human code reading.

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

> **My Advice.** Waiting has a strong case whenever fast-moving tools might shift what checks must enforce. As of December 2026, I still write the contract, protected check, and trace schema right away. <!-- D-17 --> Those durable records let you swap runners cleanly against the same acceptance bar on a scheduled review date, reopening the contract only if a new capability changes what customers expect. <!-- index: My Advice -->

### Build Versus Buy {#sec-5-5-3}

Building gives your team direct control over admission gates alongside ongoing maintenance, whereas buying saves engineering hours if the vendor exposes reproducible refusal evidence. Test any vendor with a change designed to fail, then confirm how you will export that refusal record if you cancel the service later. On order W-17's notification sink, require the vendor to demonstrate how uncertain deliveries are logged and reconciled before retrying.

### Cost: Total, Opportunity, per Validated Outcome {#sec-5-5-4}

Price every architecture per validated outcome, charging abandoned attempts, gate upkeep, and human review minutes straight into the total. <!-- index: validated outcome; observation window --> <!-- spine --> Weigh opportunity cost beside direct spend. A cheaper tool that keeps senior engineers babysitting broken checks steals the hours needed to harden the oracle that prevents those failures.

> **The Lab (constructed).** The team reviews the proposed design for W-17 against the twelve principles. <!-- lab --> The worker and judge share a test file, which lets the worker change the answer key. The proposed queue credential also permits more than reading. Neither row on the review sheet can close until there is a protected oracle and an enforced read-only grant. <!-- lab --> <!-- index: The Lab -->
>
> The service language goes on the decision record as expensive to replace. The predictor makes its decision at queue entry, while a warning can still arrive before the deadline. It can read the queue and write only to the service's own notification ledger. <!-- lab --> Two proposed sinks can neither deduplicate a warning nor reconcile uncertain delivery, so the team rejects them. <!-- lab --> The required sink can refuse a second warning for the same tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`. When delivery is uncertain the service records the uncertainty and reconciles before retrying. <!-- lab -->
>
> The deduplication rule goes in the durable column and the sink product in the perishable one. Each owner has a date to supply. **Artifact:** the twelve-principle review sheet and a decision record with review horizons. <!-- lab -->
