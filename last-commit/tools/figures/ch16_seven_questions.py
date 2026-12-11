#!/usr/bin/env python3
"""Draw Figure 16-2: Seven questions mapped to the nine campaign-card fields.

Pure-vector, Amazon KDP-compliant sequential decision-filter diagram for
Section 16.1 (Seven Questions Before You Believe a Claim) of *The Last Commit*,
built using tools/figures/theme.py.

Data-free structural template diagram (Data: none; zero fabricated private
metrics, zero empirical claims, zero pooled rates). Maps the seven ordered
claim-sorting audit questions (Q1 to Q7) onto the nine fixed campaign-card
fields (F1 to F9, Table 16-1), showing the missing-answer stop exit beside each
gate and the cross-field tier noun cap linking evaluator tier (F2) to status
and boundary (F8):

  - Left column (If unanswered): seven rounded stop tags paired with dashed
    leftward open-triangle-head exit arrows (No objective,
    No judge, No noun cap, Unbounded cost, No baseline, Survivor bias, Hold
    or blank). Redundantly encoded for grayscale printing with dashed borders,
    tinted fills, and analytically clipped 45-degree diagonal hatching along
    each tag's left stripe (perpendicular spacing 5.0 pt, stroke 0.85 pt).
  - Center column (Sequential audit gates): rounded stadium trigger
    "Invention claim enters" feeding Q1 Chooser through Q7 Status and rights
    top-to-bottom via solid black filled-head downward arrows (every bare
    shaft strictly >= 12.0 pt, stopping 0.80 pt clear of box borders). Each
    gate prints its inverted monochrome Q-badge, short label, and the full
    audit question in horizontal sentence case.
  - Mapping gutter: solid accent horizontal connectors and grouping brackets
    with zero wire crossings (Q1 -> F1, Q2 + Q3 -> F2, Q4 -> F3 to F4,
    Q5 -> F5 and F6, Q6 -> F7, Q7 -> F8 to F9), every visible bare horizontal
    shaft strictly >= 12.0 pt and stopping 0.80 pt clear of boxes and brackets.
  - Right column (Nine-field record): accent-outlined Campaign card container
    topped by a doubled black-and-accent bar (distinct in monochrome print),
    housing all nine verbatim card fields F1 to F9 grouped with left accent
    bars. Field F2 holds two sub-rows separating evaluator from the three
    non-interchangeable tiers (Screen, Report, Physical).
  - Right outer gutter: dash-dot accent coupling rail starting from a filled
    diamond at F2's tier sub-row and terminating in a filled arrowhead at F8,
    representing the rule that evaluator tier caps the allowed noun in field 8
    (completing Q2 + Q3 -> F2 + F8 with zero line crossings).
  - Bottom convergence row: compact stop-column reminder aligned beside a
    double-bordered focal outcome banner ("Readable headline result and allowed
    noun") with a native vector checkmark badge, fed only after all seven gates
    pass and all nine card fields map.
  - Single-row monochrome-safe legend and one-line template footer.

Geometry: 367.2 pt (5.10 in) wide by 540.0 pt tall (<= 545.0 pt KDP single-page
budget including caption). Opaque PAPER backdrop rect (stroke="none").
Typography: Linux Biolinum O only; every text element >= 8.0 pt.
Strokes: every non-zero stroke-width >= 0.85 pt (clearing KDP's 0.75 pt floor).
Zero em dashes (U+2014) anywhere in SVG source, visible text, or spec.
Zero double quotes or braces inside Alt text.
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    TINT,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

FIG_ID = "fig-16-2"
SLUG = "fig-16-2-seven-questions-gate"
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
H = 540.0  # fits one 7 x 10 in paperback page with caption (<= 545.0 pt)

CLEAR = 0.80  # stroke-clear margin separating arrow tips/starts from box edges

TITLE = "Seven questions mapped to the nine campaign-card fields"
SUBTITLE = "Check each gate in order before reading a score; missing answers exit on the left."
FOOTER = (
    "Data-free template; uncleared cards print blank, and held nulls "
    "record denominator and interval in F6."
)

CAPTION = (
    "Figure 16-2. The seven claim-sorting questions mapped onto fields one through "
    "nine of the campaign card, with the missing-answer exit beside each gate."
)

# Zero double quotes, curly quotes, braces, or em dashes in ALT (also SVG <desc>).
ALT = (
    "A three-column vertical sequential decision-filter diagram mapping seven audit "
    "questions onto the nine fields of a campaign card, with a missing-answer exit "
    "beside every gate. A pill at the top of the center column reads Invention claim "
    "enters and points downward through seven numbered white gate boxes linked in "
    "order by solid black downward arrows labeled Yes at the first step: Q1 Chooser, "
    "asking Who chose the objective; Q2 Evaluator, asking What judged it; Q3 Tier, "
    "asking At what tier; Q4 Budget, asking What was the budget; Q5 Control, asking "
    "What did random search do with the same budget; Q6 Discards, asking What was "
    "discarded; and Q7 Status and rights, asking What is the status today, and who "
    "holds the rights. From the left side of each gate, a dashed gray arrow with an "
    "open triangular head, labeled No at the first step, points left to a tinted, "
    "dashed-border stop tag carrying a diagonally hatched left stripe: No objective "
    "beside Q1, No judge beside Q2, No noun cap beside Q3, Unbounded cost beside Q4, "
    "No baseline beside Q5, Survivor bias beside Q6, and Hold or blank beside Q7. "
    "From the right side of the gates, solid accent arrows and grouping brackets map "
    "with no crossings into a nine-field Campaign card container framed in accent "
    "with a doubled black-and-accent top bar and subtitle Table 16-1 template: Q1 "
    "maps to F1 Objective and chooser, named person; Q2 and Q3 merge through a "
    "bracket into F2 Evaluator and tier, showing three tier tags Screen, Report, and "
    "Physical; Q4 maps through a bracket to F3 Algorithm and search structure and F4 "
    "Budget and compute; Q5 maps through a bracket to F5 Equal-budget control and F6 "
    "Result, denominator, and interval or held null; Q6 maps to F7 Failures and "
    "discarded work; and Q7 maps through a bracket to F8 Current status and boundary "
    "and F9 Rights and provenance. Along the far right margin outside the card, a "
    "dash-dot accent arrow beginning at a filled diamond beside the tier sub-row of "
    "F2 drops cleanly down to F8 to show that the evaluator tier caps the allowed "
    "noun repeated in field 8. At the bottom left, a dashed stop reminder box with "
    "an X icon reads Stop reading headline score. At the bottom right, downward "
    "arrows labeled All 7 answered from Q7 and All 9 mapped from the campaign card "
    "enter a double-bordered focal box with a checkmark icon reading Readable "
    "headline result and allowed noun. A single-row legend decodes pass gate, "
    "missing stop, maps to field, and tier caps F8 noun above a footer note stating "
    "that this is a data-free template where uncleared cards print blank and held "
    "nulls record denominator and interval in F6."
)

SPEC = """# Figure 16-2: {title}

- **Figure ID:** fig-16-2 (`figures/ch16/fig-16-2-seven-questions-gate.svg`)
- **Title:** {title}
- **Kind:** sequential decision-filter and schema-mapping diagram (three-column vertical template; horizontal sentence-case labels throughout, `docs/04-format.md`, Figures)
- **Section:** 16.1 (Seven Questions Before You Believe a Claim, `s01-seven-questions-before-you-believe-a-claim.md`; placed after 16.1.5 before the `Questions to Ask.` box, bridging into Table 16-1 in 16.2)
- **Purpose:** Show how the seven ordered claim-sorting questions map onto fields 1 through 9 of a campaign card and halt unsupported claims before a reader accepts a headline score or noun.
- **Data:** none (data-free structural template diagram; makes no empirical claim, cites no ledger IDs, prints no private metrics, and pools no campaigns)
- **Elements:** Opaque white backdrop at full 5.10 in (`367.2 pt`) printed text width by `540.0 pt` height; header block with bold sentence-case title, right-aligned dashed `Card template` pill, one-line subtitle, and a full-width `1.20 pt` solid ink rule; three aligned column headers (`If unanswered`, `Sequential audit gates`, `Nine-field record`) distinguished by dashed gray, solid ink, and solid accent underlines. Center column holds an inverted black stadium pill (`Invention claim enters`) linked top-to-bottom by solid black filled-head downward arrows (`1.10 pt`, bare shafts all `>= 12.8 pt`, stopping `0.80 pt` clear of box edges, with `Yes` placed beside the first transition) through seven white rounded gate cards (`1.10 pt` solid ink border, tinted top strip, inverted black `Q1` to `Q7` badge, bold short label, and the full audit question): `Q1 Chooser` (`Who chose the objective?`), `Q2 Evaluator` (`What judged it?`), `Q3 Tier` (`At what tier?`), `Q4 Budget` (`What was the budget?`), `Q5 Control` (`What did random search do with the same budget?`), `Q6 Discards` (`What was discarded?`), and `Q7 Status and rights` (`What is the status today, and who holds the rights?`). Left column holds seven aligned missing-answer stop tags fed by leftward dashed dark-gray arrows (`0.90 pt`, open white-filled triangular heads, bare shafts `12.9 pt`, stopping `0.80 pt` clear of box edges, with `No` above the first exit); each stop tag carries a tinted fill, a dashed `0.90 pt` dark-gray border, and an analytically clipped 45-degree diagonal-hatched left stripe (`5.0 pt` perpendicular spacing, `0.85 pt` dark-gray stroke) for grayscale distinction: `No objective`, `No judge`, `No noun cap`, `Unbounded cost`, `No baseline`, `Survivor bias`, and `Hold or blank`. Mapping gutter holds solid accent horizontal arrows and square brackets (`1.15 pt`, filled accent heads, zero line crossings, bare horizontal shafts all `>= 14.3 pt`, stopping `0.80 pt` clear of box and bracket strokes) joining `Q1` to `F1`, `Q2` and `Q3` (merged bracket) to `F2`, `Q4` to the paired bracket `F3` and `F4`, `Q5` to the paired bracket `F5` and `F6`, `Q6` to `F7`, and `Q7` to the paired bracket `F8` and `F9`. Right column renders the `Campaign card` (`Table 16-1 template`) inside a tinted container bordered in `1.20 pt` solid accent with a doubled black-and-accent top header bar (`2.40 pt` ink, `1.80 pt` white channel, `1.80 pt` accent) for black-and-white distinction, holding all nine white rounded field rows with bold bordered `F1` to `F9` badges and `2.0 pt` internal accent group bars: `F1 Objective and chooser` (`Named person`), two-compartment `F2 Evaluator and tier` (`What judged it` above three bordered tier tags `Screen`, `Report`, and `Physical`, styled dashed gray, solid ink, and top-capped solid accent respectively, with note `Tier caps F8 noun`), `F3 Algorithm and search structure`, `F4 Budget and compute` (`Fixed before run`), `F5 Equal-budget control` (`Same-budget random`), `F6 Result, denominator, and interval (or null)`, `F7 Failures and discarded work`, `F8 Current status and boundary` (`Repeats F2 tier`), and `F9 Rights and provenance`. Outer right gutter carries a dash-dot accent coupling rail (`1.15 pt`, dasharray `4.5,2.2,1.2,2.2`) anchored by a filled diamond beside F2's tier compartment and ending in a filled arrowhead at F8 (stopping `0.80 pt` clear on both ends; terminal bare horizontal shaft `13.1 pt`, vertical shaft `214.7 pt`), expressing the `Q2 + Q3` to `F2 + F8` noun-cap constraint without a single line crossing. Bottom convergence row pairs a dashed stop-column summary (`X` badge, `Stop reading headline score`) beside a focal double-bordered outcome box (`1.30 pt` ink outer frame, `1.80 pt` white channel, `1.05 pt` accent inner frame, tinted fill, inverted accent circle with vector checkmark, `Readable headline result and allowed noun`), reached by downward arrows `All 7 answered` from `Q7` and `All 9 mapped` from the campaign card. Bottom band holds a `0.85 pt` light-gray divider rule, a single-row four-item monochrome-safe connector legend (`Pass gate (yes)`, `Missing (stop)`, `Maps to field`, `Tier caps F8 noun`), and a one-line footer noting that uncleared cards print blank and held nulls record denominator and interval in `F6`.
- **The one thing to see:** A claim cannot reach a readable result or allowed noun without passing all seven gates into a matching campaign-card field.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch16_seven_questions.py`. Do not redraw or relabel; change the generator.
"""

# Horizontal geometry across W = 367.2 pt (6.0 pt outer left/right safe margin).
MX_L = 6.0
STOP_X, STOP_W = 6.0, 73.0       # 6.0 .. 79.0
GAP1_W = 19.5                    # 79.0 .. 98.5 (exit arrow bare shaft = 12.9 pt)
GATE_X = STOP_X + STOP_W + GAP1_W
GATE_W = 107.0                   # 98.5 .. 205.5
GATE_CX = GATE_X + GATE_W / 2.0  # 152.0
GAP2_W = 25.0                    # 205.5 .. 230.5 (map arrow bare shaft >= 14.3 pt)
CARD_X = GATE_X + GATE_W + GAP2_W
CARD_W = 110.0                   # 230.5 .. 340.5
CARD_CX = CARD_X + CARD_W / 2.0  # 285.5
RAIL_X = 359.2                   # outer right gutter rail (340.5 .. 361.2)
MX_R_END = 361.2                 # W - 6.0


@dataclass(frozen=True)
class Gate:
    code: str
    short: str
    question: tuple[str, ...]
    stop_label: str
    y: float
    h: float

    @property
    def y_bot(self) -> float:
        return self.y + self.h

    @property
    def y_mid(self) -> float:
        return self.y + self.h / 2.0


@dataclass(frozen=True)
class FieldRow:
    code: str
    lines: tuple[str, ...]
    note: str
    y: float
    h: float

    @property
    def y_bot(self) -> float:
        return self.y + self.h

    @property
    def y_mid(self) -> float:
        return self.y + self.h / 2.0


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.5,
) -> list[str]:
    """Return analytically clipped 45-degree '/' hatch lines inside a rectangle."""
    assert perp_step >= 5.0, f"hatch spacing below 5.0 pt: {perp_step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    step_c = perp_step * math.sqrt(2.0)
    c_min = x0 + y0 + step_c * 0.5
    c_max = x1 + y1 - step_c * 0.25
    elems: list[str] = []
    c = c_min
    while c <= c_max:
        # Intersect x + y = c with [x0, x1] x [y0, y1].
        px_a = max(x0, c - y1)
        px_b = min(x1, c - y0)
        if px_b - px_a >= 0.6:
            py_a = c - px_a
            py_b = c - px_b
            elems.append(line(px_a, py_a, px_b, py_b, stroke=stroke, sw=sw))
        c += step_c
    return elems


def arrow_h(
    x_start: float,
    x_tip: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.0,
    dash: str = "",
    head_len: float = 5.0,
    head_half_h: float = 2.9,
    open_head: bool = False,
    min_bare: float = 12.0,
) -> list[str]:
    """Draw a horizontal arrow with explicit polygon head and asserted bare shaft."""
    assert sw >= 0.80, f"stroke below 0.80 pt: {sw}"
    direction = 1.0 if x_tip > x_start else -1.0
    x_base = x_tip - direction * head_len
    bare = abs(x_base - x_start)
    assert bare >= min_bare - 1e-6, (
        f"horizontal arrow bare shaft {bare:.2f} pt < {min_bare:.1f} pt "
        f"({x_start:.2f} -> {x_tip:.2f} at y={y:.2f})"
    )
    shaft = line(x_start, y, x_base, y, stroke=stroke, sw=sw, dash=dash)
    tip_d = (
        f"M{x_tip:.2f},{y:.2f} "
        f"L{x_base:.2f},{y - head_half_h:.2f} "
        f"L{x_base:.2f},{y + head_half_h:.2f} Z"
    )
    if open_head:
        head = (
            f'<path d="{tip_d}" fill="{PAPER}" stroke="{stroke}" '
            f'stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
        )
    else:
        head = f'<path d="{tip_d}" fill="{stroke}" stroke="none"/>'
    return [shaft, head]


def arrow_v(
    x: float,
    y_start: float,
    y_tip: float,
    stroke: str = INK,
    sw: float = 1.1,
    dash: str = "",
    head_len: float = 5.0,
    head_half_w: float = 3.0,
    min_bare: float = 12.0,
) -> list[str]:
    """Draw a vertical arrow with explicit filled polygon head and asserted bare shaft."""
    assert sw >= 0.80, f"stroke below 0.80 pt: {sw}"
    direction = 1.0 if y_tip > y_start else -1.0
    y_base = y_tip - direction * head_len
    bare = abs(y_base - y_start)
    assert bare >= min_bare - 1e-6, (
        f"vertical arrow bare shaft {bare:.2f} pt < {min_bare:.1f} pt "
        f"({y_start:.2f} -> {y_tip:.2f} at x={x:.2f})"
    )
    shaft = line(x, y_start, x, y_base, stroke=stroke, sw=sw, dash=dash)
    tip_d = (
        f"M{x:.2f},{y_tip:.2f} "
        f"L{x - head_half_w:.2f},{y_base:.2f} "
        f"L{x + head_half_w:.2f},{y_base:.2f} Z"
    )
    head = f'<path d="{tip_d}" fill="{stroke}" stroke="none"/>'
    return [shaft, head]


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    if stroke != "none":
        assert sw >= 0.80, f"circle stroke below 0.80 pt: {sw}"
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'
    )


def diamond(cx: float, cy: float, rx: float, ry: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    if stroke != "none":
        assert sw >= 0.80, f"diamond stroke below 0.80 pt: {sw}"
    d = (
        f"M{cx:.2f},{cy - ry:.2f} L{cx + rx:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + ry:.2f} L{cx - rx:.2f},{cy:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def draw_header(body: list[str]) -> None:
    """Top title block, dashed template tag, subtitle, and solid ink divider."""
    body.append(text(MX_L, 17.5, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))

    pill_w, pill_h = 56.5, 13.4
    pill_x, pill_y = MX_R_END - pill_w, 7.6
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.2, dash="2.6,1.8"))
    body.append(text(pill_x + pill_w / 2.0, pill_y + 9.2, "Card template", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(text(MX_L, 29.5, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(MX_L, 35.4, MX_R_END, 35.4, stroke=INK, sw=1.20))

    # Three aligned column labels with distinct monochrome-safe underlines.
    hdr_y = 48.2
    rule_y = 52.0
    body.append(text(STOP_X + STOP_W / 2.0, hdr_y, "If unanswered", size=8.0, weight="bold", fill=GRAY_DARK))
    body.append(line(STOP_X, rule_y, STOP_X + STOP_W, rule_y, stroke=GRAY_DARK, sw=0.90, dash="3.0,2.0"))

    body.append(text(GATE_CX, hdr_y, "Sequential audit gates", size=8.0, weight="bold", fill=INK))
    body.append(line(GATE_X, rule_y, GATE_X + GATE_W, rule_y, stroke=INK, sw=1.05))

    body.append(text(CARD_CX, hdr_y, "Nine-field record", size=8.0, weight="bold", fill=ACCENT))
    body.append(line(CARD_X, rule_y, CARD_X + CARD_W, rule_y, stroke=ACCENT, sw=1.15))


def draw_stop_tag(body: list[str], label: str, y_mid: float) -> None:
    """Left-column missing-answer exit card with hatched left stripe and dashed frame."""
    h = 24.0
    y = y_mid - h / 2.0
    stripe_w = 4.8
    body.append(rect(STOP_X, y, STOP_W, h, fill=TINT, stroke="none", sw=0, rx=2.0))
    body.extend(diag_hatch_rect(STOP_X + 0.4, y + 0.4, stripe_w, h - 0.8, perp_step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.2))
    body.append(line(STOP_X + stripe_w + 0.4, y + 0.5, STOP_X + stripe_w + 0.4, y + h - 0.5, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(STOP_X, y, STOP_W, h, fill="none", stroke=GRAY_DARK, sw=0.90, rx=2.0, dash="3.0,1.9"))
    tx = STOP_X + stripe_w + 0.4 + (STOP_W - stripe_w - 0.4) / 2.0
    body.append(text(tx, y_mid + 2.7, label, size=8.0, weight="bold", fill=INK, anchor="middle"))


def draw_gate(body: list[str], g: Gate) -> None:
    """Center-column sequential audit gate with inverted monochrome Q-badge."""
    hdr_h = 13.0
    badge_w = 19.2
    # Main white body.
    body.append(rect(GATE_X, g.y, GATE_W, g.h, fill=PAPER, stroke="none", sw=0, rx=2.4))
    # Tinted header bar (square bottom, inset cleanly inside rounded border).
    body.append(rect(GATE_X + 0.5, g.y + 0.5, GATE_W - 1.0, hdr_h - 0.5, fill=TINT, stroke="none", sw=0, rx=1.8))
    body.append(rect(GATE_X + 0.5, g.y + hdr_h - 3.0, GATE_W - 1.0, 3.0, fill=TINT, stroke="none", sw=0))
    # Inverted solid ink badge holding Q1..Q7.
    body.append(rect(GATE_X + 0.5, g.y + 0.5, badge_w, hdr_h - 0.5, fill=INK, stroke="none", sw=0, rx=1.6))
    body.append(rect(GATE_X + badge_w - 2.0, g.y + 0.5, 2.5, hdr_h - 0.5, fill=INK, stroke="none", sw=0))
    body.append(rect(GATE_X + 0.5, g.y + hdr_h - 2.6, badge_w, 2.6, fill=INK, stroke="none", sw=0))
    # Bottom rule under gate header.
    body.append(line(GATE_X + 0.5, g.y + hdr_h, GATE_X + GATE_W - 0.5, g.y + hdr_h, stroke=GRAY_LIGHT, sw=0.85))
    # Crisp outer border.
    body.append(rect(GATE_X, g.y, GATE_W, g.h, fill="none", stroke=INK, sw=1.10, rx=2.4))

    # Gate number and short title.
    body.append(text(GATE_X + 0.5 + badge_w / 2.0, g.y + 9.4, g.code, size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(GATE_X + badge_w + 4.8, g.y + 9.5, g.short, size=8.2, weight="bold", fill=INK, anchor="start"))

    # Full audit question centered vertically in the lower region.
    body_top = g.y + hdr_h
    body_h = g.h - hdr_h
    if len(g.question) == 1:
        body.append(text(GATE_CX, body_top + body_h / 2.0 + 2.6, g.question[0], size=8.0, fill=INK, anchor="middle"))
    else:
        leading = 9.5
        block_mid = body_top + body_h / 2.0
        body.append(text(GATE_CX, block_mid - leading / 2.0 + 2.5, g.question[0], size=8.0, fill=INK, anchor="middle"))
        body.append(text(GATE_CX, block_mid + leading / 2.0 + 2.5, g.question[1], size=8.0, fill=INK, anchor="middle"))


def draw_badge_f(body: list[str], x: float, y_center: float, code: str) -> None:
    """Small monochrome-safe field code pill inside a campaign-card row."""
    bw, bh = 16.0, 12.2
    by = y_center - bh / 2.0
    body.append(rect(x, by, bw, bh, fill=TINT, stroke=ACCENT, sw=0.90, rx=1.8))
    body.append(text(x + bw / 2.0, y_center + 2.7, code, size=8.0, weight="bold", fill=INK, anchor="middle"))


def draw_field_row(body: list[str], f: FieldRow, inner_x: float, inner_w: float) -> None:
    """Standard campaign-card field row (F1, F3 to F9)."""
    body.append(rect(inner_x, f.y, inner_w, f.h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.8))
    draw_badge_f(body, inner_x + 3.0, f.y_mid, f.code)

    tx = inner_x + 22.2
    all_lines: list[tuple[str, str, str, str]] = [
        (ln, "normal", "normal", INK) for ln in f.lines
    ]
    if f.note:
        all_lines.append((f.note, "normal", "italic", GRAY_DARK))

    if len(all_lines) == 1:
        txt, wt, st, fl = all_lines[0]
        body.append(text(tx, f.y_mid + 2.6, txt, size=8.0, weight=wt, style=st, fill=fl, anchor="start"))
    elif len(all_lines) == 2:
        leading = 9.3
        for idx, (txt, wt, st, fl) in enumerate(all_lines):
            ly = f.y_mid + (idx - 0.5) * leading + 2.5
            body.append(text(tx, ly, txt, size=8.0, weight=wt, style=st, fill=fl, anchor="start"))
    else:
        leading = 8.9
        for idx, (txt, wt, st, fl) in enumerate(all_lines):
            ly = f.y_mid + (idx - 1.0) * leading + 2.5
            body.append(text(tx, ly, txt, size=8.0, weight=wt, style=st, fill=fl, anchor="start"))


def draw_field_f2(body: list[str], y: float, h: float, inner_x: float, inner_w: float) -> float:
    """Two-compartment field F2 showing Evaluator above the three tiers; returns tier exit y."""
    split_y = y + 25.0
    body.append(rect(inner_x, y, inner_w, h, fill=PAPER, stroke=ACCENT, sw=0.95, rx=1.8))

    # Upper sub-row: F2 label and evaluator description.
    up_mid = (y + split_y) / 2.0
    draw_badge_f(body, inner_x + 3.0, up_mid, "F2")
    tx = inner_x + 22.2
    body.append(text(tx, up_mid - 2.0, "Evaluator and tier", size=8.0, weight="normal", fill=INK, anchor="start"))
    body.append(text(tx, up_mid + 7.2, "What judged it", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Internal dashed divider clearing the 0.80 pt stroke floor.
    body.append(line(inner_x + 2.5, split_y, inner_x + inner_w - 2.5, split_y, stroke=GRAY_LIGHT, sw=0.85, dash="2.5,1.8"))

    # Lower sub-row: three escalating non-interchangeable tier chips + F8 cap note.
    chip_y = split_y + 4.8
    chip_h = 13.0
    pad_x = 3.2
    gap_c = 2.0
    widths = (29.4, 29.4, 33.4)
    assert abs(sum(widths) + 2 * gap_c + 2 * pad_x - inner_w) < 0.05
    cx = inner_x + pad_x
    specs = (
        ("Screen", PAPER, GRAY_DARK, 0.85, "2.2,1.4", "normal"),
        ("Report", TINT, INK, 0.85, "", "normal"),
        ("Physical", TINT, ACCENT, 1.05, "", "normal"),
    )
    for (lbl, fl, st, sw, dsh, wt), cw in zip(specs, widths):
        body.append(rect(cx, chip_y, cw, chip_h, fill=fl, stroke=st, sw=sw, rx=1.4, dash=dsh))
        if lbl == "Physical":
            # Extra solid top bar gives Physical a third non-color cue in grayscale.
            body.append(line(cx + 0.8, chip_y + 1.15, cx + cw - 0.8, chip_y + 1.15, stroke=INK, sw=1.10))
        ty = chip_y + (9.55 if lbl == "Physical" else 9.2)
        body.append(text(cx + cw / 2.0, ty, lbl, size=8.0, weight=wt, fill=INK, anchor="middle"))
        cx += cw + gap_c

    note_y = chip_y + chip_h + 10.6
    body.append(text(inner_x + inner_w / 2.0, note_y, "Tier caps F8 noun", size=8.0, style="italic", fill=ACCENT, anchor="middle"))
    return note_y - 2.6


def draw_bracket_merge_right(
    body: list[str],
    x_left: float,
    x_spine: float,
    y_top: float,
    y_bot: float,
    y_out: float,
    x_tip: float,
    color: str = ACCENT,
    sw: float = 1.15,
) -> None:
    """Two-to-one right-pointing merge bracket with asserted horizontal bare arrow shaft."""
    assert y_top < y_out < y_bot, "merge outlet must lie between top and bottom inputs"
    d = (
        f"M{x_left:.2f},{y_top:.2f} L{x_spine:.2f},{y_top:.2f} "
        f"L{x_spine:.2f},{y_bot:.2f} L{x_left:.2f},{y_bot:.2f}"
    )
    body.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
    body.extend(arrow_h(x_spine, x_tip, y_out, stroke=color, sw=sw, head_len=4.9, head_half_h=2.8, min_bare=12.0))


def draw_bracket_split_right(
    body: list[str],
    x_start: float,
    x_spine: float,
    x_right: float,
    y_in: float,
    y_top: float,
    y_bot: float,
    color: str = ACCENT,
    sw: float = 1.15,
) -> None:
    """One-to-two right-pointing arrow feeding an opening vertical pair bracket."""
    assert y_top <= y_in <= y_bot, f"split input y={y_in:.2f} outside bracket [{y_top:.2f}, {y_bot:.2f}]"
    body.extend(arrow_h(x_start, x_spine - CLEAR, y_in, stroke=color, sw=sw, head_len=4.8, head_half_h=2.8, min_bare=12.0))
    d = (
        f"M{x_right:.2f},{y_top:.2f} L{x_spine:.2f},{y_top:.2f} "
        f"L{x_spine:.2f},{y_bot:.2f} L{x_right:.2f},{y_bot:.2f}"
    )
    body.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')


def draw_group_bar(body: list[str], x: float, y_top: float, y_bot: float) -> None:
    """Internal left accent marker bar binding paired rows inside the campaign card."""
    body.append(line(x, y_top + 1.4, x, y_bot - 1.4, stroke=ACCENT, sw=2.10))


def draw() -> str:
    body: list[str] = []

    # Opaque PAPER backdrop rectangle (required for clean PDF/print compositing).
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    draw_header(body)

    # Top entry trigger pill above the center gate column.
    entry_x, entry_y, entry_w, entry_h = GATE_X + 2.0, 58.0, GATE_W - 4.0, 18.0
    body.append(rect(entry_x, entry_y, entry_w, entry_h, fill=INK, stroke=INK, sw=1.00, rx=9.0))
    body.append(text(GATE_CX, entry_y + 11.7, "Invention claim enters", size=8.0, weight="bold", fill=PAPER))

    # Subtle alignment cue above the left exit column.
    body.append(text(STOP_X + STOP_W / 2.0, 65.4, "Pause before", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(text(STOP_X + STOP_W / 2.0, 74.6, "reading score", size=8.0, style="italic", fill=GRAY_DARK))

    # Seven sequential audit gates (every inter-gate vertical gap = 19.4 pt -> bare shaft = 12.8 pt).
    gates = [
        Gate("Q1", "Chooser", ("Who chose the objective?",), "No objective", 96.0, 31.0),
        Gate("Q2", "Evaluator", ("What judged it?",), "No judge", 146.4, 30.5),
        Gate("Q3", "Tier", ("At what tier?",), "No noun cap", 196.3, 30.5),
        Gate("Q4", "Budget", ("What was the budget?",), "Unbounded cost", 246.2, 31.0),
        Gate("Q5", "Control", ("What did random search do", "with the same budget?"), "No baseline", 296.6, 39.0),
        Gate("Q6", "Discards", ("What was discarded?",), "Survivor bias", 355.0, 31.0),
        Gate("Q7", "Status and rights", ("What is the status today,", "and who holds the rights?"), "Hold or blank", 405.4, 39.0),
    ]

    # Entry arrow into Q1 (gap = 20.0 pt -> bare shaft = 13.4 pt).
    body.extend(arrow_v(GATE_CX, entry_y + entry_h + CLEAR, gates[0].y - CLEAR, stroke=INK, sw=1.15, head_len=5.0))

    # Draw gates, inter-gate pass arrows, stop tags, and dashed exit arrows.
    for idx, g in enumerate(gates):
        draw_gate(body, g)
        draw_stop_tag(body, g.stop_label, g.y_mid)
        body.extend(
            arrow_h(
                GATE_X - CLEAR,
                STOP_X + STOP_W + CLEAR,
                g.y_mid,
                stroke=GRAY_DARK,
                sw=0.90,
                dash="3.0,1.9",
                head_len=5.0,
                head_half_h=2.9,
                open_head=True,
                min_bare=12.0,
            )
        )
        if idx == 0:
            # Label only the first exit and pass transition to stay crisp and uncluttered.
            body.append(text((STOP_X + STOP_W + GATE_X) / 2.0 + 0.8, g.y_mid - 5.2, "No", size=8.0, weight="bold", fill=GRAY_DARK))

        if idx < len(gates) - 1:
            nxt = gates[idx + 1]
            body.extend(arrow_v(GATE_CX, g.y_bot + CLEAR, nxt.y - CLEAR, stroke=INK, sw=1.10, head_len=5.0))
            if idx == 0:
                mid_arrow_y = (g.y_bot + nxt.y) / 2.0
                body.append(text(GATE_CX + 5.2, mid_arrow_y + 2.4, "Yes", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Right column: outer Campaign card frame with doubled black-and-accent top bar.
    card_top = 58.0
    card_bot = 461.0
    card_h = card_bot - card_top
    card_hdr_bot = 88.2
    body.append(rect(CARD_X, card_top + 4.3, CARD_W, card_h - 4.3, fill=TINT, stroke="none", sw=0, rx=2.2))
    body.append(rect(CARD_X + 0.6, card_top + 5.8, CARD_W - 1.2, card_hdr_bot - card_top - 5.8, fill=PAPER, stroke="none", sw=0))
    # Doubled top bar (solid ink cap + clear white channel + solid accent bar) for B&W distinction.
    body.append(line(CARD_X + 0.6, card_hdr_bot, CARD_X + CARD_W - 0.6, card_hdr_bot, stroke=ACCENT, sw=1.05))
    body.append(rect(CARD_X, card_top + 4.8, CARD_W, card_h - 4.8, fill="none", stroke=ACCENT, sw=1.20, rx=2.0))
    body.append(rect(CARD_X - 0.6, card_top, CARD_W + 1.2, 2.4, fill=INK, stroke="none", sw=0, rx=1.0))
    body.append(rect(CARD_X - 0.6, card_top + 2.4, CARD_W + 1.2, 1.8, fill=PAPER, stroke="none", sw=0))
    body.append(rect(CARD_X - 0.6, card_top + 4.2, CARD_W + 1.2, 1.8, fill=ACCENT, stroke="none", sw=0))

    body.append(text(CARD_CX, 74.6, "Campaign card", size=8.4, weight="bold", fill=INK))
    body.append(text(CARD_CX, 84.0, "Table 16-1 template", size=8.0, style="italic", fill=GRAY_DARK))

    # Nine verbatim campaign-card field rows (F1 to F9).
    inner_x = CARD_X + 4.6
    inner_w = CARD_W - 7.4  # 102.6 pt
    bar_x = CARD_X + 2.4

    f1 = FieldRow("F1", ("Objective and chooser",), "Named person", 96.0, 31.0)
    f2_y, f2_h = 143.5, 63.0
    f3 = FieldRow("F3", ("Algorithm and", "search structure"), "", 222.5, 29.0)
    f4 = FieldRow("F4", ("Budget and compute",), "Fixed before run", 254.5, 27.5)
    f5 = FieldRow("F5", ("Equal-budget control",), "Same-budget random", 290.0, 27.5)
    f6 = FieldRow("F6", ("Result, denominator,", "and interval (or null)"), "", 320.5, 27.5)
    f7 = FieldRow("F7", ("Failures and", "discarded work"), "", 356.5, 28.0)
    f8 = FieldRow("F8", ("Current status", "and boundary"), "Repeats F2 tier", 393.5, 31.0)
    f9 = FieldRow("F9", ("Rights and", "provenance"), "", 427.5, 27.5)

    draw_field_row(body, f1, inner_x, inner_w)
    f2_tier_y = draw_field_f2(body, f2_y, f2_h, inner_x, inner_w)
    for fld in (f3, f4, f5, f6, f7, f8, f9):
        draw_field_row(body, fld, inner_x, inner_w)

    # Internal accent grouping bars clarifying the six mapped target clusters.
    draw_group_bar(body, bar_x, f1.y, f1.y_bot)
    draw_group_bar(body, bar_x, f2_y, f2_y + f2_h)
    draw_group_bar(body, bar_x, f3.y, f4.y_bot)
    draw_group_bar(body, bar_x, f5.y, f6.y_bot)
    draw_group_bar(body, bar_x, f7.y, f7.y_bot)
    draw_group_bar(body, bar_x, f8.y, f9.y_bot)

    # Mapping connectors in Gap 2 (zero line crossings, all bare horizontal shafts >= 14.3 pt).
    q_right = GATE_X + GATE_W + CLEAR   # 206.3
    c_left = CARD_X - CLEAR             # 229.7
    merge_spine = GATE_X + GATE_W + 4.3 # 209.8 (outlet bare shaft = 229.7 - 4.9 - 209.8 = 15.0 pt)
    split_spine = CARD_X - 4.3          # 226.2 (inlet bare shaft = 225.4 - 4.8 - 206.3 = 14.3 pt)

    # Q1 -> F1 (straight 1:1, bare shaft = 18.5 pt).
    body.extend(arrow_h(q_right, c_left, gates[0].y_mid, stroke=ACCENT, sw=1.15, head_len=4.9, head_half_h=2.8))

    # Q2 + Q3 -> F2 (2:1 merge bracket aligned to F2 midpoint).
    f2_mid = f2_y + f2_h / 2.0
    draw_bracket_merge_right(body, q_right, merge_spine, gates[1].y_mid, gates[2].y_mid, f2_mid, c_left)

    # Q4 -> F3 to F4 (1:2 split bracket).
    draw_bracket_split_right(body, q_right, split_spine, c_left, gates[3].y_mid, f3.y_mid, f4.y_mid)

    # Q5 -> F5 and F6 (1:2 split bracket).
    draw_bracket_split_right(body, q_right, split_spine, c_left, gates[4].y_mid, f5.y_mid, f6.y_mid)

    # Q6 -> F7 (straight 1:1 aligned directly via exact shared midpoint).
    assert abs(gates[5].y_mid - f7.y_mid) <= 2.0
    body.extend(arrow_h(q_right, c_left, f7.y_mid, stroke=ACCENT, sw=1.15, head_len=4.9, head_half_h=2.8))

    # Q7 -> F8 to F9 (1:2 split bracket).
    draw_bracket_split_right(body, q_right, split_spine, c_left, gates[6].y_mid, f8.y_mid, f9.y_mid)

    # Far-right outer gutter rail: dash-dot accent coupling from F2 tier sub-row to F8.
    c_right = CARD_X + CARD_W + CLEAR  # 341.3
    rail_dash = "4.5,2.2,1.2,2.2"
    body.append(diamond(c_right + 1.8, f2_tier_y, 2.5, 2.5, fill=ACCENT, stroke=INK, sw=0.85))
    rail_d = (
        f"M{c_right + 4.3:.2f},{f2_tier_y:.2f} "
        f"L{RAIL_X:.2f},{f2_tier_y:.2f} "
        f"L{RAIL_X:.2f},{f8.y_mid:.2f}"
    )
    body.append(path(rail_d, stroke=ACCENT, sw=1.15, dash=rail_dash))
    # Terminal leftward horizontal arrow leg into F8 (359.2 -> 341.3 = 17.9 pt; bare shaft = 13.1 pt).
    body.extend(
        arrow_h(
            RAIL_X,
            c_right,
            f8.y_mid,
            stroke=ACCENT,
            sw=1.15,
            dash=rail_dash,
            head_len=4.8,
            head_half_h=2.8,
            min_bare=12.0,
        )
    )

    # Bottom convergence row (aligned top-to-bottom across left stop summary and pass banner).
    out_y, out_h = 480.8, 23.4
    out_mid = out_y + out_h / 2.0

    # Downward completion arrows feeding the focal outcome box.
    body.extend(arrow_v(GATE_CX, gates[-1].y_bot + CLEAR, out_y - CLEAR, stroke=INK, sw=1.20, head_len=5.1))
    body.append(text(GATE_CX + 5.2, (gates[-1].y_bot + out_y) / 2.0 + 2.4, "All 7 answered", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.extend(arrow_v(CARD_CX, card_bot + CLEAR, out_y - CLEAR, stroke=ACCENT, sw=1.20, head_len=5.1))
    body.append(text(CARD_CX + 5.2, (card_bot + out_y) / 2.0 + 1.8, "All 9 mapped", size=8.0, weight="bold", fill=ACCENT, anchor="start"))

    # Left stop-column summary reminder with vector X badge.
    body.append(rect(STOP_X, out_y, STOP_W, out_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=2.2, dash="3.0,1.9"))
    bx, by, bs = STOP_X + 4.4, out_mid - 5.2, 10.4
    body.append(rect(bx, by, bs, bs, fill=TINT, stroke=GRAY_DARK, sw=0.90, rx=1.4))
    body.append(line(bx + 2.6, by + 2.6, bx + bs - 2.6, by + bs - 2.6, stroke=INK, sw=1.05))
    body.append(line(bx + bs - 2.6, by + 2.6, bx + 2.6, by + bs - 2.6, stroke=INK, sw=1.05))
    stx = bx + bs + (STOP_X + STOP_W - (bx + bs)) / 2.0
    body.append(text(stx, out_mid - 1.9, "Stop reading", size=8.0, weight="bold", fill=GRAY_DARK))
    body.append(text(stx, out_mid + 7.2, "headline score", size=8.0, fill=GRAY_DARK))

    # Focal double-bordered pass outcome banner spanning center + mapping gutter + card.
    pass_x = GATE_X
    pass_w = CARD_X + CARD_W - GATE_X  # 242.0 pt
    body.append(rect(pass_x, out_y, pass_w, out_h, fill=PAPER, stroke=INK, sw=1.30, rx=3.0))
    body.append(rect(pass_x + 2.5, out_y + 2.5, pass_w - 5.0, out_h - 5.0, fill=TINT, stroke=ACCENT, sw=1.05, rx=1.8))

    # Native vector checkmark + label centered as a single visual lockup.
    ck_cx, ck_cy, ck_r = pass_x + 33.2, out_mid, 6.0
    body.append(circle(ck_cx, ck_cy, ck_r, fill=ACCENT, stroke=INK, sw=0.88))
    ck_d = f"M{ck_cx - 3.1:.2f},{ck_cy + 0.1:.2f} L{ck_cx - 0.9:.2f},{ck_cy + 2.4:.2f} L{ck_cx + 3.4:.2f},{ck_cy - 2.3:.2f}"
    body.append(f'<path d="{ck_d}" fill="none" stroke="{PAPER}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>')

    body.append(
        text(
            ck_cx + ck_r + 6.5,
            out_mid + 2.8,
            "Readable headline result and allowed noun",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Bottom separator rule, single-row monochrome-safe legend, and one-line footer.
    body.append(line(MX_L, 510.2, MX_R_END, 510.2, stroke=GRAY_LIGHT, sw=0.85))

    leg_y = 519.6
    # Item 1: Pass gate (yes).
    lx1 = MX_L
    body.extend(arrow_h(lx1, lx1 + 17.0, leg_y, stroke=INK, sw=1.10, head_len=4.6, head_half_h=2.5, min_bare=12.0))
    body.append(text(lx1 + 20.5, leg_y + 2.6, "Pass gate (yes)", size=8.0, fill=INK, anchor="start"))

    # Item 2: Missing (stop).
    lx2 = 99.1
    body.extend(arrow_h(lx2, lx2 + 17.0, leg_y, stroke=GRAY_DARK, sw=0.90, dash="3.0,1.8", head_len=4.6, head_half_h=2.5, open_head=True, min_bare=12.0))
    body.append(text(lx2 + 20.5, leg_y + 2.6, "Missing (stop)", size=8.0, fill=INK, anchor="start"))

    # Item 3: Maps to field.
    lx3 = 190.4
    body.extend(arrow_h(lx3, lx3 + 17.0, leg_y, stroke=ACCENT, sw=1.15, head_len=4.6, head_half_h=2.5, min_bare=12.0))
    body.append(text(lx3 + 20.5, leg_y + 2.6, "Maps to field", size=8.0, fill=INK, anchor="start"))

    # Item 4: Tier caps F8 noun.
    lx4 = 278.5
    body.append(diamond(lx4 + 2.1, leg_y, 2.1, 2.1, fill=ACCENT, stroke=INK, sw=0.85))
    body.extend(arrow_h(lx4 + 4.2, lx4 + 21.0, leg_y, stroke=ACCENT, sw=1.15, dash="3.8,1.9,1.1,1.9", head_len=4.6, head_half_h=2.5, min_bare=12.0))
    body.append(text(lx4 + 24.5, leg_y + 2.6, "Tier caps F8 noun", size=8.0, fill=INK, anchor="start"))

    body.append(text(MX_L, 533.2, FOOTER, size=8.0, fill=GRAY_DARK, anchor="start"))

    out = svg(W, H, body, TITLE, ALT)
    assert FONT in out, "expected Linux Biolinum O typeface"
    assert escape(TITLE) in out, "expected title metadata"
    return out


def main() -> int:
    dest = FIGURES / "ch16" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    assert "\u2014" not in content, "SVG source must not contain em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    src.write_text(content, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "spec must not contain em dashes"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch16_seven_questions: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
