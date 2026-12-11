#!/usr/bin/env python3
"""Draw Figure 15-4: Three tiers of evaluation evidence and their promotion gates.

Chapter 15 exhibit (Section 15.5, s05-the-evaluator-is-the-product.md) built using
tools/figures/theme.py:
- Ascending three-tier stepped diagram rising bottom-left to top-right inside a
  full-width 367.2 pt (5.10 in) opaque white canvas:
  - Tier 1: 1. Screen (tinted card, 1.05 pt dashed dark-gray border, dashed white
    T1 pill, 1/3 rigor square meter): "Score stays inside the machine; computational
    only." A compact dashed orthogonal self-loop above the card shows that more
    search loops stay inside Tier 1 rather than promoting automatically.
  - Tier 2: 2. Report (white card, 1.25 pt solid black border, tinted solid T2 pill,
    2/3 rigor square meter): "Written result; primary logs and replay still checked."
  - Tier 3: 3. Physical (tinted card, double accent border with 1.60 pt outer and
    0.95 pt inner frames separated by a clear white channel, inverted accent top
    header band, crisp black-rimmed white T3 pill, 3/3 rigor square meter):
    "Built and tested in the target world."
- Two vertical promotion gate barriers sit centered in the gaps between adjacent
  tiers, drawn as 4.0 pt solid accent pylons outlined in 0.85 pt black with solid
  black horizontal stop flanges and topped by matching inverted-header callout boxes:
  - Gate A (between Tier 1 and Tier 2): "Primary artifact + replay"
  - Gate B (between Tier 2 and Tier 3): "Held-out build + world test"
  Each barrier opens into a clean central gate aperture carrying the bold horizontal
  label "Pass" above an unbroken 1.55 pt solid accent rightward promotion arrow.
- Two straight dashed 1.05 pt black vertical rejection arrows drop from the bottom
  base plates of Gate A ("Fail: no primary logs, no replay, or gaming") and Gate B
  ("Fail: held-out build or world test failed") into a full-width diagonally hatched,
  dashed-black halt strip ("Halt" inverted black badge + opaque paper knockout plate
  holding "Leakage, gaming, or scorer overfit blocks promotion").
- Below the halt strip sits a full-width tinted rule bar anchored by a solid black
  left spine ("Rule: a lower tier never borrows the name of a higher tier."), a
  single-row monochrome-safe four-item legend, and a brief taxonomy footer note.

Structural taxonomy (Data: none; zero quantitative claims plotted). Complies with
Amazon KDP paperback print rules (367.2 pt width, 388.0 pt height <= 545.0 pt, pure
vector, zero raster image tags, Linux Biolinum O >= 8.0 pt everywhere, every non-zero
stroke >= 0.85 pt, arrow bare shafts >= 12.0 pt, zero Unicode em dashes, opaque paper
knockout plates behind text over hatching, and grayscale-redundant visual encoding).
"""

from __future__ import annotations

import math
import sys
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
H = 388.0  # comfortably <= 545.0 pt page height limit with caption
MIN_SW = 0.85  # strictly above 0.80 pt (and KDP 0.75 pt floor)
EDGE_CLEAR = 0.8  # arrow tip / tail standoff from box borders (>= 0.7 pt)
AH_LEN = 5.2  # filled triangular arrowhead length
AH_HW = 3.0  # filled triangular arrowhead half-width

TITLE = "Three tiers of evaluation evidence and their promotion gates"
SUBTITLE = "Increasing rigor left to right: each step up requires crossing a hard gate"

CAPTION = (
    "Figure 15-4. Three tiers of evaluation evidence, the gates separating them, "
    "and the failure modes that halt promotion between tiers."
)

# Zero double quotes, curly quotes, braces, or Unicode em dashes in ALT (also SVG <desc>).
ALT = (
    "Stepped three-tier diagram ascending from bottom left to top right. "
    "A top direction arrow runs from Lower rigor, in-machine, on the left to Higher rigor, "
    "target world, on the right, labeled Promotion direction. "
    "Tier 1 Screen sits bottom left with a dashed gray border, a tinted fill, a dashed white T1 tag, "
    "and reads Score stays inside the machine, computational only, with a three-square rigor meter at 1/3; "
    "a dashed self-loop directly above notes More search loops stay inside Tier 1. "
    "Tier 2 Report sits middle with a solid black border, a white fill, a tinted T2 tag, "
    "and reads Written result, primary logs and replay still checked, with a rigor meter at 2/3. "
    "Tier 3 Physical sits top right with a double accent border, a tinted fill, an inverted accent header "
    "carrying a white black-rimmed T3 tag, and reads Built and tested in the target world, "
    "with a rigor meter at 3/3. "
    "Vertical accent gate bars outlined in black with horizontal stop flanges sit between adjacent tiers, "
    "topped by inverted-header callout boxes: Gate A reads Primary artifact plus replay between Tier 1 and Tier 2, "
    "and Gate B reads Held-out build plus world test between Tier 2 and Tier 3. "
    "Open central gate apertures let solid horizontal Pass arrows cross from Tier 1 to Tier 2 and from Tier 2 to Tier 3. "
    "Dashed downward Fail arrows drop from Gate A, labeled no primary logs, no replay, or gaming, "
    "and from Gate B, labeled held-out build or world test failed, into a full-width diagonally hatched, "
    "dashed-black halt strip tagged Halt that reads Leakage, gaming, or scorer overfit blocks promotion. "
    "Below sit a tinted rule bar with a solid black left edge stating Rule: a lower tier never borrows "
    "the name of a higher tier, a four-item legend for Tier 1 dashed frame, Pass arrow, Fail arrow, "
    "and hatched halt strip, and a footer noting this is a structural taxonomy mapped in the text and Table 15-2."
)

SPEC = """# Figure 15-4: {title}

- **Figure ID:** fig-15-4 (`figures/ch15/fig-15-4-evaluator-tiers.svg`)
- **Title:** {title}
- **Kind:** Ascending three-tier promotion gate diagram (pure vector SVG; horizontal sentence-case labels throughout)
- **Section:** 15.5 (The Evaluator Is the Product, `15.5.1` Screen, Report, Physical: Three Tiers of Evidence, `s05-the-evaluator-is-the-product.md`)
- **Purpose:** Visually separate simulation screens, written reports, and physical tests so candidates never borrow the credibility or label of a higher tier without crossing its dedicated hard verification gate.
- **Data:** none (structural taxonomy with zero numeric series plotted; running prose in Section 15.5.1 and Table 15-2 place real chapter rows including R-OT-04 and R-OT-05 strictly at Tier 1 and keep open author input A-09 and blocker B-13 marked open)
- **Elements:** Opaque white backdrop at 367.2 pt (5.10 in) width by 388.0 pt height. Header with 10.2 pt bold title, 8.2 pt dark-gray subtitle, and full-width 1.10 pt solid black rule, followed by a horizontal rigor direction bar spanning from `Lower rigor (in-machine)` to `Higher rigor (target world)` with an opaque paper knockout reading `Promotion direction`. Three stepped rounded cards (90.0 pt wide by 82.0 pt tall, 41.0 pt horizontal gaps, 36.0 pt vertical rise) ascend bottom-left to top-right with grayscale-redundant encoding: Tier 1 `1. Screen` (tinted fill, 1.05 pt dashed dark-gray border, dashed white `T1` tag, `Score stays inside the machine; computational only.`, 1/3 rigor meter, topped by a dashed orthogonal self-loop labeled `More search loops stay inside Tier 1`); Tier 2 `2. Report` (white fill, 1.25 pt solid black border, solid tinted `T2` tag, `Written result; primary logs and replay still checked.`, 2/3 rigor meter); and Tier 3 `3. Physical` (tinted fill, double accent border with 1.60 pt outer and 0.95 pt inner frames separated by a 2.0 pt white channel, inverted accent header bar, black-rimmed white `T3` tag, `Built and tested in the target world.`, 3/3 rigor meter). Centered in each 41.0 pt horizontal gap is a vertical 4.0 pt solid accent gate barrier outlined in 0.85 pt black with solid black stop flanges, anchored beneath an inverted-header callout box (84.0 pt by 41.0 pt): `Gate A` (`Primary artifact + replay`) between Tier 1 and Tier 2, and `Gate B` (`Held-out build + world test`) between Tier 2 and Tier 3. Each barrier opens into a 23.0 pt central aperture containing bold `Pass` above a continuous 1.55 pt solid accent rightward arrow clearing box borders by 0.8 pt (34.2 pt bare shaft end-to-end; 17.7 pt before and 12.5 pt after the vertical barrier column). Straight 1.05 pt dashed black vertical arrows drop from Gate A (41.2 pt bare shaft, beside `Fail: no primary logs, no replay, or gaming`) and Gate B (77.2 pt bare shaft, beside `Fail: held-out build or world test failed`) into a full-width 30.0 pt dashed-black halt strip filled with pure-vector 45-degree diagonal hatching (5.8 pt perpendicular spacing, 0.85 pt stroke), an inverted black `Halt` badge, and an opaque white knockout plate reading `Leakage, gaming, or scorer overfit blocks promotion`. Beneath sit a full-width tinted rule bar with a 3.8 pt solid black left spine stating `Rule: a lower tier never borrows the name of a higher tier.`, a light horizontal divider, a single-row four-item monochrome legend, and a quiet one-line footer pointing to the text and Table 15-2 for chapter entries.
- **The one thing to see:** Moving from a machine screen to a physical result requires crossing two separate verification gates, not scaling up the search inside Tier 1.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch15_evaluator_tiers.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a crisp filled vector triangle with no stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_right(x1: float, x2: float, y: float, stroke: str, sw: float, dash: str = "",
                ah_len: float = AH_LEN, ah_hw: float = AH_HW) -> list[str]:
    """Emit a horizontal rightward arrow with shaft stopping cleanly at arrowhead base."""
    assert sw >= MIN_SW, f"stroke below {MIN_SW} pt: {sw}"
    shaft_end = x2 - ah_len
    bare = shaft_end - x1
    assert bare >= 12.0, f"rightward arrow bare shaft below 12 pt: {bare:.2f}"
    return [
        line(x1, y, shaft_end, y, stroke=stroke, sw=sw, dash=dash),
        filled_triangle([(x2, y), (shaft_end, y - ah_hw), (shaft_end, y + ah_hw)], stroke),
    ]


def arrow_down(x: float, y1: float, y2: float, stroke: str, sw: float, dash: str = "",
               ah_len: float = AH_LEN, ah_hw: float = AH_HW) -> list[str]:
    """Emit a vertical downward arrow with shaft stopping cleanly at arrowhead base."""
    assert sw >= MIN_SW, f"stroke below {MIN_SW} pt: {sw}"
    shaft_end = y2 - ah_len
    bare = shaft_end - y1
    assert bare >= 12.0, f"downward arrow bare shaft below 12 pt: {bare:.2f}"
    return [
        line(x, y1, x, shaft_end, stroke=stroke, sw=sw, dash=dash),
        filled_triangle([(x, y2), (x - ah_hw, shaft_end), (x + ah_hw, shaft_end)], stroke),
    ]


def solid_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a stroke-free filled rectangle (for backdrops, spines, flanges, and knockouts)."""
    r_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{r_attr} fill="{fill}" stroke="none"/>'


def top_rounded_rect(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded only on its top two corners (no stroke)."""
    d = (
        f"M{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def left_rounded_rect(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded only on its left two corners (no stroke)."""
    d = (
        f"M{x + w:.2f},{y:.2f} "
        f"L{x + r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x:.2f},{y + r:.2f} "
        f"L{x:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x + r:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float,
    stroke: str,
    sw: float,
    inset: float = 0.9,
) -> list[str]:
    """Emit pure-vector 45-degree upward-right hatch segments analytically clipped to a rect."""
    assert perp_step >= 5.0, f"hatch perpendicular step below 5.0 pt: {perp_step}"
    assert sw >= MIN_SW, f"hatch stroke below {MIN_SW} pt: {sw}"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    dc = perp_step * math.sqrt(2.0)
    c_start = x0 + y0 + dc * 0.45
    c_end = x1 + y1 - dc * 0.25
    out: list[str] = []
    c = c_start
    while c <= c_end:
        pts: list[tuple[float, float]] = []
        xt = c - y0
        if x0 <= xt <= x1:
            pts.append((xt, y0))
        xb = c - y1
        if x0 <= xb <= x1:
            pts.append((xb, y1))
        yl = c - x0
        if y0 < yl < y1:
            pts.append((x0, yl))
        yr = c - x1
        if y0 < yr < y1:
            pts.append((x1, yr))
        if len(pts) >= 2:
            pts.sort()
            p_a, p_b = pts[0], pts[-1]
            if math.hypot(p_b[0] - p_a[0], p_b[1] - p_a[1]) >= 1.2:
                out.append(line(p_a[0], p_a[1], p_b[0], p_b[1], stroke=stroke, sw=sw))
        c += dc
    return out


def rigor_meter(x: float, baseline_y: float, filled_count: int, fill_color: str, bold_label: bool = False) -> list[str]:
    """Draw a compact native-SVG three-square ascending rigor indicator paired with n/3 text."""
    assert filled_count in (1, 2, 3)
    weight = "bold" if bold_label else "normal"
    label_fill = INK if filled_count >= 2 else GRAY_DARK
    sq = 5.8
    gap = 2.5
    sq_y = baseline_y - 5.5
    sq_x0 = x + 23.0
    out = [text(x, baseline_y, "Rigor", size=8.0, weight=weight, fill=label_fill, anchor="start")]
    for i in range(3):
        f = fill_color if i < filled_count else PAPER
        out.append(rect(sq_x0 + i * (sq + gap), sq_y, sq, sq, fill=f, stroke=INK, sw=0.85, rx=0.7))
    out.append(
        text(
            sq_x0 + 3 * sq + 2 * gap + 4.0,
            baseline_y,
            f"{filled_count}/3",
            size=8.0,
            weight=weight,
            fill=label_fill,
            anchor="start",
        )
    )
    return out


def draw_gate_box(cx: float, top_y: float, w: float, h: float, heading: str, line1: str, line2: str) -> list[str]:
    """Draw a framed promotion-gate callout box with an inverted accent header bar."""
    x = cx - w / 2.0
    r = 2.5
    hdr_h = 14.2
    out = [
        solid_rect(x, top_y, w, h, fill=PAPER, rx=r),
        top_rounded_rect(x, top_y, w, hdr_h, r, fill=ACCENT),
        rect(x, top_y, w, h, fill="none", stroke=INK, sw=1.05, rx=r),
        line(x, top_y + hdr_h, x + w, top_y + hdr_h, stroke=INK, sw=0.85),
        text(cx, top_y + 10.0, heading, size=8.0, weight="bold", fill=PAPER, anchor="middle"),
        text(cx, top_y + 25.2, line1, size=8.0, weight="normal", fill=INK, anchor="middle"),
        text(cx, top_y + 35.0, line2, size=8.0, weight="normal", fill=INK, anchor="middle"),
    ]
    return out


def draw_gate_barrier(
    gx: float,
    box_bot_y: float,
    arr_y: float,
    base_y: float,
    left_card_right: float,
    right_card_left: float,
) -> list[str]:
    """Draw a vertical black-outlined accent gate pylon with open aperture and crossing Pass arrow."""
    bar_w = 4.0
    flange_w = 10.8
    flange_h = 2.4
    jaw_top = arr_y - 16.5
    jaw_bot = arr_y + 6.5

    upper_h = (jaw_top - flange_h) - box_bot_y
    lower_top = jaw_bot + flange_h
    lower_h = (base_y - flange_h) - lower_top
    assert upper_h >= 12.0 and lower_h >= 8.0, f"gate pylon segments too short: {upper_h:.1f}, {lower_h:.1f}"

    # Verify both sub-spans around the vertical barrier face independently meet >= 12.0 pt.
    arr_x1 = left_card_right + EDGE_CLEAR
    arr_x2 = right_card_left - EDGE_CLEAR
    left_sub = (gx - bar_w / 2.0) - arr_x1
    right_sub = (arr_x2 - AH_LEN) - (gx + bar_w / 2.0)
    assert left_sub >= 12.0, f"left gate arrow sub-span below 12 pt: {left_sub:.2f}"
    assert right_sub >= 12.0, f"right gate arrow sub-span below 12 pt: {right_sub:.2f}"

    out = [
        # Upper pylon anchored to bottom of gate callout box.
        rect(gx - bar_w / 2.0, box_bot_y, bar_w, upper_h, fill=ACCENT, stroke=INK, sw=0.85),
        solid_rect(gx - flange_w / 2.0, jaw_top - flange_h, flange_w, flange_h, fill=INK, rx=0.6),
        # Lower pylon anchored flush with adjacent upper-tier card bottom.
        solid_rect(gx - flange_w / 2.0, jaw_bot, flange_w, flange_h, fill=INK, rx=0.6),
        rect(gx - bar_w / 2.0, lower_top, bar_w, lower_h, fill=ACCENT, stroke=INK, sw=0.85),
        solid_rect(gx - flange_w / 2.0, base_y - flange_h, flange_w, flange_h, fill=INK, rx=0.6),
        # Open central gate aperture: Pass label clear above the solid accent crossing arrow.
        text(gx, arr_y - 5.4, "Pass", size=8.0, weight="bold", fill=ACCENT, anchor="middle"),
    ]
    out.extend(arrow_right(arr_x1, arr_x2, arr_y, stroke=ACCENT, sw=1.55))
    return out


def draw_rich_rule_text(x: float, y: float) -> str:
    """Emit the single-line bottom rule sentence with bold lead-in using Linux Biolinum O."""
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="8.4" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Rule:</tspan>'
        f" {escape('a lower tier never borrows the name of a higher tier.')}"
        f"</text>"
    )


def draw_fail_callout(x: float, y1: float, y2: float, rest1: str, line2: str) -> list[str]:
    """Emit a two-line gate rejection note with a bold Fail lead-in."""
    first = (
        f'<text x="{x:.2f}" y="{y1:.2f}" font-family="{FONT}" font-size="8.0" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Fail:</tspan>'
        f" {escape(rest1)}"
        f"</text>"
    )
    second = text(x, y2, line2, size=8.0, weight="normal", fill=GRAY_DARK, anchor="start")
    return [first, second]


def draw() -> str:
    mx = 7.6
    live_w = W - 2.0 * mx  # 352.0 pt
    card_w = 90.0
    card_h = 82.0
    gap_w = 41.0
    step_rise = 36.0
    assert abs(3 * card_w + 2 * gap_w - live_w) < 0.05

    x1 = mx  # 7.6 .. 97.6 (Tier 1)
    gx_a = x1 + card_w + gap_w / 2.0  # 118.1 (Gate A)
    x2 = x1 + card_w + gap_w  # 138.6 .. 228.6 (Tier 2)
    gx_b = x2 + card_w + gap_w / 2.0  # 249.1 (Gate B)
    x3 = x2 + card_w + gap_w  # 269.6 .. 359.6 (Tier 3)

    y3 = 116.0  # 116.0 .. 198.0 (Tier 3)
    y2 = y3 + step_rise  # 152.0 .. 234.0 (Tier 2)
    y1 = y2 + step_rise  # 188.0 .. 270.0 (Tier 1)

    arr_b_y = (y2 + (y3 + card_h)) / 2.0  # 175.0
    arr_a_y = (y1 + (y2 + card_h)) / 2.0  # 211.0

    gate_w = 84.0
    gate_h = 41.0
    gate_gap = 9.0
    gate_b_top = y3 - gate_gap - gate_h  # 66.0 .. 107.0
    gate_a_top = y2 - gate_gap - gate_h  # 102.0 .. 143.0

    halt_y = 282.0
    halt_h = 30.0
    rule_y = 321.0
    rule_h = 24.0

    body: list[str] = []

    # Opaque PAPER full-canvas backdrop (zero stroke).
    body.append(solid_rect(0.0, 0.0, W, H, fill=PAPER))

    # Header block: bold sentence-case title, concise subtitle, solid black top rule.
    body.append(text(mx, 16.5, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 29.0, SUBTITLE, size=8.2, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 37.0, W - mx, 37.0, stroke=INK, sw=1.10))

    # Top horizontal rigor-direction strip anchored across live width.
    dir_y = 49.4
    body.append(text(mx, 52.0, "Lower rigor (in-machine)", size=8.0, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(text(W - mx, 52.0, "Higher rigor (target world)", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.extend(arrow_right(97.5, 252.5, dir_y, stroke=GRAY_DARK, sw=0.90, ah_len=5.0, ah_hw=2.7))
    ko_w = 78.0
    dir_cx = (97.5 + 247.5) / 2.0
    body.append(solid_rect(dir_cx - ko_w / 2.0, dir_y - 5.6, ko_w, 11.2, fill=PAPER))
    body.append(text(dir_cx, 51.9, "Promotion direction", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Dashed orthogonal self-loop directly above Tier 1 showing extra search stays in Tier 1.
    loop_cx = 43.0
    loop_x_l = 24.0
    loop_x_r = 62.0
    loop_top_y = 166.4
    loop_base_y = y1 - EDGE_CLEAR  # 187.2
    loop_r = 3.2
    body.append(text(loop_cx, 150.0, "More search loops", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(loop_cx, 159.5, "stay inside Tier 1", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    down_shaft_end = loop_base_y - AH_LEN
    assert (down_shaft_end - (loop_top_y + loop_r)) >= 12.0
    assert (loop_base_y - loop_top_y) >= 12.0 and (loop_x_r - loop_x_l) >= 12.0
    loop_d = (
        f"M{loop_x_r:.2f},{loop_base_y:.2f} "
        f"L{loop_x_r:.2f},{loop_top_y + loop_r:.2f} "
        f"A{loop_r:.2f},{loop_r:.2f} 0 0 0 {loop_x_r - loop_r:.2f},{loop_top_y:.2f} "
        f"L{loop_x_l + loop_r:.2f},{loop_top_y:.2f} "
        f"A{loop_r:.2f},{loop_r:.2f} 0 0 0 {loop_x_l:.2f},{loop_top_y + loop_r:.2f} "
        f"L{loop_x_l:.2f},{down_shaft_end:.2f}"
    )
    body.append(path(loop_d, stroke=GRAY_DARK, sw=0.95, dash="3.8,2.6"))
    body.append(
        filled_triangle(
            [(loop_x_l, loop_base_y), (loop_x_l - 2.7, down_shaft_end), (loop_x_l + 2.7, down_shaft_end)],
            GRAY_DARK,
        )
    )

    # Tier 1 card: 1. Screen (tinted fill, dashed dark-gray border, dashed white T1 tag).
    body.append(rect(x1, y1, card_w, card_h, fill=TINT, stroke=GRAY_DARK, sw=1.05, rx=3.0, dash="4.5,3.0"))
    body.append(text(x1 + 6.0, y1 + 14.2, "1. Screen", size=8.8, weight="bold", fill=INK, anchor="start"))
    t1_tag_x, t1_tag_y, tag_w, tag_h = x1 + card_w - 23.5, y1 + 4.9, 18.2, 12.4
    body.append(rect(t1_tag_x, t1_tag_y, tag_w, tag_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.8, dash="2.6,1.8"))
    body.append(text(t1_tag_x + tag_w / 2.0, t1_tag_y + 8.9, "T1", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(line(x1 + 5.0, y1 + 21.0, x1 + card_w - 5.0, y1 + 21.0, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.2"))
    body.append(text(x1 + 6.0, y1 + 34.5, "Score stays inside", size=8.0, fill=INK, anchor="start"))
    body.append(text(x1 + 6.0, y1 + 45.3, "the machine;", size=8.0, fill=INK, anchor="start"))
    body.append(text(x1 + 6.0, y1 + 56.1, "computational only.", size=8.0, fill=INK, anchor="start"))
    body.extend(rigor_meter(x1 + 6.0, y1 + 74.0, filled_count=1, fill_color=GRAY_DARK, bold_label=False))

    # Tier 2 card: 2. Report (white fill, solid black border, tinted solid T2 tag).
    body.append(rect(x2, y2, card_w, card_h, fill=PAPER, stroke=INK, sw=1.25, rx=3.0))
    body.append(text(x2 + 6.0, y2 + 14.2, "2. Report", size=8.8, weight="bold", fill=INK, anchor="start"))
    t2_tag_x, t2_tag_y = x2 + card_w - 23.5, y2 + 4.9
    body.append(rect(t2_tag_x, t2_tag_y, tag_w, tag_h, fill=TINT, stroke=INK, sw=0.90, rx=1.8))
    body.append(text(t2_tag_x + tag_w / 2.0, t2_tag_y + 8.9, "T2", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(line(x2 + 5.0, y2 + 21.0, x2 + card_w - 5.0, y2 + 21.0, stroke=INK, sw=0.85))
    body.append(text(x2 + 6.0, y2 + 34.5, "Written result;", size=8.0, fill=INK, anchor="start"))
    body.append(text(x2 + 6.0, y2 + 45.3, "primary logs and", size=8.0, fill=INK, anchor="start"))
    body.append(text(x2 + 6.0, y2 + 56.1, "replay still checked.", size=8.0, fill=INK, anchor="start"))
    body.extend(rigor_meter(x2 + 6.0, y2 + 74.0, filled_count=2, fill_color=INK, bold_label=False))

    # Tier 3 card: 3. Physical (double accent border, white channel, inverted accent header).
    inset = 3.3
    body.append(rect(x3, y3, card_w, card_h, fill=PAPER, stroke=ACCENT, sw=1.60, rx=3.2))
    ix, iy, iw, ih = x3 + inset, y3 + inset, card_w - 2.0 * inset, card_h - 2.0 * inset
    t3_hdr_h = 19.6
    body.append(solid_rect(ix, iy, iw, ih, fill=TINT, rx=1.8))
    body.append(top_rounded_rect(ix, iy, iw, t3_hdr_h, 1.8, fill=ACCENT))
    body.append(rect(ix, iy, iw, ih, fill="none", stroke=ACCENT, sw=0.95, rx=1.8))
    body.append(line(ix, iy + t3_hdr_h, ix + iw, iy + t3_hdr_h, stroke=ACCENT, sw=0.90))
    body.append(text(ix + 4.4, iy + 13.0, "3. Physical", size=8.6, weight="bold", fill=PAPER, anchor="start"))
    t3_tag_w, t3_tag_h = 17.4, 12.0
    t3_tag_x, t3_tag_y = ix + iw - t3_tag_w - 3.4, iy + 3.8
    body.append(rect(t3_tag_x, t3_tag_y, t3_tag_w, t3_tag_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.6))
    body.append(text(t3_tag_x + t3_tag_w / 2.0, t3_tag_y + 8.7, "T3", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(ix + 5.0, y3 + 41.0, "Built and tested in", size=8.0, fill=INK, anchor="start"))
    body.append(text(ix + 5.0, y3 + 52.2, "the target world.", size=8.0, fill=INK, anchor="start"))
    body.extend(rigor_meter(ix + 5.0, y3 + 73.2, filled_count=3, fill_color=ACCENT, bold_label=True))

    # Vertical promotion gate barriers and topped callout boxes.
    body.extend(draw_gate_box(gx_a, gate_a_top, gate_w, gate_h, "Gate A", "Primary artifact", "+ replay"))
    body.extend(draw_gate_barrier(gx_a, gate_a_top + gate_h, arr_a_y, y2 + card_h, x1 + card_w, x2))

    body.extend(draw_gate_box(gx_b, gate_b_top, gate_w, gate_h, "Gate B", "Held-out build", "+ world test"))
    body.extend(draw_gate_barrier(gx_b, gate_b_top + gate_h, arr_b_y, y3 + card_h, x2 + card_w, x3))

    # Downward dashed black Fail arrows dropping from both gate barriers to the hatched halt strip.
    fail_a_y1 = y2 + card_h + EDGE_CLEAR  # 234.8
    fail_b_y1 = y3 + card_h + EDGE_CLEAR  # 198.8
    fail_y2 = halt_y - EDGE_CLEAR  # 281.2
    body.extend(arrow_down(gx_a, fail_a_y1, fail_y2, stroke=INK, sw=1.05, dash="4.2,2.8"))
    body.extend(draw_fail_callout(gx_a + 6.8, 254.0, 264.0, "no primary logs,", "no replay, or gaming"))

    body.extend(arrow_down(gx_b, fail_b_y1, fail_y2, stroke=INK, sw=1.05, dash="4.2,2.8"))
    body.extend(draw_fail_callout(gx_b + 6.8, 254.0, 264.0, "held-out build", "or world test failed"))

    # Full-width hatched dashed-black Halt strip catching blocked promotions.
    body.append(solid_rect(mx, halt_y, live_w, halt_h, fill=PAPER, rx=2.5))
    body.extend(diag_hatch_rect(mx, halt_y, live_w, halt_h, perp_step=5.8, stroke=GRAY_LIGHT, sw=0.85, inset=1.0))
    body.append(rect(mx, halt_y, live_w, halt_h, fill="none", stroke=INK, sw=1.10, rx=2.5, dash="5.0,3.0"))

    badge_x, badge_y, badge_w, badge_h = mx + 8.5, halt_y + 6.4, 35.0, 17.2
    body.append(solid_rect(badge_x - 2.6, badge_y - 2.0, badge_w + 5.2, badge_h + 4.0, fill=PAPER, rx=2.2))
    body.append(solid_rect(badge_x, badge_y, badge_w, badge_h, fill=INK, rx=2.0))
    body.append(text(badge_x + badge_w / 2.0, badge_y + 11.4, "Halt", size=8.2, weight="bold", fill=PAPER, anchor="middle"))

    halt_cx = (badge_x + badge_w + (W - mx - 8.5)) / 2.0
    halt_ko_w = 216.0
    body.append(solid_rect(halt_cx - halt_ko_w / 2.0, halt_y + 6.0, halt_ko_w, 18.0, fill=PAPER, rx=1.8))
    body.append(
        text(
            halt_cx,
            halt_y + 17.8,
            "Leakage, gaming, or scorer overfit blocks promotion",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Full-width tinted non-borrowing rule bar anchored by a solid black left edge spine.
    body.append(solid_rect(mx, rule_y, live_w, rule_h, fill=TINT, rx=2.0))
    body.append(left_rounded_rect(mx, rule_y, 4.2, rule_h, 2.0, fill=INK))
    body.append(rect(mx, rule_y, live_w, rule_h, fill="none", stroke=INK, sw=1.00, rx=2.0))
    body.append(draw_rich_rule_text(mx + 12.2, rule_y + 14.8))

    # Subtle divider, single-row four-item monochrome-safe legend, and quiet taxonomy footer.
    body.append(line(mx, 353.0, W - mx, 353.0, stroke=GRAY_LIGHT, sw=0.85))

    leg_y = 365.4
    mid_y = leg_y - 2.7
    # Item 1: provisional screen frame
    lx1 = mx
    body.append(rect(lx1, mid_y - 4.0, 13.0, 8.0, fill=TINT, stroke=GRAY_DARK, sw=0.95, rx=1.2, dash="3.2,2.0"))
    body.append(text(lx1 + 17.0, leg_y, "In-machine tier", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Item 2: promotion gate passed arrow (bare shaft 13.0 pt >= 12.0 pt)
    lx2 = 100.5
    body.extend(arrow_right(lx2, lx2 + 17.6, mid_y, stroke=ACCENT, sw=1.40, ah_len=4.6, ah_hw=2.5))
    body.append(text(lx2 + 21.6, leg_y, "Gate passed", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Item 3: blocked / halted arrow (bare shaft 13.0 pt >= 12.0 pt)
    lx3 = 185.0
    body.extend(arrow_right(lx3, lx3 + 17.6, mid_y, stroke=INK, sw=1.00, dash="3.8,2.4", ah_len=4.6, ah_hw=2.5))
    body.append(text(lx3 + 21.6, leg_y, "Blocked at gate", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Item 4: hatched halt strip swatch
    lx4 = 281.5
    body.append(solid_rect(lx4, mid_y - 4.0, 14.0, 8.0, fill=PAPER, rx=1.0))
    body.extend(diag_hatch_rect(lx4, mid_y - 4.0, 14.0, 8.0, perp_step=5.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.6))
    body.append(rect(lx4, mid_y - 4.0, 14.0, 8.0, fill="none", stroke=INK, sw=0.95, rx=1.0, dash="3.2,2.0"))
    body.append(text(lx4 + 18.0, leg_y, "Halt barrier", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(
        text(
            mx,
            378.8,
            "Structural taxonomy; no numeric scale. See Section 15.5 and Table 15-2 for chapter entries.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert FONT in out, "expected Linux Biolinum O typeface"
    return out


def main() -> int:
    dest = FIGURES / "ch15" / "fig-15-4-evaluator-tiers"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    assert "\u2014" not in content, "SVG source must not contain Unicode em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    src.write_text(content, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(title=TITLE, caption=CAPTION, alt=ALT)
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch15_evaluator_tiers: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
