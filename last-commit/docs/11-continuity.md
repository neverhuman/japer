# Continuity

Source: `docs/02-spine.md`, which copies definitions, the Lab, and the theses from `tips/01-book-bible.md`, and the movements, threads, and one-home table from `tips/04-master-outline.md`. 10 December 2026. A later chapter points at a home. It does not reteach it.

## Handoff rule

The handoff at the end of a section states what the next section may assume. The handoff at the end of a chapter states what the next chapter may assume. A pointer names the chapter. It does not repeat the definition, the count, or the Lab station.

If two sections would claim the same home concept, the checker fails. A concept with no section claim is allowed. An empty `home_concepts` list is safer than a wrong home.

## One home

| Concept | Home chapter |
|---|---|
| The last commit, the discipline, the case against | 1 |
| Lifecycle figure, stage names, return paths, three vocabularies | 2 |
| Leverage, whole-job counting, the ladder, T-10 | 3 |
| The diagnosis, five mismatches, three remedies, T-01 | 4 |
| Twelve principles, architecture and technology choice | 5 |
| Canon, entropy, language count, T-02 | 6 |
| Contracts, protected oracles, delegated authority | 7 |
| Workplans, the strongest model in the plan, T-03 | 8 |
| One worker, context, recovery | 9 |
| Fleets, routing, the cohort count, T-04 | 10 |
| Receipts, the merge witness, false green | 11 |
| The forge, release, the way back, T-05 | 12 |
| Evals, traces, compiled data | 13 |
| The 30–100B canonical specialist, T-06 | 14 |
| Search, auto research, the Eureka Machine | 15 |
| The eight campaign cards | 16 |
| The single shot, T-07 | 17 |
| Speech and the real-time loop, T-08 | 18 |
| Threat model, accountability, containment | 19 |
| Dynamic IP, the regeneration drill, T-09 | 20 |
| The organization, adoption, the initial commit | 21 |

Stage homes, which are not the same as the chapter that mentions the stage: Intent in 7, Planning in 8, Execution in 9 and 10, Verification in 11, Integration in 12, Learning in 13 and 14. The substrate is Chapter 6.

## The Lab does not move

These facts are fixed. No section file repeats them as a claim. The station list stays on the chapter file. A section's Lab field stays `NONE` unless a later author explicitly assigns one sentence of that chapter's station to that section. Putting the station sentence on every section would repeat the fixed facts.

- Order W-17. A nightly export service. The contractual deadline is 06:00 America/New_York.
- On the service date, July 15, 2026, the job is green at 05:58 and the file arrives at 06:07.
- In UTC: warning decision at queue entry 09:40; job green 09:58; deadline 10:00; customer arrival 10:07.
- "Once" means once per tuple of `export_attempt_id`, `deadline_revision`, and `subscribed_recipient`. A new forecast, a model release, a configuration change, a replayed spoken request, or a queue poll does not reset the tuple.
- The queue is read-only to everything built under W-17. A spoken request cannot widen that permission.
- The bytes of the legacy CSV export do not change. The observation window is fourteen nightly cycles.
- Two timelines, joined by the digest of the deployed release.
- The Lab names no real company, product, or model. Its numbers are illustrative.
- Set pieces: the green failure in Chapter 11, the interruption in Chapter 18, the second team in Chapters 20 and 21.

The word "legacy" in the CSV sentence is the spine's fixed fact about that file's format. It is not the one permitted use of the word about platforms. That use remains the dated My Advice in Chapter 12.

## Threads a later chapter must not restart

| Thread | Introduced | Paid off |
|---|---|---|
| "Commit" in both senses | 1 | 21, after 7, 12, and 19 |
| Validation is the constraint | 1 | 20, after 3 and 11 |
| One diagnosis, three remedies | 4 | 21, after 6, 12, and 14 |
| Plan with the frontier, build with the small | 4 | 14 and 17, after 8 and 10 |
| Count the whole job | 3 | 21, after 10 and 12 |
| Entropy | 2 | 14, after 6 |
| The evaluator is the hard part | 7 | 15, 16, and 17, after 11 and 13 |
| The generator is the asset | 7 | 20 and 21 |
| The gaps are printed | 3 | 21 |

Two tracks run in every chapter. The teaching track is general. The evidence track is boxes. A reader who skips every box still gets a complete chapter.

## Words that stay stable

Use the terms in `docs/03-style.md` and `docs/18-v2-editorial-standard.md`. Stage names are Intent, Planning, Execution, Verification, Integration, and Learning. Do not rename Planning. Do not print a tenfold gain per ladder rung as a measurement; separate capability maps from empirical workload charts in Chapter 3.

## v2 Three-Thread Continuity and Single-Home Rules

- **Three distinct case threads:** (1) `W-17` teaching lab with a complete forecast contract and causal operational closure at Station 21; (2) observed delivery investigations (`GAP-09`, `E-1`, `E-2`, `E-3`, `E-10`) proving transfer on ordinary repos and CI; (3) flagship inspectable discovery campaigns (`E-7`, 356-formula null, cleared fluid screen) keeping non-software detours brief.
- **Single-home `opencode-ssh` rule:** Tell the unborn-HEAD / exit-0-on-stub story once in full in Chapter 9; use at most a single callback sentence in other chapters, and never reuse it as a Chapter 14 Failure File.
- **Single-home definitions and disclaimers:** Define `validated outcome`, `canon`, `harness`, and `forge` once in their home chapters plus the Glossary. State epistemological rules once in the Preface (*How to Read Claims in This Book*) and legal scope once in Chapter 20 (§20.6).
