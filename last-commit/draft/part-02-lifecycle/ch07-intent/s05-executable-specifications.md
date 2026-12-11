## Executable Specifications {#sec-7-5}

A clause becomes executable when a machine can run its check without asking anyone what the wording meant.

### Examples, Properties, and Models {#sec-7-5-1}

Examples check single points. A property asserts a rule over every input, while a model offers a small, slow, plainly correct reference for comparing outputs. As a full property, W-17's "once" ensures each key heading for a missed deadline triggers exactly one alert, barring duplicates and silence alike. The narrower invariant forbidding duplicates passes trivially on a broken service that swallows every alert in total silence. A complete property always specifies what must happen beside what must stay absent. Shown fixed examples inside an automated retry loop, a worker can special-case each input without implementing the underlying rule. Checking properties against withheld inputs leaves zero fixed lookup table to memorize. Turn one example in your contract into a complete property. <!-- index: executable specification -->

### What Can Be Executed and What Cannot {#sec-7-5-2}

Clauses that a machine can't run fall to a named judge or go unjudged. Some promises execute as permission blocks, as W-17's queue limit runs through a read-only credential. <!-- spine --> Taste, legal limits, and unspoken risk defy scripts. Elaine Weyuker called a program "non-testable if either an oracle does not exist" or checking output would take far too long [@weyuker1982]. She wrote about programs whose output defies practical checking. When a worker emits such output at scale, its named judge may be the sole human reader, leaving work with no oracle open as GAP-03. <!-- GAP-03 --> Mark every line executable or assign a named judge. <!-- index: GAP-03 -->

### Keeping the Specification and the System from Drifting {#sec-7-5-3}

Checks run only from memory drift rapidly away from regenerated code. Wire every executable line into the repository's gate so each submission executes it. When a field gets renamed, a live check referencing the old name breaks loudly, while a deleted check leaves silent drift. Passing the gate tracks alignment without replacing Verification. Record the exact change that turns each line stale beside it.
