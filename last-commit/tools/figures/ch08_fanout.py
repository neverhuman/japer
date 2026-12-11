#!/usr/bin/env python3
"""Draw Figure 8-2: Worker error versus shared plan error by leaf count.

Chapter 8 deterministic illustrative figure (Section 8.1.2, paired with Run the
Numbers), built strictly with tools/figures/theme.py in pure vector SVG
coordinates (no matplotlib, no <pattern>, no raster images, zero observed fleet
data):

- Top strip holds two side-by-side miniature dependency-tree schematics:
  * Panel A (One worker error): light-tinted header, valid plan root linked by
    solid dark-gray arrows to four leaves (L1 to L4), with only L3 shaded light
    gray and heavily outlined in black to mark a localized single-leaf retry.
  * Panel B (One shared plan error): inverted accent header, filled accent plan
    defect root sending dashed accent arrows to all four leaves (L1 to L4),
    each filled accent with analytically clipped 45-degree white diagonal hatch
    lines (matching the bar encoding below) to mark fan-out across every leaf.
- Bottom plot holds a grouped vertical bar chart on a true zero baseline
  comparing illustrative rework in leaf-cycles (excluding one replan pass)
  across four selected leaf counts (N = 1, 7, 20, 70; uneven horizontal spacing
  disclosed explicitly on the axis title):
  * One worker error: 1, 1, 1, 1 leaf-cycles (light-gray fill, solid border).
  * One shared plan error: 1, 7, 20, 70 leaf-cycles (accent fill with pure-
    vector white diagonal hatching, solid black border).
- Framed upper-center callout points directly to the bar at N = 70 (70x one
  worker error), and a compact four-column summary table below the x-axis gives
  the exact leaf-cycle counts beside an italic equal-unit row adding one replan
  pass (N + 1 = 2, 8, 21, 71).

    python3 tools/figures/ch08_fanout.py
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
    path,
    rect,
    svg,
    text,
)

FIG_ID = "fig-08-2"
TITLE = "Worker error versus shared plan error by leaf count"
SUBTITLE = "Illustrative arithmetic, not observed fleet data  \u00b7  Leaf-cycles to rework one defect"
CAPTION = (
    "Figure 8-2. Illustrative rework in leaf-cycles for one worker error "
    "versus one shared plan error across four leaf counts."
)
ALT = (
    "Two-part illustrative figure showing worker error versus shared plan error "
    "by leaf count, labeled as illustrative arithmetic and not observed fleet "
    "data. Across the top sit two side-by-side miniature dependency-tree panels. "
    "Panel A, titled A. One worker error with a light-tinted header, shows a "
    "valid plan root linked by four solid gray arrows to leaves L1 through L4; "
    "only leaf L3 is shaded light gray with a heavy solid black outline, and a "
    "note below states that only L3 reruns while siblings stay valid. Panel B, "
    "titled B. One shared plan error with an inverted dark teal header, shows a "
    "filled teal plan defect root sending four dashed teal arrows to leaves L1 "
    "through L4; all four leaves are filled teal with white diagonal hatching "
    "and white label boxes, and a note below states that all N leaves inherit "
    "the defect and rerun. Below a single-row legend, a grouped vertical bar "
    "chart on a zero baseline plots illustrative rework in leaf-cycles from 0 "
    "to 80, excluding one replan pass, across four selected leaf counts at "
    "uneven horizontal spacing: N equals 1, 7, 20, and 70. Light-gray "
    "solid-bordered bars for one worker error stay flat at 1 leaf-cycle across "
    "all four counts, with equal at N equals 1 labeled above the first pair. "
    "Diagonally hatched teal bars with solid black borders for one shared plan "
    "error rise to 1, 7, 20, and 70 leaf-cycles. A framed callout in the "
    "upper-center area with an arrow pointing to the bar at N equals 70 states "
    "that a worker error reruns 1 leaf at any N while a plan error reruns all N "
    "leaves, or 70x at N equals 70. Beneath the chart, a four-column summary "
    "table lists exact illustrative leaf-cycles for one worker error at 1, 1, "
    "1, and 1, for one shared plan error at 1, 7, 20, and 70, and an italic row "
    "adding one replan pass for 2, 8, 21, and 71 equal units. A two-line footer "
    "states that the values are illustrative arithmetic, not observed fleet "
    "data, that bars assume equal leaf-cycle units with no phase-cost "
    "multiplier, and that review effort also grows with N."
)

SPEC = """# Figure 8-2: {title}

- **Figure ID:** {fig_id} (Figure 8-2)
- **Title:** {title}
- **Kind:** Paired vertical bar chart with miniature dependency-tree schematic header and summary readout table (illustrative arithmetic)
- **Section:** 8.1 The Decomposition Thesis (8.1.2, paired with Run the Numbers)
- **Purpose:** Show geometrically why one localized worker defect stays bounded to a single leaf as a workplan grows, while one shared plan defect fans out across every leaf inheriting it.
- **Data:** illustrative (deterministic arithmetic only, zero empirical claim or observed fleet data, equal leaf-cycle units, no phase-cost multiplier; evaluated at selected affected leaf counts N = 1, 7, 20, 70: one worker error = 1, 1, 1, 1 leaf-cycles; one shared plan error = 1, 7, 20, 70 leaf-cycles excluding 1 replan pass; equal-unit total with 1 replan pass N + 1 = 2, 8, 21, 71).
- **Elements:** Opaque white paper backdrop at full 5.10 in (367.2 pt) text width by 470.0 pt height; header holding bold sentence-case title, right-aligned tinted tag pill reading Illustrative scale, subtitle stating illustrative arithmetic and not observed fleet data with the leaf-cycle unit, and a full-width 0.90 pt black horizontal rule. Top two-panel schematic strip comparing equal-width rounded cards (172.6 by 100.0 pt): Panel A (A. One worker error, tinted header, 0.90 pt gray outline) links a white Plan (valid) root via four solid 0.90 pt dark-gray arrows (bare shafts at least 18.9 pt) to leaves L1 through L4, shading only L3 in solid light gray with a heavy 1.55 pt black border and a footer line reading Only L3 reruns; siblings stay valid; Panel B (B. One shared plan error, inverted accent header, 1.15 pt black outline) links a filled accent Plan defect root via four dashed 1.15 pt accent arrows (dash 3.8,2.4; bare shafts at least 18.9 pt) to leaves L1 through L4, filling all four leaves in accent with analytically clipped 45-degree pure-vector white diagonal hatching (5.4 pt perpendicular step, 0.88 pt stroke) behind opaque white knockout label boxes and a footer line reading All N leaves inherit defect and rerun. Single-row horizontal legend matching the solid light-gray swatch (one worker error) and diagonally hatched accent swatch (one shared plan error). Horizontal y-axis title (Illustrative rework (leaf-cycles)) paired with a right-aligned italic note (Zero baseline; 1 replan pass excluded). Grouped vertical bar chart from y = 0 to 80 (160.0 pt tall, 2.0 pt per leaf-cycle) with dashed light-gray horizontal gridlines at 20, 40, 60, and 80 (0.85 pt stroke), solid black vertical spine and baseline, paired 27.0 pt bars separated by 4.0 pt at four selected counts N = 1, 7, 20, and 70 (horizontal axis explicitly marked uneven spacing), numeric labels in Linux Biolinum O over opaque white knockout rects above every bar (1, 1, 1, 1 for worker error; 1, 7, 20, 70 for shared plan error), quiet italic note Equal at N = 1 above the tied first pair, and a framed upper-center callout box (Why fan-out dominates) connected by a horizontal 0.90 pt black arrow (42.3 pt bare shaft) to the upper left side of the N = 70 hatched bar. Below the x-axis title, a compact four-column summary table aligned across N = 1, 7, 20, and 70 displays matched swatches and exact leaf-cycle counts (1 vs. 1, 7, 20, 70) plus an italic shaded bottom row for N + 1 equal units including 1 replan pass (2, 8, 21, 71). Two-line footer restating illustrative arithmetic, not observed fleet data, equal leaf-cycle units with no phase-cost multiplier, and review effort also growing with N.
- **The one thing to see:** Worker error rework stays flat at 1 leaf-cycle as a workplan grows, while a shared plan error scales linearly with affected leaf count N (1, 7, 20, and 70 leaf-cycles before the replan pass).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_fanout.py`. Do not redraw or relabel; change the generator.
"""

LEAF_COUNTS = (1, 7, 20, 70)
Y_TICKS = (0, 20, 40, 60, 80)
LEAF_LABELS = ("L1", "L2", "L3", "L4")

# Marker geometry from theme.py: viewBox 0..10, refX=9, markerWidth=7 -> 6.3 pt tail, 0.7 pt tip overhang
ARROW_TAIL_PT = 6.3
ARROW_TIP_OVERHANG_PT = 0.7
ARROW_TOTAL_LEN_PT = ARROW_TAIL_PT + ARROW_TIP_OVERHANG_PT
MIN_STROKE_PT = 0.80
MIN_BARE_SHAFT_PT = 12.0
MIN_HATCH_STEP_PT = 5.0

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
for _field in (TITLE, SUBTITLE, CAPTION, ALT, SPEC):
    assert "\u2014" not in _field, "Unicode em dash (U+2014) is not permitted"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Opaque filled rectangle with no stroke (zero hairline risk)."""
    r_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{r_attr} fill="{fill}" stroke="none"/>'


def top_rounded_fill(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Filled rectangle with rounded top corners and flat bottom corners."""
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"Q{x + w:.2f},{y:.2f} {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def hatched_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str = ACCENT,
    hatch_color: str = PAPER,
    border: str = INK,
    border_sw: float = 1.0,
    step: float = 5.4,
    hatch_sw: float = 0.88,
    phase: float = 0.45,
    inset: float = 0.22,
    min_len: float = 0.65,
) -> list[str]:
    """Emit a pure-vector filled rect overlaid with analytically clipped 45-degree diagonal hatching.

    Perpendicular spacing between adjacent diagonals equals `step` (>= 5.0 pt), using
    `dc = step * sqrt(2)` along `u + v = c`. Avoids SVG <pattern> so rsvg-convert and
    pdftocairo always emit pure vector strokes at exact KDP-compliant width.
    """
    assert step >= MIN_HATCH_STEP_PT, f"hatch step below {MIN_HATCH_STEP_PT} pt: {step}"
    assert hatch_sw >= MIN_STROKE_PT, f"hatch stroke below {MIN_STROKE_PT} pt: {hatch_sw}"
    assert border_sw >= MIN_STROKE_PT, f"border stroke below {MIN_STROKE_PT} pt: {border_sw}"

    out = [fill_rect(x, y, w, h, fill=fill)]
    ix = x + inset
    iy = y + inset
    iw = w - 2.0 * inset
    ih = h - 2.0 * inset
    if iw > 0.3 and ih > 0.3:
        dc = step * math.sqrt(2.0)
        segs: list[str] = []
        c = dc * phase
        limit = iw + ih
        while c < limit:
            u1 = max(0.0, c - ih)
            u2 = min(iw, c)
            seg_len = (u2 - u1) * math.sqrt(2.0)
            if seg_len >= min_len:
                v1 = c - u1
                v2 = c - u2
                segs.append(f"M{ix + u1:.2f},{iy + v1:.2f} L{ix + u2:.2f},{iy + v2:.2f}")
            c += dc
        if segs:
            d = " ".join(segs)
            out.append(
                f'<path d="{d}" fill="none" stroke="{hatch_color}" '
                f'stroke-width="{hatch_sw:.2f}" stroke-linecap="butt"/>'
            )
    out.append(rect(x, y, w, h, fill="none", stroke=border, sw=border_sw))
    return out


def arrow_segment(
    x_start: float,
    y_start: float,
    x_tip: float,
    y_tip: float,
    stroke: str = INK,
    sw: float = 0.90,
    dash: str = "",
    marker: str = "arrow",
) -> str:
    """Draw a straight arrow whose filled tip terminates exactly at (x_tip, y_tip).

    Pulls back the stroked endpoint by ARROW_TIP_OVERHANG_PT (0.7 pt for theme.py
    markers) and asserts the visible bare shaft clears MIN_BARE_SHAFT_PT (12.0 pt).
    """
    assert sw >= MIN_STROKE_PT, f"arrow stroke below {MIN_STROKE_PT} pt: {sw}"
    dx = x_tip - x_start
    dy = y_tip - y_start
    dist = math.hypot(dx, dy)
    bare_shaft = dist - ARROW_TOTAL_LEN_PT
    assert bare_shaft >= MIN_BARE_SHAFT_PT, f"bare arrow shaft {bare_shaft:.2f} pt < {MIN_BARE_SHAFT_PT} pt"
    ux = dx / dist
    uy = dy / dist
    x_end = x_tip - ARROW_TIP_OVERHANG_PT * ux
    y_end = y_tip - ARROW_TIP_OVERHANG_PT * uy
    return line(x_start, y_start, x_end, y_end, stroke=stroke, sw=sw, dash=dash, marker=marker)


def draw_dag_panel(x: float, y: float, w: float, h: float, shared: bool) -> list[str]:
    """Draw miniature 1-to-4 dependency-tree card comparing local retry vs. fan-out."""
    out: list[str] = []
    cx = x + w / 2.0
    head_h = 17.5
    radius = 3.0

    # Card paper surface and header band
    out.append(fill_rect(x, y, w, h, fill=PAPER, rx=radius))
    if shared:
        out.append(top_rounded_fill(x, y, w, head_h, radius, fill=ACCENT))
        out.append(line(x, y + head_h, x + w, y + head_h, stroke=INK, sw=0.85))
        out.append(text(cx, y + 11.7, "B. One shared plan error", size=8.3, weight="bold", fill=PAPER))
    else:
        out.append(top_rounded_fill(x, y, w, head_h, radius, fill=TINT))
        out.append(line(x, y + head_h, x + w, y + head_h, stroke=GRAY_DARK, sw=0.85))
        out.append(text(cx, y + 11.7, "A. One worker error", size=8.3, weight="bold", fill=INK))

    # Plan root node
    root_w = 72.0 if shared else 66.0
    root_h = 17.0
    root_x = cx - root_w / 2.0
    root_y = y + 23.5
    root_bottom = root_y + root_h
    if shared:
        root_sw = 1.15
        out.append(rect(root_x, root_y, root_w, root_h, fill=ACCENT, stroke=INK, sw=root_sw, rx=2.0))
        out.append(text(cx, root_y + 11.2, "Plan defect", size=8.0, weight="bold", fill=PAPER))
    else:
        root_sw = 0.90
        out.append(rect(root_x, root_y, root_w, root_h, fill=PAPER, stroke=GRAY_DARK, sw=root_sw, rx=2.0))
        out.append(text(cx, root_y + 11.2, "Plan (valid)", size=8.0, weight="normal", fill=GRAY_DARK))

    # Leaf node geometry (4 leaves across panel width)
    leaf_w = 32.0
    leaf_h = 17.5
    leaf_gap = 8.0
    row_w = 4.0 * leaf_w + 3.0 * leaf_gap
    row_x0 = cx - row_w / 2.0
    leaf_y = y + 66.0  # 25.5 pt nominal gap beneath root bottom

    # Arrows fanned cleanly from distinct anchor points along root bottom edge
    root_offsets = (-18.0, -6.0, 6.0, 18.0)
    y_arrow_start = root_bottom + root_sw / 2.0 + 0.95
    for i, lbl in enumerate(LEAF_LABELS):
        lx = row_x0 + i * (leaf_w + leaf_gap)
        lcx = lx + leaf_w / 2.0
        is_worker_fault = (not shared) and (i == 2)
        target_sw = 1.55 if is_worker_fault else (1.00 if shared else 0.85)
        y_arrow_tip = leaf_y - target_sw / 2.0 - 0.95
        if shared:
            out.append(
                arrow_segment(
                    cx + root_offsets[i],
                    y_arrow_start,
                    lcx,
                    y_arrow_tip,
                    stroke=ACCENT,
                    sw=1.15,
                    dash="3.8,2.4",
                    marker="arrow-accent",
                )
            )
            out.extend(
                hatched_rect(
                    lx,
                    leaf_y,
                    leaf_w,
                    leaf_h,
                    fill=ACCENT,
                    hatch_color=PAPER,
                    border=INK,
                    border_sw=target_sw,
                    step=5.4,
                    hatch_sw=0.88,
                    phase=0.35,
                )
            )
            # White knockout pill behind leaf label for crisp contrast over hatching
            ko_w, ko_h = 14.0, 10.6
            out.append(fill_rect(lcx - ko_w / 2.0, leaf_y + (leaf_h - ko_h) / 2.0, ko_w, ko_h, fill=PAPER, rx=1.4))
            out.append(text(lcx, leaf_y + 11.4, lbl, size=8.0, weight="bold", fill=INK))
        elif is_worker_fault:
            out.append(
                arrow_segment(
                    cx + root_offsets[i],
                    y_arrow_start,
                    lcx,
                    y_arrow_tip,
                    stroke=GRAY_DARK,
                    sw=0.90,
                    marker="arrow-gray",
                )
            )
            out.append(rect(lx, leaf_y, leaf_w, leaf_h, fill=GRAY_LIGHT, stroke=INK, sw=target_sw))
            out.append(text(lcx, leaf_y + 11.4, lbl, size=8.0, weight="bold", fill=INK))
        else:
            out.append(
                arrow_segment(
                    cx + root_offsets[i],
                    y_arrow_start,
                    lcx,
                    y_arrow_tip,
                    stroke=GRAY_DARK,
                    sw=0.90,
                    marker="arrow-gray",
                )
            )
            out.append(rect(lx, leaf_y, leaf_w, leaf_h, fill=PAPER, stroke=GRAY_DARK, sw=target_sw))
            out.append(text(lcx, leaf_y + 11.4, lbl, size=8.0, weight="normal", fill=GRAY_DARK))

    # Bottom takeaway inside card
    if shared:
        out.append(text(cx, y + h - 5.5, "All N leaves inherit defect and rerun", size=8.0, weight="bold", fill=INK))
        out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=1.15, rx=radius))
    else:
        out.append(text(cx, y + h - 5.5, "Only L3 reruns; siblings stay valid", size=8.0, weight="normal", fill=INK))
        out.append(rect(x, y, w, h, fill="none", stroke=GRAY_DARK, sw=0.90, rx=radius))
    return out


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 470.0  # 6.53 in (<= 545.0 pt; fits one 7 x 10 in page with caption)
    mx = 6.0
    right = W - mx  # 361.2 pt
    span_w = right - mx  # 355.2 pt
    body: list[str] = []

    # Opaque paper backdrop (required for KDP print compliance)
    body.append(fill_rect(0.0, 0.0, W, H, fill=PAPER))

    # Header band
    body.append(text(mx, 15.6, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    tag_w, tag_h = 74.0, 14.6
    tag_x, tag_y = right - tag_w, 5.2
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.2))
    body.append(text(tag_x + tag_w / 2.0, tag_y + 9.9, "Illustrative scale", size=8.0, fill=INK))
    body.append(text(mx, 27.6, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.0, right, 34.0, stroke=INK, sw=0.90))

    # Top miniature dependency-tree schematics
    card_gap = 10.0
    card_w = (span_w - card_gap) / 2.0  # 172.6 pt
    card_y = 41.0
    card_h = 100.5
    body.extend(draw_dag_panel(mx, card_y, card_w, card_h, shared=False))
    body.extend(draw_dag_panel(mx + card_w + card_gap, card_y, card_w, card_h, shared=True))

    # Single-row legend aligned flush to the Panel A and Panel B column grid
    leg_y = 156.5
    sw_w, sw_h = 14.0, 10.5
    lx1 = mx
    body.append(rect(lx1, leg_y - sw_h / 2.0, sw_w, sw_h, fill=GRAY_LIGHT, stroke=INK, sw=1.10))
    body.append(text(lx1 + sw_w + 5.5, leg_y + 2.8, "One worker error (1 leaf-cycle, flat)", size=8.1, fill=INK, anchor="start"))

    lx2 = mx + card_w + card_gap
    body.extend(
        hatched_rect(
            lx2,
            leg_y - sw_h / 2.0,
            sw_w,
            sw_h,
            fill=ACCENT,
            hatch_color=PAPER,
            border=INK,
            border_sw=1.00,
            step=5.0,
            hatch_sw=0.85,
            phase=0.35,
        )
    )
    body.append(text(lx2 + sw_w + 5.5, leg_y + 2.8, "One shared plan error (N leaf-cycles)", size=8.1, fill=INK, anchor="start"))

    # Horizontal y-axis title and right-aligned scale note
    body.append(text(mx, 178.0, "Illustrative rework (leaf-cycles)", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            right,
            178.0,
            "Zero baseline; 1 replan pass excluded",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Zero-baseline grouped vertical bar chart
    px0, px1 = 31.0, right - 2.0  # 31.0..359.2 (328.2 pt)
    py0, py1 = 186.0, 346.0       # 160.0 pt (2.0 pt per leaf-cycle)
    plot_w = px1 - px0
    plot_h = py1 - py0
    y_max = 80.0

    def sy(cycles: float) -> float:
        return py1 - (cycles / y_max) * plot_h

    # Plot backdrop
    body.append(fill_rect(px0, py0, plot_w, plot_h, fill=PAPER))

    # Horizontal dashed gridlines, outward ticks, and y-axis labels
    for yv in Y_TICKS:
        ty = sy(yv)
        if yv > 0:
            body.append(line(px0, ty, px1, ty, stroke=GRAY_LIGHT, sw=0.85, dash="2.4,2.8"))
        body.append(line(px0 - 3.6, ty, px0, ty, stroke=INK, sw=0.85))
        body.append(text(px0 - 6.0, ty + 2.7, str(yv), size=8.1, fill=INK, anchor="end"))

    # Paired bars for N = 1, 7, 20, 70
    slot_w = plot_w / len(LEAF_COUNTS)  # 82.05 pt
    bar_w = 27.0
    bar_gap = 4.0
    plan_bar_x70 = 0.0

    for i, n in enumerate(LEAF_COUNTS):
        gcx = px0 + (i + 0.5) * slot_w
        wx = gcx - bar_gap / 2.0 - bar_w
        px = gcx + bar_gap / 2.0
        w_cx = wx + bar_w / 2.0
        p_cx = px + bar_w / 2.0

        # Worker error bar (always 1 leaf-cycle)
        w_h = (1.0 / y_max) * plot_h  # 2.0 pt (strictly proportional on zero baseline)
        w_top = py1 - w_h
        body.append(rect(wx, w_top, bar_w, w_h, fill=GRAY_LIGHT, stroke=INK, sw=0.90))
        body.append(fill_rect(w_cx - 5.5, w_top - 11.4, 11.0, 9.2, fill=PAPER))
        body.append(text(w_cx, w_top - 4.0, "1", size=8.2, weight="normal", fill=INK))

        # Shared plan error bar (N leaf-cycles)
        p_h = (float(n) / y_max) * plot_h
        p_top = py1 - p_h
        if n == 70:
            plan_bar_x70 = px
        body.extend(
            hatched_rect(
                px,
                p_top,
                bar_w,
                p_h,
                fill=ACCENT,
                hatch_color=PAPER,
                border=INK,
                border_sw=1.00,
                step=5.4,
                hatch_sw=0.88,
                phase=0.45,
                inset=0.22,
            )
        )
        lbl_str = str(n)
        ko_w = 11.0 if len(lbl_str) == 1 else 15.6
        body.append(fill_rect(p_cx - ko_w / 2.0, p_top - 12.0, ko_w, 9.5, fill=PAPER))
        body.append(text(p_cx, p_top - 4.4, lbl_str, size=8.6, weight="bold", fill=INK))

        # Quiet tie indicator above N = 1 pair
        if n == 1:
            body.append(fill_rect(gcx - 28.0, 315.4, 56.0, 10.6, fill=PAPER))
            body.append(text(gcx, 323.3, "Equal at N = 1", size=8.0, style="italic", fill=GRAY_DARK))

        # Subtle group tick below baseline + x-axis label
        body.append(line(gcx, py1, gcx, py1 + 3.2, stroke=INK, sw=0.85))
        body.append(text(gcx, py1 + 13.0, f"N = {n}", size=8.3, weight="bold", fill=INK))

    # Crisp axes drawn last so baseline and spine sit flush across bar edges
    body.append(line(px0, py0, px0, py1, stroke=INK, sw=0.95))
    body.append(line(px0, py1, px1, py1, stroke=INK, sw=1.05))

    # Framed upper-center editorial callout pointing cleanly to the N = 70 bar
    box_x, box_y, box_w, box_h = 122.0, 194.5, 146.0, 43.5
    body.append(rect(box_x, box_y, box_w, box_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.2))
    body.append(text(box_x + 8.0, box_y + 12.0, "Why fan-out dominates", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(box_x + 8.0, box_y + 23.6, "Worker error: rerun 1 leaf at any N.", size=8.0, fill=INK, anchor="start"))
    body.append(text(box_x + 8.0, box_y + 35.0, "Plan error: rerun all N (70x at N = 70).", size=8.0, fill=INK, anchor="start"))
    arrow_y = box_y + box_h / 2.0  # 216.25 pt: centered on box, below 206.0 bar top, above 226.0 gridline
    body.append(
        arrow_segment(
            box_x + box_w + 0.425 + 1.0,
            arrow_y,
            plan_bar_x70 - 0.50 - 1.0,
            arrow_y,
            stroke=INK,
            sw=0.90,
            marker="arrow",
        )
    )

    # X-axis title disclosing uneven spacing of selected counts
    body.append(
        text(
            (px0 + px1) / 2.0,
            372.0,
            "Affected leaf count, N (selected counts; uneven horizontal spacing)",
            size=8.1,
            weight="bold",
            fill=INK,
        )
    )

    # Compact four-column readout table linking plotted leaf-cycles to N + 1 (incl. 1 replan pass)
    tbl_x = mx
    tbl_y = 381.5
    stub_w = 163.2
    col_w = (span_w - stub_w) / len(LEAF_COUNTS)  # 48.0 pt each
    row_h = 14.5

    def col_cx(idx: int) -> float:
        return tbl_x + stub_w + (idx + 0.5) * col_w

    # Row backgrounds
    body.append(fill_rect(tbl_x, tbl_y, span_w, row_h, fill=TINT))
    body.append(fill_rect(tbl_x, tbl_y + row_h, span_w, row_h * 2.0, fill=PAPER))
    body.append(fill_rect(tbl_x, tbl_y + row_h * 3.0, span_w, row_h, fill=TINT))

    # Horizontal booktabs-style rules
    body.append(line(tbl_x, tbl_y, right, tbl_y, stroke=INK, sw=0.90))
    body.append(line(tbl_x, tbl_y + row_h, right, tbl_y + row_h, stroke=INK, sw=0.85))
    body.append(line(tbl_x, tbl_y + row_h * 2.0, right, tbl_y + row_h * 2.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(tbl_x, tbl_y + row_h * 3.0, right, tbl_y + row_h * 3.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(tbl_x, tbl_y + row_h * 4.0, right, tbl_y + row_h * 4.0, stroke=INK, sw=0.90))

    # Header row
    hy = tbl_y + 10.1
    body.append(text(tbl_x + 5.0, hy, "Illustrative rework count", size=8.0, weight="bold", fill=INK, anchor="start"))
    for i, n in enumerate(LEAF_COUNTS):
        body.append(text(col_cx(i), hy, f"N = {n}", size=8.0, weight="bold", fill=INK))

    # Row 1: One worker error (plotted)
    r1_y = tbl_y + row_h
    body.append(rect(tbl_x + 5.0, r1_y + 3.5, 10.0, 7.4, fill=GRAY_LIGHT, stroke=INK, sw=0.85))
    body.append(text(tbl_x + 19.5, r1_y + 10.0, "One worker error (leaf-cycles)", size=8.0, fill=INK, anchor="start"))
    for i in range(len(LEAF_COUNTS)):
        body.append(text(col_cx(i), r1_y + 10.0, "1", size=8.0, fill=INK))

    # Row 2: One shared plan error (plotted)
    r2_y = tbl_y + row_h * 2.0
    body.extend(
        hatched_rect(
            tbl_x + 5.0,
            r2_y + 3.5,
            10.0,
            7.4,
            fill=ACCENT,
            hatch_color=PAPER,
            border=INK,
            border_sw=0.85,
            step=5.0,
            hatch_sw=0.86,
            phase=0.35,
            inset=0.20,
        )
    )
    body.append(text(tbl_x + 19.5, r2_y + 10.0, "Shared plan error (leaf-cycles)", size=8.0, fill=INK, anchor="start"))
    for i, n in enumerate(LEAF_COUNTS):
        body.append(text(col_cx(i), r2_y + 10.0, str(n), size=8.0, weight="bold", fill=INK))

    # Row 3: Adding 1 replan pass (equal-unit count matching Run the Numbers)
    r3_y = tbl_y + row_h * 3.0
    body.append(
        text(
            tbl_x + 5.0,
            r3_y + 10.0,
            "With 1 replan pass (N + 1 units)",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    for i, n in enumerate(LEAF_COUNTS):
        body.append(text(col_cx(i), r3_y + 10.0, str(n + 1), size=8.0, style="italic", fill=GRAY_DARK))

    # Two-line footer note
    foot_y = tbl_y + row_h * 4.0 + 12.0  # 451.5 pt
    body.append(
        text(
            mx,
            foot_y,
            "Note: Illustrative arithmetic, not observed fleet data. Bars assume equal",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 10.6,
            "leaf-cycle units with no phase-cost multiplier. Review effort also grows with N.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    worker_cycles = [1 for _ in LEAF_COUNTS]
    plan_cycles = [n for n in LEAF_COUNTS]
    plan_with_replan = [n + 1 for n in LEAF_COUNTS]
    assert worker_cycles == [1, 1, 1, 1]
    assert plan_cycles == [1, 7, 20, 70]
    assert plan_with_replan == [2, 8, 21, 71]

    dest = FIGURES / "ch08" / "fig-08-2-plan-error-fanout"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    spec_path = dest.with_name(dest.name + ".spec.md")
    spec_path.write_text(SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT), encoding="utf-8")
    print(f"ch08_fanout: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
