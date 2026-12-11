---
part: II
directory: part-02-lifecycle
chapters: [6, 7, 8, 9, 10, 11, 12, 13, 14]
words: 57700
pages: 170
source: "tips/11-part-2-the-lifecycle-in-depth.md"
status: split
---

# Part II. The Agentic Engineering Lifecycle in Depth

Split verbatim from `tips/11-part-2-the-lifecycle-in-depth.md`. This file is the part contract. It does not add teaching.

## What this part is for

This is the heart of the book. Chapter 6 covers the substrate beneath the lifecycle, the codebase itself. Chapters 7 to 14 then follow one piece of work around the lifecycle in order: Intent, Planning, Execution, Verification, Integration, Learning. Execution gets two chapters, one worker and then many. Learning gets two, the instruments and then the tuned model. Along the way the reader climbs the first five zeros and meets the three remedies named in Chapter 4.

## After this part the reader can

make a repository agent-ready, write an executable contract, break it into a workplan, leave one worker alone, run a fleet and count what it finished, build a gate that catches a green failure, ship and take back a change, turn finished work into evals and training data, and decide whether a tuned small model has earned traffic.

## Part-level instructions

- Every chapter opens the way the model book's lifecycle chapters do: one paragraph on why the stage matters, a sentence that lists what the chapter covers, and the lifecycle figure with this chapter's stage highlighted.
- The second section of every chapter is *Key Engineering Considerations*: the questions an engineer asks at this stage, as a list, each answered in a short paragraph.
- Every chapter ends with the same closers in the same order: *Whom You'll Work With*, *Undercurrents and Their Impact on [stage]* (one short subsection per undercurrent), *Where the Human Stays*, *Open Problems*, *Half-Life*, *Conclusion*, *Additional Resources*.
- Chapters 7 to 14 each carry one **Asset Note**: three sentences, within 60 words, on what this stage adds to what the firm owns. Chapter 20 collects them.
- The Lab moves forward exactly one station per chapter. Its fixed facts are in `docs/02-spine.md`.
- A concept taught in Part I is pointed to, never re-taught.

## Chapters

- [6. The Canonical Codebase: Standards, Entropy, and Legacy Code](ch06-the-canonical-codebase/00-chapter.md)
- [7. Intent: Contracts, Authority, and Protected Oracles](ch07-intent/00-chapter.md)
- [8. Planning: Workplans and Why the Strongest Model Belongs in the Plan](ch08-planning/00-chapter.md)
- [9. Execution: Harnesses, Context, and Recovery](ch09-execution/00-chapter.md)
- [10. Orchestration: Fleets, Routing, and the 97% Question](ch10-orchestration/00-chapter.md)
- [11. Verification: Who Tests the Test?](ch11-verification/00-chapter.md)
- [12. Integration: The Forge, the Release, and the Way Back](ch12-integration/00-chapter.md)
- [13. Learning: Evals, Traces, and Data](ch13-learning/00-chapter.md)
- [14. Specialization: Training the 30–100B Coder on Canonical Code](ch14-specialization/00-chapter.md)
