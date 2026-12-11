#!/usr/bin/env python3
"""Draw Figure 15-3: A search method selector anchored to an equal-budget control.

Chapter 15 (Section 15.4, Choosing a Search, s04-choosing-a-search.md, after 15.4.5)
built using tools/figures/theme.py:
- Two-tier branching decision diagram at full 5.10 in (367.2 pt) print text width:
  - Tier 1 (pre-search screening gates and mandatory control): left-to-right flow
    from Candidate problem into Gate 1 (Protected oracle?) and Gate 2 (Budget buys
    control?), both passing rightward along solid arrows labeled Yes into the
    mandatory accent-bordered box [required] Run random baseline at matched budget.
    Answering No at either gate drops along a vertical dashed arrow into a shaded
    double-bordered [stop] box (Build oracle first; do not search, and Shrink eval
    or hold search).
  - Tier 2 (2 x 2 search-family routing grid): a continuous heavy solid accent trunk
    descends from the required random-baseline box across a masked Tier 2 divider
    into a two-row orthogonal horizontal splitter bus (with unobstructed center-gutter
    spine and junction dots, zero crossed lines) feeding four unranked leaf cards
    encoded with four distinct B&W flush-left edge patterns:
    1. Evolution and islands (Sec. 15.4.2): solid black bar.
    2. Model-guided search (Sec. 15.4.3): 45-degree diagonal-hatched bar (step 5.0 pt,
       stroke 0.85 pt).
    3. One-file auto research (Sec. 15.6): double vertical accent bar.
    4. Self-play (Sec. 15.4.4): vertical circular-dot column bar.
  - Shared keep-rule bar beneath the grid tying adoption back to beating equal-budget
    random search and logging all discards.
  - Single-row monochrome-safe key and one-line qualitative footer note.

Structural decision rubric (Data: none; illustrative; no performance ranking).
Complies with Amazon KDP paperback print rules: 367.2 pt width, 480.0 pt height
(<= 545.0 pt), opaque PAPER backdrop, pure vector with zero rasters, Linux Biolinum O
only at >= 8.0 pt everywhere, every non-zero stroke >= 0.85 pt, bare arrow shafts
>= 12.0 pt stopping >= 0.7 pt clear of outer box strokes, PAPER knockout halos at
line crossings, zero em dashes, and B&W-distinct redundant encodings.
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
    MIN_PT,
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
H = 480.0  # comfortably <= 545.0 pt for one 7 x 10 in page with caption

TITLE = "Search method selector anchored to a random control"
EYEBROW = "Decision rubric (no ranking)"
SUBTITLE = "Pass two stop gates and a matched-budget baseline before choosing a search family"

CAPTION = (
    "Figure 15-3. A screening flow that filters out problems lacking an oracle or control "
    "budget before routing candidates among four search families."
)

# NOTE: Zero double quotes, curly quotes, braces, or em dashes in ALT (reused in SVG <desc>).
ALT = (
    "Two-tier branching decision diagram spanning 5.1 inches wide with a title header above. "
    "Across Tier 1, the top screening row moves left to right across four headered boxes: "
    "Input, Candidate problem in a light-gray-capped tinted box, connects via a solid arrow "
    "to Gate 1, inverted black header, asking Protected oracle with sublabel Held-out check; "
    "a solid arrow labeled Yes leads to Gate 2, inverted black header, asking Budget buys "
    "control with sublabel Even split; a heavier solid accent arrow labeled Yes enters a "
    "tinted, bold accent-bordered box with an inverted accent header reading [required] and "
    "body text Run random baseline at matched budget. "
    "Beneath Gate 1 and Gate 2, vertical dashed arrows labeled No drop into two shaded, "
    "double-bordered stop boxes: under Gate 1, [stop] Build oracle first; do not search, "
    "and under Gate 2, [stop] Shrink eval or hold search. A muted side label on the left "
    "reads Stop gates: exit without searching. "
    "From the bottom of the required random-baseline box, a bold solid accent trunk labeled "
    "Log control, then route descends cleanly across a masked horizontal divider into Tier 2, "
    "labeled Route to one search family by problem structure. "
    "An orthogonal splitter bus with junction dots and a center-gutter vertical spine feeds "
    "downward arrows without crossing into a two-by-two grid of four unranked leaf cards, "
    "each marked with a distinct monochrome-safe left edge pattern: "
    "top left, solid black bar, Evolution and islands, Sec. 15.4.2, Fit: cheap eval; keep "
    "diversity, Parallel islands; bounded migration, Ex: shift schedules, pick-path rules; "
    "top right, diagonal-hatched bar, Model-guided search, Sec. 15.4.3, Fit: code edits from "
    "archive, Model proposes; loop scores every edit, Ex: isolated functions, bin-packing; "
    "bottom left, double vertical accent bar, One-file auto research, Sec. 15.6, Fit: "
    "fixed-clock experiment unit, Keep better commits; reset the rest, Ex: single-file "
    "training loop + eval lock; "
    "bottom right, dotted vertical bar, Self-play, Sec. 15.4.4, Fit: opponent + exact rule "
    "check, Keep frozen snapshots to avoid cycles, Ex: parser fuzzing, fixed-rule auctions. "
    "A dashed tinted bar below the grid states Keep rule: adopt a method only if it beats "
    "equal-budget random search; log all discards. "
    "A single-row bottom key identifies arrows for Yes or pass, Control route, and No stop, "
    "plus swatches for the double-bordered Stop box and Required accent box, above a footer "
    "reading Method choice follows problem structure; no single branch wins everywhere."
)

SPEC = """# Figure 15-3: A search method selector anchored to an equal-budget control

- **Figure ID:** fig-15-3 (`figures/ch15/fig-15-3-search-selector.svg`)
- **Title:** A search method selector anchored to an equal-budget control
- **Kind:** Left-to-right branching decision diagram and two-by-two routing grid (pure-vector SVG; horizontal sentence-case labels throughout)
- **Section:** 15.4 (Choosing a Search, `s04-choosing-a-search.md`, placed after `15.4.5` following the prose cue contrasting the two stop gates with the four search-family branches)
- **Purpose:** Give engineers a repeatable screening order that blocks search when no protected oracle or control budget exists, enforces equal-budget random search first, and routes surviving problems to one of four unranked search families without leaving the baseline behind.
- **Data:** none (structural decision rubric; illustrative; no empirical measurements plotted and no performance ranking implied; complements Section 15.4 conceptual lineage `L-Ch15-1` through `L-Ch15-5` in the chapter text)
- **Elements:** Opaque white backdrop (`367.2 pt` wide by `480.0 pt` tall; `5.10 in` by `6.67 in`, clearing the `545.0 pt` one-page KDP budget with caption headroom), `Linux Biolinum O` only (`8.0` to `10.2 pt`), all non-zero strokes `0.85` to `1.60 pt`, zero rasters, and zero em dashes. Header band holding bold title (`Search method selector anchored to a random control`), right-aligned eyebrow (`Decision rubric (no ranking)`), subtitle (`Pass two stop gates and a matched-budget baseline before choosing a search family`), and a full-width `1.10 pt` solid black rule. Tier 1 (`Tier 1. Screen the problem and run the matched-budget control`): four `62.0 pt` tall headered rounded boxes across the `359.2 pt` live width connected by horizontal solid arrows with filled triangular heads (all bare shafts `12.7` to `13.4 pt`, stopping `>= 0.87 pt` clear of outer box strokes): `Input` / `Candidate problem` (`59.0 pt` wide, light-gray header cap over tinted body, `1.00 pt` black border with `0.85 pt` header divider), `Gate 1` / `Protected oracle?` / `Held-out check` (`71.5 pt` wide, inverted solid black header, white body, `1.25 pt` black border), `Gate 2` / `Budget buys control?` / `Even split` (`75.5 pt` wide, inverted solid black header, white body, `1.25 pt` black border), and `[required]` / `Run random baseline at matched budget` (`88.7 pt` wide, inverted solid accent header, tinted body, `1.60 pt` solid accent border); `Yes` labels sit cleanly above the arrows leaving Gate 1 and Gate 2. Below Gate 1 and Gate 2, vertical dashed `1.00 pt` dark-gray arrows (`19.4 pt` bare shafts, labeled `No`) drop into two `83.0 x 44.0 pt` shaded (`#C9C9C6`) double-bordered `[stop]` boxes (`1.20 pt` outer black stroke, `2.7 pt` inset, `0.85 pt` inner black stroke): `[stop] Build oracle first; do not search` and `[stop] Shrink eval or hold search`, balanced on the left by italic cue `Stop gates: exit without searching`. From the bottom center of the required random-baseline box, a continuous bold `1.60 pt` solid accent trunk labeled `Log control, then route` descends across a `0.85 pt` light-gray horizontal divider (masked with opaque white knockout rectangles behind both the crossing trunk and the `Tier 2. Route to one search family by problem structure` label) into a two-level orthogonal horizontal splitter bus with `r = 2.25 pt` accent junction dots, an unobstructed spine running down the `21.2 pt` center gutter, and four downward entry arrows (`13.4 pt` bare shafts beneath each bus line, stopping `>= 0.80 pt` clear of outer card strokes). Tier 2 two-by-two grid of four equal `169.0 x 64.0 pt` white leaf cards, each distinguished for grayscale print by a unique flush-left edge pattern, inline section pointer, `0.85 pt` light-gray header underline, `Fit:` line, mechanism line, and concrete examples: (1) solid black left bar (`8.2 pt`), `Evolution and islands` (`Sec. 15.4.2`), `Fit: cheap eval; keep diversity`, `Parallel islands; bounded migration`, `Ex: shift schedules, pick-path rules`; (2) 45-degree pure-vector diagonal-hatched left bar (`8.6 pt`, perpendicular step `5.0 pt`, `0.85 pt` black stroke on tint with `0.85 pt` inner divider), `Model-guided search` (`Sec. 15.4.3`), `Fit: code edits from archive`, `Model proposes; loop scores every edit`, `Ex: isolated functions, bin-packing`; (3) double vertical accent left bar (two equal `2.7 pt` visible solid accent stripes separated by a `3.0 pt` white channel, paired with a `1.20 pt` accent border), `One-file auto research` (`Sec. 15.6`), `Fit: fixed-clock experiment unit`, `Keep better commits; reset the rest`, `Ex: single-file training loop + eval lock`; and (4) dotted left bar (`r = 1.65 pt` solid black circles at `7.0 pt` pitch inside an `8.6 pt` strip with `0.85 pt` dark-gray inner divider), `Self-play` (`Sec. 15.4.4`), `Fit: opponent + exact rule check`, `Keep frozen snapshots to avoid cycles`, `Ex: parser fuzzing, fixed-rule auctions`. Below the grid sits a full-width `22.0 pt` dashed-black tinted anchor bar reading `Keep rule: adopt a method only if it beats equal-budget random search; log all discards.` Beneath a `0.85 pt` light-gray divider sit a single-row monochrome-safe key (`Yes / pass`, `Control route`, `No (stop)`, `Stop box`, and `Required`, with legend arrow bare shafts `>= 13.0 pt`) and a footer reading `Method choice follows problem structure; no single branch wins everywhere.`
- **The one thing to see:** Two stop gates and a matched-budget random baseline stand in front of every search algorithm.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch15_search_selector.py`. Do not redraw or relabel; change the generator.
"""

AH_LEN = 5.4
AH_HW = 2.85
SHAFT_OVERLAP = 0.40  # tuck shaft end just inside triangle base to eliminate hairline seam


@dataclass(frozen=True)
class LeafCard:
    title: str
    sec_ref: str
    fit: str
    mechanism: str
    examples: str
    bar_style: str  # "solid" | "hatch" | "double" | "dots"


CARDS: tuple[LeafCard, ...] = (
    LeafCard(
        title="Evolution and islands",
        sec_ref="Sec. 15.4.2",
        fit="cheap eval; keep diversity",
        mechanism="Parallel islands; bounded migration",
        examples="Ex: shift schedules, pick-path rules",
        bar_style="solid",
    ),
    LeafCard(
        title="Model-guided search",
        sec_ref="Sec. 15.4.3",
        fit="code edits from archive",
        mechanism="Model proposes; loop scores every edit",
        examples="Ex: isolated functions, bin-packing",
        bar_style="hatch",
    ),
    LeafCard(
        title="One-file auto research",
        sec_ref="Sec. 15.6",
        fit="fixed-clock experiment unit",
        mechanism="Keep better commits; reset the rest",
        examples="Ex: single-file training loop + eval lock",
        bar_style="double",
    ),
    LeafCard(
        title="Self-play",
        sec_ref="Sec. 15.4.4",
        fit="opponent + exact rule check",
        mechanism="Keep frozen snapshots to avoid cycles",
        examples="Ex: parser fuzzing, fixed-rule auctions",
        bar_style="dots",
    ),
)


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure-vector filled arrowhead triangle with no stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_right(
    x_start: float,
    x_tip: float,
    y: float,
    color: str,
    sw: float,
    dash: str = "",
    head_len: float = AH_LEN,
    head_hw: float = AH_HW,
) -> list[str]:
    """Draw a rightward horizontal arrow and assert visible bare shaft >= 12.0 pt."""
    assert sw >= 0.85, f"stroke below 0.85 pt: {sw}"
    base_x = x_tip - head_len
    bare = base_x - x_start
    assert bare >= 12.0, f"rightward bare shaft {bare:.2f} pt < 12.0 pt"
    return [
        line(x_start, y, base_x + SHAFT_OVERLAP, y, stroke=color, sw=sw, dash=dash),
        filled_triangle([(x_tip, y), (base_x, y - head_hw), (base_x, y + head_hw)], color),
    ]


def arrow_down(
    x: float,
    y_start: float,
    y_tip: float,
    color: str,
    sw: float,
    dash: str = "",
    head_len: float = AH_LEN,
    head_hw: float = AH_HW,
) -> list[str]:
    """Draw a downward vertical arrow and assert visible bare shaft >= 12.0 pt."""
    assert sw >= 0.85, f"stroke below 0.85 pt: {sw}"
    base_y = y_tip - head_len
    bare = base_y - y_start
    assert bare >= 12.0, f"downward bare shaft {bare:.2f} pt < 12.0 pt"
    return [
        line(x, y_start, x, base_y + SHAFT_OVERLAP, stroke=color, sw=sw, dash=dash),
        filled_triangle([(x, y_tip), (x - head_hw, base_y), (x + head_hw, base_y)], color),
    ]


def draw_top_bar(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Emit a horizontal flush-top cap rounded only on its top-left and top-right corners."""
    d = (
        f"M{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + rx:.2f} "
        f"A{rx:.2f},{rx:.2f} 0 0 1 {x + rx:.2f},{y:.2f} "
        f"L{x + w - rx:.2f},{y:.2f} "
        f"A{rx:.2f},{rx:.2f} 0 0 1 {x + w:.2f},{y + rx:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def draw_left_bar(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Emit a vertical flush-left stripe rounded only on its outer-left corners."""
    r = min(rx, w)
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
    inset: float = 0.2,
) -> list[str]:
    """Emit pure-vector 45-degree upward-right hatch lines clipped to a rectangle."""
    assert perp_step >= 5.0, f"hatch perpendicular spacing below 5.0 pt: {perp_step}"
    assert sw >= 0.85, f"hatch stroke below 0.85 pt: {sw}"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    dc = perp_step * math.sqrt(2.0)
    c = x0 + y0 + dc * 0.45
    c_end = x1 + y1 - dc * 0.25
    out: list[str] = []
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
            pa, pb = pts[0], pts[-1]
            if math.hypot(pb[0] - pa[0], pb[1] - pa[1]) >= 1.5:
                out.append(line(pa[0], pa[1], pb[0], pb[1], stroke=stroke, sw=sw))
        c += dc
    return out


def rich_text_label_value(
    x: float,
    y: float,
    prefix: str,
    rest: str,
    size: float = 8.0,
    fill: str = INK,
    anchor: str = "start",
) -> str:
    """Emit a single-line <text> with a bold lead-in phrase separated by a preserved space."""
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {prefix!r}"
    # Use U+00A0 after the closing </tspan> so librsvg does not collapse inter-span whitespace.
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'fill="{fill}" text-anchor="{anchor}">'
        f'<tspan font-weight="bold">{escape(prefix.rstrip())}</tspan>\u00a0{escape(rest.lstrip())}</text>'
    )


def draw_headered_box(
    x: float,
    y: float,
    w: float,
    h: float,
    cap_h: float,
    cap_fill: str,
    cap_text: str,
    cap_text_fill: str,
    body_fill: str,
    border_stroke: str,
    border_sw: float,
    body_lines: list[tuple[str, float, str, str, float]],
    cap_divider: bool = False,
    rx: float = 2.6,
) -> list[str]:
    """Draw a rounded box with a flush-top title strip and centered body text lines."""
    cx = x + w * 0.5
    out = [
        rect(x, y, w, h, fill=body_fill, stroke="none", sw=0, rx=rx),
        draw_top_bar(x, y, w, cap_h, rx, cap_fill),
    ]
    if cap_divider:
        out.append(line(x + 0.4, y + cap_h, x + w - 0.4, y + cap_h, stroke=border_stroke, sw=0.85))
    out.append(text(cx, y + cap_h * 0.5 + 2.7, cap_text, size=8.0, weight="bold", fill=cap_text_fill))
    for label, dy, weight, fill, sz in body_lines:
        out.append(text(cx, y + dy, label, size=sz, weight=weight, fill=fill))
    out.append(rect(x, y, w, h, fill="none", stroke=border_stroke, sw=border_sw, rx=rx))
    return out


def draw_stop_box(x: float, y: float, w: float, h: float, line1: str, line2: str) -> list[str]:
    """Draw a shaded double-bordered [stop] exit box for grayscale clarity."""
    cx = x + w * 0.5
    inset = 2.7
    return [
        rect(x, y, w, h, fill=GRAY_LIGHT, stroke=INK, sw=1.20, rx=2.0),
        rect(x + inset, y + inset, w - 2 * inset, h - 2 * inset, fill="none", stroke=INK, sw=0.85, rx=1.0),
        text(cx, y + 14.6, "[stop]", size=8.0, weight="bold", fill=INK),
        text(cx, y + 25.4, line1, size=8.0, fill=INK),
        text(cx, y + 35.4, line2, size=8.0, fill=INK),
    ]


def draw_leaf_card(x: float, y: float, w: float, h: float, card: LeafCard) -> list[str]:
    """Draw one search-family leaf card with a B&W-distinct flush-left bar pattern."""
    rx = 2.6
    out = [rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=rx)]
    border_color = INK
    border_sw = 1.10

    if card.bar_style == "solid":
        out.append(draw_left_bar(x, y, 8.2, h, rx, INK))
    elif card.bar_style == "hatch":
        out.append(draw_left_bar(x, y, 8.6, h, rx, TINT))
        out.extend(diag_hatch_rect(x + 0.5, y + 0.5, 7.8, h - 1.0, perp_step=5.0, stroke=INK, sw=0.85, inset=0.1))
        out.append(line(x + 8.6, y + 0.5, x + 8.6, y + h - 0.5, stroke=INK, sw=0.85))
    elif card.bar_style == "double":
        # Outer 1.20 pt stroke adds 0.60 pt left of x, making both vertical accent stripes 2.70 pt wide.
        out.append(draw_left_bar(x, y, 2.1, h, 2.0, ACCENT))
        out.append(rect(x + 5.1, y + 0.5, 2.7, h - 1.0, fill=ACCENT, stroke="none", sw=0))
        border_color = ACCENT
        border_sw = 1.20
    elif card.bar_style == "dots":
        n_dots = 8
        y_first = y + 7.5
        step = (h - 15.0) / (n_dots - 1)
        dot_cx = x + 4.4
        for i in range(n_dots):
            out.append(f'<circle cx="{dot_cx:.2f}" cy="{y_first + i * step:.2f}" r="1.65" fill="{INK}" stroke="none"/>')
        out.append(line(x + 8.6, y + 0.5, x + 8.6, y + h - 0.5, stroke=GRAY_DARK, sw=0.85))
    else:
        raise ValueError(f"unknown bar_style: {card.bar_style!r}")

    tx = x + 14.8
    xr = x + w - 7.4
    out.append(text(tx, y + 14.6, card.title, size=8.5, weight="bold", fill=INK, anchor="start"))
    out.append(text(xr, y + 14.3, card.sec_ref, size=8.0, fill=GRAY_DARK, anchor="end"))
    out.append(line(tx, y + 20.2, xr, y + 20.2, stroke=GRAY_LIGHT, sw=0.85))
    out.append(rich_text_label_value(tx, y + 32.6, "Fit: ", card.fit, size=8.0, fill=INK, anchor="start"))
    out.append(text(tx, y + 44.1, card.mechanism, size=8.0, fill=INK, anchor="start"))
    out.append(text(tx, y + 55.6, card.examples, size=8.0, fill=GRAY_DARK, anchor="start"))
    out.append(rect(x, y, w, h, fill="none", stroke=border_color, sw=border_sw, rx=rx))
    return out


def draw() -> str:
    body: list[str] = []

    # Opaque PAPER backdrop for Amazon KDP compositing.
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    mx = 4.0
    x_right = W - mx  # 363.2 pt (live width 359.2 pt)

    # -- Header band ----------------------------------------------------------
    body.append(text(mx, 15.2, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(x_right, 14.7, EYEBROW, size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(mx, 27.0, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 33.5, x_right, 33.5, stroke=INK, sw=1.10))

    # -- Tier 1: Pre-search screening row -------------------------------------
    body.append(
        text(mx, 46.5, "Tier 1. Screen the problem and run the matched-budget control", size=8.0, weight="bold", fill=INK, anchor="start")
    )

    top_y = 53.0
    top_h = 62.0
    cap_h = 16.0
    arr_y = top_y + cap_h + (top_h - cap_h) * 0.5  # 92.0 pt (body vertical midline)

    x0, w0 = 4.0, 59.0     # [4.0, 63.0], cx = 33.50
    x1, w1 = 84.0, 71.5    # [84.0, 155.5], cx = 119.75
    x2, w2 = 177.0, 75.5   # [177.0, 252.5], cx = 214.75
    x3, w3 = 274.5, 88.7   # [274.5, 363.2], cx = 318.85
    assert abs((x3 + w3) - x_right) < 1e-6

    cx0 = x0 + w0 * 0.5
    cx1 = x1 + w1 * 0.5
    cx2 = x2 + w2 * 0.5
    cx3 = x3 + w3 * 0.5

    body.extend(
        draw_headered_box(
            x0, top_y, w0, top_h, cap_h,
            cap_fill=GRAY_LIGHT, cap_text="Input", cap_text_fill=INK,
            body_fill=TINT, border_stroke=INK, border_sw=1.00,
            cap_divider=True,
            body_lines=[
                ("Candidate", 36.2, "bold", INK, 8.2),
                ("problem", 47.0, "bold", INK, 8.2),
            ],
        )
    )
    body.extend(
        draw_headered_box(
            x1, top_y, w1, top_h, cap_h,
            cap_fill=INK, cap_text="Gate 1", cap_text_fill=PAPER,
            body_fill=PAPER, border_stroke=INK, border_sw=1.25,
            body_lines=[
                ("Protected", 30.2, "bold", INK, 8.2),
                ("oracle?", 40.4, "bold", INK, 8.2),
                ("Held-out check", 51.8, "normal", GRAY_DARK, 8.0),
            ],
        )
    )
    body.extend(
        draw_headered_box(
            x2, top_y, w2, top_h, cap_h,
            cap_fill=INK, cap_text="Gate 2", cap_text_fill=PAPER,
            body_fill=PAPER, border_stroke=INK, border_sw=1.25,
            body_lines=[
                ("Budget buys", 30.2, "bold", INK, 8.2),
                ("control?", 40.4, "bold", INK, 8.2),
                ("Even split", 51.8, "normal", GRAY_DARK, 8.0),
            ],
        )
    )
    body.extend(
        draw_headered_box(
            x3, top_y, w3, top_h, cap_h,
            cap_fill=ACCENT, cap_text="[required]", cap_text_fill=PAPER,
            body_fill=TINT, border_stroke=ACCENT, border_sw=1.60,
            body_lines=[
                ("Run random", 30.0, "bold", INK, 8.2),
                ("baseline at", 40.8, "bold", INK, 8.2),
                ("matched budget", 51.6, "bold", INK, 8.2),
            ],
        )
    )

    # Horizontal pass arrows stopping >= 0.87 pt clear of outer box strokes.
    body.extend(arrow_right(64.4, 82.5, arr_y, INK, sw=1.00))
    body.extend(arrow_right(157.0, 175.5, arr_y, INK, sw=1.00))
    body.append(text((155.5 + 177.0) * 0.5, arr_y - 5.8, "Yes", size=8.0, weight="bold", fill=INK))
    body.extend(arrow_right(254.0, 272.8, arr_y, ACCENT, sw=1.50))
    body.append(text((252.5 + 274.5) * 0.5, arr_y - 5.8, "Yes", size=8.0, weight="bold", fill=INK))

    # -- Stop-gate row (No exits beneath Gate 1 and Gate 2) -------------------
    stop_y = 143.0
    stop_h = 44.0
    stop_w = 83.0

    # Left margin contextual cue aligned with Input column.
    body.append(text(cx0, stop_y + 13.8, "Stop gates:", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(text(cx0, stop_y + 24.4, "exit without", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(text(cx0, stop_y + 35.0, "searching", size=8.0, style="italic", fill=GRAY_DARK))

    # Downward dashed No arrows stopping >= 0.97 pt clear of outer strokes.
    no_y_start = top_y + top_h + 1.6   # 116.60 (0.975 pt below Gate outer stroke 115.625)
    no_y_tip = stop_y - 1.6            # 141.40 (1.00 pt above Stop outer stroke 142.40)
    body.extend(arrow_down(cx1, no_y_start, no_y_tip, GRAY_DARK, sw=1.00, dash="3.3,2.2"))
    body.append(text(cx1 + 5.2, (no_y_start + no_y_tip) * 0.5 + 2.0, "No", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.extend(arrow_down(cx2, no_y_start, no_y_tip, GRAY_DARK, sw=1.00, dash="3.3,2.2"))
    body.append(text(cx2 + 5.2, (no_y_start + no_y_tip) * 0.5 + 2.0, "No", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.extend(draw_stop_box(cx1 - stop_w * 0.5, stop_y, stop_w, stop_h, "Build oracle first;", "do not search"))
    body.extend(draw_stop_box(cx2 - stop_w * 0.5, stop_y, stop_w, stop_h, "Shrink eval or", "hold search"))

    # Note beside the descending random-control trunk (clear of Stop Box 2).
    body.append(text(cx3 - 7.4, stop_y + 18.8, "Log control,", size=8.0, style="italic", fill=INK, anchor="end"))
    body.append(text(cx3 - 7.4, stop_y + 29.2, "then route", size=8.0, style="italic", fill=INK, anchor="end"))

    # -- Tier 1 / Tier 2 zone divider with opaque PAPER knockout halos --------
    div_y = 203.5
    body.append(line(mx, div_y, x_right, div_y, stroke=GRAY_LIGHT, sw=0.85))
    # Knockout behind Tier 2 heading.
    body.append(rect(mx - 1.0, div_y - 6.8, 209.0, 13.6, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(mx, div_y + 2.7, "Tier 2. Route to one search family by problem structure", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    # Knockout halo where the solid accent trunk crosses the light-gray divider.
    body.append(rect(cx3 - 5.4, div_y - 4.2, 10.8, 8.4, fill=PAPER, stroke="none", sw=0))

    # -- Tier 2 orthogonal splitter bus feeding the 2 x 2 grid ----------------
    card_w = 169.0
    card_h = 64.0
    col_gap = 21.2
    col_l_x = mx                          # 4.0
    col_r_x = mx + card_w + col_gap       # 194.2
    assert abs((col_r_x + card_w) - x_right) < 1e-6

    cx_l = col_l_x + card_w * 0.5         # 88.5
    cx_r = col_r_x + card_w * 0.5         # 278.7
    cx_m = col_l_x + card_w + col_gap * 0.5  # 183.6 (center of gutter)

    bus_sw = 1.60
    trunk_y0 = top_y + top_h + 1.5        # 116.50 (0.70 pt clear of outer accent stroke 115.80)
    bus1_y = 219.5
    row1_y = 240.5
    bus2_y = 316.5
    row2_y = 337.5

    tip1_y = row1_y - 1.4                 # 239.10 (0.85 pt clear of outer stroke 239.95)
    tip2_y = row2_y - 1.4                 # 336.10 (0.80 pt clear of outer accent stroke 336.90)
    base1_y = tip1_y - AH_LEN
    base2_y = tip2_y - AH_LEN
    assert base1_y - (bus1_y + bus_sw * 0.5) >= 12.0, "Row 1 tap bare shaft below 12 pt"
    assert base2_y - (bus2_y + bus_sw * 0.5) >= 12.0, "Row 2 tap bare shaft below 12 pt"

    # Trunk -> Bus 1 -> Tap 1 shaft (continuous orthogonal stroke for clean corners).
    body.append(
        path(
            f"M{cx3:.2f},{trunk_y0:.2f} L{cx3:.2f},{bus1_y:.2f} "
            f"L{cx_l:.2f},{bus1_y:.2f} L{cx_l:.2f},{base1_y + SHAFT_OVERLAP:.2f}",
            stroke=ACCENT,
            sw=bus_sw,
        )
    )
    # Tap 2 shaft down to Row 1 right card.
    body.append(line(cx_r, bus1_y, cx_r, base1_y + SHAFT_OVERLAP, stroke=ACCENT, sw=bus_sw))
    # Center vertical spine dropping through the unobstructed column gutter to Bus 2.
    body.append(line(cx_m, bus1_y, cx_m, bus2_y, stroke=ACCENT, sw=bus_sw))
    # Bus 2 -> Tap 3 and Tap 4 shafts down to Row 2 cards.
    body.append(
        path(
            f"M{cx_l:.2f},{base2_y + SHAFT_OVERLAP:.2f} L{cx_l:.2f},{bus2_y:.2f} "
            f"L{cx_r:.2f},{bus2_y:.2f} L{cx_r:.2f},{base2_y + SHAFT_OVERLAP:.2f}",
            stroke=ACCENT,
            sw=bus_sw,
        )
    )
    # Filled circular junction dots marking unranked parallel splits.
    for jx, jy in ((cx_r, bus1_y), (cx_m, bus1_y), (cx_m, bus2_y)):
        body.append(f'<circle cx="{jx:.2f}" cy="{jy:.2f}" r="2.25" fill="{ACCENT}" stroke="none"/>')

    # Four downward arrowhead tips entering the 2 x 2 leaf cards.
    for tx_tip, ty_tip, by in (
        (cx_l, tip1_y, base1_y),
        (cx_r, tip1_y, base1_y),
        (cx_l, tip2_y, base2_y),
        (cx_r, tip2_y, base2_y),
    ):
        body.append(filled_triangle([(tx_tip, ty_tip), (tx_tip - AH_HW, by), (tx_tip + AH_HW, by)], ACCENT))

    # -- 2 x 2 grid of search-family leaf cards -------------------------------
    positions = (
        (col_l_x, row1_y),
        (col_r_x, row1_y),
        (col_l_x, row2_y),
        (col_r_x, row2_y),
    )
    for (cx_box, cy_box), card in zip(positions, CARDS):
        body.extend(draw_leaf_card(cx_box, cy_box, card_w, card_h, card))

    # -- Shared random-control adoption rule strip ----------------------------
    rule_y = 412.5
    rule_h = 22.0
    body.append(rect(mx, rule_y, x_right - mx, rule_h, fill=TINT, stroke=INK, sw=0.95, rx=2.2, dash="4.0,2.4"))
    body.append(
        rich_text_label_value(
            W * 0.5,
            rule_y + 13.8,
            "Keep rule: ",
            "adopt a method only if it beats equal-budget random search; log all discards.",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )

    # -- Single-row monochrome-safe legend and footer note --------------------
    leg_rule_y = 444.5
    body.append(line(mx, leg_rule_y, x_right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.85))

    ly = 456.8
    lbase = ly + 2.6
    body.append(text(mx, lbase, "Key:", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.extend(arrow_right(31.5, 50.0, ly, INK, sw=1.00, head_len=5.0, head_hw=2.5))
    body.append(text(53.5, lbase, "Yes / pass", size=8.0, fill=INK, anchor="start"))

    body.extend(arrow_right(100.0, 118.5, ly, ACCENT, sw=1.60, head_len=5.0, head_hw=2.5))
    body.append(text(122.0, lbase, "Control route", size=8.0, fill=INK, anchor="start"))

    body.extend(arrow_right(181.0, 199.5, ly, GRAY_DARK, sw=1.00, dash="3.2,2.1", head_len=5.0, head_hw=2.5))
    body.append(text(203.0, lbase, "No (stop)", size=8.0, fill=INK, anchor="start"))

    sw_w, sw_h = 16.0, 10.6
    sw_y = ly - sw_h * 0.5
    # Stop box swatch (shaded double border).
    sx1 = 248.0
    body.append(rect(sx1, sw_y, sw_w, sw_h, fill=GRAY_LIGHT, stroke=INK, sw=1.05, rx=1.4))
    body.append(rect(sx1 + 2.3, sw_y + 2.3, sw_w - 4.6, sw_h - 4.6, fill="none", stroke=INK, sw=0.85, rx=0.6))
    body.append(text(sx1 + sw_w + 3.5, lbase, "Stop box", size=8.0, fill=INK, anchor="start"))

    # Required box swatch (tinted body + inverted accent header cap + bold accent border).
    sx2 = 310.5
    body.append(rect(sx2, sw_y, sw_w, sw_h, fill=TINT, stroke="none", sw=0, rx=1.4))
    body.append(draw_top_bar(sx2, sw_y, sw_w, 3.6, 1.4, ACCENT))
    body.append(rect(sx2, sw_y, sw_w, sw_h, fill="none", stroke=ACCENT, sw=1.40, rx=1.4))
    body.append(text(sx2 + sw_w + 3.5, lbase, "Required", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            mx,
            472.6,
            "Method choice follows problem structure; no single branch wins everywhere.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, "A search method selector anchored to an equal-budget control", ALT)
    assert FONT in out, "expected Linux Biolinum O typeface"
    return out


def main() -> int:
    dest = FIGURES / "ch15" / "fig-15-3-search-selector"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    assert "\u2014" not in content, "SVG source must not contain em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    src.write_text(content, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Spec must not contain em dashes"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch15_search_selector: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
