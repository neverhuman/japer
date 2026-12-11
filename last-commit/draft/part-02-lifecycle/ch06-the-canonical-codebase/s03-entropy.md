## Entropy {#sec-6-3}

Before a worker writes a line in your codebase, it picks among the ways the codebase already does that job, and you can count those branches.

### The Variety an Agent Must Resolve Before It Can Act {#sec-6-3-1}

Here, *entropy*{.def} means the variety an agent must resolve before it can act. <!-- spine --> Chapter 5's ninth principle asks you to reduce variety, and this section shows how to measure it. Under the law as Belady and Lehman stated it in 1976, "The entropy of a system (its unstructuredness) increases with time" [@belady1976, 228]. <!-- L-43 --> Their caveat rides along: unstructuredness grows unless specific work maintains or reduces it [@belady1976, 228]. <!-- L-43 --> Where they studied structural decay across releases, we track choices an agent settles on entry. Ratchets perform that upkeep on every patch. Skip it, and every run repays the bill. <!-- index: entropy; Belady, Laszlo A.; Lehman, Meir M. -->

### Sources: Languages, Frameworks, Patterns, Layouts, Names, Duplicated Behavior {#sec-6-3-2}

Extra languages swap toolchains, rival frameworks split APIs, competing patterns fracture concerns, uneven layouts obscure file placement, overloaded names blur meaning, and duplicated logic hides the governing copy. Trace one thread on W-17 through this chapter. Suppose two helpers test whether an export is late, one using job finish and the other using customer file arrival. Code comments stay silent on which matches the contract. A peer walks over to ask. A worker grabs whichever helper loads first and keeps writing.

### Human Entropy: Habit, Preference, History {#sec-6-3-3}

Human entropy is the part that comes from habit, preference, and history. <!-- spine --> A past squad's naming habit lingers in one package, a library chosen by taste sits in another, and a stalled migration halves error handling. Those layers are unpriced, not wrong. Engineers who remember the migration filter the old half effortlessly, while every worker reads both halves as current precedent. <!-- index: human entropy -->

### Observable Proxies: Paths Inspected, Choices Offered, Disagreement, Tokens {#sec-6-3-4}

Measure entropy from two sides. An *entropy inventory*{.def} maps each variety source in a repository to the ambiguity it creates, the repository counter inspected, and the matching rule in the canon. Table 6-1, waiting beside the canon at the end of the next section, provides that supply-side template. Four proxies gauge what workers spend: paths read before editing, options offered for one job, diff disagreement across runs, and tokens consumed pre-edit. All four stay operational proxies rather than formal information measures. Run the disagreement test tomorrow by handing one work order to several isolated workers and tallying how many distinct patterns appear in their diffs. <!-- index: entropy inventory -->

### Why Agents Pay More for It than People Do {#sec-6-3-5}

Stateless resets trigger the extra cost,[^ch06-ch4-entropy] yet parallel feedback amplifies it. Two independent workers hitting the same fork often merge opposite conventions. Both diffs immediately enter the codebase as live samples for tomorrow's sessions, so drift compounds through the fleet's own output. Whether cutting that loop raises success rates or trims expense awaits the experiment ending this chapter.

[^ch06-ch4-entropy]: See Chapter 4 for why stateless workers reset between sessions and miss unrecorded team conventions.
