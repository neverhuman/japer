## Two Timelines {#sec-2-9}

A service has two histories, how it was built and how it is used, and they live in different records, which different people may keep. A verdict from one history says nothing about the other until something joins them.

### Building a Service and Using It {#sec-2-9-1}

The engineering history holds contracts, plans, changes, receipts, merges, and releases. The operational history holds runs, requests served, incidents, and operators' actions. Three identities run through them. A change is known by its revision. A release is known by the digest of what was deployed, its built artifact with its configuration. A run is one execution of a release. A verdict has to say which of these it judged, because a worker's receipt judges only the revision it was handed and an observation record judges a release in use. A validated outcome needs both. <!-- index: two timelines; engineering history; operational history; revision; digest -->

Take a change that passes every check on its revision, while users of the release still see failures. The release combined the change with a configuration applied at deploy, which no check on the revision could see. Every receipt was true, and none of them judged what users ran. When a verdict does not name the identity it judged, ask which one it was, because your fix depends on the answer.

### The Running Release as the Join {#sec-2-9-2}

The digest of the running release is the one identity both histories share. In Figure 2-4, find the two verdicts, one on each line, and the single connector between the lines.

![Figure 2-4. Two timelines joined by the digest of the running release.](../figures/ch02/fig-02-4-two-timelines.svg){#fig-2-4 alt="Two horizontal timelines, one above the other. The upper line, labeled building the service, carries marks for a contract, a workplan, a change, a receipt, a merge, and a release; the receipt is labeled judges a revision. The lower line, labeled using the service, carries marks for the release starting to run, requests served, an observation record, an incident, and an operator's action; the observation record is labeled judges a release in use. A single vertical connector joins the release mark on the upper line to the point where that release starts running on the lower line, labeled digest of the running release. No other line joins the two timelines."}

Without the digest, you cannot tie an incident to the change that caused it, or a change to the outcome it produced. An incident report that names a time and a service but no digest leaves you to guess which release was running. The digest settles what ran and nothing more, so who may use the release, and whether it was right, still need records of their own. When an incident arrives, find the digest of what was running before you read a diff. <!-- index: digest; incident -->
