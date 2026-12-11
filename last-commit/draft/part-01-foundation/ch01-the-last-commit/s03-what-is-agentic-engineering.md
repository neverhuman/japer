## What Is Agentic Engineering? {#sec-1-3}

Clear practice starts with exact terms, because grouping every AI habit under one label hides where verification and ownership live. <!-- index: agentic engineering -->

### Agentic Engineering Defined {#sec-1-3-1}

Two definitions anchor this book. First, *agentic engineering*{.def} is the discipline of producing validated software outcomes by directing, constraining, and verifying machine agents across a lifecycle, with a person accountable for every change. <!-- spine --> Second, an *agentic engineer*{.def} is an engineer whose main products are intent, plans, checks, and decisions, and who answers for what ships. <!-- spine --> Validated outcomes beat raw diff volume, and accountability stays attached to one person. <!-- index: agentic engineering; agentic engineer; validated outcome -->

### Agent = Model + Harness {#sec-1-3-2}

Equating an agent with its model hides the half you control directly. An *agent*{.def} is a model plus a harness. <!-- spine --> Meanwhile, a *harness*{.def} means everything around the model that decides what it sees, what it may do, when it stops, and what counts as done. <!-- spine --> Two linting workers sharing identical weights perform differently when one uses a sandboxed branch, schema validators, and a read-only token while the other holds unrestricted shell access. Like a CNC spindle inside fixtures and interlocks, reliability depends on the enclosure. <!-- index: agent; harness -->

### The Agentic Engineering Lifecycle, in One Paragraph {#sec-1-3-3}

Six ordered stages organize delegated work by the inspectable artifact each leaves behind, mapped with their return paths in the next chapter. Intent puts outcomes, limits, and authority into a contract. Planning splits that contract into a checkable workplan of work orders. Execution runs a worker in bounded context, leaving a change and trace. Verification applies an independent oracle and stores receipts. Integration releases verified work through a forge with rollback intact. Learning converts runs into stronger evals, canon, and controls. Underneath sits a *substrate*{.def}, the codebase the lifecycle runs on. <!-- spine --> A canonical codebase is one an agent can navigate and a tool can check. <!-- spine --> <!-- index: Intent; Planning; Execution; Verification; Integration; Learning; substrate; canonical codebase; contract; workplan; oracle; receipt; forge -->

### A Taxonomy: Autocomplete, Assisted Coding, Vibe Coding, Agentic Engineering, AI Engineering {#sec-1-3-4}

Sorting adjacent practices by mechanism stops casual rebranding. On February 2, 2025, Andrej Karpathy popularized *vibe coding* for exploratory prompting checked informally [@karpathy2025-vibecoding] [VERIFY]. <!-- L-68b --> On February 4, 2026, he proposed and popularized *agentic engineering* for disciplined agent work, joining earlier 2025 uses [@karpathy2026-agentic-eng] [VERIFY]. <!-- X-26 --> Gene Kim and Steve Yegge used *vibe coding* for a 320-page book on October 21, 2025, arguing for structured production workflows [@kim2025-vibecoding]. <!-- M-04 spine --> Under the wider umbrella sits Chip Huyen's 534-page *AI Engineering*, released digitally December 4, 2024, and in print January 2025, surveying foundation-model applications, a role named earlier by others [@huyen2025-ai-engineering]. <!-- M-05 spine --> Editor categories blur as tools add loops, yet loop closure and verification owner stay durable lines. Figure 1-3 maps that progression inside the wider field. Table 1-1 pairs each practice with its output unit, linking W-17's "Leave the queue alone" straight to the harness. <!-- spine --> <!-- index: autocomplete; assisted coding; vibe coding; AI engineering -->

![Figure 1-3. Conceptual taxonomy of autocomplete, assisted coding, vibe coding, and agentic engineering inside the wider field of AI engineering. <!-- spine -->](../figures/ch01/fig-01-3-taxonomy-of-practices.svg){#fig-1-3 alt="A conceptual diagram framed inside a large shaded dashed rectangle labeled AI engineering, the wider field of building applications with foundation models. Horizontal arrow reads action scope from tokens to lifecycle and vertical arrow reads structured verification rigor, with no numeric scales. Four cards appear inside with distinct borders: Autocomplete with a dotted border at lower left, Assisted coding with a dashed border slightly higher and right, Vibe coding with a dash-dot border farther right but lower on verification rigor, and Agentic engineering with a dark solid bold border at upper right. A small inset box at top left states Agent equals model plus harness. A solid bottom bar states that agentic engineering never means zero human accountability."}

Table: Table 1-1. Five neighboring practices compared by output unit, loop closure, and verification owner. <!-- spine M-04 M-05 L-68b -->

| Practice | Unit of output | Loop closes itself? | Primary verification owner |
| --------------------- | ---------------------- | ----------------------- | ----------------------------------- |
| Autocomplete | Next tokens | No | Person at the keyboard |
| Assisted coding | Proposed diff | No | Person reading the diff |
| Vibe coding | Working prototype | Optional, loosely gated | Person by informal inspection |
| Agentic engineering | Validated outcome | Yes, inside a harness | Protected checks plus named owner |
| AI engineering | Foundation-model app | Varies by system design | Application engineering team |

### What It Is Not {#sec-1-3-5}

Even "100% autonomous programming" never means zero human accountability. <!-- spine --> It removes hand-typed code and line-by-line review on a declared class of work over a declared window. <!-- spine --> You still decide what to build, set limits, activate releases, and hold the stop switch. <!-- spine --> No bare headline percentages appear here without coverage, declined orders, excluded risk classes, operating labor, and later failures. <!-- spine --> <!-- index: accountability; autonomous programming -->
