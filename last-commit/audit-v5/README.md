# The Last Commit — developmental audit

Open The-Last-Commit-Audit.pdf or Review.html. This is a proposal against [the frozen V4 archive](https://api.github.com/repositories/1252795807/tarball/9831bd2ce8ae90edadce6dc81344124e4439a0e1). The manuscript and the registered results are unchanged.

## Reproduce the new exercises

Extract the ZIP. In its top directory run with Python 3.11+ and an IANA timezone database. Use the default interpreter settings so assertions execute.

```sh
python3 audit-v5/rehearsal.py
python3 audit-v5/campaign.py
```

The first runs four checks against the included service. The second regenerates traffic.csv in place. Its output should match results.txt. The 2,500 rows are aggregate scores per trace. Seeds, hot shares and offsets identify the exact inputs. The results are exploratory synthetic stress tests. The search uses seed 7, six prefix sizes per arm, a shuffled control seeded with 13 and an unchanged 16-slot cache. Each window starts cold. Ordinary LRU provides the reference.

Reuse the same 500 seeds (1000–1499) within each regime. Compare policies on identical request streams. Rotate key identity by 64 modulo 128 while freezing the original priority list. Assert the LRU count is unchanged and that rotating the priority list restores its original cost. Each score is checked by both the original implementation and a separate list-based counter. These are two pieces of code under the same team’s control. External replication remains open. The reported Monte Carlo standard error is the sample standard deviation of paired savings divided by the square root of 500. Never pool the regimes as independent samples. No production latency, capacity or profit inference follows.

## Editorial material

- sections.csv covers openings and level-two headings. The pdf column gives the start of the chapter in the physical paperback PDF. Heading counts refer to source markup. V4 already runs many subheads into paragraphs.
- figures.csv links the caption and alternative text of each figure with its physical PDF page and proposed treatment. atlas.pdf is a grayscale contact sheet for triage. Prioritize reader decisions over decorative changes.
- The three SVGs are original editorial mockups. Regenerate them with art.py. Before adopting them, move them into the book figure pipeline with final label bounds, accessible descriptions and physical proof checks.
- receipts.txt records the E-7 count and digest check. receipts.py needs the V4 Git history. inventory.py and atlas.py use the full book checkout, rendered print assets, Poppler and WeasyPrint. They are maintenance tools, outside the two offline examples.
- Audit.md is the editable report. Run bash render.sh inside audit-v5 with Pandoc, Poppler, EB Garamond, DejaVu Sans and WeasyPrint installed.
- V4’s service is included with the timestamp fix. The five boundary regressions in tests/test_lead.py supplement the original two time scenarios. The full book checkout has the rest of the service suite. SOURCE.patch records the local companion changes relative to V4.

The proof and the chapter inventory are scoped to 9831bd2. No physical proof, outside case interview, rights decision or production result is implied.
