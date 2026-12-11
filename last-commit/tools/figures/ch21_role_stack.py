#!/usr/bin/env python3
"""Draw Figure 21-1: The agentic engineering role stack.

Chapter 21 (Section 21.2.2) pure-vector, Amazon KDP monochrome-safe functional
architecture diagram built on tools/figures/theme.py. Conceptual diagram with
zero empirical claims, zero headcount ratios or hiring forecasts, zero dated
predictions, zero repository or external ledger citations, zero filesystem
paths, zero account handles, zero project code names, and zero vendor or model
names.

Layout at the 5.10 in (367.2 pt) printed text block (height 446.0 pt):
  - Editorial header block (y = 6.0 to 38.0 pt): bold sentence-case title,
    right-aligned dashed dark-gray pill ("Conceptual model"), single-line
    subtitle, and a full-width 1.20 pt solid ink divider rule.
  - Top accountability bar (y = 46.5 to 80.5 pt, full width 363.2 pt): solid
    #1A1A1A inverted banner stating "Accountable human per change" and
    "Principle 8: scope, release approval, and stop control".
  - Corridor 1 (y = 80.5 to 107.5 pt): vertical governance arrows aligned to
    the card column axes (left downward solid black "Scope and stop", 18.90 pt
    bare shaft; right upward short-dashed dark-gray hollow-head "Release
    gate", 18.35 pt bare shaft), plus quiet italic "Unresolved seam" eyebrow
    above the right sidebar.
  - Middle functional architecture (y = 107.5 to 317.5 pt, height 210.0 pt):
      * Left upper band, Operators (x = 2.0 to 260.0 pt, y = 107.5 to 194.5):
        10.2% neutral warm-gray fill (#E5E5E2), 4.5 pt solid ink left rail,
        solid 1.30 pt ink border, inverted black badge 1, subtitle "(run the
        lifecycle)", cadence cue "Daily loop", and two equal white rounded seat
        cards (Planner for intent and planning; Fleet owner for fleet
        operations).
      * Corridor 2 (y = 194.5 to 230.5 pt): bidirectional coupling between
        Operators and Toolmakers (left downward solid black arrow labeled
        "Feedback", right upward long-dashed accent arrow labeled "Receipts",
        each with a 27.35 pt uninterrupted bare shaft) flanking a centered
        framed white callout reading "Feedback and receipts" above "Principle
        7: separate doer and judge".
      * Left lower band, Toolmakers (x = 2.0 to 260.0 pt, y = 230.5 to 317.5):
        opaque white fill (#FFFFFF), 4.5 pt solid accent left rail with 0.85 pt
        ink inner seam, dashed 1.20 pt dark-gray border, open white ink-rimmed
        badge 2, subtitle "(own the harness)", cadence cue "Harness upkeep",
        and two equal shaded square-cornered seat cards (Verifier for harness
        and verification; Canon steward for substrate standard).
      * Right sidebar, Entry seam (x = 273.2 to 365.2 pt, y = 107.5 to 317.5,
        separated by a 13.2 pt architectural gutter): pure-vector 45-degree
        diagonal hatching (step = 5.8 pt, sw = 0.85 pt, #5E5E5E on #FFFFFF)
        framed by a 1.30 pt dashed accent border, carrying an inset opaque
        white text plate ("Entry seam", "Early-career pipeline", inverted
        ink-rimmed accent pill "Status: open", "No curriculum in the ledger",
        "How novices build judgment stays open", "See GAP-14").
  - Corridor 3 (y = 317.5 to 344.5 pt): two downward solid black harness
    enforcement arrows aligned to the Verifier ("Gates, receipts") and Canon
    steward ("Canon rules") column axes (each with a 18.52 pt bare shaft), and
    an italic "No wired path yet" cue beneath the open sidebar.
  - Bottom foundation band (y = 344.5 to 379.5 pt, full width 363.2 pt):
    shaded (#E5E5E2) solid-bordered slab with a 3.2 pt dark-gray bottom plinth
    reading "Canonical codebase (substrate) and forge" above "Normative rules,
    protected oracles, merge gate, and stored receipts".
  - Light divider rule, two monochrome-safe legend rows (every legend arrow
    bare shaft >= 13.5 pt), and a quiet two-line italic footer.

Run from the repository checkout:
    python3 tools/figures/ch21_role_stack.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    finish,
    line,
    rect,
    svg,
    text,
)

# ---------------------------------------------------------------------------
# Canvas geometry and KDP monochrome-safe palette
# ---------------------------------------------------------------------------
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed block)
H = 446.0  # fits one 7 x 10 in KDP page with caption (<= 545.0 pt)

# >= 10% warm neutral gray ink density per channel (229/255 = 89.8% luminance)
# so shaded backgrounds hold cleanly in KDP black-ink paperback printing.
SHADE = "#E5E5E2"

ML = 2.0
MR = 2.0
USABLE_W = round(W - ML - MR, 2)  # 363.2 pt
RIGHT_X = round(W - MR, 2)  # 365.2 pt
CANVAS_CX = round(ML + USABLE_W / 2.0, 2)  # 183.6 pt

# Left two-band stack and right open-seam sidebar separated by 13.2 pt gutter.
LEFT_X = ML  # 2.0 pt
LEFT_W = 258.0
LEFT_R = round(LEFT_X + LEFT_W, 2)  # 260.0 pt
RAIL_W = 4.5
INNER_X = round(LEFT_X + RAIL_W, 2)  # 6.5 pt

GUTTER_W = 13.2
SIDE_X = round(LEFT_R + GUTTER_W, 2)  # 273.2 pt
SIDE_W = round(RIGHT_X - SIDE_X, 2)  # 92.0 pt
SIDE_CX = round(SIDE_X + SIDE_W / 2.0, 2)  # 319.2 pt

# Two equal seat cards inside each functional band (8.0 + 114.0 + 9.5 + 114.0 + 8.0 = 253.5 pt).
CARD_PAD_X = 8.0
CARD_GAP_X = 9.5
CARD_W = 114.0
CARD_H = 55.5
CARD_L_X = round(INNER_X + CARD_PAD_X, 2)  # 14.5 pt
CARD_R_X = round(CARD_L_X + CARD_W + CARD_GAP_X, 2)  # 138.0 pt
CARD_L_CX = round(CARD_L_X + CARD_W / 2.0, 2)  # 71.5 pt
CARD_R_CX = round(CARD_R_X + CARD_W / 2.0, 2)  # 195.0 pt
STACK_MID_CX = round((CARD_L_X + CARD_R_X + CARD_W) / 2.0, 2)  # 133.25 pt
assert abs((CARD_R_X + CARD_W + CARD_PAD_X) - LEFT_R) < 1e-6

# Vertical band coordinates.
ACC_TOP = 46.5
ACC_H = 34.0
ACC_BOT = ACC_TOP + ACC_H  # 80.5 pt

OP_TOP = 107.5  # 27.0 pt Corridor 1 beneath accountability bar
BAND_H = 87.0
OP_BOT = OP_TOP + BAND_H  # 194.5 pt

TM_TOP = 230.5  # 36.0 pt Corridor 2 between Operators and Toolmakers
TM_BOT = TM_TOP + BAND_H  # 317.5 pt

SIDE_TOP = OP_TOP  # 107.5 pt (flush with Operators top)
SIDE_BOT = TM_BOT  # 317.5 pt (flush with Toolmakers bottom)
SIDE_H = SIDE_BOT - SIDE_TOP  # 210.0 pt

SUB_TOP = 344.5  # 27.0 pt Corridor 3 beneath Toolmakers
SUB_H = 35.0
SUB_BOT = SUB_TOP + SUB_H  # 379.5 pt

# Stroke widths (every non-zero stroke strictly >= 0.85 pt, clearing KDP 0.75 pt floor).
SW_DIV_HDR = 1.20
SW_OP = 1.30
SW_TM = 1.20
SW_SIDE = 1.30
SW_SUB = 1.15
SW_CARD = 0.95
SW_HAIR = 0.85
SW_HATCH = 0.85

# Dash patterns (distinct geometries so grayscale rendering never relies on hue alone).
DASH_TM = "5.2,2.8"
DASH_SIDE = "5.2,2.6"
DASH_PILL = "3.2,2.0"
DASH_RECEIPTS = "4.6,2.0"
DASH_ESCALATE = "2.0,2.2"

# ---------------------------------------------------------------------------
# Metadata and accessibility strings (zero em dashes; zero quotes/braces in ALT)
# ---------------------------------------------------------------------------
FIG_ID = "fig-21-1"
TITLE = "The agentic engineering role stack"

CAPTION = (
    "Figure 21-1. Functional split between operators and toolmakers mapped "
    "across four stage-aligned seats under one accountable human, with the "
    "open early-career entry seam marked beside them."
)

ALT = (
    "A pure-vector functional architecture diagram titled The agentic "
    "engineering role stack, tagged at top right with a dashed pill reading "
    "Conceptual model and subtitled Functional split across four stage-aligned "
    "seats under one accountable human. A solid black full-width top bar reads "
    "Accountable human per change, Principle 8: scope, release approval, and "
    "stop control. Below it on the left sit two stacked horizontal functional "
    "bands connected to the top bar by two vertical arrows: a downward solid "
    "black arrow labeled Scope and stop and an upward short-dashed dark-gray "
    "arrow with a white hollow arrowhead labeled Release gate. The shaded "
    "upper band has a solid black border, a solid black left rail, an inverted "
    "black badge numbered 1, the heading Operators, run the lifecycle, the "
    "cadence cue Daily loop, and two equal white rounded boxes: Planner, for "
    "intent and planning, holding the workplan and framing contracts and "
    "scope; and Fleet owner, for fleet operations, holding controller and "
    "state and directing agents inside scope. The white lower band has a "
    "dashed dark-gray border, a solid teal left rail with a thin black inner "
    "seam, an open white black-bordered badge numbered 2, the heading "
    "Toolmakers, own the harness, the cadence cue Harness upkeep, and two "
    "equal shaded square-cornered boxes: Verifier, for harness and "
    "verification, holding independent check and receipts, separate from the "
    "doer; and Canon steward, for substrate standard, holding the normative "
    "standard and versioning and governing rules. Between the two bands, a "
    "downward solid black arrow on the left labeled Feedback and an upward "
    "long-dashed teal arrow on the right labeled Receipts flank a centered "
    "white framed callout reading Feedback and receipts, Principle 7: separate "
    "doer and judge. To the right of both bands across an empty gutter under "
    "the label Unresolved seam stands a tall diagonally hatched sidebar with "
    "a dashed teal outer border and an inset white plate reading Entry seam, "
    "Early-career pipeline, an inverted teal black-rimmed pill reading Status: "
    "open, No curriculum in the ledger, How novices build judgment stays open, "
    "and See GAP-14, with No wired path yet noted beneath it. Two downward "
    "solid black arrows connect the toolmaker band to a full-width shaded "
    "bottom band with a dark-gray plinth: Gates, receipts beneath Verifier and "
    "Canon rules beneath Canon steward. The bottom band reads Canonical "
    "codebase, substrate, and forge, above Normative rules, protected oracles, "
    "merge gate, and stored receipts. A two-row monochrome-safe legend decodes "
    "the three band styles and three arrow styles, and a two-line italic "
    "footer notes that these are functional seats rather than headcount "
    "ratios, job titles, or hiring forecasts, that one engineer may hold "
    "multiple seats, that toolmakers rotate through operating the loop, and "
    "that doer and verifier stay separate per change under Principle 7."
)

SPEC = """# Figure 21-1: {title}

- **Figure ID:** fig-21-1
- **Title:** {title}
- **Kind:** Two-layer functional architecture diagram (`docs/04-format.md`, Figures; conceptual diagram)
- **Section:** 21.2.2 (*Planner, Verifier, Fleet Owner, Canon Steward*), inside Section 21.2 (*The New Role Stack*)
- **Purpose:** Show that operators and toolmakers are complementary organizational functions mapped onto four stage-aligned seats beneath one accountable human (Principle 8), separated by the doer-versus-judge check boundary (Principle 7), standing above the canonical codebase substrate and forge alongside the unresolved early-career entry seam.
- **Data:** `none` (conceptual diagram derived from spine terms, Principles 7 and 8, and `GAP-14`; makes no empirical measurement, claim of adoption, headcount ratio, employment forecast, or dated prediction; zero `R-*`, `X-*`, or `L-*` ledger rows).
- **Elements:** Pure-vector architecture diagram on an opaque white (`#FFFFFF`) backdrop sized to the full printed text width (`367.2` pt / `5.10` in) by `446.0` pt height (`6.19` in, fitting comfortably on one `7 x 10` in KDP paperback page with its caption), using only `Linux Biolinum O` (`8.0` pt to `10.8` pt), horizontal sentence-case labels, every non-zero stroke width strictly at least `0.85` pt (clearing KDP's `0.75` pt floor with scaling margin), zero raster `<image>` tags, zero gradients or opacity, and zero em dashes:
  - *Header block (`y = 6.0` to `37.5` pt):* Left-aligned bold display title (`The agentic engineering role stack`, `10.8` pt), right-aligned `0.90` pt dashed dark-gray pill (`Conceptual model`), single-line subtitle (`Functional split across four stage-aligned seats under one accountable human`), and a full-width `1.20` pt solid ink horizontal divider rule.
  - *Top accountability bar (`x = 2.0` to `365.2` pt, `y = 46.5` to `80.5` pt):* Full-width solid `#1A1A1A` inverted banner reading `Accountable human per change` (`9.2` pt bold white) above `Principle 8: scope, release approval, and stop control` (`8.0` pt regular white).
  - *Corridor 1, governance connectors (`y = 80.5` to `107.5` pt):* Aligned to the two seat-column axes (`x = 71.5` and `195.0` pt), a downward solid `#1A1A1A` arrow (`1.15` pt, filled head, `18.90` pt bare shaft) labeled `Scope and stop`, and an upward short-dashed (`2.0,2.2`) `#5E5E5E` arrow (`1.10` pt, white hollow dark-gray-rimmed rounded-join head, `18.35` pt bare shaft) labeled `Release gate`, each stopping at least `1.30` pt clear of adjacent outer ink edges; italic eyebrow `Unresolved seam` sits centered above the right sidebar.
  - *Left upper band, Operators (`x = 2.0` to `260.0` pt, `y = 107.5` to `194.5` pt):* Shaded warm gray (`#E5E5E2`, 10.2% neutral ink density for KDP monochrome retention), `4.5` pt solid `#1A1A1A` left rail, solid `1.30` pt `#1A1A1A` outer border, inverted solid black rounded badge `1`, heading `Operators (run the lifecycle)`, italic cadence label `Daily loop`, and two equal white rounded seat cards (`114.0 x 55.5` pt, `rx = 2.4`, `0.95` pt solid ink border): `Planner` (`Intent and planning`: `Holds the workplan` / `Frames contracts and scope`) and `Fleet owner` (`Fleet operations`: `Holds controller and state` / `Directs agents inside scope`).
  - *Corridor 2, bidirectional coupling (`y = 194.5` to `230.5` pt):* Flanking a centered `PAPER`-backed white framed callout (`Feedback and receipts` above italic `Principle 7: separate doer and judge`), a downward solid `#1A1A1A` arrow on the left (`x = 52.0` pt, `1.15` pt, filled head, `27.35` pt bare shaft) labeled `Feedback` and an upward long-dashed (`4.6,2.0`) `#16697A` arrow on the right (`x = 214.5` pt, `1.20` pt, filled accent head, `27.35` pt bare shaft) labeled `Receipts`, stopping at least `1.30` pt clear of both bands' outer ink edges.
  - *Left lower band, Toolmakers (`x = 2.0` to `260.0` pt, `y = 230.5` to `317.5` pt):* Opaque white (`#FFFFFF`) fill, `4.5` pt solid `#16697A` left rail bounded by a `0.85` pt solid `#1A1A1A` inner vertical seam, dashed (`5.2,2.8`) `1.20` pt `#5E5E5E` outer border, open white square badge `2` (`1.05` pt solid ink rim), heading `Toolmakers (own the harness)`, italic cadence label `Harness upkeep`, and two equal shaded square-cornered seat cards (`114.0 x 55.5` pt, `rx = 0`, `#E5E5E2` fill, `0.95` pt solid ink border): `Verifier` (`Harness and verification`: `Independent check, receipts` / `Separate from the doer`) and `Canon steward` (`Substrate standard`: `Holds normative standard` / `Versions and governs rules`).
  - *Right sidebar, Entry seam (`x = 273.2` to `365.2` pt, `y = 107.5` to `317.5` pt, `13.2` pt empty gutter):* Pure-vector analytically clipped 45-degree diagonal hatching (`step = 5.8` pt perpendicular spacing, `0.85` pt `#5E5E5E` strokes on `#FFFFFF`) enclosed in a dashed (`5.2,2.6`) `1.30` pt `#16697A` outer border, with no arrow wiring it into the functional bands. An inset opaque white plate (`78.0 x 162.0` pt, `0.85` pt solid `#5E5E5E` rim) leaves visible hatched framing on all four edges (`24.0` pt top and bottom, `7.0` pt left and right) and prints `Entry seam`, `Early-career / pipeline`, an inverted `#16697A` ink-rimmed pill reading `Status: open`, `No curriculum / in the ledger`, italic `How novices / build judgment / stays open`, and bold `See GAP-14`.
  - *Corridor 3, substrate enforcement (`y = 317.5` to `344.5` pt):* Two downward solid `#1A1A1A` arrows aligned on the Verifier (`x = 71.5` pt, `Gates, receipts`) and Canon steward (`x = 195.0` pt, `Canon rules`) axes (`1.15` pt, filled head, `18.52` pt bare shaft, stopping `1.25` pt clear of outer ink edges), with italic `No wired path yet` centered beneath the open entry seam.
  - *Bottom substrate band (`x = 2.0` to `365.2` pt, `y = 344.5` to `379.5` pt):* Full-width `#E5E5E2` foundation slab with a `3.2` pt solid `#5E5E5E` bottom plinth (`0.85` pt `#1A1A1A` seam above) and `1.15` pt solid `#1A1A1A` outer border reading `Canonical codebase (substrate) and forge` above `Normative rules, protected oracles, merge gate, and stored receipts`.
  - *Legend and footer (`y = 388.0` to `440.0` pt):* `0.85` pt light-gray rule above two monochrome-safe legend rows decoding the three band styles (Operators shaded/solid, Toolmakers white/dashed, Open seam hatched/dashed) and three arrow styles (solid filled black, long-dashed filled accent, short-dashed hollow-head dark gray; each legend arrow bare shaft `13.6` pt), followed by a quiet two-line italic footer stating that these are functional seats rather than headcount ratios, job titles, or hiring forecasts, that one engineer may hold multiple seats, that toolmakers rotate through operating the loop, and that doer and verifier stay separate per change under Principle 7.
- **The one thing to see:** The split separates running the lifecycle from shaping the harness across four stage-aligned seats, keeps one accountable human above every change, and marks the early-career entry seam explicitly open with no wired path yet.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch21_role_stack.py`. Do not redraw or relabel; change the generator.
"""


# ---------------------------------------------------------------------------
# Pure-vector drawing helpers (all non-zero strokes strictly >= 0.85 pt)
# ---------------------------------------------------------------------------
def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit an opaque filled rectangle with no stroke."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return (
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"'
        f'{rx_attr} fill="{fill}" stroke="none"/>'
    )


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.8,
    stroke: str = GRAY_DARK,
    sw: float = SW_HATCH,
) -> list[str]:
    """Return 45-degree bottom-left-to-top-right (/) segments clipped to [x, x+w] x [y, y+h].

    ``step`` is the perpendicular spacing between neighboring hatch lines (pt).
    Phase is centered on the rectangle midpoint for visual symmetry.
    """
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    dc = step * math.sqrt(2.0)
    x0, y0, x1, y1 = x, y, x + w, y + h
    c_min = x0 + y0
    c_max = x1 + y1
    c_mid = 0.5 * (c_min + c_max)
    k_start = math.floor((c_min - c_mid) / dc)
    k_end = math.ceil((c_max - c_mid) / dc)

    segs: list[str] = []
    for k in range(k_start, k_end + 1):
        c = c_mid + k * dc
        # Parameterize line x + y = c by x in [x0, x1] subject to y = c - x in [y0, y1].
        xa = max(x0, c - y1)
        xb = min(x1, c - y0)
        if xb - xa < 0.45:
            continue
        ya = c - xa
        yb = c - xb
        segs.append(
            f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb:.2f}" y2="{yb:.2f}" '
            f'stroke="{stroke}" stroke-width="{sw:.2f}"/>'
        )
    return segs


def v_arrow(
    x: float,
    y_edge_start: float,
    y_edge_end: float,
    *,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
    clear_start: float = 1.25,
    clear_end: float = 1.25,
    head_len: float = 4.80,
    head_half_w: float = 2.65,
    hollow: bool = False,
) -> list[str]:
    """Draw a crisp vertical arrow (up or down) with explicit triangle head.

    ``y_edge_start`` and ``y_edge_end`` are the outer ink edges of the adjacent
    boxes; the helper pulls back by ``clear_start`` and ``clear_end`` and
    asserts that the uninterrupted visible bare shaft is at least 12.0 pt.
    """
    direction = 1.0 if y_edge_end > y_edge_start else -1.0
    y_start = y_edge_start + direction * clear_start
    y_tip = y_edge_end - direction * clear_end
    y_base = y_tip - direction * head_len
    bare_shaft = abs(y_base - y_start)
    assert bare_shaft >= 12.0, f"vertical arrow bare shaft too short: {bare_shaft:.2f} pt"
    assert sw >= 0.80, f"arrow stroke below 0.80 pt: {sw}"

    out = [line(x, y_start, x, y_base, stroke=stroke, sw=sw, dash=dash)]
    pts = f"{x:.2f},{y_tip:.2f} {x - head_half_w:.2f},{y_base:.2f} {x + head_half_w:.2f},{y_base:.2f}"
    if hollow:
        head_sw = max(0.85, sw - 0.15)
        out.append(
            f'<polygon points="{pts}" fill="{PAPER}" stroke="{stroke}" '
            f'stroke-width="{head_sw:.2f}" stroke-linejoin="round"/>'
        )
    else:
        out.append(f'<polygon points="{pts}" fill="{stroke}" stroke="none"/>')
    return out


def h_arrow_right(
    x_start: float,
    x_tip: float,
    y: float,
    *,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
    head_len: float = 4.60,
    head_half_h: float = 2.45,
    hollow: bool = False,
) -> list[str]:
    """Draw a horizontal rightward arrow (used in the legend) with bare shaft >= 12.0 pt."""
    x_base = x_tip - head_len
    bare_shaft = x_base - x_start
    assert bare_shaft >= 12.0, f"horizontal arrow bare shaft too short: {bare_shaft:.2f} pt"
    assert sw >= 0.80, f"arrow stroke below 0.80 pt: {sw}"

    out = [line(x_start, y, x_base, y, stroke=stroke, sw=sw, dash=dash)]
    pts = f"{x_tip:.2f},{y:.2f} {x_base:.2f},{y - head_half_h:.2f} {x_base:.2f},{y + head_half_h:.2f}"
    if hollow:
        head_sw = max(0.85, sw - 0.15)
        out.append(
            f'<polygon points="{pts}" fill="{PAPER}" stroke="{stroke}" '
            f'stroke-width="{head_sw:.2f}" stroke-linejoin="round"/>'
        )
    else:
        out.append(f'<polygon points="{pts}" fill="{stroke}" stroke="none"/>')
    return out


def seat_card(
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    fill: str,
    rx: float,
    rule_color: str,
    kicker: str,
    title: str,
    line1: str,
    line2: str,
) -> list[str]:
    """Render one stage-aligned functional seat card with centered balanced copy."""
    cx = x + w / 2.0
    inset = 10.0
    return [
        rect(x, y, w, h, fill=fill, stroke=INK, sw=SW_CARD, rx=rx),
        text(cx, y + 12.0, kicker, size=8.0, style="italic", fill=GRAY_DARK),
        text(cx, y + 23.0, title, size=8.9, weight="bold", fill=INK),
        line(x + inset, y + 27.6, x + w - inset, y + 27.6, stroke=rule_color, sw=SW_HAIR),
        text(cx, y + 38.2, line1, size=8.0, fill=INK),
        text(cx, y + 48.2, line2, size=8.0, fill=GRAY_DARK),
    ]


# ---------------------------------------------------------------------------
# Main SVG assembly
# ---------------------------------------------------------------------------
def draw() -> str:
    body: list[str] = []

    # 1. Opaque white canvas backdrop (no stroke).
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # 2. Editorial header block.
    body.append(text(ML, 17.5, TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))

    pill_w, pill_h = 74.0, 15.0
    pill_x = round(RIGHT_X - pill_w, 2)
    pill_y = 6.6
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=2.0, dash=DASH_PILL))
    body.append(text(pill_x + pill_w / 2.0, pill_y + 10.1, "Conceptual model", size=8.0, fill=GRAY_DARK))

    body.append(
        text(
            ML,
            30.4,
            "Functional split across four stage-aligned seats under one accountable human",
            size=8.1,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ML, 37.5, RIGHT_X, 37.5, stroke=INK, sw=SW_DIV_HDR))

    # 3. Top accountability apex bar (full width, inverted black).
    body.append(fill_rect(ML, ACC_TOP, USABLE_W, ACC_H, INK))
    body.append(text(CANVAS_CX, ACC_TOP + 14.3, "Accountable human per change", size=9.2, weight="bold", fill=PAPER))
    body.append(
        text(
            CANVAS_CX,
            ACC_TOP + 26.5,
            "Principle 8: scope, release approval, and stop control",
            size=8.0,
            fill=PAPER,
        )
    )

    # 4. Corridor 1: accountability-to-operators governance arrows + right eyebrow.
    c1_top_ink = ACC_BOT  # filled rect has no exterior stroke
    c1_bot_ink = OP_TOP - SW_OP / 2.0  # 106.85 pt
    c1_label_y = round(0.5 * (c1_top_ink + c1_bot_ink) + 2.6, 2)

    body.extend(
        v_arrow(
            CARD_L_CX,
            c1_top_ink,
            c1_bot_ink,
            stroke=INK,
            sw=1.15,
            clear_start=1.35,
            clear_end=1.30,
            head_len=4.80,
            hollow=False,
        )
    )
    body.append(text(CARD_L_CX + 6.4, c1_label_y, "Scope and stop", size=8.0, fill=INK, anchor="start"))

    body.extend(
        v_arrow(
            CARD_R_CX,
            c1_bot_ink,
            c1_top_ink,
            stroke=GRAY_DARK,
            sw=1.10,
            dash=DASH_ESCALATE,
            clear_start=1.30,
            clear_end=1.90,
            head_len=4.80,
            hollow=True,
        )
    )
    body.append(text(CARD_R_CX - 6.4, c1_label_y, "Release gate", size=8.0, fill=GRAY_DARK, anchor="end"))

    body.append(text(SIDE_CX, SIDE_TOP - 6.2, "Unresolved seam", size=8.0, style="italic", fill=GRAY_DARK))

    # 5. Left upper band: Operators (run the lifecycle).
    body.append(fill_rect(LEFT_X, OP_TOP, LEFT_W, BAND_H, SHADE))
    body.append(fill_rect(LEFT_X, OP_TOP, RAIL_W, BAND_H, INK))
    body.append(rect(LEFT_X, OP_TOP, LEFT_W, BAND_H, fill="none", stroke=INK, sw=SW_OP))

    # Band 1 inverted numbered badge and header labels.
    b1_y = OP_TOP + 5.6
    body.append(fill_rect(CARD_L_X, b1_y, 13.0, 13.0, INK, rx=1.8))
    body.append(text(CARD_L_X + 6.5, b1_y + 9.3, "1", size=8.0, weight="bold", fill=PAPER))
    body.append(text(CARD_L_X + 17.8, b1_y + 9.4, "Operators", size=9.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(CARD_L_X + 62.5, b1_y + 9.3, "(run the lifecycle)", size=8.0, fill=INK, anchor="start"))
    body.append(text(CARD_R_X + CARD_W, b1_y + 9.3, "Daily loop", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # Band 1 rounded white seat cards.
    op_card_y = OP_TOP + 23.5
    body.extend(
        seat_card(
            CARD_L_X,
            op_card_y,
            CARD_W,
            CARD_H,
            fill=PAPER,
            rx=2.4,
            rule_color=GRAY_LIGHT,
            kicker="Intent and planning",
            title="Planner",
            line1="Holds the workplan",
            line2="Frames contracts and scope",
        )
    )
    body.extend(
        seat_card(
            CARD_R_X,
            op_card_y,
            CARD_W,
            CARD_H,
            fill=PAPER,
            rx=2.4,
            rule_color=GRAY_LIGHT,
            kicker="Fleet operations",
            title="Fleet owner",
            line1="Holds controller and state",
            line2="Directs agents inside scope",
        )
    )

    # 6. Corridor 2: bidirectional coupling arrows + Principle 7 framed callout.
    c2_top_ink = OP_BOT + SW_OP / 2.0  # 195.15 pt
    c2_bot_ink = TM_TOP - SW_TM / 2.0  # 229.90 pt
    c2_mid_y = round(0.5 * (c2_top_ink + c2_bot_ink), 2)  # 212.52 pt

    arr_fb_x = 52.0
    arr_rc_x = round(2.0 * STACK_MID_CX - arr_fb_x, 2)  # 214.5 pt (symmetric around 133.25)

    body.extend(
        v_arrow(
            arr_fb_x,
            c2_top_ink,
            c2_bot_ink,
            stroke=INK,
            sw=1.15,
            clear_start=1.30,
            clear_end=1.30,
            head_len=4.80,
            hollow=False,
        )
    )
    body.append(text(arr_fb_x - 6.0, c2_mid_y + 2.6, "Feedback", size=8.0, fill=INK, anchor="end"))

    body.extend(
        v_arrow(
            arr_rc_x,
            c2_bot_ink,
            c2_top_ink,
            stroke=ACCENT,
            sw=1.20,
            dash=DASH_RECEIPTS,
            clear_start=1.30,
            clear_end=1.30,
            head_len=4.80,
            hollow=False,
        )
    )
    body.append(text(arr_rc_x + 6.0, c2_mid_y + 2.6, "Receipts", size=8.0, fill=INK, anchor="start"))

    # Centered opaque white framed callout separating the two bands visually.
    p7_w, p7_h = 132.0, 26.6
    p7_x = round(STACK_MID_CX - p7_w / 2.0, 2)
    p7_y = round(c2_mid_y - p7_h / 2.0, 2)
    body.append(rect(p7_x, p7_y, p7_w, p7_h, fill=PAPER, stroke=GRAY_LIGHT, sw=SW_HAIR, rx=2.0))
    body.append(text(STACK_MID_CX, p7_y + 10.6, "Feedback and receipts", size=8.2, weight="bold", fill=INK))
    body.append(
        text(
            STACK_MID_CX,
            p7_y + 21.4,
            "Principle 7: separate doer and judge",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )

    # 7. Left lower band: Toolmakers (own the harness).
    tm_half = SW_TM / 2.0
    body.append(fill_rect(LEFT_X, TM_TOP, LEFT_W, BAND_H, PAPER))
    body.append(
        fill_rect(LEFT_X + tm_half, TM_TOP + tm_half, RAIL_W - tm_half, BAND_H - SW_TM, ACCENT)
    )
    body.append(line(INNER_X, TM_TOP + tm_half, INNER_X, TM_BOT - tm_half, stroke=INK, sw=SW_HAIR))
    body.append(rect(LEFT_X, TM_TOP, LEFT_W, BAND_H, fill="none", stroke=GRAY_DARK, sw=SW_TM, dash=DASH_TM))

    # Band 2 open white numbered badge and header labels.
    b2_y = TM_TOP + 5.6
    body.append(rect(CARD_L_X, b2_y, 13.0, 13.0, fill=PAPER, stroke=INK, sw=1.05, rx=0.0))
    body.append(text(CARD_L_X + 6.5, b2_y + 9.3, "2", size=8.0, weight="bold", fill=INK))
    body.append(text(CARD_L_X + 17.8, b2_y + 9.4, "Toolmakers", size=9.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(CARD_L_X + 69.6, b2_y + 9.3, "(own the harness)", size=8.0, fill=INK, anchor="start"))
    body.append(
        text(CARD_R_X + CARD_W, b2_y + 9.3, "Harness upkeep", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )

    # Band 2 square-cornered shaded seat cards (contrasting both fill and corner shape against Band 1).
    tm_card_y = TM_TOP + 23.5
    body.extend(
        seat_card(
            CARD_L_X,
            tm_card_y,
            CARD_W,
            CARD_H,
            fill=SHADE,
            rx=0.0,
            rule_color=GRAY_LIGHT,
            kicker="Harness and verification",
            title="Verifier",
            line1="Independent check, receipts",
            line2="Separate from the doer",
        )
    )
    body.extend(
        seat_card(
            CARD_R_X,
            tm_card_y,
            CARD_W,
            CARD_H,
            fill=SHADE,
            rx=0.0,
            rule_color=GRAY_LIGHT,
            kicker="Substrate standard",
            title="Canon steward",
            line1="Holds normative standard",
            line2="Versions and governs rules",
        )
    )

    # 8. Right sidebar: Entry seam (early-career pipeline, GAP-14).
    body.append(fill_rect(SIDE_X, SIDE_TOP, SIDE_W, SIDE_H, PAPER))
    body.extend(
        clip_diag_hatch(
            SIDE_X + 0.65,
            SIDE_TOP + 0.65,
            SIDE_W - 1.30,
            SIDE_H - 1.30,
            step=5.8,
            stroke=GRAY_DARK,
            sw=SW_HATCH,
        )
    )
    body.append(rect(SIDE_X, SIDE_TOP, SIDE_W, SIDE_H, fill="none", stroke=ACCENT, sw=SW_SIDE, dash=DASH_SIDE))

    # Opaque white inset knockout plate preserving generous hatched framing on all four edges.
    pad_sx, pad_sy = 7.5, 24.0
    plate_x = round(SIDE_X + pad_sx, 2)
    plate_y = round(SIDE_TOP + pad_sy, 2)
    plate_w = round(SIDE_W - 2.0 * pad_sx, 2)  # 77.0 pt
    plate_h = round(SIDE_H - 2.0 * pad_sy, 2)  # 162.0 pt
    body.append(rect(plate_x, plate_y, plate_w, plate_h, fill=PAPER, stroke=GRAY_DARK, sw=SW_HAIR))

    body.append(text(SIDE_CX, plate_y + 18.0, "Entry seam", size=8.8, weight="bold", fill=INK))
    body.append(text(SIDE_CX, plate_y + 31.0, "Early-career", size=8.2, weight="bold", fill=ACCENT))
    body.append(text(SIDE_CX, plate_y + 41.2, "pipeline", size=8.2, weight="bold", fill=ACCENT))

    st_w, st_h = 59.0, 15.2
    st_x = round(SIDE_CX - st_w / 2.0, 2)
    st_y = plate_y + 50.2
    body.append(rect(st_x, st_y, st_w, st_h, fill=ACCENT, stroke=INK, sw=SW_HAIR, rx=1.8))
    body.append(text(SIDE_CX, st_y + 10.3, "Status: open", size=8.0, weight="bold", fill=PAPER))

    body.append(line(plate_x + 9.0, plate_y + 74.8, plate_x + plate_w - 9.0, plate_y + 74.8, stroke=GRAY_LIGHT, sw=SW_HAIR))
    body.append(text(SIDE_CX, plate_y + 87.8, "No curriculum", size=8.0, fill=INK))
    body.append(text(SIDE_CX, plate_y + 98.2, "in the ledger", size=8.0, fill=INK))

    body.append(text(SIDE_CX, plate_y + 112.0, "How novices", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(text(SIDE_CX, plate_y + 122.0, "build judgment", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(text(SIDE_CX, plate_y + 132.0, "stays open", size=8.0, style="italic", fill=GRAY_DARK))

    body.append(
        line(plate_x + 9.0, plate_y + 141.8, plate_x + plate_w - 9.0, plate_y + 141.8, stroke=GRAY_LIGHT, sw=SW_HAIR)
    )
    body.append(text(SIDE_CX, plate_y + 153.8, "See GAP-14", size=8.1, weight="bold", fill=INK))

    # 9. Corridor 3: toolmakers-to-substrate enforcement arrows + open-seam cue.
    c3_top_ink = TM_BOT + SW_TM / 2.0  # 318.10 pt
    c3_bot_ink = SUB_TOP - SW_SUB / 2.0  # 343.925 pt
    c3_label_y = round(0.5 * (c3_top_ink + c3_bot_ink) + 2.6, 2)

    body.extend(
        v_arrow(
            CARD_L_CX,
            c3_top_ink,
            c3_bot_ink,
            stroke=INK,
            sw=1.15,
            clear_start=1.25,
            clear_end=1.25,
            head_len=4.80,
            hollow=False,
        )
    )
    body.append(text(CARD_L_CX + 6.4, c3_label_y, "Gates, receipts", size=8.0, fill=INK, anchor="start"))

    body.extend(
        v_arrow(
            CARD_R_CX,
            c3_top_ink,
            c3_bot_ink,
            stroke=INK,
            sw=1.15,
            clear_start=1.25,
            clear_end=1.25,
            head_len=4.80,
            hollow=False,
        )
    )
    body.append(text(CARD_R_CX - 6.4, c3_label_y, "Canon rules", size=8.0, fill=INK, anchor="end"))

    body.append(text(SIDE_CX, c3_label_y, "No wired path yet", size=8.0, style="italic", fill=GRAY_DARK))

    # 10. Bottom foundation band: canonical codebase (substrate) and forge.
    plinth_h = 3.2
    body.append(fill_rect(ML, SUB_TOP, USABLE_W, SUB_H, SHADE))
    body.append(fill_rect(ML, SUB_BOT - plinth_h, USABLE_W, plinth_h, GRAY_DARK))
    body.append(line(ML, SUB_BOT - plinth_h, RIGHT_X, SUB_BOT - plinth_h, stroke=INK, sw=SW_HAIR))
    body.append(rect(ML, SUB_TOP, USABLE_W, SUB_H, fill="none", stroke=INK, sw=SW_SUB))

    body.append(
        text(CANVAS_CX, SUB_TOP + 13.0, "Canonical codebase (substrate) and forge", size=8.8, weight="bold", fill=INK)
    )
    body.append(
        text(
            CANVAS_CX,
            SUB_TOP + 24.8,
            "Normative rules, protected oracles, merge gate, and stored receipts",
            size=8.0,
            fill=GRAY_DARK,
        )
    )

    # 11. Light divider rule, two monochrome-safe legend rows, and italic footer.
    body.append(line(ML, 388.0, RIGHT_X, 388.0, stroke=GRAY_LIGHT, sw=SW_HAIR))

    # Legend row 1: band encodings (aligned on three shared vertical tabs: 39, 148, 256 pt).
    leg1_bl = 401.2
    sw_w, sw_h = 12.6, 8.6
    sw_y = leg1_bl - 6.7
    col1_x, col2_x, col3_x = 39.0, 148.0, 256.0
    body.append(text(ML, leg1_bl, "Bands:", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.append(fill_rect(col1_x, sw_y, sw_w, sw_h, SHADE))
    body.append(fill_rect(col1_x, sw_y, 3.0, sw_h, INK))
    body.append(rect(col1_x, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.95))
    body.append(text(col1_x + sw_w + 4.8, leg1_bl, "Operators (lifecycle)", size=8.0, fill=INK, anchor="start"))

    body.append(fill_rect(col2_x, sw_y, sw_w, sw_h, PAPER))
    body.append(fill_rect(col2_x + 0.48, sw_y + 0.48, 2.52, sw_h - 0.96, ACCENT))
    body.append(rect(col2_x, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.95, dash="3.0,1.6"))
    body.append(text(col2_x + sw_w + 4.8, leg1_bl, "Toolmakers (harness)", size=8.0, fill=INK, anchor="start"))

    body.append(fill_rect(col3_x, sw_y, sw_w, sw_h, PAPER))
    body.extend(
        clip_diag_hatch(col3_x + 0.5, sw_y + 0.5, sw_w - 1.0, sw_h - 1.0, step=5.0, stroke=GRAY_DARK, sw=SW_HATCH)
    )
    body.append(rect(col3_x, sw_y, sw_w, sw_h, fill="none", stroke=ACCENT, sw=1.00, dash="3.0,1.6"))
    body.append(text(col3_x + sw_w + 4.8, leg1_bl, "Open seam (GAP-14)", size=8.0, fill=INK, anchor="start"))

    # Legend row 2: arrow encodings (each legend arrow keeps bare shaft = 13.6 pt >= 12.0 pt).
    leg2_bl = 414.8
    leg2_cy = leg2_bl - 2.6
    arr_len = 18.2
    body.append(text(ML, leg2_bl, "Arrows:", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.extend(h_arrow_right(col1_x, col1_x + arr_len, leg2_cy, stroke=INK, sw=1.15, hollow=False))
    body.append(text(col1_x + arr_len + 4.8, leg2_bl, "Scope, rules, feedback", size=8.0, fill=INK, anchor="start"))

    body.extend(
        h_arrow_right(col2_x, col2_x + arr_len, leg2_cy, stroke=ACCENT, sw=1.20, dash=DASH_RECEIPTS, hollow=False)
    )
    body.append(text(col2_x + arr_len + 4.8, leg2_bl, "Independent receipts", size=8.0, fill=INK, anchor="start"))

    body.extend(
        h_arrow_right(col3_x, col3_x + arr_len, leg2_cy, stroke=GRAY_DARK, sw=1.10, dash=DASH_ESCALATE, hollow=True)
    )
    body.append(text(col3_x + arr_len + 4.8, leg2_bl, "Release gate", size=8.0, fill=INK, anchor="start"))

    # Quiet two-line italic footer.
    body.append(
        text(
            ML,
            429.2,
            "Functional seats, not headcount ratios, job titles, or hiring forecasts; one engineer may hold multiple seats.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            ML,
            439.8,
            "Toolmakers rotate through operating the loop. Doer and verifier stay separate per change (Principle 7).",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found inside SVG source"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Disallowed quote or brace in Alt text"
    assert "<image" not in out, "Raster image tag found inside SVG source"
    return out


def main() -> int:
    dest = FIGURES / "ch21" / "fig-21-1-role-stack"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found inside spec markdown"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch21_role_stack: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
