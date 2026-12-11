#!/usr/bin/env python3
"""Draw Figure 21-3: The Gap Ledger at press time (Chapter 21 signature exhibit).

Pure-vector, Amazon KDP monochrome-safe twenty-row dot-track status board built
on tools/figures/theme.py for Section 21.5.1 of The Last Commit. Compares all
twenty Gap Ledger rows (GAP-01 to GAP-20) on December 11, 2026 against their
baseline when the first chapter was drafted: 20 open, 0 narrowed, 0 closed, with
adopted experiments E-1 through E-10 all not run.

Layout at the 5.10 in (367.2 pt) printed text block (height 539.0 pt <= 542.0 pt):
  - Title header ("The Gap Ledger at press time"), bordered right-aligned
    "Signature exhibit" pill tag, single-line italic subtitle, and solid 1.20 pt
    ink divider rule.
  - Summary KPI strip (y = 34.0 to 61.0 pt): shaded left context card
    ("Press-time count: December 11, 2026" / "Baseline: first draft; E-1 to E-10
    all not run.") paired flush above the status columns with three monochrome-
    distinct KPI tiles: inverted solid ink "20 / open", dashed white
    "0 / narrowed", and dashed white "0 / closed".
  - Full-width framed 20-row dot-track ledger card (x = 2.0 to 365.2 pt,
    w = 363.2 pt, y = 66.5 to 492.2 pt):
      * Column headers: ID | Scoped gap line | Open (inverted black) | Narr. |
        Closed | Closure gate.
      * 20 rows in ruled records/gap-lines.md phrasing (6 single-line rows at
        14.8 pt, 14 two-line rows at 21.6 pt, total 391.2 pt; zero unscoped
        universal absences or thesis claims stated as fact).
      * Dot tracks: faint dashed vertical guide rails down Open, Narr., and
        Closed. Every row places a concentric baseline ring plus inner press-time
        mark inside Open (zero rows crossed into Narr. or Closed).
      * Redundant monochrome-safe emphasis on Chapter 21's four home rows
        (GAP-14, GAP-15, GAP-17, GAP-20): flush double left rail (solid accent
        bar + white channel + solid ink inner rule), 10.3% warm-gray row shade
        across text and Open columns (keeping Narr. and Closed starkly white),
        darker dark-gray horizontal borders, bold ID text, heavier ink baseline
        ring, and filled accent rotated diamond (vs. black dot for the other 16).
      * Bottom Total bar mirroring the inverted Open column: "Total" |
        "20 rows unchanged since first draft" | "20" | "0" | "0" |
        "E-1 to E-10: 0 run".
  - Single-row monochrome-safe legend explaining outer ring, inner dot, and
    bar-plus-diamond home-row encoding, above a thin rule and single-line italic
    footer pointing to Appendix D and the caption sources.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    MIN_PT,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    finish,
    line,
    svg,
    text,
)

# 10.3% warm-gray shade tinted from GRAY_LIGHT so shaded fills hold reliably on
# KDP black-ink presses (which advise >= 10% gray fill for shaded areas).
SHADE = "#E5E5E2"

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 539.0  # 7.49 in (comfortably <= 542.0 pt one-page KDP card budget with caption)

SLUG = "fig-21-3-gap-ledger-press-time"
TITLE = "The Gap Ledger at press time"

CAPTION = (
    "Figure 21-3. Press-time status of all twenty Gap Ledger rows "
    "(GAP-01 to GAP-20) on December 11, 2026, compared with the first draft, "
    "showing twenty open, zero narrowed, and zero closed (E-1 to E-10)."
)

ALT = (
    "A twenty-row dot-track status board titled The Gap Ledger at press time, "
    "tagged Signature exhibit, comparing all twenty Gap Ledger rows on "
    "December 11, 2026 against the first chapter draft. A summary strip pairs "
    "a shaded context card noting that experiments E-1 to E-10 are all not run "
    "with three status counter tiles: an inverted solid black tile reading 20 "
    "open, a dashed white tile reading 0 narrowed, and a dashed white tile "
    "reading 0 closed. Below sits a bordered ledger table with six columns: "
    "ID, Scoped gap line, an inverted solid black Open column, Narr., Closed, "
    "and Closure gate. Faint vertical dashed guide lines run down the centers "
    "of Open, Narr., and Closed. Every row from GAP-01 through GAP-20 carries "
    "a concentric baseline ring and filled inner mark inside the Open column, "
    "showing zero movement since the first draft, while the entire Narr. and "
    "Closed columns stand starkly empty across all twenty rows. Sixteen rows "
    "homed in other chapters appear on white backgrounds with a dark-gray "
    "outer ring and solid black inner circle: GAP-01 whether plans need the "
    "strongest model, gate E-2, B-04; GAP-02 self-reported success and passing "
    "checks not always establishing changed behavior, gate B-01, E-1; GAP-03 "
    "work with no oracle on judgment-heavy tasks, gate Protected check; GAP-04 "
    "long-horizon recovery for restart, settlement, and unknown effects, gate "
    "B-03; GAP-05 reference harness components existing without a qualified "
    "native coding production path, gate Native receipt; GAP-06 agent identity "
    "with shared or borrowed credentials, gate Retire shared service account; "
    "GAP-07 prompt injection and agents choosing their own dependencies, gate "
    "None yet; GAP-08 integration throughput with rebase storms, review "
    "queues, and gate capacity, gate E-10; GAP-09 whether most existing code "
    "is agent-ready, gate Larger dated scan; GAP-10 whether canon conformance "
    "predicts agent success, gate E-3, B-05; GAP-11 whether a canon-tuned "
    "small coder matches a hosted tier, gate E-4, B-09; GAP-12 rights and "
    "privacy in traces and the half-life of a tune, gate B-07 rights; GAP-13 "
    "evaluator gaming by stronger search, gate Prot. eval + log; GAP-16 "
    "protectability of machine-written code, inventorship, and liability, gate "
    "Counsel 3 jur.; GAP-18 end-to-end voice measurement of whole-device "
    "power, turn-taking, interruption, and action correctness, gate E-6; and "
    "GAP-19 single-shot solver first commitment, novelty, and held-out "
    "utility on one artifact, gate E-7, A-07. Four rows homed in this chapter "
    "are highlighted redundantly with a double left rail pairing a teal accent "
    "bar and thin black inner rule, warm-gray row shading across the text and "
    "Open columns, darker horizontal edges, bold identifiers, a heavier black "
    "outer ring, and a filled teal inner diamond: GAP-14 span of supervision "
    "and comprehension debt, gate Attention count; GAP-15 in the reference "
    "forge, release approval and deployment activation stay human by design, "
    "gate Design fact; GAP-17 measuring leverage and cost per validated "
    "outcome, gate B-02, E-1; and GAP-20 no regeneration drill has been run "
    "for this book, gate E-9, A-06. A bottom Total bar reads Total, 20 rows "
    "unchanged since first draft, inverted black 20 under Open, 0 under Narr., "
    "0 under Closed, and E-1 to E-10: 0 run. A single-row legend decodes the "
    "outer ring as first draft, the inner dot as press time open, and the bar "
    "plus diamond as this chapter, above a footer noting that full ruled "
    "wording and closure gates appear in Appendix D and sources are listed in "
    "the caption."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"
assert "\u2014" not in ALT and "\u2014" not in CAPTION, "Em dash found in alt text or caption"

# (gap_id, is_ch21_home, scoped_gap_lines, closure_gate_lines)
ROWS: list[tuple[str, bool, list[str], list[str]]] = [
    ("GAP-01", False, ["Whether plans need the strongest model"], ["E-2, B-04"]),
    (
        "GAP-02",
        False,
        ["Self-reported success; passing checks do not", "always establish the changed behavior"],
        ["B-01, E-1"],
    ),
    ("GAP-03", False, ["Work with no oracle: judgment-heavy tasks"], ["Protected check"]),
    (
        "GAP-04",
        False,
        ["Long-horizon recovery: restart, settlement,", "effects whose outcome is unknown"],
        ["B-03"],
    ),
    (
        "GAP-05",
        False,
        ["Reference harness components exist; no", "qualified native coding production path"],
        ["Native receipt"],
    ),
    (
        "GAP-06",
        False,
        ["Agent identity: shared or borrowed credentials"],
        ["Retire shared", "service account"],
    ),
    (
        "GAP-07",
        False,
        ["Prompt injection; agents choosing their", "own dependencies"],
        ["None yet"],
    ),
    (
        "GAP-08",
        False,
        ["Integration throughput: rebase storms,", "review queues, gate capacity"],
        ["E-10"],
    ),
    ("GAP-09", False, ["Whether most existing code is agent-ready"], ["Larger dated scan"]),
    (
        "GAP-10",
        False,
        ["Whether canon conformance predicts", "agent success"],
        ["E-3, B-05"],
    ),
    (
        "GAP-11",
        False,
        ["Whether a canon-tuned small coder", "matches a hosted tier"],
        ["E-4, B-09"],
    ),
    (
        "GAP-12",
        False,
        ["Rights and privacy in traces;", "the half-life of a tune"],
        ["B-07 (rights)"],
    ),
    ("GAP-13", False, ["Evaluator gaming by stronger search"], ["Prot. eval + log"]),
    ("GAP-14", True, ["Span of supervision and comprehension debt"], ["Attention count"]),
    (
        "GAP-15",
        True,
        ["In the reference forge, release approval and", "deployment activation stay human by design"],
        ["Design fact"],
    ),
    (
        "GAP-16",
        False,
        ["Protectability of machine-written code;", "inventorship; liability"],
        ["Counsel (3 jur.)"],
    ),
    (
        "GAP-17",
        True,
        ["Measuring leverage and cost per", "validated outcome"],
        ["B-02, E-1"],
    ),
    (
        "GAP-18",
        False,
        ["End-to-end voice: whole-device power,", "turn-taking, interruption, action correctness"],
        ["E-6"],
    ),
    (
        "GAP-19",
        False,
        ["Single-shot solver: first commitment,", "novelty, held-out utility on one artifact"],
        ["E-7, A-07"],
    ),
    ("GAP-20", True, ["W-17 lab drill partial hold;", "field drill and counsel open"], ["E-9, A-06"]),
]

# Horizontal layout (pt)
ML = 2.0
MR = W - 2.0  # 365.2
CARD_W = MR - ML  # 363.2

COL_ID_W = 39.0
COL_GAP_W = 171.4
COL_OPEN_W = 26.8
COL_NARR_W = 25.4
COL_CLSD_W = 30.8
COL_GATE_W = 69.8
assert abs(COL_ID_W + COL_GAP_W + COL_OPEN_W + COL_NARR_W + COL_CLSD_W + COL_GATE_W - CARD_W) < 1e-6

X0 = ML  # 2.0
X_GAP = X0 + COL_ID_W  # 41.0
X_OPEN = X_GAP + COL_GAP_W  # 212.4
X_NARR = X_OPEN + COL_OPEN_W  # 239.2
X_CLSD = X_NARR + COL_NARR_W  # 264.6
X_GATE = X_CLSD + COL_CLSD_W  # 295.4
X_END = MR  # 365.2

CX_OPEN = X_OPEN + COL_OPEN_W * 0.5  # 225.8
CX_NARR = X_NARR + COL_NARR_W * 0.5  # 251.9
CX_CLSD = X_CLSD + COL_CLSD_W * 0.5  # 280.0

TX_ID = X0 + 8.0  # 10.0 (clears interior double rail ending at x = 7.45)
TX_GAP = X_GAP + 4.0  # 45.0
TX_GATE = X_GATE + 4.0  # 299.4

# Vertical layout (pt)
Y_KPI_TOP = 34.0
KPI_H = 27.0
Y_KPI_BOT = Y_KPI_TOP + KPI_H  # 61.0

Y_CARD_TOP = 66.5
HDR_H = 17.0
Y_ROWS_TOP = Y_CARD_TOP + HDR_H  # 83.5

ROW_H_1 = 14.8
ROW_H_2 = 21.6
LINE_LEAD = 9.0
TOTAL_H = 17.5

BASELINE_OFFSET = 2.25  # Optical vertical centering offset for 8.0 pt Linux Biolinum O

SPEC = """# Figure 21-3: {title}

- **Figure ID:** fig-21-3 (`figures/ch21/{slug}.svg`)
- **Title:** {title}
- **Kind:** twenty-row dot-track ledger status board (signature exhibit; monochrome-safe single-page print card; horizontal sentence-case labels throughout)
- **Section:** 21.5 (`21.5.1`, Closed, Narrowed, Open; signature exhibit for the chapter)
- **Purpose:** Print the entire twenty-row Gap Ledger on one paperback page at press time, comparing December 11, 2026 status against the first-draft baseline so that zero movement from open to narrowed or closed is immediately unmistakable.
- **Data:** `docs/02-spine.md` Gap Ledger (`GAP-01` to `GAP-20`, tracing ledger rows `R-AD-02`, `R-AD-04`, `R-AD-06`, `R-AD-07`, `R-AD-09`, `R-AD-10`, `R-AD-12`, `R-AD-18`, `R-AD-22`, `R-JK-09`, `R-JY-03`, `R-JY-06`, `R-JY-07`, `R-JY-09`, `R-JY-16`, `X-01`, `X-03`, `X-06`, `X-19`, `X-22`, `G-JK`, `G-TN`, `G-VX`, blockers `B-01` to `B-12`, and author inputs `A-06`, `A-07`), ruled printable row phrasing from `records/gap-lines.md` (`40a534e`), and `docs/07-experiments.md` (`E-1` to `E-10`: all `Not run`), as of December 11, 2026.
- **Elements:** Pure-vector dot-track status board on an opaque white (`#FFFFFF`, `stroke="none"`) backdrop sized at `367.2` pt wide by `539.0` pt tall (`5.10` in by `7.49` in, fitting comfortably beneath the `542.0` pt single-page Amazon KDP card ceiling with room for the caption on a `7 x 10` in page). Set strictly in horizontal `Linux Biolinum O` (`8.0` pt to `11.2` pt), with every non-zero stroke measuring `0.85` pt to `1.25` pt (above KDP's `0.75` pt floor with scaling margin), zero raster `<image>` tags, zero opacity/transparency attributes, zero em dashes, zero `[TOKEN]` markers, and zero `R-*`, `X-*`, or `L-*` ledger IDs inside visible SVG labels:
  - *Header (`y = 0.0` to `28.5` pt):* Bold sentence-case title `The Gap Ledger at press time` (`11.0` pt `#1A1A1A`), flush-right bordered pill `Signature exhibit` (`#E5E5E2` fill, `0.90` pt `#1A1A1A` border), single-line italic subtitle `All twenty rows compared with the first draft: zero narrowed, zero closed.` (`8.0` pt `#5E5E5E`), and full-width `1.20` pt solid `#1A1A1A` divider rule.
  - *Summary KPI strip (`y = 34.0` to `61.0` pt):* Left warm-gray context card (`#E5E5E2`, 10.3% print gray, `0.95` pt `#1A1A1A` border, `3.2` pt interior `#1A1A1A` left stripe) reading `Press-time count: December 11, 2026` and `Baseline: first draft; E-1 to E-10 all not run.`, paired flush with the `Open` column boundary (`x = 212.4` pt) against three equal `48.2` pt status counter tiles: inverted solid `#1A1A1A` `20 / open`, dashed `#5E5E5E` white `0 / narrowed`, and dashed `#5E5E5E` white `0 / closed`.
  - *Framed twenty-row ledger card (`x = 2.0` to `365.2` pt, width `363.2` pt, `y = 66.5` to `492.2` pt, `1.25` pt solid `#1A1A1A` outer border):*
    - *Column header band (`y = 66.5` to `83.5` pt, `8.0` pt bold):* `ID` (`39.0` pt, `#E5E5E2`), `Scoped gap line` (`171.4` pt, `#E5E5E2`), `Open` (`26.8` pt, inverted `#1A1A1A` with white text), `Narr.` (`25.4` pt, `#FFFFFF`), `Closed` (`30.8` pt, `#FFFFFF`), and `Closure gate` (`69.8` pt, `#E5E5E2`).
    - *Twenty rows (`y = 83.5` to `474.7` pt):* Six single-line rows (`14.8` pt tall) and fourteen two-line rows (`21.6` pt tall, `9.0` pt leading) using ruled `records/gap-lines.md` phrasing (seventeen verbatim; `GAP-05`, `GAP-18`, and `GAP-19` tightened slightly while keeping every scope qualifier) paired with each row's closure gate (`E-2, B-04`; `B-01, E-1`; `Protected check`; `B-03`; `Native receipt`; `Retire shared service account`; `None yet`; `E-10`; `Larger dated scan`; `E-3, B-05`; `E-4, B-09`; `B-07 (rights)`; `Prot. eval + log`; `Attention count`; `Design fact`; `Counsel (3 jur.)`; `B-02, E-1`; `E-6`; `E-7, A-07`; `E-9, A-06`). Continuous faint vertical dashed track guides (`0.85` pt `#C9C9C6`) run down the center of `Open`, `Narr.`, and `Closed`, framed by `1.00` pt `#1A1A1A` outer status boundaries and a `0.95` pt `#5E5E5E` threshold rule between `Open` and `Narr.`. Every marker sits atop an opaque row-matched knockout circle breaking the vertical guide rail. Sixteen non-home rows carry white fill, `0.85` pt `#C9C9C6` horizontal dividers, regular `GAP-NN` text, and a dark-gray outer baseline ring (`r = 4.2` pt, `0.90` pt stroke) encircling a solid `#1A1A1A` press-time dot (`r = 2.1` pt) inside `Open`. Four chapter-owned home rows (`GAP-14`, `GAP-15`, `GAP-17`, `GAP-20`) add redundant grayscale-safe encoding: a flush double left rail (`3.0` pt solid `#16697A` accent bar, `1.0` pt white channel, `0.85` pt solid `#1A1A1A` inner rule), `#E5E5E2` row fill across `ID`, `Scoped gap line`, `Open`, and `Closure gate` (leaving `Narr.` and `Closed` starkly white across all twenty rows), `0.90` pt `#5E5E5E` top/bottom edges, bold `GAP-NN` text, a heavier `#1A1A1A` outer baseline ring (`r = 4.3` pt, `1.00` pt stroke), and a filled `#16697A` rotated diamond inside `Open`. Zero marks appear in `Narr.` or `Closed`.
    - *Total bar (`y = 474.7` to `492.2` pt, `1.10` pt solid `#1A1A1A` top rule):* Bold `Total`, `20 rows unchanged since first draft`, inverted solid `#1A1A1A` cell displaying bold white `20` under `Open`, white cells displaying `0` under `Narr.` and `0` under `Closed`, and `E-1 to E-10: 0 run` under `Closure gate`.
  - *Legend and footer (`y = 499.0` to `539.0` pt):* Evenly spaced single-row visual key explaining the hollow outer ring (`Outer ring: first draft`), concentric dot (`Inner dot: press time (open)`), and miniature double-rail shaded swatch beside the ringed diamond (`Bar + diamond: this chapter`), followed by a `0.85` pt `#C9C9C6` horizontal rule and the single-line italic footer `Full ruled wording and closure gates in Appendix D; see the sources in the caption.`
- **The one thing to see:** Across all twenty rows, zero marks have crossed from `Open` into `Narr.` or `Closed`; both right-hand status columns stand completely empty.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch21_gap_ledger.py`. Do not redraw or relabel; change the generator.
"""


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a pure filled rectangle with stroke disabled (zero non-zero stroke risk)."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def box(x: float, y: float, w: float, h: float, fill: str, stroke: str, sw: float, rx: float = 0.0, dash: str = "") -> str:
    """Emit a stroked rectangle enforcing KDP-safe stroke width >= 0.85 pt."""
    assert sw >= 0.85, f"stroke below 0.85 pt: {sw}"
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{d_attr}/>'
    )


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    """Emit a circle with optional stroke (>= 0.85 pt whenever stroked)."""
    if stroke == "none":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85, f"circle stroke below 0.85 pt: {sw}"
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw:.2f}"/>'
    )


def diamond(cx: float, cy: float, r: float, fill: str) -> str:
    """Emit a sharp filled rotated square centered at (cx, cy) with half-diagonal r."""
    d = f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def double_rail(x_inner_left: float, y_top: float, h: float) -> list[str]:
    """Draw the monochrome-safe flush double left rail marking Chapter 21 home rows."""
    bar_w = 3.0
    gap_w = 1.0
    rule_sw = 0.85
    rule_x = x_inner_left + bar_w + gap_w + rule_sw * 0.5
    return [
        fill_rect(x_inner_left, y_top, bar_w, h, ACCENT),
        fill_rect(x_inner_left + bar_w, y_top, gap_w, h, PAPER),
        line(rule_x, y_top, rule_x, y_top + h, stroke=INK, sw=rule_sw),
    ]


def status_mark(cx: float, cy: float, is_home: bool, bg_fill: str) -> list[str]:
    """Draw the concentric open-status glyph atop an opaque guide-rail knockout halo."""
    if is_home:
        return [
            circle(cx, cy, 5.15, fill=bg_fill, stroke="none"),
            circle(cx, cy, 4.25, fill=PAPER, stroke=INK, sw=1.00),
            diamond(cx, cy, 2.75, fill=ACCENT),
        ]
    return [
        circle(cx, cy, 5.05, fill=bg_fill, stroke="none"),
        circle(cx, cy, 4.15, fill=PAPER, stroke=GRAY_DARK, sw=0.90),
        circle(cx, cy, 2.05, fill=INK, stroke="none"),
    ]


def draw_lines(x: float, cy: float, lines: list[str], weight: str = "normal", fill: str = INK, anchor: str = "start") -> list[str]:
    """Vertically center one or two 8.0 pt horizontal text lines on cy."""
    if len(lines) == 1:
        return [text(x, cy + BASELINE_OFFSET, lines[0], size=MIN_PT, weight=weight, fill=fill, anchor=anchor)]
    assert len(lines) == 2, f"expected 1 or 2 lines, got {len(lines)}: {lines!r}"
    half = LINE_LEAD * 0.5
    return [
        text(x, cy - half + BASELINE_OFFSET, lines[0], size=MIN_PT, weight=weight, fill=fill, anchor=anchor),
        text(x, cy + half + BASELINE_OFFSET, lines[1], size=MIN_PT, weight=weight, fill=fill, anchor=anchor),
    ]


def build_svg() -> str:
    row_geom: list[tuple[float, float, str, bool, list[str], list[str]]] = []
    y_cur = Y_ROWS_TOP
    for gid, is_home, glines, clines in ROWS:
        rh = ROW_H_1 if max(len(glines), len(clines)) == 1 else ROW_H_2
        row_geom.append((y_cur, rh, gid, is_home, glines, clines))
        y_cur += rh

    y_rows_bot = round(y_cur, 2)  # 474.70
    y_total_top = y_rows_bot
    y_card_bot = round(y_total_top + TOTAL_H, 2)  # 492.20
    card_h = round(y_card_bot - Y_CARD_TOP, 2)  # 425.70

    body: list[str] = []

    # 1. Opaque white paper backdrop (zero border stroke).
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # 2. Header band.
    body.append(text(ML, 12.6, TITLE, size=11.0, weight="bold", fill=INK, anchor="start"))
    pill_w, pill_h = 77.0, 14.0
    pill_x, pill_y = MR - pill_w, 2.0
    body.append(box(pill_x, pill_y, pill_w, pill_h, fill=SHADE, stroke=INK, sw=0.90, rx=2.2))
    body.append(text(pill_x + pill_w * 0.5, pill_y + pill_h * 0.5 + BASELINE_OFFSET, "Signature exhibit", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        text(
            ML,
            23.6,
            "All twenty rows compared with the first draft: zero narrowed, zero closed.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ML, 28.5, MR, 28.5, stroke=INK, sw=1.20))

    # 3. Summary KPI strip (aligned flush with outer edges and Open column left spine).
    ctx_w = X_OPEN - ML - 4.4  # 206.0 pt
    body.append(box(ML, Y_KPI_TOP, ctx_w, KPI_H, fill=SHADE, stroke=INK, sw=0.95, rx=1.2))
    body.append(fill_rect(ML + 0.48, Y_KPI_TOP + 0.48, 3.2, KPI_H - 0.96, INK))
    body.append(text(ML + 10.2, Y_KPI_TOP + 10.9, "Press-time count: December 11, 2026", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(ML + 10.2, Y_KPI_TOP + 21.3, "8 public pilots archived (App. C); 0 prod rows closed.", size=8.0, fill=INK, anchor="start"))

    tile_gap = 4.1
    tile_w = (MR - X_OPEN - 2.0 * tile_gap) / 3.0  # 48.20 pt
    kpis = [
        ("20", "open", True),
        ("0", "narrowed", False),
        ("0", "closed", False),
    ]
    for idx, (num, label, filled) in enumerate(kpis):
        tx = X_OPEN + idx * (tile_w + tile_gap)
        tcx = tx + tile_w * 0.5
        if filled:
            body.append(box(tx, Y_KPI_TOP, tile_w, KPI_H, fill=INK, stroke=INK, sw=0.95, rx=1.4))
            body.append(text(tcx, Y_KPI_TOP + 12.8, num, size=11.2, weight="bold", fill=PAPER, anchor="middle"))
            body.append(text(tcx, Y_KPI_TOP + 22.3, label, size=8.0, fill=PAPER, anchor="middle"))
        else:
            body.append(box(tx, Y_KPI_TOP, tile_w, KPI_H, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=1.4, dash="3.0,2.0"))
            body.append(text(tcx, Y_KPI_TOP + 12.8, num, size=11.2, weight="bold", fill=GRAY_DARK, anchor="middle"))
            body.append(text(tcx, Y_KPI_TOP + 22.3, label, size=8.0, fill=GRAY_DARK, anchor="middle"))

    # 4. Ledger card interior opaque backdrop.
    body.append(fill_rect(X0, Y_CARD_TOP, CARD_W, card_h, PAPER))

    # 5. Column header fills.
    body.append(fill_rect(X0, Y_CARD_TOP, COL_ID_W + COL_GAP_W, HDR_H, SHADE))
    body.append(fill_rect(X_OPEN, Y_CARD_TOP, COL_OPEN_W, HDR_H, INK))
    body.append(fill_rect(X_NARR, Y_CARD_TOP, COL_NARR_W + COL_CLSD_W, HDR_H, PAPER))
    body.append(fill_rect(X_GATE, Y_CARD_TOP, COL_GATE_W, HDR_H, SHADE))

    # 6. Warm-gray shading on Chapter 21's four home rows (Narr. and Closed stay stark white).
    for y0, rh, _gid, is_home, _glines, _clines in row_geom:
        if is_home:
            body.append(fill_rect(X0, y0, X_NARR - X0, rh, SHADE))
            body.append(fill_rect(X_GATE, y0, X_END - X_GATE, rh, SHADE))

    # 7. Bottom Total bar fills (mirroring the inverted Open column header).
    body.append(fill_rect(X0, y_total_top, COL_ID_W + COL_GAP_W, TOTAL_H, SHADE))
    body.append(fill_rect(X_OPEN, y_total_top, COL_OPEN_W, TOTAL_H, INK))
    body.append(fill_rect(X_NARR, y_total_top, COL_NARR_W + COL_CLSD_W, TOTAL_H, PAPER))
    body.append(fill_rect(X_GATE, y_total_top, COL_GATE_W, TOTAL_H, SHADE))

    # 8. Vertical dashed dot-track lane guides (drawn beneath horizontal rules and markers).
    for cx in (CX_OPEN, CX_NARR, CX_CLSD):
        body.append(line(cx, Y_ROWS_TOP, cx, y_rows_bot, stroke=GRAY_LIGHT, sw=0.85, dash="1.4,2.8"))

    # 9. Horizontal row dividers (regular light gray first, darker home-row boundaries over them).
    for idx in range(1, len(row_geom)):
        yb = row_geom[idx][0]
        body.append(line(X0, yb, X_END, yb, stroke=GRAY_LIGHT, sw=0.85))
    for y0, rh, _gid, is_home, _glines, _clines in row_geom:
        if is_home:
            for yb in (y0, y0 + rh):
                if Y_ROWS_TOP < yb < y_rows_bot:
                    body.append(line(X0, yb, X_NARR, yb, stroke=GRAY_DARK, sw=0.90))
                    body.append(line(X_GATE, yb, X_END, yb, stroke=GRAY_DARK, sw=0.90))

    # 10. Structural horizontal rules enclosing the 20 rows.
    body.append(line(X0, Y_ROWS_TOP, X_END, Y_ROWS_TOP, stroke=INK, sw=1.10))
    body.append(line(X0, y_total_top, X_END, y_total_top, stroke=INK, sw=1.10))

    # 11. Vertical column dividers.
    body.append(line(X_GAP, Y_CARD_TOP, X_GAP, y_card_bot, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(X_OPEN, Y_CARD_TOP, X_OPEN, y_card_bot, stroke=INK, sw=1.00))
    body.append(line(X_NARR, Y_CARD_TOP, X_NARR, y_card_bot, stroke=GRAY_DARK, sw=0.95))
    body.append(line(X_CLSD, Y_CARD_TOP, X_CLSD, y_card_bot, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(X_GATE, Y_CARD_TOP, X_GATE, y_card_bot, stroke=INK, sw=1.00))

    # 12. Interior flush double left rails on Chapter 21's four home rows.
    outer_sw = 1.25
    rail_x = X0 + outer_sw * 0.5
    for y0, rh, _gid, is_home, _glines, _clines in row_geom:
        if is_home:
            body.extend(double_rail(rail_x, y0 + 0.45, rh - 0.90))

    # 13. Crisp solid ink outer border framing the entire ledger card.
    body.append(box(X0, Y_CARD_TOP, CARD_W, card_h, fill="none", stroke=INK, sw=outer_sw))

    # 14. Column header text.
    hdr_y = Y_CARD_TOP + HDR_H * 0.5 + BASELINE_OFFSET
    body.append(text(TX_ID, hdr_y, "ID", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(TX_GAP, hdr_y, "Scoped gap line", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(CX_OPEN, hdr_y, "Open", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(CX_NARR, hdr_y, "Narr.", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(CX_CLSD, hdr_y, "Closed", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(TX_GATE, hdr_y, "Closure gate", size=8.0, weight="bold", fill=INK, anchor="start"))

    # 15. Row text and concentric dot-track status glyphs (all 20 inside Open).
    for y0, rh, gid, is_home, glines, clines in row_geom:
        cy = y0 + rh * 0.5
        bg = SHADE if is_home else PAPER
        body.extend(status_mark(CX_OPEN, cy, is_home, bg))
        body.append(text(TX_ID, cy + BASELINE_OFFSET, gid, size=8.0, weight="bold" if is_home else "normal", fill=INK, anchor="start"))
        body.extend(draw_lines(TX_GAP, cy, glines, weight="normal", fill=INK, anchor="start"))
        body.extend(draw_lines(TX_GATE, cy, clines, weight="normal", fill=INK, anchor="start"))

    # 16. Bottom Total bar text.
    tot_y = y_total_top + TOTAL_H * 0.5 + BASELINE_OFFSET
    body.append(text(TX_ID, tot_y, "Total", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(TX_GAP, tot_y, "20 prod/legal rows open (8 public pilots run)", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(CX_OPEN, tot_y, "20", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(CX_NARR, tot_y, "0", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(CX_CLSD, tot_y, "0", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(TX_GATE, tot_y, "8 pilots; prod open", size=8.0, fill=INK, anchor="start"))

    # 17. Single-row monochrome-safe legend (symmetrically balanced across [ML, MR]).
    leg_cy = 507.0
    leg_ty = leg_cy + BASELINE_OFFSET

    # Item 1: outer ring (first-draft baseline)
    body.append(circle(10.8, leg_cy, 4.15, fill=PAPER, stroke=GRAY_DARK, sw=0.90))
    body.append(text(18.8, leg_ty, "Outer ring: first draft", size=8.0, fill=INK, anchor="start"))

    # Item 2: concentric filled circle (press-time open, other chapters)
    body.append(circle(118.2, leg_cy, 4.15, fill=PAPER, stroke=GRAY_DARK, sw=0.90))
    body.append(circle(118.2, leg_cy, 2.05, fill=INK, stroke="none"))
    body.append(text(126.2, leg_ty, "Inner dot: press time (open)", size=8.0, fill=INK, anchor="start"))

    # Item 3: double-rail shaded row swatch + ringed accent diamond (this chapter's 4 home rows)
    sw_x, sw_y, sw_w, sw_h = 241.0, leg_cy - 5.2, 13.5, 10.4
    body.append(fill_rect(sw_x, sw_y, sw_w, sw_h, SHADE))
    body.extend(double_rail(sw_x + 0.42, sw_y + 0.42, sw_h - 0.84))
    body.append(box(sw_x, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.85))
    body.append(circle(262.2, leg_cy, 4.25, fill=PAPER, stroke=INK, sw=1.00))
    body.append(diamond(262.2, leg_cy, 2.75, fill=ACCENT))
    body.append(text(270.2, leg_ty, "Bar + diamond: this chapter", size=8.0, fill=INK, anchor="start"))

    # 18. Footer rule and single-line italic source note.
    body.append(line(ML, 520.2, MR, 520.2, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            ML,
            531.6,
            "Full ruled wording and closure gates in Appendix D; see the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found in SVG output"
    return out


def main() -> int:
    out_dir = FIGURES / "ch21"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(build_svg(), encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(SPEC.format(title=TITLE, slug=SLUG, caption=CAPTION, alt=ALT), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
