## Learning {#sec-2-7}

Learning sets what outlasts a run, so that the next run starts ahead of this one. It receives the release, its observation record, and the trace, and hands what it keeps to the next Intent. A lesson kept in the wrong place, or kept wrong, reaches every later run that uses that place.

### The Question, What It Produces, How It Fails {#sec-2-7-1}

What does the system keep from this? <!-- spine --> Its product is eval cases, traces, a better harness, canon, a model, or a solver, and its typical failures are lessons kept nowhere or kept without rights. <!-- spine --> Take a worker that keeps adding a second HTTP client library to a codebase that already has one. A reviewer catches it each time, and the lesson is kept nowhere. The next worker starts from what the system kept, which does not include the reviewer's comment, so it adds the library again. When a failure you fixed comes back like this, ask where its lesson was kept. <!-- index: Learning -->

### Six Places a System Can Keep a Lesson, from Memory to the Solver {#sec-2-7-2}

You can keep the same lesson in six places, and each changes a different part of the system. In Figure 2-3, read the second line under each cell, which says how far a wrong lesson kept there would reach.

![Figure 2-3. Six places to keep a lesson, and how far each carries a wrong one.](../figures/ch02/fig-02-3-six-places.svg){#fig-2-3 alt="Six equal cells in a row, labeled memory, skills, the harness, the canon, the weights, and the solver. Under each cell, one line says what keeping a lesson there changes, and a second line says what a wrong lesson kept there would reach. Memory: a note the next run reads; it reaches the next run that reads it. Skills: a procedure a worker can load; it reaches every worker that loads it. The harness: a rule around the model; it reaches every run in the harness. The canon: a checked rule for the code; it reaches every change to the code. The weights: the model itself; it reaches every use of the model. The solver: how candidate solutions are searched for or generated; it reaches every candidate it produces. The cells are not ranked."}

A *canon*{.def} is a normative, versioned, tool-enforced standard for how code in a repository is shaped. <!-- spine --> The lesson about the second HTTP client could live in a memory note, a skill that names the approved client, or a harness rule that refuses the second library. It could also be a canon rule a tool enforces, training data for the weights, or a constraint on a solver's search. Kept in the canon, the lesson becomes a guide the next worker reads and a sensor that checks its change. Chapter 13 chooses among them by cost. <!-- index: six places to keep a lesson; memory; skills; canon; weights; solver -->

### Compounding, and How It Fails {#sec-2-7-3}

A lesson that is kept changes every later run that draws on the place it was kept, which is both the reward and the risk. A wrong lesson compounds as fast as a right one, because each later run applies it without asking whether it was right. Take a reviewer who was wrong about the second client, because the code in fact needed it. Kept in the canon, that mistake refuses correct code in every change until someone removes the rule. A lesson kept without rights carries a provenance problem into every run that uses it. Admit a lesson the way you admit a change, with a check by someone other than the run that produced it. <!-- index: compounding -->

> **Questions to Ask.** When agent work fails, ask from the top:
>
> - **Intent.** Which word in the request could a worker read two ways, and who settled it?
> - **Planning.** Which leaf has no check of its own, and which file has more than one writer?
> - **Execution.** What did the worker's checkout hold, and what could the worker reach?
> - **Verification.** Which receipt names the revision that will merge, and who ran its check?
> - **Integration.** Which release is running, and has anyone run its way back?
> - **Learning.** Where was this failure's lesson kept, and who checked it before it was kept? <!-- index: Questions to Ask -->
