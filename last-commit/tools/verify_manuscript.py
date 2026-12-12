#!/usr/bin/env python3
"""Run the scripted manuscript checks L01-L22 on assembled chapters (L21 and L22 extend the runbook's twenty).

The check IDs and rules are the source runbook's (tips/05-production-runbook.md,
section 8.1), kept in force by docs/08-production.md. Targets come from
docs/03-style.md and docs/04-format.md. Facts resolve against
docs/05-evidence-ledger.md, the spine, the experiments, the decisions, the
cards and evidence/ledger-additions.md.

    python3 tools/verify_manuscript.py --chapters 2,10          # whole chapters
    python3 tools/verify_manuscript.py --chapters 2 --partial   # while drafting
    python3 tools/verify_manuscript.py --chapters 2 --section 2.3

A chapter run writes records/chNN.checks.json. Exit status is 1 when any check
fails. A script cannot judge a claim's class or a month test; the seven
judgment checks belong to the verifier (docs/08-production.md).
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from check_conduct import ARCHIVE as RETIRED_ARCHIVE, JSONL as RETIRED_JSONL, RATE as COHORT_RATE, phrase_hit  # noqa: E402
from manuscript_lib import (
    BOX_NAMES,
    pack_is_stale,
    CARDS,
    CITE_RE,
    CLOSER_ANCHORS,
    CLOSERS,
    COMMENT_RE,
    DOCS,
    EVIDENCE,
    IMAGE_RE,
    MANUSCRIPT,
    RECORDS,
    ROOT,
    TOKEN_RE,
    Block,
    ChapterSpec,
    assemble_text,
    atom_paths,
    box_body,
    count_words,
    list_items,
    load_chapter,
    parse_blocks,
    plain,
    sentences,
    traces,
    words,
)

# --------------------------------------------------------------------------- word lists (docs/03-style.md)

HYPE = ["revolutionary", "game-changing", "unprecedented", "world-class", "cutting-edge", "magic", "magical",
        "superhuman", "the world's most"]
FILLER = ["very", "really", "quite", "simply", "just", "basically", "essentially", "actually", "clearly",
          "obviously", "of course", "it is important to note", "it is worth noting", "needless to say"]
SIGNPOST = ["in this section we will", "in this section, we will", "as mentioned earlier", "let's dive in",
            "let us dive in", "let's take a closer look", "in conclusion", "to summarize", "the key takeaway is",
            "in this chapter we will", "in this chapter, we will"]
ABSOLUTES = re.compile(r"\b(prove[sdn]?|proving|solve[sd]?|solving|guarantee[sd]?|guaranteeing|eliminate[sd]?|eliminating)\b", re.I)
TENX_ADJ = re.compile(r"\b10x\b(?=\s+[a-z])", re.I)

PROTECTED = ["100% parity", "drop-in replacement", "100% Rust", "half the power", "50% power", "world's most", "97% of"]
NEAR_97 = re.compile(r"\b9[6-8](?:\.\d+)?\s?(?:%|percent\b|per\s+cent\b|&#37;|&percnt;)|\bninety-(?:six|seven|eight)\s+(?:percent|per\s+cent)\b", re.I)
NEAR_97_ALLOWED = {10: {"sec-10-6"}}

MODEL_NAMES = re.compile(
    r"\b(GPT[-\s]?\d[\w.]*|gpt-[\w.-]+|ChatGPT|Claude|Opus|Sonnet|Haiku|Gemini|Llama|Luna|Sol|Codex|Grok|Qwen|"
    r"DeepSeek|Mistral|Mixtral|o3|o4-mini|Copilot)\b"
)
MODEL_NAMES_ANY_CASE = re.compile(r"\b(gpt-?\d[\w.]*|chatgpt|claude|gemini|grok|qwen|deepseek|mixtral|llama-?\d[\w.]*)\b", re.I)
HOSTS = re.compile(r"\b(localhost|[\w-]+\.(?:local|internal|lan|corp|home|intra))\b", re.I)
IPS = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
PATHS = re.compile(r"(?:(?<![\w.])/(?:home|Users|tmp|var|etc|opt|root|mnt|srv)/|~/|\b[A-Z]:\\)")
EMAILS = re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}")
ACCOUNTS = re.compile(r"\b(neverhuman)\b")
PUBLIC_STACK_URLS = re.compile(r"https://github\.com/neverhuman/(?:jankurai|jeryu|admiralty)(?:/[^\s)\"'>]*)?")
CODE_NAMES = re.compile(r"\b(jeryu-forge|jankurai-audit)\b", re.I)


def private_terms() -> list[tuple[re.Pattern[str], str]]:
    """Host, account and project names that must never be printed, kept outside the repository.

    One term per line in the file named by LC_PRIVATE_TERMS, or in
    ~/.config/last-commit/private-terms.txt: a regular expression, a tab, and a label.
    The repository is public, so the names themselves are not committed.
    """
    import os

    path = Path(os.environ.get("LC_PRIVATE_TERMS", Path.home() / ".config" / "last-commit" / "private-terms.txt"))
    out: list[tuple[re.Pattern[str], str]] = []
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                rx, _, label = line.partition("\t")
                # Identifiers in paths and log labels often join words with underscores.
                # Keep letters and digits as word characters while treating "_" as a separator.
                bounded = rf"(?<![^\W_])({rx.strip()})(?![^\W_])"
                out.append((re.compile(bounded, re.I), label.strip() or "private name"))
    return out


PRIVATE = private_terms()
DOMAINS = re.compile(r"\b[\w-]+\.(?:ai|io|com|org|net|dev)\b")

NAMED_SYSTEMS = re.compile(r"\b(Jankurai|Admiralty|Jeryu|DOPE|Isosyll|JSR|XSR|ISR|EurekaZero|Eureka Machine)\b")
EXEMPT_NUMBERS = [
    r"\bChapters?\s+\d+(?:\s*(?:,|and|to|through|–|-)\s*\d+)*",
    r"\b[Ss]ections?\s+\d+(?:\.\d+)+(?:\s*(?:,|and|to|through|–|-)\s*\d+(?:\.\d+)+)*",
    r"\b(?:Figure|Table)\s+\d+-\d+",
    r"\bR-[A-Z]{2}-\d+\b",
    r"\b(?:GAP|LAB|T|E|A|B|C|D|S|X|M|L|P)-\d+[a-z]?\b",
    r"\bW-17\b",
    r"\bP[1-9]\b",
    r"\bprinciples?\s+\d+(?:\s*(?:,|and|to)\s*\d+)*",
    r"\bsec-[\d-]+",
    r"\bPart\s+[IV]+\b",
]
EXEMPT_NUM_RE = re.compile("|".join(EXEMPT_NUMBERS))
SPECIAL_TRACES = {"spine", "lab", "illustrative"}

LAB_TIMES = {"05:58", "06:07", "06:00", "09:40", "09:58", "10:00", "10:07", "05:52"}
LAB_TUPLE = {"export_attempt_id", "deadline_revision", "subscribed_recipient"}

BOX_LIMITS = {"lab": 250, "engine": 220, "thesis": 150, "numbers": 150, "failure": 150, "advice": 120,
              "floor": 120, "asset": 60, "tryit": 100}
MINOR = {"a", "an", "the", "and", "but", "or", "nor", "for", "so", "yet", "as", "at", "by", "in", "of", "off",
         "on", "per", "to", "up", "via", "vs", "with", "from", "into", "onto", "over", "than", "if"}

# Quantities written in words (red-team probe, December 11, 2026: all of these passed L07 to L09).
_TENS = r"(?:twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:-(?:one|two|three|four|five|six|seven|eight|nine))?"
_TEENS = r"(?:eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen)"
_SMALL = r"(?:two|three|four|five|six|seven|eight|nine|ten)"
PCT_WORD_RE = re.compile(r"\b(?:" + _TENS + "|" + _TEENS + "|" + _SMALL + r"|one hundred|a hundred)\s+(?:percent|per cent)\b", re.I)
UNQUANTIFIED_RE = re.compile(
    r"\b(?:nearly|almost|virtually|practically)\s+(?:all|every|none)\b|\bthe\s+(?:vast\s+|overwhelming\s+|great\s+)?majority\s+of\b"
    r"|\ba\s+handful\s+of\b|\bmost\s+of\s+the\s+(?:tasks|time|runs|failures|work|changes|orders)\b", re.I)
MULT_WORD_RE = re.compile(
    r"\b(?:twice|half|thrice)\s+as\b|\b(?:doubl|tripl|quadrupl|halv)(?:e|ed|es|ing)\b"
    r"|\b(?:" + _SMALL + r"|a\s+hundred|a\s+thousand|hundreds\s+of|thousands\s+of)\s+times\s+(?:as|more|less|faster|slower|cheaper"
    r"|better|worse|larger|smaller|fewer|higher|lower|bigger)\b|\borders?\s+of\s+magnitude\b", re.I)
# A spelled quantity that reads as a measurement needs a trace like a digit does. Small structural counts
# ("six stages", "two histories") do not; eleven and above, "five of the seven", and "seven tasks" do.
MEASURED_NOUNS = (r"(?:tasks?|rows?|labels?|runs?|orders?|days?|hours?|minutes?|seconds?|weeks?|months?|years?|nights?|projects?"
                  r"|agents?|workers?|tokens?|events?|snapshots?|failures?|passes|attempts?|leaves|changes?|releases?|incidents?)")
SPELLED_MEASURE_RE = re.compile(
    r"\b(?:" + _TENS + "|" + _TEENS + r"|hundreds?|thousands?|millions?)\b"
    r"|\b" + _SMALL + r"\s+of\s+(?:the\s+|those\s+|these\s+)?(?:other\s+|remaining\s+)?(?:" + _SMALL + r"|\d[\d,]*)\b"
    r"|\b" + _SMALL + r"\s+" + MEASURED_NOUNS + r"\b(?!\s*:|\s+(?:follow|matter|apply|recur|stand\s+out)\b)", re.I)

# Vibe patterns (L22). Fails are the kinds that invent: an attribution, a person or a quotation with no source.
WEASEL_RE = re.compile(
    r"\b(?:studies|research|surveys?|data|evidence)\s+(?:shows?|suggests?|finds|found|has\s+shown|indicates?|proves?)\b"
    r"|\bexperts?\s+(?:agree|say|believe|warn|recommend)\b|\bit\s+is\s+(?:widely|well|commonly|generally|often)\s+"
    r"(?:known|accepted|believed|understood|said|agreed)\b|\b(?:many|some)\s+(?:argue|believe|say|claim|feel)\b"
    r"|\baccording\s+to\s+(?:some|many|experts|most)\b", re.I)
PERSONA_RE = re.compile(
    r"\bnamed\s+[A-Z][a-z]+\b|\b(?:Meet|Picture|Imagine|Consider)\s+(?!(?:The|This|That|These|Those|A|An|Chapter|Figure|Table|Part|"
    r"Section|Intent|Planning|Execution|Verification|Integration|Operation|Learning|Admiralty|Jeryu|Jankurai)\b)[A-Z][a-z]+\b(?!['’]s)"
    r"|\b[A-Z][a-z]+,\s+an?\s+(?:senior\s+|junior\s+|staff\s+|principal\s+|lead\s+|new\s+|young\s+)?(?:software\s+)?"
    r"(?:engineer|developer|manager|architect|designer|analyst|founder|CTO|PM|tester|programmer)\b")
GENERALIZATION_RE = re.compile(
    r"\b(?:most|many|all|every|few)\s+(?:teams?|developers?|engineers?|companies|organizations|programmers?|people|users"
    r"|leaders|managers|practitioners)\b|\b(?:developers|engineers|teams|people|users|managers)\s+(?:often|usually|always"
    r"|rarely|tend\s+to)\b|\beveryone\s+(?:knows|agrees|has|who\s+has|wants|uses)\b"
    r"|\bnobody\s+(?:knows|wants|likes|reads|uses|cares|believes|disputes)\b", re.I)
SCENE_DETAIL_RE = re.compile(
    r"\b(?:last|this|one)\s+(?:spring|summer|fall|autumn|winter|quarter)\b|\ba\s+(?:fintech|startup|payments|e-commerce"
    r"|healthcare|insurance|retail|logistics|SaaS|Fortune\s+500)\s+(?:team|company|startup|firm|client)\b", re.I)
VAGUE_TIME_RE = re.compile(
    r"\bin\s+recent\s+years\b|\bthese\s+days\b|\bnowadays\b|\bin\s+today['’]s\b|\btoday['’]s\s+(?:developers|teams|world|engineers)\b"
    r"|\bthe\s+modern\s+(?:developer|team|world|engineer)\b|\bfast-paced\s+world\b", re.I)
RECAP_RE = re.compile(
    r"\bas\s+we(?:['’]ve|\s+have)?\s+(?:seen|saw|discussed|noted|learned)\b|\bas\s+discussed\b|\bnow\s+that\s+we(?:['’]ve|\s+have)\b"
    r"|\blet['’]s\s+(?:turn|explore|look|examine|unpack)\b|\bwe['’]ll\s+explore\b|\bthis\s+chapter\s+covers\b|\bto\s+recap\b"
    r"|\bto\s+sum\s+up\b|\bin\s+summary\b", re.I)
MACHINE_PROSE_RE = re.compile(
    r"\bdelve[sd]?\b|\btapestry\b|\btestament\s+to\b|\bin\s+the\s+realm\s+of\b|\bever-evolving\b|\bplays?\s+an?\s+(?:crucial|pivotal"
    r"|vital|key)\s+role\b|\bnavigat(?:e|ing)\s+the\s+complexit(?:y|ies)\b|\ba\s+myriad\s+of\b|\bunlock(?:s|ing)?\s+(?:the\s+|its\s+"
    r"|their\s+)?(?:full\s+)?potential\b|\bempower(?:s|ed|ing)?\b|\bseamless(?:ly)?\b|\bgame[-\s]changer\b|\bparadigm\s+shift\b"
    r"|\bsupercharge[sd]?\b|\bembark\b|\bunderscores?\b|\bshowcas(?:e|es|ed|ing)\b|\bmultifaceted\b|\bholistic\b"
    r"|\bat\s+the\s+end\s+of\s+the\s+day\b|\bin\s+a\s+world\s+where\b", re.I)
NOT_X_BUT_Y_RE = re.compile(
    r"\bit['’]?s\s+not\s+(?:about|just|merely|only)\b[^.;]{1,80}[;,.]\s*it['’]?s\b|\bnot\s+(?:just|merely|only)\s+[^,.;]{1,60},\s+but\b", re.I)
# What a trace comment may hold: IDs (R-AD-18, T-04, GAP-01, S-29) and the three special traces, nothing else.
TRACE_LIST_RE = re.compile(r"(?:(?:[A-Z][A-Z0-9-]*\d[a-z]?|spine|lab|illustrative)[,\s]*)+")
META_BLEED_RE = re.compile(
    r"\bthe\s+spine\b|\bat\s+the\s+pin\b|\bthe\s+evidence\s+ledger\b|\bdagger(?:ed)?\b"
    r"|\bChapter\s+\d+\s+owns\b|\bthe\s+brief\b|\bevidence\s+pack\b|\bteaching\s+draft\b"
    r"|\bhome\s+chapter\b|\bR-[A-Z]{2}-\d{2}\b", re.I)
SEE_FIGURE_RE = re.compile(r"^(?:See|As)\s+Figure\s+\d+-\d+\b", re.M)
HEDGE_STACK_RE = re.compile(r"\b(?:may|might|could)\s+(?:potentially|possibly|perhaps|conceivably)\b", re.I)
# A quotation is attributed when a speech verb sits next to it or the sentence names a speaker for it.
_SPEECH = (r"(?:said|says|told\s+\w+|tells\s+\w+|wrote|writes|asked|asks|recalled|recalls|argued|argues|warned|warns"
           r"|explained|explains|insisted|insists|quipped|joked|likes\s+to\s+say|once\s+said)")
ATTRIB_BEFORE_RE = re.compile(r"(?P<subj>(?:\S+\s+){0,3})" + _SPEECH + r"\s*[,:]?\s*(?:that\s+)?$", re.I)
ATTRIB_AFTER_RE = re.compile(r"^\s*[,.]?\s*(?:[A-Za-z’']+\s+){0,3}?" + _SPEECH + r"\b", re.I)
ATTRIB_ANY_RE = re.compile(r"\bas\s+(?:\S+\s+){1,4}put\s+it\b|\baccording\s+to\b|\bin\s+the\s+words\s+of\b", re.I)
# The book quoting its own parts (a section, the Lab, the contract) is a cross-reference, not a source.
INTERNAL_SUBJECT_RE = re.compile(
    r"\b(?:section|chapter|part|appendix|the\s+lab|the\s+contract|the\s+spine|the\s+plan|the\s+brief|the\s+card"
    r"|the\s+outline|this\s+book|the\s+book|this\s+chapter|the\s+glossary)\b", re.I)
CONDITIONAL_RE = re.compile(r"\b(?:if|when|whether|unless|until|once)\b[^.;:]*$", re.I)


def attributed(p: str, m: re.Match) -> bool:
    """True when the quotation in match m is put in someone's mouth rather than mentioned."""
    before = ATTRIB_BEFORE_RE.search(p[: m.start()])
    if before and not INTERNAL_SUBJECT_RE.search(before.group("subj")):
        return True
    return bool(ATTRIB_AFTER_RE.search(p[m.end() :]) or ATTRIB_ANY_RE.search(p))

COUNT_RE = re.compile(
    r"\b\d[\d,]*\s+(?:of|out of)\s+(?:the\s+|all\s+|its\s+|those\s+)?\d[\d,]*\b|\b\d+\s*/\s*\d+\b"
    r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten)\s+of\s+(?:the\s+|those\s+)?(?:\d[\d,]*|seven|ten)\b",
    re.I,
)
PCT_RE = re.compile(r"\b\d+(?:\.\d+)?\s?%|\b\d+(?:\.\d+)?\s+percent\b")
PCT_EXEMPT = re.compile(r"\b9[059]\s?%\s+(?:confidence\s+)?interval|\b9[059]\s?%\s+(?:Wilson\s+)?(?:confidence\s+)?interval"
                        r"|\b50\s?(?:%|percent)\s+time\s+horizons?\b", re.I)
MULT_RE = re.compile(
    r"\b\d[\d,]*(?:\.\d+)?\s?(?:x|×)(?=\W|$)|\b\d+(?:\.\d+)?\s+times\b|\b(?:two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million)fold\b"
    r"|\b\w+-fold\b|\b1Mx\b",
    re.I,
)
QUOTE_RE = re.compile(r"[“\"]([^”\"]{2,400})[”\"]")
BLOCK_QUOTE_RE = re.compile(r"[“\"]([^”\"]{2,})[”\"]")  # no length cap: a long quotation is the one to catch
CODE_SPAN_RE = re.compile(r"``[^\n]*?``|`[^`\n]*`")

# --------------------------------------------------------------------------- known IDs


def known_ids() -> tuple[set[str], set[str]]:
    """Every ID a trace may cite, and the subset carried with a dagger (not re-read)."""
    ids: set[str] = set()
    dagger: set[str] = set()
    idpat = re.compile(r"\b((?:R-[A-Z]{2}|GAP|LAB|[TEABCDSXMLG])-\d{1,2}[a-z]?|G-[A-Z]{2})\b")
    for p in [DOCS / "05-evidence-ledger.md", DOCS / "02-spine.md", DOCS / "07-experiments.md", DOCS / "10-decisions.md",
              EVIDENCE / "ledger-additions.md"]:
        if not p.exists():
            continue
        text = p.read_text()
        ids.update(idpat.findall(text))
        for m in re.finditer(r"^\|\s*\*{0,2}((?:R-[A-Z]{2}|[A-Z])-\d{2}[a-z]?)\*{0,2}\s*†", text, re.M):
            dagger.add(m.group(1))
        for m in re.finditer(r"not assigned:\s*([A-Z]-\d{2}(?:,\s*[A-Z]-\d{2})*)", text):
            ids.difference_update(re.findall(r"[A-Z]-\d{2}", m.group(1)))
    for p in CARDS.glob("*.md"):
        m = re.search(r"^id:\s*(\S+)", p.read_text(), re.M)
        if m:
            ids.add(m.group(1))
    return ids, dagger


def superseded() -> dict[str, str]:
    """Ledger additions the ledger has absorbed: ID -> the ID to cite instead ("" if the row names none)."""
    p = EVIDENCE / "ledger-additions.md"
    out: dict[str, str] = {}
    if p.exists():
        for line in p.read_text().splitlines():
            m = re.match(r"^\|\s*\**(L-\d{2})\**\s*[✓]?\s*\|\s*Superseded", line)
            if m:
                cite = re.search(r"Cite (\S+?),? not this row", line)
                out[m.group(1)] = cite.group(1) if cite else ""
    return out


def reverified() -> dict[str, str]:
    """ID -> status from evidence/reverification.md (first two table cells)."""
    out: dict[str, str] = {}
    p = EVIDENCE / "reverification.md"
    if not p.exists():
        return out
    for m in re.finditer(r"^\|\s*\**((?:R-[A-Z]{2}|[A-Z])-\d{2}[a-z]?)\**\s*\|\s*([^|]+?)\s*\|", p.read_text(), re.M):
        out[m.group(1)] = m.group(2).strip().lower()
    return out


def bibliography_entries() -> dict[str, dict]:
    """Every CSL entry under evidence/, by key."""
    out: dict[str, dict] = {}
    for p in sorted(EVIDENCE.glob("references*.yaml")):
        for r in (yaml.safe_load(p.read_text()) or {}).get("references", []):
            out[str(r["id"])] = r
    return out


def bibliography_keys() -> set[str]:
    """Keys from every CSL file under evidence/ (references.yaml and its supplements)."""
    keys: set[str] = set()
    for p in sorted(EVIDENCE.glob("references*.yaml")):
        data = yaml.safe_load(p.read_text()) or {}
        keys |= {str(r["id"]) for r in data.get("references", [])}
    return keys


# --------------------------------------------------------------------------- results


@dataclass
class Check:
    id: str
    name: str
    status: str = "pass"
    items: list[dict] = field(default_factory=list)

    def fail(self, where: str, msg: str, text: str = "") -> None:
        self.status = "fail"
        self.items.append({"level": "fail", "where": where, "msg": redact_report(msg), "text": redact_report(text)[:240]})

    def warn(self, where: str, msg: str, text: str = "") -> None:
        if self.status == "pass":
            self.status = "warn"
        self.items.append({"level": "warn", "where": where, "msg": redact_report(msg), "text": redact_report(text)[:240]})


def redact(s: str) -> str:
    """Replace every private name with its label. Reports land in records/, which is public;
    the line number in `where` is enough to find the name locally."""
    for rx, label in PRIVATE:
        s = rx.sub(f"[{label}]", s)
    return s


REPORT_MASKS = [(EMAILS, "[email]"), (IPS, "[ip]"), (HOSTS, "[host]"), (ACCOUNTS, "[account]"), (CODE_NAMES, "[code name]")]


def redact_report(s: str) -> str:
    """For checks.json and the console: private names, plus whatever L11 found (hosts, addresses, paths,
    accounts, code names). L11 says what kind of thing it found; the line number says where."""
    s = redact(s)
    for rx, label in REPORT_MASKS:
        s = rx.sub(label, s)
    return PATHS.sub("[path]/", s)


NAMES = {
    "L01": "Length", "L02": "Structure", "L03": "Section budgets", "L04": "Style measures", "L05": "Banned words",
    "L06": "Mechanics", "L07": "Bare percentages", "L08": "Multipliers", "L09": "Traces", "L10": "Ledger",
    "L11": "Sanitization", "L12": "Protected phrases", "L13": "Boxes", "L14": "Lab facts", "L15": "Figures",
    "L16": "Closers", "L17": "References", "L18": "Headings", "L19": "Quotations", "L20": "Repetition",
    # Beyond the runbook's twenty: a traced sentence whose numbers are not in its own source text.
    "L21": "Trace agreement",
    # Prose that sounds sourced or specific without being either (red-team probe, December 11, 2026).
    "L22": "Vibe patterns",
}


NUMBER_WORDS = {
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
    "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100, "thousand": 1000, "million": 1000000,
}
UNIT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9}
NUMBER_WORD_RE = re.compile(
    r"\b(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)(?:-(one|two|three|four|five|six|seven|eight|nine))?\b"
    r"|\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen"
    r"|eighteen|nineteen|hundred|thousand|million)\b"
)
LABEL_RE = re.compile(r"\b[A-Z]{1,2}\d{1,3}\b")  # P1, L21, H100: labels and line numbers, not quantities


def number_values(text: str, words_too: bool = True, one_and_zero: bool = False) -> set[float]:
    """The quantities a text states, in digits or words. "1,126" is 1126; "05:00Z" is 5 and 0."""
    t = LABEL_RE.sub(" ", EXEMPT_NUM_RE.sub(" ", text))
    out: set[float] = set()
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", t):
        tok = m.group(0).rstrip(",")
        parts = [tok.replace(",", "")] if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", tok) else tok.split(",")
        out |= {round(float(x), 4) for x in parts if x}
    if words_too:
        low = t.lower()
        for m in NUMBER_WORD_RE.finditer(low):
            if m.group(1):
                out.add(float(NUMBER_WORDS[m.group(1)] + (UNIT_WORDS[m.group(2)] if m.group(2) else 0)))
            else:
                out.add(float(NUMBER_WORDS[m.group(3)]))
        if one_and_zero:
            if re.search(r"\bone\b", low):
                out.add(1.0)
            if re.search(r"\bzero\b", low):
                out.add(0.0)
    return out


def load_pack_blocks(ch: ChapterSpec) -> dict[str, str] | None:
    """Per-ID source text from the chapter's evidence pack: the entry, the entries a scene rests on,
    ledger-addition rows, and the section 9 sentences that name the ID. None if there is no pack."""
    p = RECORDS / f"{ch.tag}.evidence.md"
    if not p.exists():
        return None
    text = p.read_text()
    blocks: dict[str, str] = {}
    for m in re.finditer(r"^### (\S+)\n(.*?)(?=^### |^## |\Z)", text, re.S | re.M):
        blocks[m.group(1)] = m.group(2)
    for line in text.splitlines():
        m = re.match(r"^\|\s*\**(L-\d{2})\b", line)
        if m:
            blocks[m.group(1)] = blocks.get(m.group(1), "") + "\n" + line
    sec9 = re.search(r"^## Ledger section 9.*?(?=^## |\Z)", text, re.S | re.M)
    if sec9:
        for line in sec9.group(0).splitlines():
            if line.startswith("|"):
                for i in set(re.findall(r"\b((?:R-[A-Z]{2}|[A-Z]{1,3})-\d{1,2}[a-z]?)\b", line)):
                    blocks[i] = blocks.get(i, "") + "\n" + line
    for k, v in list(blocks.items()):
        for base in re.findall(r"This scene rests on (\S+?)\.", v):
            blocks[k] = blocks[k] + "\n" + blocks.get(base, "")
    return blocks


def spine_theses() -> dict[str, str]:
    """T-nn -> the thesis as docs/02-spine.md states it (the second cell of its row)."""
    out: dict[str, str] = {}
    for m in re.finditer(r"^\|\s*\*\*(T-\d{2})\*\*\s*\|\s*([^|]+?)\s*\|", (DOCS / "02-spine.md").read_text(), re.M):
        out[m.group(1)] = m.group(2)
    return out


def norm_thesis(t: str) -> str:
    t = re.sub(r"\s+", " ", t).strip().rstrip(".").replace("’", "'")
    return t[:1].lower() + t[1:]


def where(b: Block) -> str:
    loc = b.subsection or b.section or "opening"
    return f"{loc} (line {b.line})"


def in_resources(b: Block) -> bool:
    """The Additional Resources closer ({#sec-N-resources}) is a list of sources, not running text."""
    return b.section.endswith("-resources")


def is_running(b: Block) -> bool:
    return b.kind in ("para", "list") and not in_resources(b)


def unit_texts(b: Block) -> list[str]:
    if b.kind == "list":
        return list_items(b.text)
    if b.kind == "box":
        return [box_body(b.text)]
    return [b.text]


def strip_quotes(text: str) -> str:
    return QUOTE_RE.sub(" ", text)


# --------------------------------------------------------------------------- the checks


class Verifier:
    def __init__(self, ch: ChapterSpec, text: str, partial: bool, only_section: str | None):
        self.ch = ch
        self.text = text
        self.partial = partial
        self.only = "sec-" + only_section.replace(".", "-") if only_section else None
        self.all_blocks = parse_blocks(text)
        if self.only:
            self.blocks = [b for b in self.all_blocks if b.section == self.only]
        else:
            self.blocks = self.all_blocks
        self.checks = {k: Check(k, v) for k, v in NAMES.items()}
        self.ids, self.dagger = known_ids()
        self.rever = reverified()
        self.superseded = superseded()
        self.theses = spine_theses()
        self.bib = bibliography_keys()
        self.pack = load_pack_blocks(ch)
        gov = [DOCS / "02-spine.md", RECORDS / f"{ch.tag}.evidence.md"]
        self.governing_text = re.sub(r"\s+", " ", " ".join(x.read_text() for x in gov if x.exists())).lower()
        self.stats: dict = {}
        self.tokens: list[dict] = []
        self.section_words: dict[str, int] = {}

    # ----------------------------------------------------------------- helpers

    def structural(self, check: str, where_: str, msg: str, text: str = "") -> None:
        """A failure that is expected while a chapter is still being drafted."""
        if self.partial:
            self.checks[check].warn(where_, msg + " (partial draft)", text)
        else:
            self.checks[check].fail(where_, msg, text)

    def sentences_of(self, blocks: list[Block], boxes: bool = False) -> list[tuple[Block, str]]:
        out = []
        for b in blocks:
            if b.kind in ("para", "list") or (boxes and b.kind == "box"):
                for unit in unit_texts(b):
                    for s in sentences(unit):
                        out.append((b, s))
        return out

    # ----------------------------------------------------------------- L01 L02 L03

    def length_structure(self) -> None:
        total = sum(count_words(b.text if b.kind != "box" else b.text) for b in self.all_blocks
                    if b.kind not in ("comment", "footnote", "code") and not (b.kind == "heading" and b.level == 1))
        self.stats["words"] = total
        c = self.checks["L01"]
        if total > self.ch.ceiling:
            c.fail("chapter", f"{total} words, over the ceiling of {self.ch.ceiling}")
        elif total < 0.8 * self.ch.ceiling:
            c.warn("chapter", f"{total} words, under 80% of the ceiling of {self.ch.ceiling}")
        c.items.append({"level": "info", "where": "chapter", "msg": f"{total} of {self.ch.ceiling} words"})

        # L02: top-level H2 sections in order, with anchors.
        # v3 editorial standard collapses thin H3 micro-subsections into deep multi-paragraph sections,
        # so missing legacy H3 outline headings are permitted while H2 order/anchors remain enforced.
        c = self.checks["L02"]
        heads = [b for b in self.all_blocks if b.kind == "heading" and b.level in (2, 3)]
        anchors = [b.anchor for b in heads]
        expected: list[tuple[str, str]] = []
        for s in self.ch.sections:
            if self.only and s.anchor != self.only:
                continue
            expected.append((s.anchor, s.title))
        pos = -1
        for anchor, title in expected:
            if anchor not in anchors:
                self.structural("L02", anchor, f"missing heading with anchor {{#{anchor}}}: {title}")
                continue
            i = anchors.index(anchor)
            if i < pos:
                c.fail(anchor, f"out of order: {title}")
            pos = max(pos, i)
            got = heads[i].text
            a = set(re.findall(r"[a-z0-9]+", got.lower()))
            e = set(re.findall(r"[a-z0-9]+", title.lower()))
            if e and len(a & e) / len(e) < 0.6:
                c.warn(anchor, f"heading '{got}' strays from the brief's '{title}'")
        opening = [b for b in self.all_blocks if not b.section and b.kind == "para"]
        if not opening:
            self.structural("L02", "opening", "no opening before the first section")
        for b in heads:
            if b.level == 2 and b.anchor and not (b.anchor in {e[0] for e in expected} or b.anchor.startswith(f"sec-{self.ch.number}-")
                                                  or b.anchor.split("-")[-1] in CLOSER_ANCHORS):
                c.warn(where(b), f"A-head with an anchor the brief does not have: {b.anchor}")

        # L03: section budgets within 20%. Tables and captions spend their section's budget, as the chapter
        # ceiling counts them (docs/04-format.md); boxes have their own limits and are excluded.
        c = self.checks["L03"]
        moved = {}
        bp = RECORDS / f"{self.ch.tag}.budgets.json"
        if bp.exists():
            moved = json.loads(bp.read_text())
        for s in self.ch.sections:
            budget = int(moved.get(s.number, s.words))
            n = sum(count_words(b.text) for b in self.all_blocks
                    if b.section == s.anchor and b.kind in ("para", "list", "heading", "table", "caption"))
            self.section_words[s.number] = n
            if not n:
                continue
            if n > budget * 1.2:
                c.fail(s.anchor, f"{n} words against a budget of {budget} (over 20%)")
            elif n < budget * 0.8:
                c.warn(s.anchor, f"{n} words against a budget of {budget} (under 80%)")
        self.stats["section_words"] = self.section_words

    # ----------------------------------------------------------------- L04 style measures

    def style(self) -> None:
        c = self.checks["L04"]
        run_blocks = [b for b in self.blocks if is_running(b)]
        sents = [s for _, s in self.sentences_of(run_blocks)]
        lens = [len(words(s)) for s in sents]
        body_words = sum(count_words(b.text) for b in run_blocks)
        paras = [count_words(b.text) for b in self.blocks if b.kind == "para" and not in_resources(b)]
        para_sents = [len(sentences(b.text)) for b in self.blocks if b.kind == "para" and not in_resources(b)]
        if not lens or body_words < 50:
            return
        text_nobox = " ".join(strip_quotes(plain(b.text)) for b in run_blocks)
        you = len(re.findall(r"\b(?:you|your|yours|yourself|you'll|you're|you've|you'd)\b", text_nobox, re.I))
        i_count = len(re.findall(r"\bI(?:'m|'ve|'d|'ll)?\b", re.sub(r"\bPart I\b", "", text_nobox)))
        we = len(re.findall(r"\b(?:we|our|us|we'll|we're)\b", text_nobox, re.I))
        q = sum(1 for s in sents if plain(s).rstrip(" *_\"”’)").endswith("?"))
        heads = sum(1 for b in self.blocks if b.kind == "heading" and b.level in (2, 3, 4))
        st = {
            "sentences": len(lens),
            "mean_sentence": round(statistics.mean(lens), 1),
            "short_share": round(100 * sum(1 for n in lens if n <= 12) / len(lens), 1),
            "long_share": round(100 * sum(1 for n in lens if n >= 30) / len(lens), 1),
            "median_paragraph": statistics.median(paras) if paras else 0,
            "median_paragraph_sentences": statistics.median(para_sents) if para_sents else 0,
            "you_per_1000": round(1000 * you / body_words, 1),
            "i_per_1000": round(1000 * i_count / body_words, 1),
            "we_per_1000": round(1000 * we / body_words, 1),
            "question_share": round(100 * q / len(lens), 1),
            "words_per_heading": round(body_words / heads) if heads else None,
            "running_words": body_words,
            "semicolons": text_nobox.count(";"),
        }
        self.stats["style"] = st
        targets = [
            ("mean_sentence", 17, 21), ("short_share", 22, 32), ("long_share", 0, 12), ("median_paragraph", 60, 110),
            ("you_per_1000", 6, 11), ("i_per_1000", 1, 4), ("question_share", 0, 6), ("words_per_heading", 200, 450),
        ]
        for key, lo, hi in targets:
            v = st[key]
            if v is None:
                continue
            if not lo <= v <= hi:
                msg = f"{key} = {v}, target {lo} to {hi}"
                hard = key in ("mean_sentence", "long_share", "question_share") and not self.only
                (c.fail if hard and (v < lo * 0.9 or v > hi * 1.1) else c.warn)("chapter" if not self.only else self.only, msg)
        if st["semicolons"] > max(3, body_words // 1000):
            c.warn("chapter", f"{st['semicolons']} semicolons; use a period where one works")
        # Cross-references: 2 to 5 per chapter, each naming the chapter.
        xrefs = [int(n) for n in re.findall(r"\bChapters?\s+(\d+)", text_nobox) if int(n) != self.ch.number]
        st["cross_references"] = len(xrefs)
        if not self.only and not 2 <= len(xrefs) <= 5:
            c.warn("chapter", f"{len(xrefs)} cross-references in running text, target 2 to 5")

    # ----------------------------------------------------------------- L05 L06 banned words, mechanics

    def words_and_mechanics(self) -> None:
        c5, c6 = self.checks["L05"], self.checks["L06"]
        for b in self.blocks:
            if b.kind not in ("para", "list", "box", "caption", "table", "heading"):
                continue
            raw = CODE_SPAN_RE.sub(" ", COMMENT_RE.sub(" ", b.text))  # inline code is not prose
            text = strip_quotes(plain(raw))
            low = text.lower()
            for w in HYPE + FILLER + SIGNPOST:
                if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low):
                    c5.fail(where(b), f"banned: '{w}'", text)
            if TENX_ADJ.search(text):
                c5.fail(where(b), "banned: '10x' as an adjective", text)
            for m in ABSOLUTES.finditer(text):
                c5.warn(where(b), f"'{m.group(0)}' is not used about any system; confirm the subject", text)
            if "—" in raw or re.search(r"(?<!-)---(?!-)", raw) or " -- " in raw:
                c6.fail(where(b), "em dash", text)
            body = re.sub(r"!\[", "[", raw)
            if "!" in re.sub(r"<!--.*?-->", "", body):
                c6.fail(where(b), "exclamation mark", text)
            if "…" in raw or re.search(r"(?<!\.)\.\.\.(?!\.)", raw):
                c6.fail(where(b), "ellipsis", text)

    # ----------------------------------------------------------------- L07 L08 percentages and multipliers

    def numbers(self) -> None:
        c7, c8 = self.checks["L07"], self.checks["L08"]
        for b in self.blocks:
            if b.kind == "table":
                for row in b.text.split("\n"):
                    if PCT_RE.search(row) and not COUNT_RE.search(row) and not re.match(r"^\|[\s:|-]+\|?$", row):
                        c7.warn(where(b), "percentage in a table row with no count in the row", row)
                continue
            if b.kind not in ("para", "list", "box", "caption"):
                continue
            for unit in unit_texts(b):
                ss = sentences(unit)
                for k, s in enumerate(ss):
                    p = strip_quotes(plain(s))
                    for m in PCT_RE.finditer(p):
                        span = p[max(0, m.start() - 30) : m.end() + 30]
                        if PCT_EXEMPT.search(span):
                            continue
                        window = " ".join(plain(x) for x in ss[max(0, k - 1) : k + 2])
                        if not COUNT_RE.search(window):
                            c7.fail(where(b), f"bare percentage '{m.group(0)}' with no count in this or the next sentence", s)
                    for m in MULT_RE.finditer(p):
                        c8.warn(where(b), f"multiplier '{m.group(0)}': state numerator, denominator, baseline, window, judge", s)
                    for m in MULT_WORD_RE.finditer(p):
                        c8.warn(where(b), f"multiplier in words '{m.group(0)}': state numerator, denominator, baseline, window, judge", s)
                    for m in PCT_WORD_RE.finditer(p):
                        if PCT_EXEMPT.search(p[max(0, m.start() - 30) : m.end() + 30]):
                            continue
                        window = " ".join(plain(x) for x in ss[max(0, k - 1) : k + 2])
                        if not COUNT_RE.search(window):
                            c7.fail(where(b), f"bare percentage in words '{m.group(0)}' with no count in this or the next sentence", s)
                    for m in UNQUANTIFIED_RE.finditer(p):
                        c7.warn(where(b), f"unquantified rate '{m.group(0)}': give the count and denominator, or narrow", s)

    # ----------------------------------------------------------------- L09 L10 traces and ledger

    def trace_checks(self) -> None:
        c9, c10, c21 = self.checks["L09"], self.checks["L10"], self.checks["L21"]
        stale = pack_is_stale(self.ch)
        if stale is not False:
            reason = "missing" if stale is None else "stale"
            msg = f"records/{self.ch.tag}.evidence.md is {reason}; run tools/evidence_pack.py"
            (c10.warn if self.partial else c10.fail)("chapter", msg)
        reverified_ok = {k for k, v in self.rever.items() if v.startswith("confirmed")}
        record = RECORDS / f"{self.ch.tag}.record.yaml"
        if record.exists():
            rec = yaml.safe_load(record.read_text()) or {}
            for k in rec.get("dagger_facts_reverified") or []:
                # The record may add a re-read the log has not caught up with. It may not overrule the log.
                if k in self.rever and not self.rever[k].startswith("confirmed"):
                    c10.fail("chapter", f"the record lists {k} as re-verified; evidence/reverification.md says '{self.rever[k]}'")
                else:
                    reverified_ok.add(k)
        for b in self.blocks:
            if b.kind not in ("para", "list", "box", "caption"):
                continue
            in_lab = b.kind == "box" and b.box == "lab"
            for unit in unit_texts(b):
                for s in sentences(unit):
                    tr = traces(s)
                    cites = re.findall(r"@([\w:.#$%&+?<>~/-]+)", " ".join(CITE_RE.findall(s)))
                    p = plain(s)
                    p_check = EXEMPT_NUM_RE.sub(" ", TOKEN_RE.sub(" ", p))
                    needs = (bool(re.search(r"\d", p_check)) or bool(NAMED_SYSTEMS.search(p))
                             or bool(SPELLED_MEASURE_RE.search(strip_quotes(p_check))))
                    if needs and not tr and not cites:
                        c9.fail(where(b), "sentence with a number, date or named system has no trace", s)
                    for t in tr:
                        if t in self.superseded:
                            use = self.superseded[t]
                            c10.fail(where(b), f"{t} is superseded by the ledger" + (f": cite {use}" if use else ""), s)
                        if t in SPECIAL_TRACES:
                            if t == "lab" and not in_lab:
                                c10.warn(where(b), "trace 'lab' outside the Lab box", s)
                            continue
                        if t not in self.ids:
                            c10.fail(where(b), f"traced ID '{t}' is not in the ledger, spine, experiments, decisions, cards or additions", s)
                        elif t in self.dagger and t not in reverified_ok and "[VERIFY]" not in s:
                            c10.fail(where(b), f"dagger entry {t} is not re-verified and the sentence carries no [VERIFY]", s)
                    for k in cites:
                        if k not in self.bib:
                            c10.fail(where(b), f"citation key '@{k}' is not in evidence/references*.yaml", s)
                    self.trace_agreement(c21, b, s, tr)
                    for m in TOKEN_RE.finditer(s):
                        self.tokens.append({"token": m.group(0), "where": where(b), "sentence": redact_report(plain(s))[:200]})

    def trace_agreement(self, c21: Check, b: Block, s: str, tr: list[str]) -> None:
        """L21: a traced sentence states only numbers its cited entries state (red-team finding, December 11, 2026).

        L09 asks whether a trace is present and L10 whether its ID exists; neither asks whether the source says
        this. A sentence that changed 14 days to 1,400 days, or traced 14 days to an unrelated row, passed both.
        This is a warning that points the verifier at the sentence. A number the book derives (a difference, a
        share) is fine once the verifier recomputes it and records that in the chapter record."""
        ids = [t for t in tr if t not in SPECIAL_TRACES]
        if not ids or "illustrative" in tr or self.pack is None:
            return
        for t in ids:
            if t in self.ids and t not in self.pack:
                c21.warn(where(b), f"{t} is not in this chapter's evidence pack, the drafter's work order", s)
        src = "\n".join(self.pack.get(t, "") for t in ids)
        if not src.strip():
            return
        stated = number_values(plain(CITE_RE.sub(" ", TOKEN_RE.sub(" ", s))))
        known = number_values(src, one_and_zero=True)
        extra = sorted(v for v in stated if v not in known)
        if extra:
            shown = ", ".join(str(int(v)) if v == int(v) else str(v) for v in extra)
            c21.warn(where(b), f"number(s) {shown} not in the cited entries ({' '.join(ids)}): recompute and record, retrace, or narrow", s)

    def cadence(self) -> None:
        """L22, chapter level: cadence the red-team audit found in machine drafts. Warnings, with the measure."""
        c = self.checks["L22"]
        run_words = 0
        nots = colons = illus = 0
        leads = []
        for b in self.blocks:
            if b.kind == "comment":
                illus += len(re.findall(r"<!--\s*illustrative\s*-->", b.text))
                continue
            if b.kind not in ("para", "list") or in_resources(b):
                continue
            illus += len(re.findall(r"<!--\s*illustrative\s*-->", b.text))
            p = plain(CODE_SPAN_RE.sub(" ", COMMENT_RE.sub(" ", b.text)))
            run_words += len(words(p))
            nots += len(re.findall(r",\s+not\b|\bIt\s+is\s+not\b|\bIt['’]s\s+not\b", p))
            colons += p.count(":")
            if b.kind == "para":
                if SEE_FIGURE_RE.match(p):
                    leads.append(where(b))
                ss = sentences(p)
                streak = 0
                for x in ss:
                    streak = streak + 1 if len(words(x)) <= 8 else 0
                    if streak == 3:
                        c.warn(where(b), "three or more sentences of 8 words or fewer in a row", p[:200])
        if run_words >= 400:
            per_k = lambda n: 1000 * n / run_words  # noqa: E731
            for n, limit, what in [(nots, 2.0, "', not' and 'it is not' antitheses"), (colons, 3.0, "colons in running text"),
                                   (illus, 3.0, "illustrative traces")]:
                if per_k(n) > limit:
                    c.warn("chapter", f"{what}: {per_k(n):.1f} per 1,000 running words (above {limit})")
        if len(leads) >= 2:
            c.warn("chapter", f"{len(leads)} paragraphs open with 'See Figure N-k': vary the lead-in", ", ".join(leads))

    def retired(self) -> None:
        """The archive's superseded figures and the sentences the review retired (tools/check_conduct.py)
        never reach the manuscript. The cohort sentence (check_conduct.RATE) prints once, in 10.6, after
        the T-04 box. The needles live in check_conduct.py; this file only imports them."""
        c = self.checks["L12"]
        rate_at = []
        t04_at = None
        for idx, b in enumerate(self.blocks):
            if b.kind == "comment":
                continue
            low = b.text.lower()
            for needle in RETIRED_ARCHIVE + (RETIRED_JSONL,):
                if needle.lower() in low:
                    c.fail(where(b), f"retired archive figure '{needle}': the ledger does not carry it", plain(b.text)[:200])
            for line in b.text.splitlines():
                hit = phrase_hit(line)
                if hit:
                    c.fail(where(b), f"retired sentence ('{hit}'): see docs/15-agent-conduct.md", plain(line)[:200])
            if b.kind == "box" and b.box == "thesis" and "T-04" in b.text:
                t04_at = idx
            if COHORT_RATE.lower() in plain(b.text).lower():
                rate_at.append(idx)
        for n, idx in enumerate(rate_at):
            b = self.blocks[idx]
            if b.section != "sec-10-6":
                c.fail(where(b), f"'{COHORT_RATE}' prints only in section 10.6", plain(b.text)[:200])
            elif n > 0:
                c.fail(where(b), f"'{COHORT_RATE}' prints once", plain(b.text)[:200])
            elif not self.only and (t04_at is None or t04_at > idx):
                c.fail(where(b), f"'{COHORT_RATE}' prints directly under the T-04 box", plain(b.text)[:200])

    def vibe_patterns(self) -> None:
        """L22: prose that sounds sourced or specific without being either. An unsourced attribution, named
        person or quotation fails (each is an invention: hard failure 1). The rest warn for the verifier, who
        keeps the sentence only if it names its mechanism, its source or its count."""
        c = self.checks["L22"]
        for b in self.blocks:
            if b.kind not in ("para", "list", "box", "caption"):
                continue
            for unit in unit_texts(b):
                ss = sentences(unit)
                for k, s in enumerate(ss):
                    sourced = bool(traces(s)) or bool(CITE_RE.search(s))
                    near = " ".join(ss[max(0, k - 1) : k + 2])
                    near_sourced = bool(traces(near)) or bool(CITE_RE.search(near))
                    p = plain(CODE_SPAN_RE.sub(" ", s))
                    for m in WEASEL_RE.finditer(p):
                        if not sourced:
                            c.fail(where(b), f"attribution with no source '{m.group(0)}': cite the study or cut the attribution", s)
                    for m in PERSONA_RE.finditer(p):
                        if not sourced:
                            c.fail(where(b), f"named person with no source '{m.group(0)}': use a role (the product owner) or a sourced name", s)
                    for m in QUOTE_RE.finditer(p):
                        if len(words(m.group(1))) < 4 or near_sourced:
                            continue
                        q = re.sub(r"\s+", " ", m.group(1).strip(" .,;:")).lower()
                        if attributed(p, m):
                            c.fail(where(b), "quotation attributed to a speaker with no citation or trace: an invented quotation", s)
                        elif q and q in self.governing_text:
                            c.warn(where(b), "quoted words come from the spine or the evidence pack: add the trace", s)
                        else:
                            c.warn(where(b), "quoted words with no source: cite a quotation; check a mention against the spine or the Lab", s)
                    for m in META_BLEED_RE.finditer(p):
                        c.warn(where(b), f"production vocabulary in reader text: '{m.group(0)}'", s)
                    checks = [(GENERALIZATION_RE, "generalization about people: count it, cite it, or narrow it"),
                              (SCENE_DETAIL_RE, "scene detail with no source: cite it or leave [SCENE NEEDED]"),
                              (VAGUE_TIME_RE, "vague time: give the date or cut it"),
                              (RECAP_RE, "recap or signpost: say the thing instead"),
                              (MACHINE_PROSE_RE, "stock phrase: name the mechanism instead"),
                              (NOT_X_BUT_Y_RE, "'not X but Y' flourish: state the claim plainly"),
                              (HEDGE_STACK_RE, "stacked hedge: say how sure, and why")]
                    for rx, msg in checks:
                        for m in rx.finditer(p):
                            if rx is GENERALIZATION_RE and (sourced or CONDITIONAL_RE.search(p[: m.start()])):
                                continue
                            c.warn(where(b), f"{msg}: '{m.group(0)}'", s)

    # ----------------------------------------------------------------- L11 L12 sanitization, protected phrases

    def cited_sources(self, c11: Check) -> None:
        """A note prints its source's title, container, publisher, URL and note. None may carry what running
        text may not (found by the Chapter 2 planner: repository URLs under the account, a code-named repository)."""
        entries = bibliography_entries()
        cited = {k for b in self.blocks for k in re.findall(r"@([\w:.#$%&+?<>~/-]+)", b.text)}
        rules = [(ACCOUNTS, "account name"), (CODE_NAMES, "repository code name"), (EMAILS, "email address"),
                 (HOSTS, "host name")] + PRIVATE
        for k in sorted(cited & set(entries)):
            for field in ("title", "container-title", "collection-title", "publisher", "URL", "note", "author"):
                v = str(entries[k].get(field, ""))
                for rx, label in rules:
                    chk_v = PUBLIC_STACK_URLS.sub("", v) if rx is ACCOUNTS else v
                    if rx.search(chk_v):
                        c11.fail("references", f"@{k} would print its {label} in the {field} field: fix the entry in evidence/")
                if field != "URL" and (MODEL_NAMES.search(v) or MODEL_NAMES_ANY_CASE.search(v)):
                    c11.warn("references", f"@{k} prints a model or product name in its {field}: a dated exhibit only")

    def sanitize(self) -> None:
        c11, c12 = self.checks["L11"], self.checks["L12"]
        self.cited_sources(c11)
        hidden_rules = [(HOSTS, "host name"), (IPS, "address"), (PATHS, "absolute path"), (EMAILS, "email address"),
                        (ACCOUNTS, "account name"), (CODE_NAMES, "repository code name")] + PRIVATE
        for b in self.blocks:
            # The draft atoms are public, the screen edition shows trace comments, and Pandoc prints link
            # targets and citation locators. None of them may carry what running text may not.
            hidden = [x.strip() for x in COMMENT_RE.findall(b.text)]
            hidden += re.findall(r"\]\(([^)]*)\)", b.text)
            hidden += [loc for loc in re.findall(r"\[@[^\],;]+,\s*([^\]]*)\]", b.text)]
            for h in hidden:
                for rx, label in hidden_rules:
                    chk_h = PUBLIC_STACK_URLS.sub("", h) if rx is ACCOUNTS else h
                    for m in rx.finditer(chk_h):
                        c11.fail(where(b), f"{label} in a comment, link target or citation locator: '{m.group(0)}'", h)
            for c_body in re.findall(r"<!--\s*(.*?)\s*-->", b.text, re.S):
                if not (TRACE_LIST_RE.fullmatch(c_body) or re.match(r"(?i)index:", c_body)):
                    self.checks["L06"].warn(where(b), "comment is neither a trace list nor an index tag: the screen edition drops it", c_body[:120])
            if b.kind in ("comment",):
                continue
            raw = COMMENT_RE.sub(" ", b.text)
            text = re.sub(r"\]\([^)]*\)", "]", CITE_RE.sub(" ", raw)) if b.kind != "figure" else raw
            dated_exhibit = b.kind == "box" and b.box == "engine"
            for rx, label in [(HOSTS, "host name"), (IPS, "address"), (PATHS, "absolute path"), (EMAILS, "email address"),
                              (ACCOUNTS, "account name"), (CODE_NAMES, "repository code name")] + PRIVATE:
                chk_t = PUBLIC_STACK_URLS.sub("", text) if rx is ACCOUNTS else text
                for m in rx.finditer(chk_t):
                    if b.kind == "figure" and label in ("absolute path",):
                        continue
                    c11.fail(where(b), f"{label}: '{m.group(0)}'", text)
            if not dated_exhibit:
                for m in MODEL_NAMES.finditer(text):
                    c11.fail(where(b), f"model product name outside a dated exhibit: '{m.group(0)}'", text)
                for m in MODEL_NAMES_ANY_CASE.finditer(text):
                    if not MODEL_NAMES.search(m.group(0)):
                        c11.fail(where(b), f"model product name outside a dated exhibit: '{m.group(0)}'", text)
                if b.kind != "figure":
                    for m in DOMAINS.finditer(text):
                        c11.warn(where(b), f"domain in running text: '{m.group(0)}' (belongs in a note)", text)
            in_thesis = b.kind == "box" and b.box == "thesis"
            if not in_thesis and b.kind != "heading":
                for ph in PROTECTED:
                    if ph.lower() in plain(raw).lower():
                        c12.fail(where(b), f"protected phrase '{ph}' outside a Thesis box", plain(raw))
                allowed = NEAR_97_ALLOWED.get(self.ch.number, set())
                if b.kind != "figure" and b.section not in allowed:
                    for m in NEAR_97.finditer(plain(raw)):
                        c12.fail(where(b), f"a rate near 97% ('{m.group(0)}') outside the Thesis box and the cohort section", plain(raw))

    # ----------------------------------------------------------------- L13 L14 boxes and the Lab

    def boxes(self) -> None:
        c13, c14 = self.checks["L13"], self.checks["L14"]
        boxes = [b for b in self.all_blocks if b.kind == "box"]
        counts = Counter(b.box for b in boxes)
        self.stats["boxes"] = dict(counts)
        n = self.ch.number
        thesis_named = bool(self.ch.fields.get("Thesis box", "").strip())
        rules = {
            "lab": (1, 1), "engine": (0, 1), "thesis": (1, 1) if thesis_named else (0, 0), "questions": (1, 1),
            "numbers": (0, 1), "failure": (0, 1), "advice": (0, 2), "floor": (0, 2),
            "asset": (1, 1) if 7 <= n <= 18 else (0, 0), "tryit": (1, 1),
        }
        if not self.only:
            for kind, (lo, hi) in rules.items():
                got = counts.get(kind, 0)
                if got > hi:
                    c13.fail("chapter", f"{got} {BOX_NAMES[kind]} boxes, at most {hi}")
                elif got < lo:
                    self.structural("L13", "chapter", f"{got} {BOX_NAMES[kind]} boxes, needs {lo}")
        for b in boxes if not self.only else [x for x in boxes if x.section == self.only]:
            if b.box == "quote":
                c13.fail(where(b), "a blockquote that is not a box; quotations run inline, 14 words at most", b.text)
                continue
            body = box_body(b.text)
            nw = count_words(body)
            if b.box == "questions":
                qs = [x for x in list_items(body) if plain(x).strip().endswith("?")]
                if not 5 <= len(qs) <= 9:
                    c13.fail(where(b), f"Questions to Ask has {len(qs)} questions, needs 5 to 9")
            elif nw > BOX_LIMITS[b.box]:
                c13.fail(where(b), f"{BOX_NAMES[b.box]} box is {nw} words, limit {BOX_LIMITS[b.box]}")
            if b.box == "thesis":
                self.thesis_matches_spine(c13, b)
                for row in ("**Evidence today.**", "**Test.**"):
                    if row not in b.text:
                        c13.fail(where(b), f"Thesis box lacks its '{row.strip('*')}' row")
                if "I believe" not in b.text:
                    c13.warn(where(b), "Thesis box: the thesis is in the author's first person ('I believe')")
            if b.box == "engine":
                for row in ("**What it is.**", "**Wins.**", "**Gaps.**", "**Blocker.**", "**How it closes.**"):
                    if row not in b.text:
                        c13.fail(where(b), f"Engine Room lacks its '{row.strip('*')}' row")
                if not re.search(r"\b20\d\d\b", body):
                    c13.fail(where(b), "Engine Room names no date read")
            if b.box == "floor" and "[INTERVIEW]" not in b.text:
                c13.warn(where(b), "From the Floor with no [INTERVIEW] token: confirm a recorded interview exists")
            if b.box == "advice" and not re.search(r"\b20\d\d\b|\[AUTHOR", body):
                c13.fail(where(b), "My Advice is not dated")
            if b.box == "lab":
                self.lab_facts(b, body)
        # Try It is last before the closers.
        if not self.only and counts.get("tryit"):
            idx = next(i for i, b in enumerate(self.all_blocks) if b.kind == "box" and b.box == "tryit")
            nxt = next((b for b in self.all_blocks[idx + 1 :] if b.kind not in ("comment",)), None)
            if nxt is not None and not (nxt.kind == "heading" and nxt.level == 2 and nxt.text in CLOSERS):
                c13.fail(where(self.all_blocks[idx]), "Try It is not the last block before the closers")

    def thesis_matches_spine(self, c13: Check, b: Block) -> None:
        m = re.search(r"\*\*Thesis\.\*\*\s*(.*?)(?=\n>?\s*\n|\n>\s*\*\*|$)", b.text, re.S)
        if not m:
            return
        row = m.group(1)
        ids = [t for t in traces(row) if re.fullmatch(r"T-\d{2}", t)]
        if not ids:
            c13.fail(where(b), "Thesis box carries no T-nn trace", row)
            return
        said = norm_thesis(re.sub(r"^I believe(?: that)?\s+", "", plain(COMMENT_RE.sub(" ", row)).strip()))
        spine = norm_thesis(self.theses.get(ids[0], ""))
        if spine and said != spine:
            c13.fail(where(b), f"Thesis box does not print {ids[0]} as the spine states it", row)

    def lab_facts(self, b: Block, body: str) -> None:
        c = self.checks["L14"]
        p = plain(body)
        if "W-17" not in p:
            c.fail(where(b), "the Lab box does not name order W-17")
        for t in re.findall(r"\b\d{2}:\d{2}\b", p):
            if t not in LAB_TIMES:
                c.fail(where(b), f"time {t} is not one of the Lab's fixed times")
        for d in re.findall(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},\s+\d{4}", p):
            if d != "July 15, 2026":
                c.fail(where(b), f"date '{d}' is not the Lab's service date")
        snake = set(re.findall(r"\b[a-z]+(?:_[a-z]+)+\b", p))
        stray = snake - LAB_TUPLE
        if stray:
            c.warn(where(b), f"identifiers not in the fixed tuple: {sorted(stray)}")
        if ("tuple" in p.lower()) and not LAB_TUPLE <= snake:
            c.fail(where(b), "the tuple is named without all three fixed fields", p)
        if re.search(r"\b(?:nights|nightly cycles|observation window)\b", p) and not re.search(r"\b(?:fourteen|14)\b", p):
            c.warn(where(b), "observation window mentioned without fourteen nightly cycles")
        for rx, label in [(NAMED_SYSTEMS, "a real system"), (MODEL_NAMES, "a model product")]:
            m = rx.search(p)
            if m:
                c.fail(where(b), f"the Lab names {label}: '{m.group(0)}'")
        if re.search(r"\bqueue\b", p, re.I) and re.search(r"\b(?:writes? to the queue|modif(?:y|ies) the queue|deletes?)\b", p, re.I):
            c.fail(where(b), "the Lab lets something write to the read-only queue", p)
        if re.search(r"\b(?:proves?|demonstrates that|shows that)\b", p, re.I):
            c.warn(where(b), "the Lab is never evidence; check the verb", p)

    # ----------------------------------------------------------------- L15 figures

    def figures(self) -> None:
        c = self.checks["L15"]
        figs = [(i, b) for i, b in enumerate(self.all_blocks) if b.kind == "figure"]
        self.stats["figures"] = len(figs)
        if not self.only and not 4 <= len(figs) <= 7:
            self.structural("L15", "chapter", f"{len(figs)} figures, needs 4 to 7")
        running = [(i, plain(b.text)) for i, b in enumerate(self.all_blocks) if b.kind in ("para", "list", "box")]
        for k, (i, b) in enumerate(figs, start=1):
            m = IMAGE_RE.match(b.text.strip())
            if not m:
                c.fail(where(b), "figure is not a single Markdown image with attributes", b.text)
                continue
            cap = plain(m.group("caption"))
            label = f"Figure {self.ch.number}-{k}"
            if not cap.startswith(label + "."):
                c.fail(where(b), f"caption should open '{label}.'", cap)
            if len(sentences(cap[len(label) + 1 :])) > 1:
                c.warn(where(b), "a caption is one sentence", cap)
            if not any(j < i and re.search(re.escape(label) + r"\b", t) for j, t in running):
                c.fail(where(b), f"{label} is not mentioned in the text before it appears")
            src = (ROOT / "manuscript" / m.group("src")).resolve()
            if not src.exists():
                c.fail(where(b), f"image file missing: {m.group('src')}")
            attrs = m.group("attrs") or ""
            if 'alt="' not in attrs:
                c.fail(where(b), f"{label} has no alt text attribute")
            spec = src.with_suffix(".spec.md")
            if not spec.exists():
                c.fail(where(b), f"{label} has no spec at {spec.relative_to(ROOT) if spec.is_relative_to(ROOT) else spec}")
            else:
                st = spec.read_text().lower()
                for fld in ("figure id", "title", "kind", "purpose", "data", "elements", "one thing to see", "alt text"):
                    if fld not in st:
                        c.fail(where(b), f"{label} spec lacks '{fld}'")

    # ----------------------------------------------------------------- L16 closers

    def closers(self) -> None:
        if self.only:
            return
        c = self.checks["L16"]
        a_heads = [b for b in self.all_blocks if b.kind == "heading" and b.level == 2]
        names = [b.text for b in a_heads]
        got = [x for x in names if x in CLOSERS]
        if got != CLOSERS:
            self.structural("L16", "closers", f"closers present {got}, needs {CLOSERS} in order")
            return
        first = names.index(CLOSERS[0])
        if any(x not in CLOSERS for x in names[first:]):
            c.fail("closers", "a numbered section follows the closers")

        def body(name: str) -> list[Block]:
            anchor_blocks = []
            on = False
            for b in self.all_blocks:
                if b.kind == "heading" and b.level == 2:
                    on = b.text == name
                    continue
                if on:
                    anchor_blocks.append(b)
            return anchor_blocks

        closing_words = sum(count_words(b.text) for nm in CLOSERS[:4] for b in body(nm))
        self.stats["closing_words"] = closing_words
        budget = self.ch.budgets.get("closing", 350)
        if closing_words > budget * 1.2:
            c.warn("closers", f"closers take {closing_words} words before Additional Resources; budget {budget}")
        hl = " ".join(b.text for b in body("Half-Life"))
        if "**Durable.**" not in hl or "**Perishable.**" not in hl:
            c.fail("Half-Life", "Half-Life needs the labeled sentences Durable and Perishable")
        op = " ".join(b.text for b in body("Open Problems"))
        gaps = re.findall(r"\bGAP-\d{2}\b", op)
        if not gaps:
            c.fail("Open Problems", "Open Problems names no gap by ID")
        concl = " ".join(b.text for b in body("Conclusion") if b.kind == "para")
        cw = count_words(concl)
        if not 120 <= cw <= 200:
            c.fail("Conclusion", f"Conclusion is {cw} words, needs 120 to 200")
        handoff = self.ch.fields.get("Handoff", "")
        nxt = re.findall(r"Chapter (\d+)", handoff)
        tail = " ".join(sentences(concl)[-2:])
        if nxt and f"Chapter {nxt[0]}" not in tail:
            c.fail("Conclusion", f"Conclusion does not end on the handoff to Chapter {nxt[0]}")
        res = [b for b in body("Additional Resources") if b.kind == "list"]
        items = [x for b in res for x in list_items(b.text)]
        if not 5 <= len(items) <= 10:
            c.fail("Additional Resources", f"{len(items)} resources, needs 5 to 10")

    # ----------------------------------------------------------------- L17 references

    def references(self) -> None:
        c = self.checks["L17"]
        anchors = {b.anchor for b in self.all_blocks if b.anchor} | {f"ch-{self.ch.number}"}
        own_figs = {f"Figure {self.ch.number}-{k}" for k in range(1, 1 + sum(1 for b in self.all_blocks if b.kind == "figure"))}
        caps = [plain(b.text) for b in self.all_blocks if b.kind == "caption"]
        own_tables = set()
        for cap in caps:
            m = re.search(r"Table (\d+-\d+)\.", cap)
            if m:
                own_tables.add(f"Table {m.group(1)}")
        tabs = sum(1 for b in self.all_blocks if b.kind == "table")
        self.stats["tables"] = tabs
        if not self.only and not 1 <= tabs <= 3:
            c.warn("chapter", f"{tabs} tables, target 1 to 3")
        for k, cap in enumerate([x for x in caps if x.startswith(("Table:", ": "))], start=1):
            want = f"Table {self.ch.number}-{k}."
            if want not in cap:
                c.fail("tables", f"table caption {k} should read '{want} …'", cap)
        for b in self.blocks:
            if b.kind not in ("para", "list", "box", "caption", "table"):
                continue
            p = plain(b.text)
            for m in re.finditer(r"\bChapters?\s+(\d+)", p):
                if not 1 <= int(m.group(1)) <= 21:
                    c.fail(where(b), f"no such chapter: {m.group(0)}")
            for m in re.finditer(r"\b(Figure|Table) (\d+)-(\d+)\b", p):
                ref = m.group(0)
                if int(m.group(2)) == self.ch.number:
                    if ref not in (own_figs if m.group(1) == "Figure" else own_tables):
                        c.fail(where(b), f"{ref} does not exist in this chapter")
                else:
                    other = sorted(MANUSCRIPT.glob(f"ch{int(m.group(2)):02d}-*.md"))
                    if not other or ref not in other[0].read_text():
                        c.warn(where(b), f"{ref} is in a chapter not yet drafted; check at integration")
            for m in re.finditer(r"\]\(#([\w:-]+)\)", b.text):
                if m.group(1) not in anchors:
                    c.fail(where(b), f"link to #{m.group(1)} does not resolve")

    # ----------------------------------------------------------------- L18 headings

    def headings(self) -> None:
        c = self.checks["L18"]
        brief_titles = {s.title for s in self.ch.sections} | {sub.title for s in self.ch.sections for sub in s.subsections}
        blocks = self.all_blocks
        for i, b in enumerate(blocks):
            if b.kind != "heading" or b.level == 1:
                continue
            if self.only and b.section != self.only:
                continue
            t = b.text
            if re.match(r"^\d+(\.\d+)*\s", t):
                c.fail(where(b), "printed heading carries a number", t)
            if re.search(r"[.,;:!]$", t):
                c.fail(where(b), "heading ends in punctuation", t)
            if t not in brief_titles and t not in CLOSERS:
                ws = re.findall(r"[A-Za-z][\w'’-]*", t)
                for k, w in enumerate(ws):
                    first_last = k == 0 or k == len(ws) - 1 or (k > 0 and re.search(re.escape(ws[k - 1]) + r"\s*:\s*" + re.escape(w), t))
                    for part in w.split("-"):
                        if not part:
                            continue
                        if part.lower() in MINOR and not first_last:
                            if part[0].isupper() and part.lower() != part:
                                c.warn(where(b), f"title case: '{part}' is a minor word", t)
                        elif part[0].islower() and not (part.lower() in MINOR and not first_last):
                            c.fail(where(b), f"title case: '{part}' should be capitalized", t)
            nxt = next((x for x in blocks[i + 1 :] if x.kind != "comment"), None)
            if nxt is not None and nxt.kind == "heading":
                c.fail(where(b), "stacked heading: a heading directly follows another", t)
        # No heading with a single child.
        for i, b in enumerate(blocks):
            if b.kind != "heading" or b.level not in (2, 3):
                continue
            kids = 0
            for x in blocks[i + 1 :]:
                if x.kind == "heading" and x.level <= b.level:
                    break
                if x.kind == "heading" and x.level == b.level + 1:
                    kids += 1
            if kids == 1:
                c.fail(where(b), "heading with a single child", b.text)

    # ----------------------------------------------------------------- L19 quotations

    def quotations(self) -> None:
        c = self.checks["L19"]
        seen: dict[str, int] = defaultdict(int)
        for b in self.blocks:
            if b.kind not in ("para", "list", "box", "caption"):
                continue
            raw = CODE_SPAN_RE.sub(" ", COMMENT_RE.sub(" ", b.text))  # inline code is not prose
            raw = re.sub(r"\n>\s?", "\n", raw)  # a quotation may run across the lines of a box
            for m in BLOCK_QUOTE_RE.finditer(raw):
                n = len(words(m.group(1)))
                if n > 14:
                    c.fail(where(b), f"quotation of {n} words; 14 at most", m.group(0)[:240])
                if n >= 4:
                    # The source is the citation that follows the quotation, before the sentence ends.
                    after = re.split(r"(?<=[.?!])\s+(?=[A-Z])", raw[m.end() : m.end() + 240], maxsplit=1)[0]
                    for k in re.findall(r"@([\w:.#$%&+?<>~/-]+)", after):
                        seen[k] += 1
                        if seen[k] > 1:
                            c.warn(where(b), f"second quotation from source @{k}; one per source", m.group(0)[:240])

    # ----------------------------------------------------------------- L20 repetition

    def repetition(self) -> None:
        if self.only:
            return
        c = self.checks["L20"]
        # Both sides go through plain(), so the spine's code spans and underscores tokenize as the chapter's do
        # (found by the Chapter 2 planner: the tuple sentence was never spine-exempt).
        spine_grams = shingles(plain((DOCS / "02-spine.md").read_text()).lower())

        def grams_of(text: str) -> dict[tuple, str]:
            out = {}
            for b in parse_blocks(text):
                if b.kind in ("para", "list", "box"):
                    for g in shingles(plain(b.text).lower()):
                        out.setdefault(g, b.section)
            return out

        mine = grams_of(self.text)
        for other in sorted(MANUSCRIPT.glob("ch[0-9][0-9]-*.md")):
            n = int(other.name[2:4])
            if n >= self.ch.number:
                continue
            shared = set(mine) & set(grams_of(other.read_text())) - spine_grams
            for g in sorted(shared)[:20]:
                c.fail(mine[g], f"eight-word run shared with Chapter {n}: '{' '.join(g)}'")
        # Inside the chapter: report repeated runs, outside spine definitions.
        seen: dict[tuple, str] = {}
        dup = 0
        for b in self.all_blocks:
            if b.kind not in ("para", "list", "box"):
                continue
            for g in set(shingles(plain(b.text).lower())):
                if g in seen and seen[g] != f"{b.line}" and g not in spine_grams:
                    dup += 1
                    if dup <= 12:
                        c.warn(where(b), f"eight-word run repeated inside the chapter: '{' '.join(g)}'")
                seen.setdefault(g, f"{b.line}")

    # ----------------------------------------------------------------- run

    def run(self) -> dict:
        self.length_structure()
        self.style()
        self.words_and_mechanics()
        self.numbers()
        self.trace_checks()
        self.vibe_patterns()
        if not self.only:
            self.cadence()
        self.retired()
        self.sanitize()
        self.boxes()
        if not self.only:
            self.figures()
        self.closers()
        self.references()
        self.headings()
        self.quotations()
        self.repetition()
        if self.only:
            for k in ("L01", "L02", "L15", "L16", "L20"):
                self.checks[k].items = [x for x in self.checks[k].items if x["level"] != "info"]
                self.checks[k].status = "skipped"
        summary = Counter(c.status for c in self.checks.values())
        return {
            "chapter": self.ch.number,
            "title": self.ch.title,
            "section": self.only,
            "partial": self.partial,
            "words": self.stats.get("words"),
            "ceiling": self.ch.ceiling,
            "stats": self.stats,
            "checks": {k: {"name": c.name, "status": c.status, "items": c.items} for k, c in self.checks.items()},
            "tokens": self.tokens,
            "summary": dict(summary),
        }


def shingles(text: str, n: int = 8) -> set[tuple]:
    ws = re.findall(r"[a-z0-9']+", text)
    return {tuple(ws[i : i + n]) for i in range(len(ws) - n + 1)}


def report(result: dict, verbose: bool) -> None:
    ch = result["chapter"]
    scope = f"section {result['section']}" if result["section"] else "chapter"
    print(f"\nChapter {ch}: {result['title']} ({scope}{', partial' if result['partial'] else ''})")
    if result["words"] is not None and not result["section"]:
        print(f"  words {result['words']} / {result['ceiling']}")
    st = result["stats"].get("style")
    if st:
        print("  style " + ", ".join(f"{k} {v}" for k, v in st.items() if k not in ("running_words",)))
    for k, c in result["checks"].items():
        mark = {"pass": "ok  ", "warn": "WARN", "fail": "FAIL", "skipped": "--  "}[c["status"]]
        print(f"  {mark} {k} {c['name']}")
        shown = c["items"] if verbose else [x for x in c["items"] if x["level"] == "fail"][:8]
        for x in shown:
            if x["level"] == "info":
                continue
            print(f"         [{x['level']}] {x['where']}: {x['msg']}")
            if verbose and x.get("text"):
                print(f"                 > {x['text'][:160]}")
    if result["tokens"]:
        print(f"  tokens: {len(result['tokens'])} ({', '.join(sorted({t['token'] for t in result['tokens']}))})")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--chapters", required=True, help="comma-separated chapter numbers")
    ap.add_argument("--partial", action="store_true", help="downgrade structure gaps to warnings while drafting")
    ap.add_argument("--section", help="check one section only, for example 2.3")
    ap.add_argument("--from-manuscript", action="store_true", help="read manuscript/ instead of assembling the atoms")
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--json", action="store_true", help="print the JSON result")
    args = ap.parse_args()
    RECORDS.mkdir(exist_ok=True)
    failed = False
    for n in [int(x) for x in args.chapters.split(",") if x.strip()]:
        ch = load_chapter(n)
        if args.from_manuscript:
            text = ch.manuscript_path.read_text()
        else:
            if not atom_paths(ch):
                print(f"Chapter {n}: no draft atoms in {ch.draft_dir.relative_to(ROOT)}")
                failed = True
                continue
            text = assemble_text(ch)
        result = Verifier(ch, text, args.partial, args.section).run()
        if not args.section:
            (RECORDS / f"{ch.tag}.checks.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            report(result, args.verbose)
        failed |= any(c["status"] == "fail" for c in result["checks"].values())
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
