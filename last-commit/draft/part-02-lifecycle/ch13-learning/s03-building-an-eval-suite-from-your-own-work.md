## Building an Eval Suite from Your Own Work {#sec-13-3}

Completed work orders already encode the repository conventions, coupling, and malformed inputs that break agents in production.

### Completed Orders as Cases {#sec-13-3-1}

An *eval suite*{.def} is a versioned set of tasks built from real work orders, each pairing frozen inputs, an isolated environment, and a grader scoring candidates against one contract. Build version one straight from closed work orders rather than toy prompt banks. When a rate-limiter backoff bug escapes and gets repaired, pin the parent commit, mock clock seed, burst payload, and assertion into a reusable case. Remember two boundaries: past orders trail greenfield workflows, and freezing outputs checked by a weak old test bakes false green into your suite.

### Hidden and Visible Splits {#sec-13-3-2}

Storing eval fixtures inside the active workspace turns testing into open-book memorization. A *hidden split*{.def} is an access-controlled partition withheld from workers and harness engineers during iteration and run only for promotion decisions, extending Chapter 7's six-question protection across a whole regression pack. Keep standard cases visible for debugging while holding edge variants outside worker read grants.

### Keeping It from Leaking {#sec-13-3-3}

Leakage enters through ordinary developer plumbing. Truncate Git history at the parent commit so workers cannot read merged fixes, block trace pipelines from indexing hidden fixtures into shared search, and return verdict digests rather than raw payloads from promotion runs. Figure 13-2 maps the intake gate, split wall, and one-way demotion whenever a hidden case leaks. <!-- index: eval suite; hidden split; visible split; leakage; protected oracle -->

![Figure 13-2. Flow from completed work orders to visible development splits and access-controlled hidden splits.](../figures/ch13/fig-13-2-eval-from-work.svg){#fig-13-2 alt="Flow diagram routing completed work orders and escaped defects through a rights screen into frozen cases split across an access wall into a visible development split and an access-controlled hidden promotion split with one-way demotion on leak."}
