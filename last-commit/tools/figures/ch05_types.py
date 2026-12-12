#!/usr/bin/env python3
"""Draw Figure 5-3: Seven architecture types.

Chapter 5 (section 5.4) seven-panel schematic diagram built with tools/figures/theme.py:
- Row 1 (four panels): 1. The pair; 2. Background worker; 3. Planner, workers, judge;
  4. Single-controller fleet.
- Row 2 (three wider centered panels): 5. Software factory (with and without a reader,
  following Chapter 5 plan section 12 decision 17); 6. Search loop;
  7. Voice-fronted system.

Every panel uses the same monochrome-safe geometric primitives:
- Person: filled dark head circle plus shoulders arc.
- Agent: sharp white rectangle with a single dark outline.
- Check / gate / judge / evaluator: solid accent fill, heavy dark border, and a crisp
  white vector checkmark so meaning never relies on hue alone.
- Solid arrows show work or control flow; dashed arrows show feedback, return, or rule
  oversight.

Schematic diagram only; makes no measured claim and names no product, vendor, or model.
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
    TINT,
    finish,
    line,
    rect,
    svg,
    text,
)

TITLE = "Seven architecture types"
CAPTION = "Figure 5-3. Seven architecture types, each drawn with a person, agents, and a check."
ALT = (
    "Seven small schematic panels arranged in two rows, four across the top and three across "
    "the bottom, each showing a person icon, agents, a check box marked with a checkmark, and "
    "a Fits when line. "
    "A legend above the panels defines the geometric person icon, the white outlined agent box, "
    "the shaded heavy-bordered check or gate box with a white checkmark, solid arrows for work "
    "or control flow, and dashed arrows for feedback, return, or oversight rules. "
    "Panel 1, The pair: one person paired directly with a check badge at the top and one agent "
    "below connected by a two-way loop labeled task going down and diff coming up, with the "
    "note reads each step; fits when exploration. "
    "Panel 2, Background worker: one agent at the bottom sending a change upward through a "
    "separate check box to one person at the top, who is noted as on the grant rather than in "
    "the step; fits when a piece with its own check. "
    "Panel 3, Planner, workers, judge: one person at the top passing a goal down to a planner, "
    "the planner fanning out to three workers labeled W1, W2, and W3, and all three workers "
    "feeding into a separate judge check box below; fits when work that splits into checkable "
    "pieces. "
    "Panel 4, Single-controller fleet: one owner at the top with a stop line to a controller, "
    "the controller fanning out to three workers labeled W1, W2, and W3, and each worker "
    "reporting straight down into a shared ledger bar paired with a check cell beneath; fits "
    "when many independent pieces. "
    "Panel 5, Software factory, with and without a reader: split horizontally into two "
    "arrangements. The upper half, labeled With a reader for a high-risk class, encloses stacked "
    "agents, a check box, and the person together inside one dashed loop, noting person inside "
    "the loop. The lower half, labeled Without a reader for gate only, encloses only the stacked "
    "agents up to a check gate on the boundary while the person stands outside with a dashed "
    "arrow to the gate, noting person outside at checks; fits when high-risk class at top or "
    "gate-refusable class at bottom. "
    "Panel 6, Search loop: one person above a dashed budget-capped loop box sending a goal down "
    "and receiving the best candidate back; inside the frame, labeled Budget cap, a generator "
    "agent sends drafts down to an evaluator check box and receives scores back; fits when an "
    "objective a machine can score. "
    "Panel 7, Voice-fronted system: one person with geometric sound-wave arcs at the top in a "
    "two-way speak and read back exchange with a rounded voice box, which trades intent and "
    "results with a bounds check box above a dashed bounded-reach enclosure holding two agents "
    "labeled A1 and A2; fits when scarce attention, bounded actions."
)

SPEC = """# Figure 5-3: {title}

- **Figure ID:** fig-05-3
- **Title:** {title}
- **Kind:** seven-panel schematic diagram (docs/04-format.md, Figures)
- **Section:** 5.4 Types of Agentic Architecture
- **Purpose:** show the seven common arrangements of coding agents side by side so a reader can compare human placement, check placement, and fit without tying any shape to a specific model or product
- **Data:** none; schematic teaching diagram (a diagram makes no claim)
- **Elements:** header with title, subtitle stating the reading key, and rule; a single-row legend decoding the geometric person silhouette (circle head plus shoulders arc), white outlined agent rectangle, solid accent heavy-bordered check or gate box with a bold white vector checkmark, solid work-or-control arrow, and dashed feedback-return-or-rule arrow; Row 1 holding four equal panels (1. The pair, 2. Background worker, 3. Planner, workers, judge, 4. Single-controller fleet); Row 2 holding three equal panels spanning the same centered 5.10-inch measure (5. Software factory with and without a reader, recast without retired wording per Chapter 5 plan section 12 decision 17; 6. Search loop; 7. Voice-fronted system); each panel combining a shaded numbered title band, a schematic zone with explicit person, agent, and check primitives, and a shaded bottom band stating when the shape fits; a quiet italic footer note stating that these are schematic shapes only. Distinct silhouettes, fill luminance, stroke weights, checkmarks, and solid versus dashed arrows keep every distinction legible in monochrome print.
- **The one thing to see:** The types differ in where the person stands and where the check sits, not in which model runs.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch05_types.py`. Do not redraw or relabel; change the generator.
"""

# Marker geometry from theme.markers(): viewBox 0..10, markerWidth=7, refX=9.
# One viewBox unit = 0.7 pt. The arrow tip projects 0.7 pt past the line end (x2, y2),
# and the triangle head covers 6.3 pt behind (x2, y2).
MARKER_TIP_EXT = 0.7
MARKER_HEAD_LEN = 6.3
MIN_VISIBLE_SHAFT = 12.0


def arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    kind: str = "solid",
    sw: float | None = None,
    clearance_start: float = 0.8,
    clearance_end: float = 0.8,
) -> str:
    """Draw a straight arrow whose drawn tail and tip stop clear of endpoint box edges.

    (x1, y1) and (x2, y2) should be the outer stroke faces (or anchor rims) of the source
    and target elements. Asserts at least 12.0 pt of uncovered shaft behind the arrowhead.
    """
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    ux, uy = dx / dist, dy / dist
    sx = x1 + ux * clearance_start
    sy = y1 + uy * clearance_start
    ex = x2 - ux * (clearance_end + MARKER_TIP_EXT)
    ey = y2 - uy * (clearance_end + MARKER_TIP_EXT)
    seg_len = math.hypot(ex - sx, ey - sy)
    visible_shaft = seg_len - MARKER_HEAD_LEN
    assert visible_shaft >= MIN_VISIBLE_SHAFT - 1e-6, (
        f"arrow shaft too short: {visible_shaft:.2f} pt (seg={seg_len:.2f} pt) "
        f"from ({x1:.1f},{y1:.1f}) to ({x2:.1f},{y2:.1f})"
    )
    if kind == "solid":
        return line(sx, sy, ex, ey, stroke=INK, sw=0.9 if sw is None else sw, marker="arrow")
    if kind == "dashed":
        return line(
            sx,
            sy,
            ex,
            ey,
            stroke=GRAY_DARK,
            sw=0.85 if sw is None else sw,
            dash="2.8,2.0",
            marker="arrow-gray",
        )
    raise ValueError(f"unknown arrow kind: {kind!r}")


def person_icon(cx: float, cy: float, scale: float = 1.0, fill: str = INK) -> list[str]:
    """Simple geometric person bust centered around (cx, cy); height ~12.4*scale, width ~11.6*scale."""
    r = 2.75 * scale
    head_y = cy - 3.35 * scale
    top_y = cy + 0.25 * scale
    bot_y = cy + 6.0 * scale
    hw = 5.7 * scale
    d = (
        f"M{cx - hw:.2f},{bot_y:.2f} "
        f"A{hw:.2f},{bot_y - top_y:.2f} 0 0,1 {cx + hw:.2f},{bot_y:.2f} Z"
    )
    return [
        f'<circle cx="{cx:.2f}" cy="{head_y:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>',
        f'<path d="{d}" fill="{fill}" stroke="none"/>',
    ]


def person_with_label(cx: float, cy: float, label: str, label_w: float, scale: float = 0.94) -> list[str]:
    """Horizontally center a person icon paired with a right-hand label around cx."""
    icon_w = 11.4 * scale
    gap = 4.0
    total = icon_w + gap + label_w
    left = cx - total / 2.0
    icx = left + icon_w / 2.0
    tx = left + icon_w + gap
    elems = person_icon(icx, cy, scale=scale)
    elems.append(text(tx, cy + 2.7, label, size=8.0, weight="bold", fill=INK, anchor="start"))
    return elems


def checkmark(cx: float, cy: float, size: float = 7.0, stroke: str = PAPER, sw: float = 1.35) -> str:
    """Pure-vector geometric checkmark centered on (cx, cy)."""
    x1, y1 = cx - 0.44 * size, cy + 0.04 * size
    x2, y2 = cx - 0.12 * size, cy + 0.36 * size
    x3, y3 = cx + 0.46 * size, cy - 0.34 * size
    d = f"M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} L{x3:.2f},{y3:.2f}"
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def agent_box(cx: float, y: float, w: float, h: float, label: str, fill: str = PAPER, sw: float = 0.85, rx: float = 1.4) -> list[str]:
    """Draw a centered rectangular agent (or controller/interface) node."""
    x = cx - w / 2.0
    return [
        rect(x, y, w, h, fill=fill, stroke=INK, sw=sw, rx=rx),
        text(cx, y + h / 2.0 + 2.65, label, size=8.0, fill=INK, anchor="middle"),
    ]


def check_box(
    cx: float,
    y: float,
    w: float,
    h: float,
    label: str = "",
    label_w: float = 0.0,
    sw: float = 1.2,
    check_size: float = 6.8,
) -> list[str]:
    """Draw a B&W-safe check/gate box: solid ACCENT fill, heavy INK border, crisp white checkmark."""
    x = cx - w / 2.0
    cy = y + h / 2.0
    elems = [rect(x, y, w, h, fill=ACCENT, stroke=INK, sw=sw, rx=1.4)]
    if not label:
        elems.append(checkmark(cx, cy, size=check_size, stroke=PAPER, sw=1.4))
    else:
        gap = 3.6
        total = check_size + gap + label_w
        left = cx - total / 2.0
        elems.append(checkmark(left + check_size / 2.0, cy, size=check_size, stroke=PAPER, sw=1.3))
        elems.append(text(left + check_size + gap, cy + 2.65, label, size=8.0, weight="bold", fill=PAPER, anchor="start"))
    return elems


def stacked_agents(x: float, y: float, w: float, h: float, label: str = "A") -> list[str]:
    """Two slightly offset agent rectangles indicating multiple factory agents."""
    off = 2.6
    return [
        rect(x + off, y - off, w, h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=1.2),
        rect(x, y, w, h, fill=PAPER, stroke=INK, sw=0.85, rx=1.2),
        text(x + w / 2.0, y + h / 2.0 + 2.65, label, size=8.0, fill=INK, anchor="middle"),
    ]


def sound_waves(x: float, cy: float) -> list[str]:
    """Two small concentric geometric arcs indicating spoken input."""
    elems: list[str] = []
    for r in (2.8, 5.4):
        dx = r * 0.45
        dy = r * 0.80
        d = f"M{x + dx:.2f},{cy - dy:.2f} A{r:.2f},{r:.2f} 0 0,1 {x + dx:.2f},{cy + dy:.2f}"
        elems.append(
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.85" stroke-linecap="round"/>'
        )
    return elems


def panel_shell_back(
    x: float,
    y: float,
    w: float,
    h: float,
    title_lines: list[tuple[str, str, str]],
    fits_lines: list[str],
    *,
    hh: float = 26.0,
    fh: float = 35.0,
) -> list[str]:
    """Emit shaded header/footer fills, rules, titles, and Fits when text for a panel."""
    inset = 0.45
    elems = [
        rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=2.0),
        rect(x + inset, y + inset, w - 2 * inset, hh - inset, fill=TINT, stroke="none", sw=0),
        line(x, y + hh, x + w, y + hh, stroke=INK, sw=0.85),
    ]
    if len(title_lines) == 1:
        s, weight, fill = title_lines[0]
        elems.append(text(x + 5.2, y + hh / 2.0 + 2.75, s, size=8.1, weight=weight, fill=fill, anchor="start"))
    else:
        for idx, (s, weight, fill) in enumerate(title_lines):
            ty = y + 10.6 + idx * 9.8
            style = "italic" if weight == "italic" else "normal"
            wt = "normal" if weight == "italic" else weight
            elems.append(text(x + 5.2, ty, s, size=8.0, weight=wt, style=style, fill=fill, anchor="start"))

    yf = y + h - fh
    elems.append(rect(x + inset, yf, w - 2 * inset, fh - inset, fill=TINT, stroke="none", sw=0))
    elems.append(line(x, yf, x + w, yf, stroke=GRAY_LIGHT, sw=0.85))
    elems.append(text(x + 5.2, yf + 10.0, "Fits when:", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    for idx, fl in enumerate(fits_lines):
        elems.append(text(x + 5.2, yf + 19.8 + idx * 9.5, fl, size=8.0, fill=INK, anchor="start"))
    return elems


def panel_shell_border(x: float, y: float, w: float, h: float) -> str:
    """Crisp outer border drawn last so interior fills never bleed over the frame."""
    return rect(x, y, w, h, fill="none", stroke=INK, sw=0.85, rx=2.0)


def draw_panel_1_pair(x: float, dy: float, w: float, dh: float) -> list[str]:
    """1. The pair: one person (as the check) and one agent in a tight loop."""
    cx = x + w / 2.0
    elems: list[str] = []

    # Top unit: person icon directly paired with a check badge
    py = dy + 22.0
    elems.extend(person_icon(cx - 10.0, py, scale=1.0))
    elems.extend(check_box(cx + 10.0, py - 6.8, 13.6, 13.6, sw=1.2, check_size=7.0))
    elems.append(text(cx, dy + 40.5, "Person = check", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Tight two-way vertical loop (both shafts > 21 pt visible)
    y_top_rim = dy + 44.5
    agent_y = dy + 78.5
    agent_h = 17.0
    y_bot_rim = agent_y - 0.42
    elems.append(arrow(cx - 9.0, y_top_rim, cx - 9.0, y_bot_rim, kind="solid"))
    elems.append(text(cx - 13.5, (y_top_rim + y_bot_rim) / 2.0 + 2.6, "task", size=8.0, fill=INK, anchor="end"))
    elems.append(arrow(cx + 9.0, y_bot_rim, cx + 9.0, y_top_rim, kind="dashed"))
    elems.append(text(cx + 13.5, (y_top_rim + y_bot_rim) / 2.0 + 2.6, "diff", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Agent node
    elems.extend(agent_box(cx, agent_y, 50.0, agent_h, "Agent"))
    elems.append(text(cx, dy + 114.5, "Reads each step", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    return elems


def draw_panel_2_background(x: float, dy: float, w: float, dh: float) -> list[str]:
    """2. Background worker: agent sends change up through a separate check to the person."""
    cx = x + w / 2.0
    elems: list[str] = []

    # Person at top, present on the grant rather than inside the step
    elems.extend(person_with_label(cx, dy + 14.2, "Person", label_w=24.9))
    elems.append(text(cx, dy + 30.8, "on the grant", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Check sits between the worker's change and the person
    chk_y = dy + 59.8
    chk_h = 16.5
    elems.extend(check_box(cx, chk_y, 56.0, chk_h, label="Check", label_w=23.0))

    # Agent at bottom
    ag_y = dy + 104.2
    ag_h = 16.5
    elems.extend(agent_box(cx, ag_y, 50.0, ag_h, "Agent"))

    # Upward arrows: Agent -> Check (change), Check -> Person (result)
    elems.append(arrow(cx, ag_y - 0.42, cx, chk_y + chk_h + 0.60, kind="solid"))
    elems.append(text(cx + 5.0, (ag_y + chk_y + chk_h) / 2.0 + 2.6, "change", size=8.0, fill=INK, anchor="start"))

    elems.append(arrow(cx, chk_y - 0.60, cx, dy + 36.4, kind="dashed"))
    elems.append(text(cx + 5.0, (chk_y + dy + 36.4) / 2.0 + 2.6, "result", size=8.0, fill=GRAY_DARK, anchor="start"))
    return elems


def draw_panel_3_pwj(x: float, dy: float, w: float, dh: float) -> list[str]:
    """3. Planner, workers, judge: person -> planner -> three workers -> separate judge check."""
    cx = x + w / 2.0
    elems: list[str] = []

    # Person above
    p_cy = dy + 11.2
    elems.extend(person_with_label(cx, p_cy, "Person", label_w=24.9, scale=0.88))

    # Planner
    pl_y, pl_h = dy + 39.2, 14.8
    elems.extend(agent_box(cx, pl_y, 52.0, pl_h, "Planner"))
    elems.append(arrow(cx, p_cy + 5.4, cx, pl_y - 0.42, kind="solid", clearance_start=0.6, clearance_end=0.7))
    elems.append(text(cx + 5.0, (p_cy + 5.4 + pl_y) / 2.0 + 2.6, "goal", size=8.0, fill=INK, anchor="start"))

    # Three workers
    wk_y, wk_w, wk_h, wk_gap = dy + 77.2, 21.0, 14.8, 5.0
    wk_cxs = [cx + i * (wk_w + wk_gap) for i in (-1, 0, 1)]
    for i, wcx in enumerate(wk_cxs, 1):
        elems.extend(agent_box(wcx, wk_y, wk_w, wk_h, f"W{i}"))
        src_x = cx + (i - 2) * 11.0
        elems.append(arrow(src_x, pl_y + pl_h + 0.42, wcx, wk_y - 0.42, kind="solid", clearance_start=0.6, clearance_end=0.7))

    # Separate judge check box beneath
    jg_y, jg_h = dy + 115.6, 15.8
    elems.extend(check_box(cx, jg_y, 58.0, jg_h, label="Judge", label_w=21.0))
    for i, wcx in enumerate(wk_cxs):
        dst_x = cx + (i - 1) * 12.0
        elems.append(arrow(wcx, wk_y + wk_h + 0.42, dst_x, jg_y - 0.60, kind="solid", clearance_start=0.6, clearance_end=0.7))

    return elems


def draw_panel_4_fleet(x: float, dy: float, w: float, dh: float) -> list[str]:
    """4. Single-controller fleet: owner -> controller -> three workers -> checked shared ledger."""
    cx = x + w / 2.0
    elems: list[str] = []

    # Single accountable owner above with one stop
    p_cy = dy + 11.2
    elems.extend(person_with_label(cx, p_cy, "Owner", label_w=25.1, scale=0.88))

    # Controller
    ct_y, ct_h = dy + 39.2, 14.8
    elems.extend(agent_box(cx, ct_y, 56.0, ct_h, "Controller", fill=TINT, sw=0.95))
    elems.append(arrow(cx, p_cy + 5.4, cx, ct_y - 0.48, kind="dashed", clearance_start=0.6, clearance_end=0.7))
    elems.append(text(cx + 5.0, (p_cy + 5.4 + ct_y) / 2.0 + 2.6, "stop", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Three independent workers
    wk_y, wk_w, wk_h, wk_gap = dy + 77.2, 21.0, 14.8, 5.0
    wk_cxs = [cx + i * (wk_w + wk_gap) for i in (-1, 0, 1)]
    for i, wcx in enumerate(wk_cxs, 1):
        elems.extend(agent_box(wcx, wk_y, wk_w, wk_h, f"W{i}"))
        src_x = cx + (i - 2) * 11.0
        elems.append(arrow(src_x, ct_y + ct_h + 0.48, wcx, wk_y - 0.42, kind="solid", clearance_start=0.6, clearance_end=0.7))

    # Shared ledger bar integrated with a check cell beneath all three workers
    lg_y, lg_h = dy + 115.6, 15.8
    lg_w = 3 * wk_w + 2 * wk_gap  # 73.0 pt, flush with outer worker edges
    lg_x = cx - lg_w / 2.0
    chk_w = 16.5
    elems.append(rect(lg_x, lg_y, chk_w, lg_h, fill=ACCENT, stroke=INK, sw=1.2, rx=0))
    elems.append(checkmark(lg_x + chk_w / 2.0, lg_y + lg_h / 2.0, size=6.6, stroke=PAPER, sw=1.35))
    elems.append(rect(lg_x + chk_w, lg_y, lg_w - chk_w, lg_h, fill=TINT, stroke=INK, sw=0.95, rx=0))
    elems.append(text(lg_x + chk_w + (lg_w - chk_w) / 2.0, lg_y + lg_h / 2.0 + 2.65, "Ledger", size=8.0, fill=INK, anchor="middle"))

    for i, wcx in enumerate(wk_cxs):
        top_sw_half = 0.60 if i == 0 else 0.48
        elems.append(arrow(wcx, wk_y + wk_h + 0.42, wcx, lg_y - top_sw_half, kind="solid", clearance_start=0.6, clearance_end=0.7))

    return elems


def draw_panel_5_factory(x: float, dy: float, w: float, dh: float) -> list[str]:
    """5. Software factory, split horizontally into with a reader and without a reader."""
    cx = x + w / 2.0
    elems: list[str] = []

    ag_x, ag_w, ag_h = x + 9.0, 18.0, 15.6
    chk_cx, chk_w, chk_h = x + 60.5, 16.0, 15.6
    per_cx = x + 99.5

    # Upper half: With a reader (high-risk class, person inside the loop)
    elems.append(text(x + 5.5, dy + 13.0, "With a reader", size=8.0, weight="bold", fill=INK, anchor="start"))
    elems.append(text(x + w - 5.5, dy + 13.0, "high-risk", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    loop1_y, loop1_h = dy + 19.5, 34.5
    mid1 = loop1_y + loop1_h / 2.0 + 0.8
    elems.append(rect(x + 4.8, loop1_y, w - 9.6, loop1_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=3.0, dash="2.8,2.0"))
    elems.extend(stacked_agents(ag_x, mid1 - ag_h / 2.0, ag_w, ag_h, "A"))
    elems.append(arrow(ag_x + ag_w + 0.42, mid1, chk_cx - chk_w / 2.0 - 0.60, mid1, kind="solid", clearance_start=0.7, clearance_end=0.7))
    elems.extend(check_box(chk_cx, mid1 - chk_h / 2.0, chk_w, chk_h, sw=1.2, check_size=7.0))
    elems.append(arrow(chk_cx + chk_w / 2.0 + 0.60, mid1, per_cx - 5.6, mid1, kind="solid", clearance_start=0.7, clearance_end=0.8))
    elems.extend(person_icon(per_cx, mid1, scale=0.95))
    elems.append(text(cx, dy + 64.0, "person inside the loop", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Horizontal split rule
    div_y = dy + 70.8
    elems.append(line(x + 5.2, div_y, x + w - 5.2, div_y, stroke=GRAY_LIGHT, sw=0.85))

    # Lower half: Without a reader (gate-refusable class, person outside at checks)
    elems.append(text(x + 5.5, div_y + 12.2, "Without a reader", size=8.0, weight="bold", fill=INK, anchor="start"))
    elems.append(text(x + w - 5.5, div_y + 12.2, "gate only", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    loop2_y, loop2_h = div_y + 18.8, 34.5
    mid2 = loop2_y + loop2_h / 2.0 + 0.8
    # Dashed autonomous box terminates squarely at the solid vertical gate boundary
    gate_wall_x = chk_cx
    lx = x + 4.8
    r = 2.8
    y_top, y_bot = loop2_y, loop2_y + loop2_h
    fill_d = (
        f"M{gate_wall_x:.2f},{y_top:.2f} L{lx + r:.2f},{y_top:.2f} "
        f"A{r:.2f},{r:.2f} 0 0,0 {lx:.2f},{y_top + r:.2f} "
        f"L{lx:.2f},{y_bot - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0,0 {lx + r:.2f},{y_bot:.2f} "
        f"L{gate_wall_x:.2f},{y_bot:.2f} Z"
    )
    stroke_d = fill_d[:-2]  # open on the right where the solid gate line sits
    elems.append(f'<path d="{fill_d}" fill="{TINT}" stroke="none"/>')
    elems.append(
        f'<path d="{stroke_d}" fill="none" stroke="{INK}" stroke-width="0.85" stroke-dasharray="2.8,2.0"/>'
    )
    # Solid vertical gate line reinforcing the boundary at the check box
    elems.append(
        f'<line x1="{gate_wall_x:.2f}" y1="{y_top - 0.42:.2f}" x2="{gate_wall_x:.2f}" y2="{y_bot + 0.42:.2f}" '
        f'stroke="{INK}" stroke-width="1.2"/>'
    )
    elems.extend(stacked_agents(ag_x, mid2 - ag_h / 2.0, ag_w, ag_h, "A"))
    elems.append(arrow(ag_x + ag_w + 0.42, mid2, chk_cx - chk_w / 2.0 - 0.60, mid2, kind="solid", clearance_start=0.7, clearance_end=0.7))
    elems.extend(check_box(chk_cx, mid2 - chk_h / 2.0, chk_w, chk_h, sw=1.25, check_size=7.0))
    # Person sits clearly outside on white paper, overseeing the gate rules
    elems.append(arrow(per_cx - 5.6, mid2, chk_cx + chk_w / 2.0 + 0.62, mid2, kind="dashed", clearance_start=0.8, clearance_end=0.7))
    elems.extend(person_icon(per_cx, mid2, scale=0.95))
    elems.append(text(cx, div_y + 63.3, "person outside at checks", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    return elems


def draw_panel_6_search(x: float, dy: float, w: float, dh: float) -> list[str]:
    """6. Search loop: generator and evaluator cycling under a budget cap, person outside."""
    cx = x + w / 2.0
    elems: list[str] = []

    # Person sets the goal and collects the best candidate when the budget ends
    p_cy = dy + 12.2
    elems.extend(person_with_label(cx, p_cy, "Person", label_w=24.9, scale=0.90))

    # Dashed budget-capped loop enclosure
    box_x, box_w = x + 7.5, w - 15.0
    box_y, box_h = dy + 42.0, 91.5
    elems.append(rect(box_x, box_y, box_w, box_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=3.5, dash="3.0,2.2"))

    # Goal down / best up across the budget boundary
    y_top_rim = p_cy + 5.6
    y_box_rim = box_y - 0.42
    elems.append(arrow(cx - 15.0, y_top_rim, cx - 15.0, y_box_rim, kind="solid", clearance_start=0.7, clearance_end=0.7))
    elems.append(text(cx - 19.8, (y_top_rim + y_box_rim) / 2.0 + 2.6, "goal", size=8.0, fill=INK, anchor="end"))
    elems.append(arrow(cx + 15.0, y_box_rim, cx + 15.0, y_top_rim, kind="dashed", clearance_start=0.7, clearance_end=0.7))
    elems.append(text(cx + 19.8, (y_top_rim + y_box_rim) / 2.0 + 2.6, "best", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Budget label strip inside the top of the dashed frame
    cap_h = 15.0
    elems.append(rect(box_x + 1.0, box_y + 1.0, box_w - 2.0, cap_h - 1.0, fill=TINT, stroke="none", sw=0, rx=2.2))
    elems.append(line(box_x, box_y + cap_h, box_x + box_w, box_y + cap_h, stroke=GRAY_LIGHT, sw=0.85))
    elems.append(text(cx, box_y + 10.6, "Budget cap", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Generator -> Evaluator scoring cycle
    gen_y, gen_h = box_y + 22.0, 16.0
    ev_y, ev_h = box_y + 66.5, 16.5
    elems.extend(agent_box(cx, gen_y, 68.0, gen_h, "Generator"))
    elems.extend(check_box(cx, ev_y, 70.0, ev_h, label="Evaluator", label_w=35.3))

    y_g_bot = gen_y + gen_h + 0.42
    y_e_top = ev_y - 0.60
    elems.append(arrow(cx - 11.0, y_g_bot, cx - 11.0, y_e_top, kind="solid", clearance_start=0.7, clearance_end=0.7))
    elems.append(text(cx - 15.5, (y_g_bot + y_e_top) / 2.0 + 2.6, "draft", size=8.0, fill=INK, anchor="end"))
    elems.append(arrow(cx + 11.0, y_e_top, cx + 11.0, y_g_bot, kind="dashed", clearance_start=0.7, clearance_end=0.7))
    elems.append(text(cx + 15.5, (y_g_bot + y_e_top) / 2.0 + 2.6, "score", size=8.0, fill=GRAY_DARK, anchor="start"))

    return elems


def draw_panel_7_voice(x: float, dy: float, w: float, dh: float) -> list[str]:
    """7. Voice-fronted system: speaking person <-> voice box <-> bounds check <-> bounded agents."""
    cx = x + w / 2.0
    elems: list[str] = []

    # Speaking person icon with geometric sound-wave arcs (horizontally centered group)
    p_cy = dy + 10.6
    icx = cx - 16.0
    elems.extend(person_icon(icx, p_cy, scale=0.88))
    elems.extend(sound_waves(icx + 3.2, p_cy - 2.6))
    elems.append(text(icx + 12.2, p_cy + 2.6, "Person", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Voice box interface (pill-rounded)
    vb_y, vb_h = dy + 37.5, 14.8
    elems.extend(agent_box(cx, vb_y, 62.0, vb_h, "Voice box", fill=TINT, sw=0.9, rx=4.2))
    elems.append(arrow(cx - 9.5, p_cy + 5.2, cx - 9.5, vb_y - 0.45, kind="solid", clearance_start=0.6, clearance_end=0.7))
    elems.append(text(cx - 14.0, (p_cy + 5.2 + vb_y) / 2.0 + 2.5, "speak", size=8.0, fill=INK, anchor="end"))
    elems.append(arrow(cx + 9.5, vb_y - 0.45, cx + 9.5, p_cy + 5.2, kind="dashed", clearance_start=0.7, clearance_end=0.6))
    elems.append(text(cx + 14.0, (p_cy + 5.2 + vb_y) / 2.0 + 2.5, "read back", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Bounds / contract check (speech does not widen the grant)
    bc_y, bc_h = dy + 74.4, 15.2
    elems.extend(check_box(cx, bc_y, 78.0, bc_h, label="Bounds check", label_w=50.7))
    elems.append(arrow(cx - 9.5, vb_y + vb_h + 0.45, cx - 9.5, bc_y - 0.60, kind="solid", clearance_start=0.6, clearance_end=0.7))
    elems.append(text(cx - 14.0, (vb_y + vb_h + bc_y) / 2.0 + 2.5, "intent", size=8.0, fill=INK, anchor="end"))
    elems.append(arrow(cx + 9.5, bc_y - 0.60, cx + 9.5, vb_y + vb_h + 0.45, kind="dashed", clearance_start=0.7, clearance_end=0.6))
    elems.append(text(cx + 14.0, (vb_y + vb_h + bc_y) / 2.0 + 2.5, "result", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Dashed bounded-reach enclosure containing two agents
    fn_w, fn_h = 84.0, 28.6
    fn_x, fn_y = cx - fn_w / 2.0, dy + 111.5
    elems.append(rect(fn_x, fn_y, fn_w, fn_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.5, dash="2.8,2.0"))
    elems.extend(agent_box(cx - 18.0, fn_y + 3.2, 28.0, 13.4, "A1", fill=PAPER, sw=0.85))
    elems.extend(agent_box(cx + 18.0, fn_y + 3.2, 28.0, 13.4, "A2", fill=PAPER, sw=0.85))
    elems.append(text(cx, fn_y + 25.0, "bounded reach", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    elems.append(arrow(cx - 18.0, bc_y + bc_h + 0.60, cx - 18.0, fn_y - 0.42, kind="solid", clearance_start=0.6, clearance_end=0.7))
    elems.append(arrow(cx + 18.0, fn_y - 0.42, cx + 18.0, bc_y + bc_h + 0.60, kind="dashed", clearance_start=0.7, clearance_end=0.6))

    return elems


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    mx = 2.0
    right = W - mx
    usable = right - mx  # 363.2 pt

    hh = 26.0
    fh = 35.0
    dh1 = 137.0
    ph1 = hh + dh1 + fh  # 198.0 pt
    y1 = 69.0

    dh2 = 144.0
    ph2 = hh + dh2 + fh  # 205.0 pt
    y2 = y1 + ph1 + 9.5  # 276.5 pt

    foot_rule_y = y2 + ph2 + 8.5  # 490.0 pt
    H = foot_rule_y + 18.0  # 508.0 pt (<= 555.0 pt)

    body: list[str] = [rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)]

    # Header
    body.append(text(mx, 14.5, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            26.2,
            "The types differ in where the person stands and where the check sits, not in which model runs.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 32.8, right, 32.8, stroke=INK, sw=0.85))

    # Shared compact legend band
    leg_y, leg_h = 39.0, 22.0
    leg_mid = leg_y + leg_h / 2.0
    body.append(rect(mx, leg_y, usable, leg_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.85, rx=1.5))

    body.extend(person_icon(19.0, leg_mid, scale=0.86))
    body.append(text(27.2, leg_mid + 2.65, "Person", size=8.0, fill=INK, anchor="start"))

    body.append(rect(64.5, leg_mid - 5.4, 12.6, 10.8, fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    body.append(text(80.6, leg_mid + 2.65, "Agent", size=8.0, fill=INK, anchor="start"))

    body.extend(check_box(121.0, leg_mid - 5.4, 12.6, 10.8, sw=1.15, check_size=6.2))
    body.append(text(131.0, leg_mid + 2.65, "Check / gate", size=8.0, fill=INK, anchor="start"))

    body.append(arrow(188.0, leg_mid, 209.5, leg_mid, kind="solid", clearance_start=0.0, clearance_end=0.0))
    body.append(text(213.2, leg_mid + 2.65, "Work / control", size=8.0, fill=INK, anchor="start"))

    body.append(arrow(277.0, leg_mid, 298.5, leg_mid, kind="dashed", clearance_start=0.0, clearance_end=0.0))
    body.append(text(302.2, leg_mid + 2.65, "Feedback / rule", size=8.0, fill=INK, anchor="start"))

    # Row 1: four equal panels
    gx1 = 6.0
    pw1 = (usable - 3 * gx1) / 4.0  # 86.3 pt
    row1 = [
        ([("1. The pair", "bold", INK)], ["Exploration"], draw_panel_1_pair),
        ([("2. Background", "bold", INK), ("worker", "bold", INK)], ["A piece with its", "own check"], draw_panel_2_background),
        ([("3. Planner,", "bold", INK), ("workers, judge", "bold", INK)], ["Work that splits into", "checkable pieces"], draw_panel_3_pwj),
        ([("4. Single-controller", "bold", INK), ("fleet", "bold", INK)], ["Many independent", "pieces"], draw_panel_4_fleet),
    ]
    for idx, (title_lines, fits_lines, fn) in enumerate(row1):
        px = mx + idx * (pw1 + gx1)
        body.extend(panel_shell_back(px, y1, pw1, ph1, title_lines, fits_lines, hh=hh, fh=fh))
        body.extend(fn(px, y1 + hh, pw1, dh1))
        body.append(panel_shell_border(px, y1, pw1, ph1))

    # Row 2: three equal panels spanning the same centered 5.10 in text block
    gx2 = 6.1
    pw2 = (usable - 2 * gx2) / 3.0  # 117.0 pt
    row2 = [
        (
            [("5. Software factory", "bold", INK), ("with and without a reader", "italic", GRAY_DARK)],
            ["High-risk class (top) or", "gate-refusable class (bottom)"],
            draw_panel_5_factory,
        ),
        (
            [("6. Search loop", "bold", INK)],
            ["An objective a machine", "can score"],
            draw_panel_6_search,
        ),
        (
            [("7. Voice-fronted system", "bold", INK)],
            ["Scarce attention,", "bounded actions"],
            draw_panel_7_voice,
        ),
    ]
    for idx, (title_lines, fits_lines, fn) in enumerate(row2):
        px = mx + idx * (pw2 + gx2)
        body.extend(panel_shell_back(px, y2, pw2, ph2, title_lines, fits_lines, hh=hh, fh=fh))
        body.extend(fn(px, y2 + hh, pw2, dh2))
        body.append(panel_shell_border(px, y2, pw2, ph2))

    # Quiet closing note
    body.append(line(mx, foot_rule_y, right, foot_rule_y, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            foot_rule_y + 10.8,
            "Schematic shapes only; placing a type here is not a claim that an implementation passes its check.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch05" / "fig-05-3-seven-architecture-types"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch05_types: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
