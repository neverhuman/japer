# Book map

The 21-chapter spine. Paths below are the files a drafter opens. V4 retains the original word ceilings and directory names. Section files are linked from each chapter file, not listed again here.

The body ceiling is 124,900 words. Page columns retain the original planning estimates. The V4 target is 440–460 pages including reader matter and the index. Section budgets are the teaching core only. Openings, the Lab, boxes, and closers make up the rest of each ceiling. Do not inflate section budgets to close that gap.

`docs/00-authority.md` says which file wins when two of these disagree.

## Parts

| Part | Directory | Chapters | Words | Pages |
|---|---|---|---:|---:|
| I. The Engineering Problem | [part-01-foundation](part-01-foundation/00-part.md) | 1–5 | 29,800 | 88 |
| II. Building the Software Factory | [part-02-lifecycle](part-02-lifecycle/00-part.md) | 6–14 | 57,700 | 170 |
| III. Improving the Factory | [part-03-beyond](part-03-beyond/00-part.md) | 15–18 | 22,400 | 66 |
| IV. Authority and Ownership | [part-04-ownership](part-04-ownership/00-part.md) | 19–21 | 15,000 | 44 |

## Chapters

Draft tier: S is the strongest model, C is the cheapest capable model. Blocking inputs are author inputs. A draft may still be written. The blocked claim stays inside a Thesis box or a token.

| Ch | Title | Words | Pages | Tier | Blocking | Lab artifact | File |
|---:|---|---:|---:|---|---|---|---|
| 1 | The Last Commit: Agentic Engineering Described | 5,400 | 16 | S | A-14 | Annotated request | [ch01](part-01-foundation/ch01-the-last-commit/00-chapter.md) |
| 2 | The Agentic Engineering Lifecycle | 6,100 | 18 | S | | Contract W-17 | [ch02](part-01-foundation/ch02-the-lifecycle/00-chapter.md) |
| 3 | Autonomy and Leverage: Counting the Whole Job | 6,100 | 18 | S | A-01 | Autonomy scorecard | [ch03](part-01-foundation/ch03-autonomy-and-leverage/00-chapter.md) |
| 4 | Trained on the Wrong Thing: Why Models, Code, and Platforms Resist Autonomy | 6,100 | 18 | S | A-19 | Sealed failure predictions | [ch04](part-01-foundation/ch04-trained-on-the-wrong-thing/00-chapter.md) |
| 5 | Designing Good Agentic Architecture | 6,100 | 18 | C | A-04 | Principle review; decision record | [ch05](part-01-foundation/ch05-designing-good-agentic-architecture/00-chapter.md) |
| 6 | The Canonical Codebase: Standards, Entropy, and Legacy Code | 6,800 | 20 | S | A-11 | Repository map; entropy inventory | [ch06](part-02-lifecycle/ch06-the-canonical-codebase/00-chapter.md) |
| 7 | Intent: Contracts, Authority, and Protected Oracles | 5,400 | 16 | S | | Executable contract, oracle, grant | [ch07](part-02-lifecycle/ch07-intent/00-chapter.md) |
| 8 | Planning: Workplans and Why the Strongest Model Belongs in the Plan | 6,100 | 18 | S | A-17 | Linted workplan | [ch08](part-02-lifecycle/ch08-planning/00-chapter.md) |
| 9 | Execution: Harnesses, Context, and Recovery | 6,100 | 18 | C | | Trace, manifest, handoff note | [ch09](part-02-lifecycle/ch09-execution/00-chapter.md) |
| 10 | Orchestration: Fleets, Routing, and the 97% Question | 7,500 | 22 | S | A-01, A-10, A-12, A-13 | Cohort record; cost sheet | [ch10](part-02-lifecycle/ch10-orchestration/00-chapter.md) |
| 11 | Verification: Who Tests the Test? | 6,800 | 20 | S | | Merge witness; gate fault result | [ch11](part-02-lifecycle/ch11-verification/00-chapter.md) |
| 12 | Integration: The Forge, the Release, and the Way Back | 6,800 | 20 | S | A-04 | Release record | [ch12](part-02-lifecycle/ch12-integration/00-chapter.md) |
| 13 | Learning: Evals, Traces, and Data | 6,100 | 18 | C | A-15 | Eval pack; data decision | [ch13](part-02-lifecycle/ch13-learning/00-chapter.md) |
| 14 | Specialization: Training the 30–100B Coder on Canonical Code | 6,100 | 18 | S | A-05 | Model card; promotion record | [ch14](part-02-lifecycle/ch14-specialization/00-chapter.md) |
| 15 | Invention: Search, Auto Research, and the Eureka Machine | 6,100 | 18 | S | A-09 | Search record | [ch15](part-03-beyond/ch15-invention/00-chapter.md) |
| 16 | Field Notes: Eight Invention Campaigns and What They Taught | 5,400 | 16 | S | A-08, A-09, A-20, A-21 | Campaign card W-17 | [ch16](part-03-beyond/ch16-eight-campaigns/00-chapter.md) |
| 17 | The First Artifact: From Problem to Committed Solution | 4,800 | 14 | S | A-07 | First-artifact test record | [ch17](part-03-beyond/ch17-the-single-shot/00-chapter.md) |
| 18 | Voice: Speech, Attention, and Real-Time Agents | 6,100 | 18 | S | A-02, A-03, A-16 | One turn of the record; waterfall | [ch18](part-03-beyond/ch18-voice/00-chapter.md) |
| 19 | Security, Accountability, and Responsibility | 4,800 | 14 | C | counsel | Threat model; ledger entry | [ch19](part-04-ownership/ch19-security/00-chapter.md) |
| 20 | Dynamic IP: Owning the Generator | 6,100 | 18 | S | A-06, counsel | Asset inventory; drill report | [ch20](part-04-ownership/ch20-dynamic-ip/00-chapter.md) |
| 21 | Initial Commit: The Agentic Organization and What Comes Next | 4,100 | 12 | S | A-14, A-10 | Pilot agreement; the initial commit | [ch21](part-04-ownership/ch21-initial-commit/00-chapter.md) |

Chapter 14's title uses an en dash in "30–100B", matching the brief.

## Where each order goes in the Lab

| Ch | What happens to W-17 | Artifact |
|---:|---|---|
| 1 | Green at 05:58, delivered 06:07, due 06:00. Three sentences from the operator. | Annotated request: three obligations |
| 2 | Walked once around the lifecycle on paper. "Once" has four meanings; the product owner fixes one. | Contract W-17 |
| 3 | The team defines 100% for orders like this one. Most cells read unknown. | Autonomy scorecard |
| 4 | The team predicts how each tier will fail on each obligation and seals the predictions. | Sealed failure-prediction matrix |
| 5 | The proposed design fails two principles. Language, predictor placement and notification sink are chosen. | Principle review sheet; decision record |
| 6 | Owner map, test map, generated zones. A second-language helper is ported. An unowned legacy client is characterized. | Repository map; entropy inventory; one dated exception |
| 7 | Acceptance examples, a protected oracle, a read-only grant. | Executable contract; oracle; authority grant |
| 8 | Lint rejects the plan twice. A reviewer catches a time-zone assumption. Seven leaves. | Linted workplan |
| 9 | One worker alone on the predictor leaf. Premature "done", as predicted in Chapter 4. A restart recovered. | Trace; context manifest; handoff note |
| 10 | Seven leaves in the fleet: five pass at the cheapest tier, one escalates, one is declined. | Cohort record; cost-per-outcome sheet |
| 11 | All green. The oracle fails on a revised deadline. The gate is tested with seeded faults. | Merge witness; gate fault result |
| 12 | Merged at the gated head; released with a digest; observed fourteen nights; rollback rehearsed. | Release record |
| 13 | The trace becomes fourteen eval cases. A compiled data artifact is tried and held. | Eval pack; data decision record |
| 14 | A tuned specialist shadows the cheapest tier. Promotion held. | Model card; promotion record |
| 15 | The predictor's rule is opened to search with an equal-budget control. One candidate games the evaluator. | Search record |
| 16 | The search is written up as a campaign card. | Campaign card W-17 |
| 17 | A single-shot solver's first artifact is tested against the search. | First-artifact test record |
| 18 | The operator speaks, hears a read-back, interrupts. A read-only action is dispatched. | One turn of the record; latency waterfall |
| 19 | A customer's label carries an injected instruction. It has nothing to act with. | Threat model; ledger entry; incident review |
| 20 | Everything W-17 produced is inventoried. A second team regenerates the service after a change and a withdrawn grant. | Asset and rights inventory; lineage graph; drill report |
| 21 | A pilot agreement. Then a second team, the same dashboard, 05:52, an empty repository. | Pilot agreement; second scorecard; the initial commit |

Chapters 11, 18, 20, and 21 carry the set pieces named in `docs/02-spine.md`.

## Order of production

| Wave | Chapters | Freeze before the next wave |
|---|---|---|
| 0. Lock | none | The mission, the spine, and the default decisions |
| 1. Anchors | 2, then 10 | Stage names, the lifecycle figure, contract W-17, the way a count is printed |
| 2. Foundation | 3, 4, 5 in parallel; then 6, 7 | The ladder, the mismatches, the twelve principles, the contract and the oracle |
| 3. Lifecycle | 8 and 9 beside 11 and 12; then 13 and 14; then revise 10 | The Lab through station 14 |
| 4. Reach | 15, then 16 and 17 in parallel; 18 beside them | Campaign cards and the first-artifact test |
| 5. Keep and close | 19, 20; then 21 and 1; then preface and back matter | The finished argument |
| 6. Integrate | the whole book | Continuity, the repetition cut, length, the index, human review |

What a first draft can contain, before the blocked experiments exist:

| Draft state | Chapters |
|---|---|
| Teaching text can be completed from the ledger. Chapter 19 still needs counsel before print. | 2, 5, 7, 9, 11, 13, 19 |
| Teaching text can be completed. The strong claim stays in a Thesis box with its test. | 3, 4, 6, 8, 10, 12, 14, 15, 18 |
| Teaching sections in full. A token where the author's scene, clearance, manuscript, definition, or closing words belong. | 1, 16, 17, 20, 21 |

## If the length has to change

Shorter, about 370 pages: fold Chapter 16's cards into boxes in Chapters 15 and 17 and move the full cards to an appendix. Merge Chapters 13 and 14 into one learning chapter of 9,000 words.

Longer: do not add chapters. Raise the ceilings of Chapters 10, 11, 12, and 20 by 1,000 words each.

Either change is an edit to this map and to `docs/00-authority.md` before any section file grows.
