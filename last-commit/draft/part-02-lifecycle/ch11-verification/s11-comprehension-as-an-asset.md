## Comprehension as an Asset {#sec-11-11}

Automated gates defend today's written contract, yet every active contract eventually shifts. Maintaining real human grasp of how the system behaves stays valuable long after routine diff reading shrinks.

### Comprehension Debt {#sec-11-11-1}

The phrase *comprehension debt*{.def} goes back at least to Jason Gorman's blog post of September 30, 2025, describing what accumulates "When teams produce code faster than they can understand it" [@gorman2025]. <!-- L-71 --> In his framing, that debt equals the extra time required to understand unfamiliar code before changing it safely [@gorman2025]. <!-- L-71 --> Addy Osmani's *Agentic Engineering* Early Release (second release December 2, 2026, forthcoming 2027) likewise flags comprehension debt alongside the honest limit on how many agents one person can supervise as book topics instead of empirical findings [@osmani-agentic-eng]. <!-- X-01 GAP-14 --> Treat comprehension debt strictly as an operating cost, never a moral failing. An inherited contractor handoff drops debt once at exit, whereas an active agent fleet adds to your balance every single day until an out-of-oracle outage calls the loan due. <!-- index: comprehension debt; GAP-14 -->

### Keeping a System Someone Understands {#sec-11-11-2}

In a May 1985 journal essay adapted from a keynote using two software cases, Peter Naur framed programming as building a living theory inside programmers' minds, noting that "A dead program may continue to be used for execution in a computer" [@naur1985, 258]. <!-- L-77 --> Naur warns that reviving lost program theory from documentation alone is strictly impossible [@naur1985, 258]. <!-- L-77 --> Sampled diff reads, mandatory high-tier review, and written oracle-gap notes therefore aim to retain living maintainers who can predict what checks miss, instead of resurrecting dead text. Imagine a search-ranking module staying green for six months until seasonal traffic trips an unasserted invariant. <!-- illustrative --> I gladly accept comprehension debt on disposable, sealed leaf utilities while budgeting human reading across core domains [AUTHOR: approve]. <!-- spine --> <!-- index: program theory -->

> **Asset Note.** The protected oracle and the pinned gate are the part of the generator that says no. Code without them lets volume outrun correctness and forces teams back into manual diff reading. Every sealed test, four-field receipt rule, and offline seeded fault stays durable when the implementation underneath is replaced. <!-- spine --> <!-- index: Asset Note -->
