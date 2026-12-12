## What a Canonical Standard Is {#sec-6-4}

Style guides express preference, while a canon enforces what your repository will merge. Here *canon*{.def} means a normative, versioned, tool-enforced standard for how code in a repository is shaped. <!-- spine --> <!-- index: canon --> Tim Peters put the ethic cleanly in the Zen of Python: "There should be one-- and preferably only one --obvious way to do it." [@peters2004] Because a stateless worker infers convention strictly from files on disk, a canon pins one default and blocks rival shapes from entering the tree. <!-- index: Peters, Tim -->

RFC 2119 formalizes requirement levels without dictating repository layout.[^ch06-bcp14] On `SHOULD`, it notes that "there may exist valid reasons in particular circumstances to ignore a particular item" after weighing tradeoffs [@bradner1997, sec. 3]. Agents lack authority for silent tradeoffs. Inside a canonical codebase, `MUST` rules block automatically and overriding a `SHOULD` requires a dated, human-signed exception. <!-- index: RFC 2119; RFC 8174 -->

Any rule no tool runs stays advice. Run each check locally first, then backstop it in CI strictly outside the worker's write path. Figure 6-2 maps the five rungs where a rule can live, separating rungs a worker can edit from gates enforced independently against its diff.

![Figure 6-2. Five places a rule can live, from a sentence in a document to the merge decision, marked by whether a worker can skip or edit each.](../figures/ch06/fig-06-2-where-a-rule-lives.svg){#fig-6-2 alt="A ladder of five rungs from a sentence in a document through an editor or linter warning, a local hook or test, a required CI check outside the worker's write path, and the merge decision, separating rungs a worker can skip or edit from gates enforced against it."}

Stable rule identifiers (`HLT-001` through `HLT-048` in Jankurai) and explicit version pins keep enforcement auditable across upgrades. <!-- R-JK-01 --> A *conformance level*{.def} (`HL0`–`HL5`) tracks structural adoption, kept separate from deployment autonomy. <!-- R-JK-04 --> <!-- index: conformance level --> Core rules apply to any stack, while a *reference profile*{.def} wires one concrete stack as a full example. <!-- index: reference profile --> Jankurai (`https://github.com/neverhuman/jankurai`) ships three distinct version lines [@jankurai-github]: <!-- R-JK-01 -->

- **Standard `0.9.0`** specifies ten `HL3` artifacts, five rule families across 48 rule IDs, levels `HL0`–`HL5`, and a closed five-value merge enum (Figure 6-3) [@jankurai-standard]. <!-- R-JK-01 R-JK-08 -->
- **Auditor `v1.7.6`** is the Rust CLI (`jankurai-installer.sh`, `jankurai audit`, `jankurai diff-audit`) with a default pass floor of 85 and a `91/100` self-ratchet on revision `fb97e59` [@jankurai-github]. The May 6, 2026 scan of 30 public repos ran on `v0.8.8`, following an earlier `v0.7.0` cap baseline (`15,391` findings, mean `33.37`) [@jankurai-paper; @jankurai-github]. <!-- R-JK-09 -->
- **`repo-score.json` Schema `1.9.0`** pins the `HL3` JSON report contract consumed by CI gates and witnesses [@jankurai-github].

Separating core readiness from a house profile reconciles why 43 of 60 scanned repositories (`71.7%`) passed eight or more basic checks while the 30-repository Jankurai audit averaged `33.0/100` [@jankurai-paper; @jankurai-github]. <!-- R-JK-09 GAP-09 --> In the `v0.7.0` cap breakdown across those 30 trees, universal gaps fired beside tool-specific caps [@jankurai-paper]. <!-- R-JK-09 --> Missing agent docs (`30/30`), fallback soup (`29/30`), dead-language markers (`28/30`), severe duplication (`27/30`), placeholders (`26/30`), missing one-command setup (`25/30`), and missing CI secret or dependency scans (`24/30`) hurt any autonomous fleet [@jankurai-paper]. <!-- R-JK-09 --> By contrast, `no jankurai audit lane in CI` (`30/30`) and Rust/TypeScript language rules enforce one opinionated house profile [@jankurai-paper; @jankurai-mission]. <!-- R-JK-08 R-JK-09 --> Table 6-2 highlights eleven core rules from Jankurai `v1.7.6`, and Appendix F (Section F.1) prints the full 48-rule catalog (`43` stable, `5` experimental).[^ch06-rjk08] [@jankurai-github] <!-- R-JK-01 R-JK-08 --> <!-- index: Jankurai -->

![Figure 6-3. Jankurai standard 0.9.0 (May 12, 2026, reviewed December 10, 2026): core artifacts, rule families, closed decisions, and conformance levels.](../figures/ch06/fig-06-3-canon-on-one-page.svg){#fig-6-3 alt="Dated four-panel exhibit for Jankurai standard 0.9.0, published May 12, 2026 and reviewed December 10, 2026, summarizing ten required HL3 artifacts, five rule families across 48 stable rule IDs, the five-value closed decision set, and conformance levels HL0 to HL5."}

<!-- R-JK-01 R-JK-02 R-JK-03 R-JK-04 R-JK-05 R-JK-06 R-JK-07 R-JK-16 R-JK-17 -->

Table: Table 6-2. Eleven core rules from the 48-rule Jankurai v1.7.6 catalog (HLT-001 through HLT-048) [@jankurai-github].

| Rule ID | Catches | Lane | Severity | Repair boundary |
|---------|---------|------|----------|-----------------|
| `HLT-001-DEAD-MARKER` | Placeholder stubs and markers | `fast` | `high` | Scoped cleanup keeping intent |
| `HLT-002-GENERATED-MUTATION` | Edits inside a generated zone | `contract` | `high` | Edit source and regenerate |
| `HLT-003-OWNERLESS-PATH` | Path with zero declared owners | `fast` | `high` | Human update to owner map |
| `HLT-004-UNMAPPED-PROOF` | Path missing a verification lane | `fast` | `high` | Route smallest test command |
| `HLT-006-DIRECT-DB-WRONG-LAYER` | DB access from wrong layer | `db` | `high` | Move behind storage boundary |
| `HLT-007-HANDWRITTEN-CONTRACT` | Hand-edited API contract drift | `contract` | `high` | Regenerate contract bindings |
| `HLT-008-FALSE-GREEN-RISK` | Non-discriminating test checks | `fast` | `high` | Add behavior-checking assert |
| `HLT-010-SECRET-SPRAWL` | Secret tokens in tracked files | `security` | `critical` | Human rotation and review |
| `HLT-011-PROMPT-INJECTION` | Untrusted text in policy paths | `security` | `high` | Human trust-boundary review |
| `HLT-012-OVERBROAD-AGENCY` | Worker grant exceeding scope | `security` | `high` | Human approval and narrowing |
| `HLT-048-CANONICAL-CI-GAP` | CI lacking `ops/ci/*.sh` parity | `audit` | `medium` | Extract scripts, pin SHAs |

[^ch06-bcp14]: RFC 2119 [@bradner1997] and RFC 8174 [@leiba2017] form BCP 14, restricting normative key-word meanings to uppercase.
[^ch06-rjk08]: Per its mission document [@jankurai-mission], equivalent evidence covers owner routes, verification receipts, generated-zone checks, security and UX evidence, repair queues, and merge witnesses.
