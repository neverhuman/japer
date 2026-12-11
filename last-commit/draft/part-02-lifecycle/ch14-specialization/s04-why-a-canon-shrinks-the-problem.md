## Why a Canon Shrinks the Problem {#sec-14-4}

Training on a sprawling polyglot estate teaches a compact model to hedge its bets. A tool-enforced canon narrows the target distribution because deterministic checks collapse arbitrary variation into repeatable structure. Style guides once ended formatting debates among reviewers. For an agent coder, a canon lowers label variance during optimization. Every convention settled at the repository gate removes another arbitrary branch the model must predict at runtime. <!-- index: canon; entropy; one obvious way; errors as labels -->

### One Obvious Way as a Training Signal {#sec-14-4-1}

Tim Peters first posted nineteen Python design aphorisms to `python-list` on June 4, 1999, under the subject *The Python Way*, later recorded as PEP 20 in 2004 [@peters2004]. <!-- L-95 --> Applying his preference for one obvious way to model post-training turns a style rule into a variance-reduction signal. When three competing object-relational mappers express identical queries inside one codebase, gradient updates split probability mass across equivalent paths. <!-- illustrative --> Standardizing on one migration tool concentrates updates onto the exact idiom Chapter 6's canon enforces. <!-- spine -->

### Fewer Languages, Fewer Patterns {#sec-14-4-2}

Cutting repository languages trims vocabulary fragmentation, build-tool quirks, and configuration idioms simultaneously. External work hints at vertical narrowing under tight bounds. In SWE-Spot, an October 13, 2026 preprint, Peng and colleagues explore vertical repository-centric training for compact repo-specialized agents [@peng2026-swespot]. <!-- X-12 --> Keep that scope fixed. Their study evaluates 4-billion-parameter small models and stays silent on 30 to 100 billion canonical specialists [@peng2026-swespot]. <!-- X-12 --> Tight repetition also invites overfitting to brittle surface names.

### Errors That Teach as Labels {#sec-14-4-3}

Failed tool runs sharpen your dataset's training signal only when diagnostics stay precise. Replace any opaque red failure badge with structured output. Let each linter emit a stable rule code, exact file span, and expected idiom. Pairing that structured diagnostic with the worker's accepted repair commit creates a dense error-to-fix trajectory without human relabeling. Vague stack traces teach guessing, while deterministic errors supply targeted supervision for every common mistake.
