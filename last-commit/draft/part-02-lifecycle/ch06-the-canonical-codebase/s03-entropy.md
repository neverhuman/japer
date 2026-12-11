## Entropy {#sec-6-3}

Before a worker writes a line, it picks among the ways your codebase already does that job, and you can count those branches.

### The Variety an Agent Must Resolve Before It Can Act {#sec-6-3-1}

Here, *entropy*{.def} means the variety an agent must resolve before it can act. <!-- spine --> Chapter 5's ninth principle asks you to reduce variety, and this section shows how to measure it. Belady and Lehman stated the underlying drift in 1976: "The entropy of a system (its unstructuredness) increases with time" [@belady1976, 228]. <!-- L-43 --> They warned that unstructuredness grows unless deliberate work maintains or reduces it [@belady1976, 228]. <!-- L-43 --> Where they studied release-level structural decay, we track choices an agent settles on entry. Ratchets perform that upkeep on every patch. <!-- index: entropy; Belady, Laszlo A.; Lehman, Meir M. -->

### Sources: Languages, Frameworks, Patterns, Layouts, Names, Duplicated Behavior {#sec-6-3-2}

Extra languages swap toolchains, rival frameworks split APIs, competing patterns fracture concerns, uneven layouts obscure placement, overloaded names blur meaning, and duplicated logic hides the governing copy. Trace one thread on W-17 through this chapter. Two helpers test whether an export is late, one checking job finish and the other checking customer file arrival, with silent comments. A peer walks over to ask. A worker grabs whichever helper loads first and keeps writing.

### Human Entropy: Habit, Preference, History {#sec-6-3-3}

Human entropy is the part that comes from habit, preference, and history. <!-- spine --> A past squad's naming habit lingers in one package, a library chosen by taste sits in another, and a stalled migration splits error handling across two styles. Those layers are unpriced rather than wrong. Institutional memory silently filters out the older half for long-tenured teammates, yet nothing on disk tells an incoming run which half is retired. <!-- index: human entropy -->

### Observable Proxies: Paths Inspected, Choices Offered, Disagreement, Tokens {#sec-6-3-4}

Measure entropy from two sides. An *entropy inventory*{.def} maps each variety source to its ambiguity, repository counter, and canonical rule, templated in Table 6-1 at the end of the next section. Four operational proxies gauge pre-edit spend: paths read before editing, options offered per job, diff disagreement across runs, and tokens consumed pre-edit. Test disagreement tomorrow by handing one work order to several isolated workers and tallying how many distinct patterns appear in their diffs. <!-- index: entropy inventory -->

### Why Agents Pay More for It than People Do {#sec-6-3-5}

Stateless resets trigger the extra cost,[^ch06-ch4-entropy] yet parallel runs amplify drift. Independent workers hitting the same fork often merge opposite conventions, and both diffs immediately enter the codebase as live precedent for tomorrow's sessions. Whether cutting that loop raises success rates is tested in the pilot ending this chapter.

[^ch06-ch4-entropy]: See Chapter 4 for why stateless workers reset between sessions and miss unrecorded team conventions.
