"""Fixture test for tools/verify_manuscript.py: one clean snippet, one dirty snippet.

Run: python3 -m pytest -q tools/tests
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from manuscript_lib import load_chapter, sentences  # noqa: E402
from verify_manuscript import Verifier  # noqa: E402

HEAD = "---\nchapter: 2\n---\n\n# The Agentic Engineering Lifecycle {#ch-2}\n\n"

CLEAN = HEAD + """Opening paragraph that sets up the chapter for the reader in plain words and says what the chapter is for.

## Two Timelines {#sec-2-9}

A service has two histories, and you need both to explain any failure that reaches a customer. The first is how the service was built. The second is how people use it after it runs. The two meet at one place, and that place decides what you can prove later.

### Building a Service and Using It {#sec-2-9-1}

The build history records contracts, plans, changes and receipts. The use history records requests, answers and the operator's corrections. Each history has its own clock, and each clock is honest about what it saw. Keep them apart until you have a reason to join them, because a mixed log hides which decision came first.

### The Running Release as the Join {#sec-2-9-2}

The join is the identity of the release that was running when a request arrived. One forge's scorecard counts a change as successful only if it reached production and, over the following 14 days, was not reverted or reworked and had no incident traced to it; the observation stays pending until that window has passed and incident attribution for it is available. <!-- R-JY-07 --> Record the release identity on both sides, and a question about one night becomes a question you can answer from either history.
"""

DIRTY = HEAD + """Opening paragraph.

## Two Timelines {#sec-2-9}

The fleet is very fast — it solves everything!

### Building a Service and Using It {#sec-2-9-1}

About 40% of tasks passed on the night shift. The host build-07.internal ran GPT-5 overnight. On October 18, 2026 the team reported 97% of tasks done. <!-- R-ZZ-99 -->

### The Running Release as the Join {#sec-2-9-2}

The release digest joins the histories.
"""


def run(text: str):
    ch = load_chapter(2)
    return Verifier(ch, text, partial=True, only_section="2.9").run()


def statuses(result) -> dict[str, str]:
    return {k: v["status"] for k, v in result["checks"].items()}


def test_clean_snippet_passes_section_checks():
    st = statuses(run(CLEAN))
    for check in ("L05", "L06", "L07", "L09", "L10", "L11", "L12", "L18", "L19"):
        assert st[check] in ("pass", "warn"), (check, st[check])


def test_dirty_snippet_fails_where_it_should():
    result = run(DIRTY)
    st = statuses(result)
    assert st["L05"] == "fail"  # "very"
    assert st["L06"] == "fail"  # em dash, exclamation mark
    assert st["L07"] == "fail"  # 40% with no count
    assert st["L09"] == "fail"  # a number with no trace
    assert st["L10"] == "fail"  # R-ZZ-99 does not exist
    assert st["L11"] == "fail"  # host name and model name
    assert st["L12"] == "fail"  # "97% of"
    msgs = " ".join(i["msg"] for i in result["checks"]["L05"]["items"])
    assert "very" in msgs
    assert any("solves" in i["msg"] for i in result["checks"]["L05"]["items"])


def test_sentences_keep_traces_with_their_sentence():
    s = sentences("216 of 223 passed. <!-- R-AD-18 --> The leads judged it. <!-- R-AD-18 --> Then nothing.")
    assert len(s) == 3
    assert s[0].endswith("<!-- R-AD-18 -->")
    assert s[1].startswith("The leads")


# Regressions from agy's toolchain audit (records/toolchain-audit-agy.md, December 11, 2026) and the
# abbreviation suffix bug found while fixing it.

def test_abbreviations_match_whole_tokens_not_suffixes():
    # "final." and "goal." once failed to end a sentence because they end in "al.".
    assert len(sentences("The change is final. The next step is review.")) == 2
    assert len(sentences("That was the goal. Nobody met it.")) == 2
    # "stop." must not be read as the abbreviation "p.".
    assert len(sentences("The run came to a stop. Then it restarted.")) == 2
    # Real abbreviations still hold a sentence together.
    assert len(sentences("Royce warned about it (see p. 2). The warning was ignored.")) == 2
    assert len(sentences("Brooks et al. Wrote nothing of the kind.")) == 1


def test_multiline_comment_is_a_comment_block():
    from manuscript_lib import parse_blocks

    blocks = parse_blocks("## A {#sec-2-1}\n\n<!--\nnote to the editor\n-->\n\nA paragraph.\n")
    kinds = [b.kind for b in blocks]
    assert "comment" in kinds
    assert kinds.count("para") == 1


def test_additional_resources_is_not_running_text():
    from manuscript_lib import Block
    from verify_manuscript import is_running

    assert not is_running(Block("list", "- Royce [@royce1970].", 1, section="sec-2-resources"))
    assert is_running(Block("para", "A sentence.", 1, section="sec-2-9"))


def test_reports_redact_private_names():
    import re

    import verify_manuscript as vm

    saved = vm.PRIVATE
    vm.PRIVATE = [(re.compile(r"\b(zzprivate)\b", re.I), "project code name")]
    try:
        c = vm.Check("L11", "Sanitization")
        c.fail("sec-2-1 (line 3)", "project code name: 'Zzprivate'", "The Zzprivate fleet ran overnight.")
        item = c.items[0]
        assert "zzprivate" not in (item["msg"] + item["text"]).lower()
        assert "[project code name]" in item["text"]
    finally:
        vm.PRIVATE = saved


def test_inline_code_is_not_prose_for_mechanics():
    text = HEAD + """Opening paragraph.

## Two Timelines {#sec-2-9}

A check that tests `exit != 0` is not shouting, and `git log -- path` is not an em dash.
"""
    st = statuses(run(text))
    assert st["L06"] in ("pass", "warn"), st["L06"]


# Codex's red-team probe (docs/14-red-team-review.md, "Reproduce the trace finding"): a false claim with a
# valid trace passed L09 and L10. L21 now flags both mutations; the fixture carries R-JY-07's qualifiers.

def test_clean_fixture_agrees_with_its_source():
    assert statuses(run(CLEAN))["L21"] == "pass"


def test_changed_number_under_a_valid_trace_is_flagged():
    result = run(CLEAN.replace("14 days", "1,400 days"))
    assert result["checks"]["L21"]["status"] == "warn"
    assert any("1400" in i["msg"] for i in result["checks"]["L21"]["items"])


def test_trace_to_an_unrelated_row_is_flagged():
    result = run(CLEAN.replace("R-JY-07", "R-AD-18"))
    assert result["checks"]["L21"]["status"] == "warn"
    assert any("not in this chapter's evidence pack" in i["msg"] for i in result["checks"]["L21"]["items"])


def test_number_words_count_as_numbers():
    from verify_manuscript import number_values

    assert number_values("Five of the other seven later passed.") == {5.0, 7.0}
    assert number_values("twenty-four were never judged; 1,126 rows; 05:00Z") == {24.0, 1126.0, 5.0, 0.0}


# The vibe-writing probe (December 11, 2026): every one of these passed the checker before L22 and the word rules.
# Each pair is (sentence, check that must flag it, level). A clean sentence must not trip L22.
VIBE = [
    ("Studies show that agents write better code when the plan is short.", "L22", "fail"),
    ("It is widely known that review catches fewer defects than tests.", "L22", "fail"),
    ("Imagine a developer named Sam who ships a fix on Friday night.", "L22", "fail"),
    ("Alice, a senior engineer, merged the change without reading it.", "L22", "fail"),
    ('As one engineer put it, "the plan is the product".', "L22", "fail"),
    ("Most teams skip the plan and pay for it later.", "L22", "warn"),
    ("Last spring, a fintech team in Austin lost a weekend to a silent retry.", "L22", "warn"),
    ("In recent years, agents have changed how software is written.", "L22", "warn"),
    ("As we have seen, the plan decides what the worker can do.", "L22", "warn"),
    ("Verification plays a crucial role in the ever-evolving landscape of software.", "L22", "warn"),
    ("It's not about speed; it's about trust.", "L22", "warn"),
    ("Ninety-seven percent of the tasks passed on the cheapest tier.", "L07", "fail"),
    ("Nearly all of the tasks passed on the cheapest tier.", "L07", "warn"),
    ("The fleet finished ten times faster than a single agent.", "L08", "warn"),
    ("Throughput doubled after the change.", "L08", "warn"),
    ("Twenty-four tasks were never judged.", "L09", "fail"),
]


def _section(sentence: str) -> str:
    return HEAD + "Opening paragraph.\n\n## Two Timelines {#sec-2-9}\n\n" + sentence + " A second sentence stands beside it.\n"


def test_vibe_patterns_are_flagged():
    missed = []
    for sentence, check, level in VIBE:
        items = run(_section(sentence))["checks"][check]["items"]
        if not any(i["level"] == level for i in items):
            missed.append((sentence, check, level))
    assert not missed


def test_plain_claims_do_not_trip_vibe_patterns():
    for sentence in [
        "A plan names each change, the check that proves it, and the order in which they land.",
        'The early-career path that used to be "type the small change" stops being the fastest path.',
        "Nobody has to notice the last hand-typed change.",
        'The early-career path that used to be "type the small change" is the path section 1.1 says stops being fastest.',
        'The Lab writes the sentence for "export-tooling orders like W-17" and leaves most cells unknown.',
        "If the guard logs an event and nobody reads the log, the accountability is nominal.",
        "Three failures follow: the worker can read the oracle, edit it, or be the one who wrote it.",
    ]:
        result = run(_section(sentence))["checks"]
        assert not any(i["level"] == "fail" for k in ("L09", "L22") for i in result[k]["items"]), sentence


# agy's residual list (chat, December 11, 2026, 00:30 UTC) and Grok's five Engine Room rows.

def _chapter(body: str, number: int = 2):
    """A whole-chapter run (no --section), for checks that look across the chapter."""
    head = HEAD if number == 2 else HEAD.replace("chapter: 2", f"chapter: {number}").replace("{#ch-2}", f"{{#ch-{number}}}")
    return Verifier(load_chapter(number), head + body, partial=True, only_section=None).run()


def _items(result, check: str, level: str = "fail") -> list[str]:
    return [i["msg"] for i in result["checks"][check]["items"] if i["level"] == level]


def test_bold_dagger_rows_are_daggers_and_unassigned_ids_are_unknown():
    from verify_manuscript import known_ids

    ids, dagger = known_ids()
    assert {"S-29", "S-30"} <= dagger
    assert "D-29" not in ids and "D-32" not in ids


def test_trace_to_a_superseded_addition_names_its_replacement():
    msgs = _items(run(_section("The count has two parts. <!-- L-13 -->")), "L10")
    assert any("L-13 is superseded by the ledger: cite R-AD-18" in m for m in msgs)


def test_record_cannot_overrule_the_reverification_log(tmp_path, monkeypatch):
    import verify_manuscript as vm

    # Freeze the negative case independently of later primary-source reviews.
    monkeypatch.setattr(vm, "reverified", lambda: {"R-DP-09": "not checkable"})
    (tmp_path / "ch02.record.yaml").write_text("dagger_facts_reverified: [R-DP-09]\n")
    monkeypatch.setattr(vm, "RECORDS", tmp_path)
    v = Verifier(load_chapter(2), _section("A plain sentence."), partial=True, only_section="2.9")
    v.trace_checks()
    assert any("R-DP-09 as re-verified" in i["msg"] for i in v.checks["L10"].items)


def test_engine_room_needs_five_rows():
    box = ("> **Engine Room.** The reference fleet, revision 56e97250b487, read December 10, 2026.\n>\n"
           "> **What it is.** A controller.\n>\n> **Wins.** One writer.\n>\n> **Gaps.** Self-judged.\n>\n"
           "> **Blocker and how it closes.** B-01 closes with a sample.\n")
    msgs = _items(run(_section("A sentence.\n\n" + box)), "L13")
    assert any("'Blocker.'" in m for m in msgs) and any("'How it closes.'" in m for m in msgs)


def test_thesis_box_prints_the_spine_thesis_exactly():
    def box(t: str) -> str:
        return f"> **Thesis.** I believe {t} <!-- T-04 -->\n>\n> **Evidence today.** Pending. [E-1]\n>\n> **Test.** E-1. [EXPERIMENT NOT RUN]\n"
    exact = "nearly all well-planned coding tasks can be completed by the cheapest tier on a low token budget."
    widened = "all coding tasks can be completed by the cheapest tier."
    assert not any("as the spine states it" in m for m in _items(run(_section("A sentence.\n\n" + box(exact))), "L13"))
    assert any("does not print T-04" in m for m in _items(run(_section("A sentence.\n\n" + box(widened))), "L13"))


def test_retired_figures_sentences_and_the_cohort_rate_outside_its_home():
    # Built from check_conduct's own needles: that checker scans tools/, and it owns the strings.
    from check_conduct import ARCHIVE, PHRASES, RATE

    retired_sentence = next(n for n, denial_ok in PHRASES if "tuple" in n).capitalize()
    msgs = _items(run(_section(f"The archive counted {ARCHIVE[0]}. {retired_sentence}. "
                               f"In short, {RATE} on one day. <!-- R-AD-18 -->")), "L12")
    assert any("retired archive figure" in m for m in msgs)
    assert any("retired sentence" in m for m in msgs)
    assert any("prints only in section 10.6" in m for m in msgs)
    words_rate = _items(run(_section("Ninety-seven percent of 223 tasks passed. <!-- R-AD-18 -->")), "L12")
    assert any("near 97%" in m for m in words_rate)


def test_lowercase_model_names_are_caught():
    assert any("model product name" in m for m in _items(run(_section("Then claude wrote the patch.")), "L11"))


def test_long_and_multi_sentence_quotations_are_measured():
    quote = ('He wrote: "Adding manpower to a late project makes it later. It also makes it later still when the team '
             'is new to the code and the plan was never written down." [@brooks1975, 25]')
    assert any("quotation of" in m for m in _items(run(_section(quote)), "L19"))


def test_reports_mask_what_sanitization_found():
    result = run(_section("Send the export to ops@example.com before the deadline."))
    dumped = str(result["checks"])
    assert "ops@example.com" not in dumped and "[email]" in dumped


def test_double_backtick_code_is_not_prose_and_lowercase_ch_does_not_split():
    assert statuses(run(_section("Run ``grep -c '!' build.log`` before you merge the change.")))["L06"] != "fail"
    assert len(sentences("Brooks states it in a note (ch. 2, p. 25) as a law. Then read on.")) == 2


def test_production_vocabulary_and_short_runs_warn():
    assert any("production vocabulary" in m for m in _items(run(_section("The spine says the fleet passed.")), "L22", "warn"))
    body = ("Opening paragraph.\n\n## Two Timelines {#sec-2-9}\n\nIt ran. It failed. It ran again. "
            "Then a longer sentence closes the paragraph with enough words to end the run of short ones.\n")
    assert any("8 words or fewer in a row" in m for m in _items(_chapter(body), "L22", "warn"))


def test_comments_link_targets_and_locators_are_sanitized():
    for sentence in ["The count passed. <!-- R-AD-18 ops@example.com -->",
                     "Brooks put it plainly [@brooks1975, /var/notes/brooks]."]:
        assert any("comment, link target or citation locator" in m for m in _items(run(_section(sentence)), "L11")), sentence


def test_a_comment_that_is_not_a_trace_or_index_tag_warns():
    warn = _items(run(_section("The count passed. <!-- note: ask the author -->")), "L06", "warn")
    assert any("neither a trace list nor an index tag" in m for m in warn)
    for ok in ["The count passed. <!-- R-AD-18 R-AD-24 -->", "The substrate lies beneath. <!-- spine --> <!-- Index: substrate -->"]:
        assert not any("neither a trace list" in m for m in _items(run(_section(ok)), "L06", "warn")), ok


def test_a_sentence_copied_from_the_spine_is_spine_exempt():
    from manuscript_lib import plain
    from verify_manuscript import DOCS, shingles

    spine = (DOCS / "02-spine.md").read_text()
    line = next(x for x in spine.splitlines() if "export_attempt_id" in x)
    copied = shingles(plain(line.lstrip("- ")).lower())
    assert copied and copied <= shingles(plain(spine).lower())


# From the Chapter 2 planner's risk list (records/ch02.plan.md, section 10, R-1, R-3, R-4, R-8).

def test_plain_keeps_snake_case_and_the_lab_tuple_passes_L14():
    from manuscript_lib import plain

    assert plain("the _export_attempt_id_ field and *emphasis*") == "the export_attempt_id field and emphasis"
    lab = ("> **The Lab (constructed).** Station 2. Order W-17's warning fires once per tuple of `export_attempt_id`, "
           "`deadline_revision` and `subscribed_recipient`. <!-- lab -->\n")
    msgs = _items(run(_section("A sentence.\n\n" + lab)), "L14")
    assert not any("tuple is named without" in m for m in msgs)


def test_section_budget_counts_tables_and_captions():
    table = ("Table: Table 2-9. A caption of several words for the count.\n\n| Stage | Product |\n|--------|---------|\n"
             "| Intent | The contract and its non-goals |\n| Planning | The plan with a check per step |\n")
    with_table = run(_section("A sentence that stands alone here.\n\n" + table))["stats"]["section_words"]["2.9"]
    without = run(_section("A sentence that stands alone here."))["stats"]["section_words"]["2.9"]
    assert with_table > without + 15


def test_cited_sources_are_scanned_for_what_notes_print(monkeypatch):
    import verify_manuscript as vm

    clean = _items(run(_section("The harness isolates each task. <!-- R-AD-03 --> [@admiralty-harness]")), "L11")
    assert not any("would print" in m for m in clean)
    fake = {"leaky": {"id": "leaky", "URL": "https://example.com/neverhuman/repo", "title": "t"}}
    monkeypatch.setattr(vm, "bibliography_entries", lambda: fake)
    leaky = _items(run(_section("A fact. <!-- R-AD-03 --> [@leaky]")), "L11")
    assert any("@leaky would print its account name in the URL field" in m for m in leaky)


def test_work_order_is_a_book_term_not_production_vocabulary():
    warn = _items(run(_section("Each work order names its contract.")), "L22", "warn")
    assert not any("production vocabulary" in m for m in warn)


def test_v4_three_digit_lineage():
    from verify_manuscript import known_ids
    assert "L-102" in known_ids()[0]


def test_v4_early_warning_is_a_closing_case_only():
    for n in (1, 21):
        verifier = Verifier(load_chapter(n), "", partial=True, only_section=None)
        from manuscript_lib import parse_blocks
        box = next(iter(parse_blocks("> **The Lab (constructed).** W-17 warns at 05:20.")))
        verifier.lab_facts(box, "W-17 warns at 05:20.")
        assert bool(verifier.checks["L14"].items) == (n == 1)


def test_pack_heading_boundaries():
    from evidence_pack import block_for, expand
    text = "## Chapter 10\nTen\n## Chapter 1\nOne\n### G-AD: Admiralty\nGroup"
    assert block_for(text, "## Chapter 1") == "## Chapter 1\nOne"
    assert block_for(text, "### G-AD").endswith("Group")
    assert not block_for("### L-68a\nVariant", "### L-68")
    assert expand("L-101 L-68b") == ["L-101", "L-68b"]
