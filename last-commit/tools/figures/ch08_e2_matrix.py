#!/usr/bin/env python3
"""Draw Figure 8-6: Experiment E-2 planner-by-worker design.

Chapter 8 (Section 8.11.2, Planner by worker: the experiment) pure-vector
experimental factorial matrix and outcome flow diagram built strictly with
tools/figures/theme.py (zero matplotlib, zero raster images, zero em dashes,
every non-zero stroke >= 0.85 pt, every label >= 8.0 pt in Linux Biolinum O).

Protocol-only exhibit (data-free; zero fabricated results; zero raw D-24
vendor or model names):
- Input cohort: frozen pool of unseen parent orders spanning 3 task kinds,
  fixed before dispatch and shared across all five arms.
- Experimental arms: 2 x 2 crossed matrix at matched total spend (Stronger
  planner and Weaker planner crossed with Stronger worker and Weaker worker),
  with top-right cell (Stronger planner x Weaker worker) highlighted via
  double border, inverted accent header strip, diamond marker, and opposing
  diagonal hatch as the T-03 target cell, plus a standalone thick-dashed
  single-agent baseline arm (no plan split) below the matrix. Every cell and
  the baseline arm explicitly display Pending (E-2).
- Outcome measures: (1) Integrated parent outcome (protected oracle),
  (2) Repair and replan cost (total rework), and (3) Blocking questions asked
  (raised upfront).
- Stop rule and status disclosure: pre-registered quality floor where strong
  leaf passes with failing parent orders stop promotion; protocol E-2 is not
  run, zero cells hold results, and a null outcome also settles the question.

Run with:
    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch08_e2_matrix.py
"""

from __future__ import annotations

import re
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

TIMES = "\u00d7"

FIG_ID = "fig-08-6"
TITLE = "Experiment E-2 planner-by-worker design"
DISPLAY_TITLE = "Experiment E-2: planner by worker"
DISPLAY_SUBTITLE = "Factorial protocol design and single-agent control; zero results recorded"

CAPTION = (
    "Figure 8-6. Design of experiment E-2: two planner tiers crossed with "
    "two worker tiers plus a single-agent baseline arm."
)

ALT = (
    "An experimental factorial matrix and outcome flow diagram titled "
    "Experiment E-2: planner by worker, stamped at the top right with a "
    "thick dashed white badge containing a slashed circle and reading "
    "Protocol only: not run. A horizontal legend beneath the header divider "
    "defines three swatches: upward diagonal hatching on white for a pending "
    "unrun cell, downward diagonal hatching on light tint inside a double "
    "accent and ink border with a diamond for the T-03 target cell, and a "
    "thick dashed white box for the single-agent control with no plan split. "
    "The main diagram flows left to right across three headed columns. "
    "Column 1, labeled 1. Input pool, is a full-height bordered box headed "
    "Frozen pool containing three stacked sections: Unseen parent orders, "
    "3 task kinds fixed before any dispatch, and Same pool across all five "
    "arms. Two solid horizontal arrows leave its right edge into Column 2, "
    "labeled 2. Experimental arms. The upper block in Column 2 is a solid-"
    "bordered two-by-two matrix with an inverted dark banner reading Matched "
    "total spend (2 by 2), crossing Stronger planner and Weaker planner rows "
    "with Stronger worker and Weaker worker columns. All four cells are "
    "diagonally hatched and hold centered white labels reading Pending (E-2), "
    "with no numbers or outcomes. The top-right cell, Stronger planner by "
    "Weaker worker, stands out with opposing diagonal hatching on tint, a "
    "double accent and ink frame, and an inverted accent top bar carrying a "
    "white diamond and reading T-03 target. Directly below the matrix sits a "
    "standalone bar with a thick dashed ink border reading Single-agent "
    "baseline arm, No plan split (control) on the left and a vertically "
    "aligned hatched cell reading Pending (E-2) on the right. Feeder stems "
    "from the matrix and baseline bar meet a vertical collector rail on the "
    "right, from which three solid horizontal arrows point to three stacked "
    "boxes in Column 3, labeled 3. Three measures: box 1 with a dark accent "
    "left rail reads 1. Integrated parent outcome, Protected oracle; box 2 "
    "with a light gray left rail reads 2. Repair and replan cost, Total "
    "rework; and box 3 with a light gray left rail reads 3. Blocking "
    "questions asked, Raised upfront. Across the bottom, a tinted bordered "
    "strip with a solid black left rail states the stop rule that a "
    "pre-registered quality floor holds and strong leaf passes with failing "
    "parent orders stop promotion, and the status that protocol E-2 is not "
    "run, zero cells hold results, and a null outcome also settles the "
    "question. An italic footer directs readers to see the sources in the "
    "caption."
)

SPEC = """# Figure 8-6: {title}

- **Figure ID:** {fig_id} (Figure 8-6)
- **Title:** {title}
- **Kind:** Experimental factorial matrix and outcome flow diagram (protocol only, data-free)
- **Section:** 8.11 Measuring Plan Quality (8.11.2 Planner by worker: the experiment; trace `<!-- E-2 B-04 A-17 -->`)
- **Purpose:** Specify the exact controlled test (`E-2`) required to evaluate thesis `T-03`, close blocker `B-04`, and satisfy blocking inputs `A-12` and `A-17`, visually emphasizing that zero cells hold executed results and using only generic tier labels.
- **Data:** `E-2` (`docs/07-experiments.md`; protocol only, not run; zero fabricated outcomes, dates, or raw `D-24` vendor/model names). Unlocks `A-12`, `A-17`, and `B-04` for thesis `T-03`. Honors the fieldbook fairness limit against comparing a hand-selected cheap leaf cohort with an unfiltered strong-model workload (same frozen pool of unseen parent orders spanning three task kinds shared across all five arms).
- **Elements:** Opaque white `367.2 x 304.0 pt` backdrop (`5.10 x 4.22 in`, fitting one `7 x 10 in` KDP page with caption); header holding bold display title `Experiment E-2: planner by worker`, muted subtitle `Factorial protocol design and single-agent control; zero results recorded`, a top-right corner ribbon with white fill, thick dashed ink border (`1.35 pt`), empty slashed-circle icon, and bold label `Protocol only: not run`, above a `0.95 pt` horizontal ink divider rule. Single-row horizontal legend pairing monochrome-safe hatch direction, double border weight, diamond marker, and dash pattern across three keys: `Pending cell (unrun)`, `T-03 target cell`, and `Single-agent control (no plan split)`. Three aligned sentence-case stage headings (`1. Input pool`, `2. Experimental arms`, `3. Three measures`) with subtle underlines sit above a `174.0 pt` tall left-to-right flow band. Column 1 (`64.0 pt` wide) is a full-height bordered input cohort card with an inverted dark `Frozen pool` banner and three separated text blocks (`Unseen parent orders`, `3 task kinds / Fixed before any dispatch`, and `Same pool / across all five arms`). Two solid horizontal arrows (`13.0 pt` visible bare shafts, stopping at least `0.78 pt` clear of box ink edges) route from Column 1 into two stacked blocks in Column 2 (`172.0 pt` wide). The upper block (`129.0 pt` tall) is a solid-framed `2 x 2` factorial matrix headed by an inverted dark banner reading `Matched total spend (2 x 2)`, tinted column headers (`Stronger worker`, `Weaker worker`), tinted corner cell (`Planner tier`), and tinted row headers (`Stronger planner`, `Weaker planner`). The three comparator cells carry white fill, analytically clipped upward diagonal vector hatching (`step = 5.6 pt`, `sw = 0.85 pt`, light gray), and centered white knockout rects holding `Pending (E-2)`. The top-right cell (`Stronger planner x Weaker worker`) uses redundant B&W-safe encoding for `T-03`: tinted fill, opposing downward diagonal vector hatching (`step = 5.6 pt`, `sw = 0.85 pt`, light gray), a double border (outer `1.60 pt` accent frame, crisp white separation gap, inner `0.90 pt` ink frame), an inverted accent top band holding a white diamond marker and bold label `T-03 target`, and a centered white knockout rect reading `Pending (E-2)`. Separated by a `12.0 pt` vertical gap below the matrix sits a standalone `33.0 pt` tall control bar with a thick dashed ink border (`1.25 pt`), `Single-agent baseline arm` and `No plan split (control)` on the left (`108.0 pt`), a vertical dashed divider aligned to the right matrix column seam, and a matching `64.0 pt` upward-hatched status cell reading `Pending (E-2)` on the right. Horizontal feeder stems leave both Column 2 blocks (with a `0.8 pt` clearance gap) into a vertical ink collector rail that distributes three solid horizontal arrows (`13.0 pt` visible bare shafts, stopping at least `0.8 pt` clear of box ink edges, zero line crossings) into three equal `50.0 pt` stacked outcome cards in Column 3 (`76.0 pt` wide), distinguished by bordered left rails (solid accent with heavier `1.30 pt` ink frame on the primary gate card, light gray with `0.95 pt` frames on the two companion cards) and bold numbers: `1. Integrated parent outcome / Protected oracle`, `2. Repair and replan cost / Total rework`, and `3. Blocking questions asked / Raised upfront`. A bottom bordered tint strip (`32.5 pt` tall) anchored by a solid `3.4 pt` black left bar prints two plain-text rows (`Stop rule` and `Status`) with zero `R-*`, `X-*`, or `L-*` ledger IDs, followed by an italic footer reading `See the sources in the caption.`
- **The one thing to see:** Testing the decomposition thesis crosses planner tier against worker tier at matched spend alongside a single-agent control on the same frozen parent-order pool, and every cell is still empty pending protocol E-2.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_e2_matrix.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"
assert "\u2014" not in DISPLAY_TITLE and "\u2014" not in DISPLAY_SUBTITLE, "No em dashes allowed"
assert "\u2014" not in SPEC, "No em dashes allowed in spec"


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.6,
    slope: int = 1,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree pure-vector hatch segments inside (x, y, w, h).

    slope=1 draws bottom-left to top-right (/); slope=-1 draws top-left to bottom-right (\\).
    """
    assert step >= 5.0, "Hatch step must be >= 5.0 pt for clean KDP print"
    assert sw >= 0.80, "Hatch stroke width must be >= 0.80 pt"
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    c = step * 0.5
    while c < w + h:
        if slope == 1:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
        else:
            x1 = max(0.0, c - h)
            y1 = h - (c - x1)
            x2 = min(w, c)
            y2 = h - (c - x2)
        if abs(x2 - x1) >= 0.9 and abs(y2 - y1) >= 0.9:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def diamond(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    """Return a crisp axis-aligned diamond polygon path centered at (cx, cy)."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw, fill=fill)


def empty_icon(cx: float, cy: float, r: float = 3.2, stroke: str = INK, sw: float = 0.90) -> list[str]:
    """Draw a minimal geometric empty-set (slashed circle) marker for unrun status."""
    dx = r * 0.72
    dy = r * 0.72
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>',
        line(cx - dx, cy + dy, cx + dx, cy - dy, stroke=stroke, sw=sw),
    ]


def pending_knockout(
    cx: float,
    cy: float,
    label: str = "Pending (E-2)",
    box_w: float = 50.6,
    box_h: float = 13.6,
    weight: str = "normal",
    border: str | None = None,
    border_sw: float = 0.85,
) -> list[str]:
    """Place an opaque PAPER knockout label cleanly centered inside a hatched unrun cell."""
    bx = cx - box_w / 2.0
    by = cy - box_h / 2.0
    if border is None:
        bg = rect(bx, by, box_w, box_h, fill=PAPER, stroke="none", sw=0, rx=1.4)
    else:
        bg = rect(bx, by, box_w, box_h, fill=PAPER, stroke=border, sw=border_sw, rx=1.4)
    return [
        bg,
        text(cx, cy + 2.7, label, size=8.0, weight=weight, fill=INK, anchor="middle"),
    ]


def horiz_arrow(x_left_ink: float, x_right_ink: float, y: float, sw: float = 1.05, clear: float = 0.8) -> str:
    """Emit a solid horizontal arrow with tip and tail stopping clear of rendered box ink faces.

    theme.py defines #arrow with viewBox 0..10, markerWidth=7, refX=9, so the arrowhead spans
    [x2 - 6.3, x2 + 0.7] in user units (extending 0.7 pt forward past x2).
    """
    tip_overhang = 0.7
    head_back = 6.3
    x1 = x_left_ink + clear
    x2 = x_right_ink - clear - tip_overhang
    bare_shaft = (x2 - head_back) - x1
    assert bare_shaft >= 12.0, f"Bare arrow shaft too short: {bare_shaft:.2f} pt"
    return line(x1, y, x2, y, stroke=INK, sw=sw, marker="arrow")


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in printed text block)
    H = 304.0  # 4.22 in (<= 545.0 pt; fits cleanly on one 7 x 10 in page with caption)
    mx = 3.0
    right = W - mx  # 364.2 pt
    cw = right - mx  # 361.2 pt

    body: list[str] = []

    # Opaque paper backdrop (required for KDP print safety; zero stroke)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header block and top-right Protocol-only ribbon ──────────────────────
    body.append(text(mx, 14.5, DISPLAY_TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 26.2, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))

    rib_w, rib_h = 104.0, 18.4
    rib_x = right - rib_w  # 260.2 pt (21.5 pt clear of subtitle end at ~238.7 pt)
    rib_y = 5.6
    body.append(rect(rib_x, rib_y, rib_w, rib_h, fill=PAPER, stroke=INK, sw=1.35, rx=1.8, dash="4.0,2.4"))
    body.extend(empty_icon(rib_x + 10.6, rib_y + rib_h / 2.0, r=3.1, stroke=INK, sw=0.90))
    body.append(
        text(
            rib_x + 17.6,
            rib_y + rib_h / 2.0 + 2.7,
            "Protocol only: not run",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    body.append(line(mx, 32.8, right, 32.8, stroke=INK, sw=0.95))

    # ── Compact single-row monochrome-safe legend ────────────────────────────
    leg_cy = 44.0
    leg_ty = leg_cy + 2.7
    sw_w, sw_h = 16.0, 10.6
    sw_y = leg_cy - sw_h / 2.0

    # Item 1: upward hatch = pending unrun cell
    lx1 = mx + 2.0
    body.append(rect(lx1, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx1, sw_y, sw_w, sw_h, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(lx1, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.90))
    body.append(text(lx1 + sw_w + 4.8, leg_ty, "Pending cell (unrun)", size=8.0, fill=INK, anchor="start"))

    # Item 2: opposing hatch + double accent/ink border + diamond = T-03 target cell
    lx2 = 122.0
    body.append(rect(lx2, sw_y, sw_w, sw_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx2, sw_y, sw_w, sw_h, step=5.0, slope=-1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(lx2, sw_y, sw_w, sw_h, fill="none", stroke=ACCENT, sw=1.45))
    body.append(rect(lx2 + 2.1, sw_y + 2.1, sw_w - 4.2, sw_h - 4.2, fill="none", stroke=INK, sw=0.85))
    body.append(diamond(lx2 + sw_w / 2.0, leg_cy, r=2.1, fill=ACCENT, stroke="none", sw=0))
    body.append(text(lx2 + sw_w + 4.8, leg_ty, "T-03 target cell", size=8.0, fill=INK, anchor="start"))

    # Item 3: thick dashed white box = single-agent control
    lx3 = 223.0
    body.append(rect(lx3, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.20, dash="3.4,2.0"))
    body.append(
        text(lx3 + sw_w + 4.8, leg_ty, "Single-agent control (no plan split)", size=8.0, fill=INK, anchor="start")
    )

    # ── Three-column horizontal geometry (symmetric mx = 3.0 pt) ─────────────
    c1_x, c1_w = mx, 64.0  # 3.0 .. 67.0
    c1_r = c1_x + c1_w
    gap1 = 22.6

    c2_x, c2_w = c1_r + gap1, 172.0  # 89.6 .. 261.6
    c2_r = c2_x + c2_w
    row_hdr_w = 44.0
    cell_w = (c2_w - row_hdr_w) / 2.0  # 64.0 pt each
    gap2 = 26.6

    c3_x, c3_w = c2_r + gap2, 76.0  # 288.2 .. 364.2
    assert abs((c3_x + c3_w) - right) < 1e-6

    y_top = 70.0
    y_bot = 244.0
    flow_h = y_bot - y_top  # 174.0 pt

    # Column eyebrow headings with understated underline bars
    eyebrow_y = 60.8
    eyebrow_rule_y = 64.6
    for bx, bw, label in (
        (c1_x, c1_w, "1. Input pool"),
        (c2_x, c2_w, "2. Experimental arms"),
        (c3_x, c3_w, "3. Three measures"),
    ):
        body.append(text(bx + bw / 2.0, eyebrow_y, label, size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
        body.append(line(bx, eyebrow_rule_y, bx + bw, eyebrow_rule_y, stroke=GRAY_LIGHT, sw=0.85))

    # ── Column 1: Frozen pool of unseen parent orders ────────────────────────
    c1_sw = 1.00
    banner_h = 17.5
    c1_cx = c1_x + c1_w / 2.0

    body.append(rect(c1_x, y_top, c1_w, flow_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(c1_x, y_top, c1_w, banner_h, fill=INK, stroke="none", sw=0))
    body.append(text(c1_cx, y_top + 11.4, "Frozen pool", size=8.1, weight="bold", fill=PAPER, anchor="middle"))
    body.append(rect(c1_x, y_top, c1_w, flow_h, fill="none", stroke=INK, sw=c1_sw))

    # Three evenly padded typographic strata inside Column 1 body (y = 87.5 .. 244.0)
    body.append(text(c1_cx, 109.0, "Unseen", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c1_cx, 120.0, "parent orders", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(line(c1_cx - 17.0, 134.5, c1_cx + 17.0, 134.5, stroke=GRAY_LIGHT, sw=0.85))

    body.append(text(c1_cx, 152.5, "3 task kinds", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c1_cx, 163.5, "Fixed before", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(c1_cx, 174.0, "any dispatch", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(line(c1_cx - 17.0, 189.5, c1_cx + 17.0, 189.5, stroke=GRAY_LIGHT, sw=0.85))

    body.append(text(c1_cx, 207.5, "Same pool", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c1_cx, 218.5, "across all", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(c1_cx, 229.0, "five arms", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Column 2A: Crossed 2 x 2 factorial matrix ────────────────────────────
    mat_sw = 1.05
    col_hdr_h = 25.5
    row_h = 43.0
    mat_h = banner_h + col_hdr_h + 2.0 * row_h  # 129.0 pt
    mat_y = y_top
    mat_mid = mat_y + mat_h / 2.0  # 134.5 pt

    x_col1 = c2_x + row_hdr_w  # 133.6 pt
    x_col2 = x_col1 + cell_w  # 197.6 pt
    y_chdr = mat_y + banner_h  # 87.5 pt
    y_row1 = y_chdr + col_hdr_h  # 113.0 pt
    y_row2 = y_row1 + row_h  # 156.0 pt
    y_mat_bot = y_row2 + row_h  # 199.0 pt

    # Base white surface
    body.append(rect(c2_x, mat_y, c2_w, mat_h, fill=PAPER, stroke="none", sw=0))

    # Top inverted banner
    body.append(rect(c2_x, mat_y, c2_w, banner_h, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            c2_x + c2_w / 2.0,
            mat_y + 11.5,
            f"Matched total spend (2 {TIMES} 2)",
            size=8.2,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # Tinted header strip for corner, column headers, and row headers
    body.append(rect(c2_x, y_chdr, c2_w, col_hdr_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(c2_x, y_row1, row_hdr_w, 2.0 * row_h, fill=TINT, stroke="none", sw=0))

    # Corner label
    body.append(text(c2_x + row_hdr_w / 2.0, y_chdr + 10.9, "Planner", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(c2_x + row_hdr_w / 2.0, y_chdr + 20.3, "tier", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Column header labels (worker tiers)
    for cx_left, tier_word in ((x_col1, "Stronger"), (x_col2, "Weaker")):
        ccx = cx_left + cell_w / 2.0
        body.append(text(ccx, y_chdr + 10.9, tier_word, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(ccx, y_chdr + 20.3, "worker", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Row header labels (planner tiers)
    for ry_top, tier_word in ((y_row1, "Stronger"), (y_row2, "Weaker")):
        rmy = ry_top + row_h / 2.0
        body.append(text(c2_x + row_hdr_w / 2.0, rmy - 2.0, tier_word, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(c2_x + row_hdr_w / 2.0, rmy + 7.8, "planner", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Standard pending cells: (1, 1), (2, 1), (2, 2) with upward / hatching
    for cx_left, ry_top in ((x_col1, y_row1), (x_col1, y_row2), (x_col2, y_row2)):
        body.extend(clip_diag_hatch(cx_left + 0.6, ry_top + 0.6, cell_w - 1.2, row_h - 1.2, step=5.6, slope=1, stroke=GRAY_LIGHT, sw=0.85))
        body.extend(
            pending_knockout(
                cx_left + cell_w / 2.0,
                ry_top + row_h / 2.0,
                label="Pending (E-2)",
                box_w=51.4,
                box_h=13.8,
                weight="normal",
                border=GRAY_LIGHT,
                border_sw=0.85,
            )
        )

    # Interior grid dividers before framing the highlighted target cell on top
    body.append(line(c2_x, y_row1, c2_r, y_row1, stroke=INK, sw=0.95))
    body.append(line(x_col1, y_chdr, x_col1, y_mat_bot, stroke=INK, sw=0.95))
    body.append(line(x_col2, y_chdr, x_col2, y_mat_bot, stroke=GRAY_DARK, sw=0.85))
    body.append(line(c2_x, y_row2, c2_r, y_row2, stroke=GRAY_DARK, sw=0.85))

    # Outer solid frame around the entire 2 x 2 matrix
    body.append(rect(c2_x, mat_y, c2_w, mat_h, fill="none", stroke=INK, sw=mat_sw))

    # Focal Cell (1, 2): Stronger planner x Weaker worker (T-03 target cell)
    # Redundant B&W-safe encoding: tint fill, opposing \ diagonal hatch, outer heavy
    # accent border + crisp white gap + inner ink border, inverted accent strip with
    # white diamond marker reading "T-03 target", and white knockout "Pending (E-2)".
    tx, ty, tw, th = x_col2, y_row1, cell_w, row_h
    body.append(rect(tx, ty, tw, th, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(tx + 3.4, ty + 16.0, tw - 6.8, th - 19.4, step=5.6, slope=-1, stroke=GRAY_LIGHT, sw=0.85))
    # Inverted accent tag strip spanning full width inside inner ink border
    strip_x = tx + 3.2
    strip_y = ty + 3.2
    strip_w = tw - 6.4  # 57.6 pt
    strip_h = 12.8
    body.append(rect(strip_x, strip_y, strip_w, strip_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(strip_x, strip_y + strip_h, strip_x + strip_w, strip_y + strip_h, stroke=INK, sw=0.85))
    # Centered diamond (r=2.3, width 4.6) + 2.6 pt gap + "T-03 target" (39.5 pt) = 46.7 pt
    group_x0 = strip_x + (strip_w - 46.7) / 2.0
    body.append(diamond(group_x0 + 2.3, strip_y + strip_h / 2.0, r=2.3, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(
            group_x0 + 7.2,
            strip_y + strip_h / 2.0 + 2.6,
            "T-03 target",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )
    # Centered knockout label in the hatched lower area (y = ty + 16.4 .. ty + 39.4)
    pend_cy = (strip_y + strip_h + 0.4 + ty + th - 3.6) / 2.0
    body.extend(
        pending_knockout(
            tx + tw / 2.0,
            pend_cy,
            label="Pending (E-2)",
            box_w=49.8,
            box_h=12.8,
            weight="normal",
            border=None,
        )
    )
    # Crisp white separation moat so hatch lines never bridge the double border
    body.append(rect(tx + 2.2, ty + 2.2, tw - 4.4, th - 4.4, fill="none", stroke=PAPER, sw=1.40))
    # Outer accent border and inner ink border
    body.append(rect(tx + 0.8, ty + 0.8, tw - 1.6, th - 1.6, fill="none", stroke=ACCENT, sw=1.60))
    body.append(rect(tx + 3.2, ty + 3.2, tw - 6.4, th - 6.4, fill="none", stroke=INK, sw=0.90))

    # ── Column 2B: Standalone single-agent baseline control bar ──────────────
    base_y = 211.0
    base_h = y_bot - base_y  # 33.0 pt
    base_mid = base_y + base_h / 2.0  # 227.5 pt
    base_sw = 1.25
    split_x = x_col2  # 197.6 pt: vertically aligns with the right matrix column seam
    left_zone_w = split_x - c2_x  # 108.0 pt

    body.append(rect(c2_x, base_y, c2_w, base_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(split_x + 0.6, base_y + 0.8, cell_w - 1.4, base_h - 1.6, step=5.6, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(split_x, base_y + 0.8, split_x, y_bot - 0.8, stroke=GRAY_DARK, sw=0.90, dash="2.8,2.0"))
    body.append(rect(c2_x, base_y, c2_w, base_h, fill="none", stroke=INK, sw=base_sw, dash="4.2,2.6"))

    body.append(
        text(
            c2_x + left_zone_w / 2.0,
            base_mid - 1.9,
            "Single-agent baseline arm",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            c2_x + left_zone_w / 2.0,
            base_mid + 8.3,
            "No plan split (control)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    body.extend(
        pending_knockout(
            split_x + cell_w / 2.0,
            base_mid,
            label="Pending (E-2)",
            box_w=51.4,
            box_h=13.8,
            weight="normal",
            border=GRAY_LIGHT,
            border_sw=0.85,
        )
    )

    # ── Column 3: Three stacked outcome measures ─────────────────────────────
    box_h = 50.0
    box_gap = 12.0
    rail_w = 3.6
    measures = (
        (y_top, ACCENT, 1.30, "1. Integrated", "parent outcome", "Protected oracle"),
        (y_top + box_h + box_gap, GRAY_LIGHT, 0.95, "2. Repair and", "replan cost", "Total rework"),
        (y_top + 2.0 * (box_h + box_gap), GRAY_LIGHT, 0.95, "3. Blocking", "questions asked", "Raised upfront"),
    )
    out_mids: list[float] = []
    out_sws: list[float] = []
    for by, rail_fill, bsw, line1, line2, sub in measures:
        bmid = by + box_h / 2.0
        out_mids.append(bmid)
        out_sws.append(bsw)
        body.append(rect(c3_x, by, c3_w, box_h, fill=PAPER, stroke="none", sw=0))
        body.append(rect(c3_x, by, rail_w, box_h, fill=rail_fill, stroke="none", sw=0))
        body.append(line(c3_x + rail_w, by, c3_x + rail_w, by + box_h, stroke=INK, sw=0.85))
        body.append(rect(c3_x, by, c3_w, box_h, fill="none", stroke=INK, sw=bsw))
        tcx = c3_x + rail_w + (c3_w - rail_w) / 2.0
        body.append(text(tcx, by + 15.6, line1, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(tcx, by + 25.8, line2, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(tcx, by + 38.6, sub, size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Connecting arrows (zero crossings; bare shafts >= 12.0 pt; >= 0.7 pt clear) ──
    c1_ink_r = c1_r + c1_sw / 2.0  # 67.50
    mat_ink_l = c2_x - mat_sw / 2.0  # 89.08
    base_ink_l = c2_x - base_sw / 2.0  # 88.98
    body.append(horiz_arrow(c1_ink_r, mat_ink_l, mat_mid, sw=1.05, clear=0.8))
    body.append(horiz_arrow(c1_ink_r, base_ink_l, base_mid, sw=1.05, clear=0.8))

    # Collector rail in gap 2 feeding all five experimental arms to all three measures
    mat_ink_r = c2_r + mat_sw / 2.0  # 262.13
    base_ink_r = c2_r + base_sw / 2.0  # 262.23
    x_bus = 266.8
    rail_sw = 1.05
    body.append(line(mat_ink_r + 0.8, mat_mid, x_bus, mat_mid, stroke=INK, sw=rail_sw))
    body.append(line(base_ink_r + 0.8, base_mid, x_bus, base_mid, stroke=INK, sw=rail_sw))
    # Extend the vertical spine by half stroke width at both ends so 90-degree corners close flush
    body.append(line(x_bus, out_mids[0] - rail_sw / 2.0, x_bus, base_mid + rail_sw / 2.0, stroke=INK, sw=rail_sw))

    for bmid, bsw in zip(out_mids, out_sws):
        box_ink_l = c3_x - bsw / 2.0
        # Start flush on collector rail spine; tip terminates 0.8 pt clear of target ink edge
        x2 = box_ink_l - 0.8 - 0.7
        bare_shaft = (x2 - 6.3) - x_bus
        assert bare_shaft >= 12.0, f"Output bare arrow shaft too short: {bare_shaft:.2f} pt"
        body.append(line(x_bus, bmid, x2, bmid, stroke=INK, sw=rail_sw, marker="arrow"))

    # ── Bottom stop-rule and protocol-status strip (zero R-/X-/L- ledger IDs) ──
    sb_x, sb_y, sb_w, sb_h = mx, 255.0, cw, 32.5
    body.append(rect(sb_x, sb_y, sb_w, sb_h, fill=TINT, stroke=GRAY_DARK, sw=0.90))
    body.append(rect(sb_x, sb_y, 3.4, sb_h, fill=INK, stroke="none", sw=0))

    lbl_x = sb_x + 8.4
    val_x = sb_x + 48.0
    body.append(text(lbl_x, sb_y + 13.0, "Stop rule:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            sb_y + 13.0,
            "Pre-registered quality floor; strong leaf passes with failing parent orders stop promotion.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(text(lbl_x, sb_y + 25.0, "Status:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            sb_y + 25.0,
            "Protocol E-2 is not run; zero cells hold results. A null outcome also settles the question.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Footer pointing readers to the caption for sources
    body.append(
        text(
            mx,
            297.8,
            "See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch08" / "fig-08-6-planner-by-worker-e2"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert not re.search(r"\b[RXL]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    assert "<image" not in src_text.lower(), "Raster image tag found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch08_e2_matrix: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
