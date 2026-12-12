## One Obvious Way {#sec-6-7}

Keeping a second pattern out of a repository is harder than writing the first. Every leftover duplicate acts as a live template a fresh worker will imitate on its next task. Anchor each recurring concern in one canonical module an agent can copy mechanically. Duplicates drift once a bug fix patches one copy and leaves its twin behind. Exercise care before merging look-alike helpers that encode distinct domain rules. On W-17, internal job completion and customer file arrival govern separate contractual promises, so explicit names stop cleanup workers from collapsing them into one helper.

A canon improves through a closed **failure-to-rule loop** that turns last week's review comments into next week's static checks. Suppose coding agents keep silencing webhook timeouts on W-17 with `except Exception: pass` so local unit tests turn green. <!-- spine --> Instead of leaving another pull-request comment, you turn that defect into a versioned rule extending the `HLT` catalog (Listing 6-5). <!-- R-JK-01 --> First, assign a permanent ID (`HLT-101-SILENT-FALLBACK`), severity, `agent_fix`, and `rerun_command`. <!-- R-JK-01 --> Second, commit one failing positive fixture and one passing negative fixture so the detector cannot regress. Third, snapshot existing occurrences into the baseline and wire CI's diff-audit ratchet so zero new silent handlers merge while older files refactor incrementally. Every later session hits the boundary inside its own turn loop while active releases keep shipping.

```{#lst-6-5 .python caption="Listing 6-5. Failure-to-Rule Specification with Positive and Negative Test Fixtures."}
# rule: HLT-101-SILENT-FALLBACK (severity: high, hardness: hard, lane: fast)
# agent_fix: Return typed SinkDeliveryUncertain error and write ledger receipt
# rerun_command: pytest tests/rules/test_hlt_101.py && jankurai diff-audit --base-ref origin/main

# Positive fixture (MUST FAIL rule HLT-101-SILENT-FALLBACK)
def send_warning_bad(client, payload):
    try:
        client.post(payload)
    except Exception:
        pass  # violation: swallows sink uncertainty silently

# Negative fixture (MUST PASS rule HLT-101-SILENT-FALLBACK)
def send_warning_good(client, ledger, payload):
    try:
        return client.post(payload)
    except TimeoutError as exc:
        ledger.record_uncertain(payload.attempt_id, reason=str(exc))
        raise SinkDeliveryUncertain(payload.attempt_id) from exc
```

Two controls keep variety from creeping back. A *ratchet*{.def} lets a defect count drop freely and fails any diff pushing it up. A *dated exception*{.def} records an approved deviation's human owner, scope, reason, bounding check, and expiry. Always record current behavior before deduplicating legacy helpers, and reserve exception files for humans so cleanup workers cannot grant themselves waivers. Table 6-3 pairs each answer with its stop signal. <!-- index: ratchet; dated exception -->

Table: Table 6-3. Three answers to a source of variety, and the signal that says the answer was wrong.

| Answer | When it fits | What the canon requires | Stop signal |
|------------|--------------|------------------------|-------------|
| Standardize | Two ways do one job and mean the same | One way, a blocking check, old behavior recorded first | A test recording old behavior fails after merge |
| Wrap | Variety stays behind one interface | One owner, one test-map entry, no bypass calls | Workers keep calling around it |
| Retain | Difference carries domain meaning | Dated exception with owner and bounding check | Exception expires with no decision |

> **Questions to Ask.** Before adding a language, framework, or pattern, ask:
>
> - What will it reject before a test runs?
> - Who owns its toolchain, upgrades, and security notices?
> - Which CI lane runs it, and what delay does each change add?
> - Which check blocks a worker from adding a rival way unapproved?
> - What must every worker touching it read first?
> - Does the difference carry meaning, or only habit?
> - What makes you remove it, and which check tells you? <!-- index: Questions to Ask -->
