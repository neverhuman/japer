## Entropy {#sec-6-3}

Before writing a line, an agent chooses among the ways your repository already handles that task. You can count those branches directly. In this book, *entropy*{.def} means the variety an agent must resolve before it can act. <!-- spine --> Belady and Lehman stated the structural law in 1976: "The entropy of a system (its unstructuredness) increases with time" [@belady1976, 228]. <!-- L-43 --> Unstructuredness climbs on its own unless deliberate maintenance holds it down [@belady1976, 228]. <!-- L-43 --> I track the live forks a worker hits on entry and attach ratchets that stop new forks from merging. <!-- index: entropy; Belady, Laszlo A.; Lehman, Meir M. -->

Six sources create entry friction: extra languages, rival frameworks, competing patterns, uneven directory layouts, overloaded names, and duplicated behavior. Picture order W-17 inside a tree where two helpers compute export lateness, one checking job finish and the other customer arrival. A teammate asks which helper applies. A coding agent opens whichever file loads first and builds a plausible patch on the wrong clock.

Much of that clutter is *human entropy*{.def}, variety inherited from habit, personal preference, and stalled migrations. <!-- spine --> An old error wrapper lingers in one package, a favored HTTP client sits in another, and two layouts split one domain in half. Institutional memory hides the dead half from veterans. Nothing on disk warns a fresh session. <!-- index: human entropy -->

You can measure this tax statically and in live runs. Statically, an *entropy inventory*{.def} maps each variety source to its count and canonical remedy (Table 6-1). Dynamically, four proxies track pre-edit friction: paths inspected, options in scope, structural disagreement across runs, and pre-edit tokens spent reading conventions. Hand one bounded task to three isolated workers tomorrow and compare their diffs. Divergence in file placement or helper choice measures plant entropy directly. <!-- illustrative --> <!-- index: entropy inventory -->

Agents pay more for entropy than people do for two reasons. Every fresh session starts stateless, paying the full discovery bill again instead of carrying memory across months.[^ch06-ch4-entropy] Parallel execution then multiplies the damage. When concurrent workers hit an unresolved fork, half merge pattern A and half merge pattern B, turning both into live precedent for tomorrow's fleet. Section 6.11 puts that loop to a controlled test.

Table: Table 6-1. An entropy inventory pairs each variety source with its decision, count, and canonical remedy.

| Source | What a worker must resolve | What to count in the repository | The canon's answer |
|------------|----------------------------|--------------------------------|-------------|
| Languages | Which toolchain and tests apply | Languages in a build or CI lane | One profile, each extra priced |
| Frameworks | Which library does this job | Libraries doing one job | One approved choice, checked |
| Patterns | Which shape to copy | Patterns per concern | One canonical example |
| Layouts | Where a new file goes | Paths with no owner | The owner map |
| Names | Which word means which thing | Terms with two meanings | One checked glossary |
| Duplicated behavior | Which copy is right | Functions computing one result | Record current behavior, then merge or rename |

[^ch06-ch4-entropy]: See Chapter 4 for why stateless workers reset between sessions and miss unrecorded conventions.
