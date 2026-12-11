<!-- Provisional Wave 3 draft (agy / Gemini, based on ch12.plan-agy.md + plan-check-agy.md fixes); awaiting opposite-family blind cross-family review. -->

On September 18, 2026, a merge-queue document dated that day for Jeryu, the reference forge, recorded named pull requests waiting on the same base branch [@jeryu-merge-queue] [DECISION: D-30] [DECISION: D-06] [A-18]. <!-- R-JY-06 --> Whenever one pull request merged, every other open pull request on that same base had to rebase, wait through a fresh exact-head gate, and enter review again [@jeryu-merge-queue]. <!-- R-JY-06 --> Describing those rebase cycles on the named pull requests, the document says, "Nobody wrote new code in those cycles" [@jeryu-merge-queue]. <!-- R-JY-06 --> <!-- index: rebase storm; Jeryu -->

Faster code editing stalls out when your platform forces every change in flight to restart behind the one that merged ahead of it. Even a clean merge leaves your job unfinished. A change earns the status of a validated outcome only after it deploys to users, survives observation with attribution intact, and stays recoverable by someone who missed writing it. <!-- spine -->

After finishing this chapter, you'll be able to specify what a code platform must do when most incoming diffs come from agents, and ship an agent-made change so another operator can take it back.

First you'll examine the platform's purpose, five engineering considerations, and what breaks at agent scale, then trace admission, exact-head gating, merge queues, agent identity, releases, progressive delivery, observation windows, rollback, compatibility matrices, and a testable thesis on dedicated platforms, all placed inside Figure 12-1.
