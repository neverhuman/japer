#!/usr/bin/env python3
"""Draw Figure 15-2: The invention loop and the audit question for each part.

Pure-vector, Amazon KDP monochrome-safe closed-loop architectural diagram for
Chapter 15 (Section 15.2, The Anatomy of an Invention Loop; paired with Table
15-1 as the chapter's signature exhibit), built on tools/figures/theme.py.

Pure structural teaching diagram with zero numerical claims, zero real logs,
zero local paths, zero account handles, and zero vendor or model names.

Layout sized to the 5.10 in (367.2 pt) printed text block (height 378.0 pt):
  - Title header with single-line subtitle and subtle horizontal rule.
  - Top pre-declared Budget bar (tinted fill, solid ink left bar, solid ink
    border) divided at x = 250.0 pt from its paired audit-question slot:
    "What was spent in total?".
  - Upper exit lane holding the core-loop eyebrow on the left and the target
    node "Same integration gate" (normal change gate) on the right, reached by
    a bold solid accent elbow arrow labeled "Kept" exiting the top of Selector.
  - Middle row of four equal rounded stage boxes left to right (69.0 x 66.0 pt,
    22.8 pt gaps, solid 1.10 pt ink clockwise arrows with >= 12.7 pt visible
    bare shafts stopping >= 0.8 pt clear of outer stroke ink):
      1. Generator  (white body, 1.05 pt solid ink border)
      2. Evaluator  (focal: 1.55 pt accent outer / 0.85 pt ink inner double
                     border, inverted accent header tagged "[locked]")
      3. Selector   (tinted body, 1.25 pt solid ink border)
      4. Archive    (tinted body, 6.5 pt left diagonal-hatched edge at
                     step = 5.0 pt, sw = 0.85 pt, bounded by 0.85 pt ink rule)
  - Directly beneath each stage box, linked by a short light gray center tick,
    sits its unboxed 8.0 pt italic audit question:
      "Can it alter the scorer?" | "Held out and replayable?" |
      "Fixed rule or cherry-pick?" | "Are losers logged too?"
  - Lower discard channel: dashed dark-gray orthogonal arrow exiting the lower
    right of Selector and turning up into the lower left of Archive, labeled
    "Discard pile / logged as result".
  - Bottom feedback loop: bold solid accent return path leaving the right edge
    of Archive, routing cleanly down the right channel and left beneath all
    four stages, crossing an opaque PAPER knockout pill reading "prior tries
    inform next proposal", and rising into the lower left of Generator.
  - Bottom dotted control lane (flush with the top Budget bar, tagged
    "[control]") reading "Equal-budget random search: Scored by the same
    evaluator; logged in the same archive", divided at x = 250.0 pt from its
    audit question "Did search beat a shuffle?". Two vertical dotted ink arrows
    rise cleanly from the control lane into Evaluator ("same evaluator") and
    Archive ("same archive"), bridging beneath the solid return line via opaque
    PAPER knockouts.
  - Horizontal divider, single-row five-item monochrome-safe legend, and quiet
    italic footer naming the four required items in every campaign result.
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 378.0  # comfortably <= 545.0 pt so figure + caption fit one 7 x 10 in page

TITLE = "The invention loop and the audit question for each part"

CAPTION = (
    "Figure 15-2. The four parts of an invention loop, its pre-declared budget, "
    "its discard path, its equal-budget control track, and the audit question "
    "attached to each part."
)

ALT = (
    "Horizontal architectural diagram of an invention loop titled The invention "
    "loop and the audit question for each part. A top bar labeled Budget spans "
    "the full width, noting fixed evals, wall clock, or cost split with control "
    "declared before launch, paired on its right side with the audit question "
    "What was spent in total? Below the bar sit four numbered connected boxes "
    "running left to right linked by solid clockwise arrows: 1 Generator on "
    "white fill proposing a candidate; 2 Evaluator marked locked inside an "
    "inverted accent header with a double border scoring held-out checks; 3 "
    "Selector on light shaded fill keeping or dropping tries; and 4 Archive on "
    "light shaded fill with a diagonally hatched left edge storing all tries. "
    "One short italic audit question sits beneath each box: Can it alter the "
    "scorer? under Generator, Held out and replayable? under Evaluator, Fixed "
    "rule or cherry-pick? under Selector, and Are losers logged too? under "
    "Archive. From the top of Selector, a solid accent arrow labeled Kept exits "
    "up and right to a box reading Same integration gate, normal change gate. "
    "From the bottom of Selector, a dashed dark gray arrow loops down and up "
    "into Archive, labeled Discard pile, logged as result. A solid accent return "
    "arrow exits the right edge of Archive, runs across beneath the row through "
    "a white knockout label reading prior tries inform next proposal, and turns "
    "up into Generator. At the bottom, a dotted horizontal lane labeled control "
    "shows equal-budget random search scored by the same evaluator and logged in "
    "the same archive, with dotted upward arrows pointing to Evaluator and "
    "Archive and the audit question Did search beat a shuffle? on its right. A "
    "single-row legend decodes the locked evaluator, archive hatch, kept or "
    "return path, discard path, and control lane above a footer stating that "
    "evaluator, budget, control, and discards all belong in the campaign result."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"

SPEC = """# Figure 15-2: {title}

- **Figure ID:** fig-15-2
- **Title:** {title}
- **Kind:** annotated closed-loop architectural diagram (pure-vector SVG; paired signature exhibit with Table 15-1; `docs/04-format.md`, Figures)
- **Section:** 15.2 (`s02-the-anatomy-of-an-invention-loop.md`, placed after `15.2.3`)
- **Purpose:** Show the four core parts of an invention loop, the pre-declared budget envelope, both kept and discarded exits, the clockwise feedback return from archive to generator, the parallel equal-budget random-search control track feeding the same evaluator and archive, and one concrete audit question attached to each part.
- **Data:** none (pure structural teaching diagram; zero numerical claims; aligned to `records/ch15.plan-agy.md` lines 74-83 and conceptual spine anatomy referencing `B-13` discard-pile provenance discipline in Section 15.2).
- **Elements:** Pure-vector diagram on an opaque white (`#FFFFFF`) backdrop at 367.2 pt width by {height:.1f} pt height (5.10 in by {height_in:.2f} in), rendered strictly in `Linux Biolinum O` (`8.0` pt to `10.2` pt) with every non-zero stroke width at least `0.85` pt (clearing KDP's `0.75` pt floor with scaling margin) and zero em dashes in visible text:
  - *Header (`y = 6.0` to `35.5` pt):* Bold sentence-case title (`10.2` pt), quiet subtitle (`8.0` pt), and `0.85` pt light-gray rule spanning the `358.0` pt live block (`x = 4.6` to `362.6` pt).
  - *Top Budget bar (`y = 43.0` to `76.0` pt):* Full-width tinted (`#F1F1EE`) rounded band (`1.15` pt solid ink border, `4.2` pt solid ink left anchor stripe) holding an inverted `Budget` stamp, `declared before launch`, and `Fixed evals, wall clock, or cost split with control`. A `0.85` pt solid dark-gray vertical divider at `x = 250.0` pt separates an opaque white right audit compartment tagged `Q` `Audit question` reading *What was spent in total?*.
  - *Upper exit lane (`y = 88.0` to `117.0` pt):* Left eyebrow `Core loop stages (left to right)` with `0.85` pt light-gray extension rule. Right destination box `Same integration gate` (subtitle `normal change gate`, `1.35` pt solid accent `#16697A` border plus `3.8` pt solid accent left bar) fed by a `1.35` pt solid accent orthogonal arrow exiting the top of `Selector` (`25.0` pt bare vertical rise, `19.9` pt bare horizontal run) labeled `Kept`.
  - *Four core loop stages (`y = 132.0` to `198.0` pt):* Four equal `69.0 x 66.0` pt rounded rectangles separated by `22.8` pt gaps and connected left to right by `1.10` pt solid ink horizontal arrows (`12.75` to `12.95` pt visible bare shafts, stopping `>= 0.82` pt clear of outer stroke ink):
    1. `Generator` (`#FFFFFF` fill, `1.05` pt solid ink border, square badge `1`, subtitle `proposes candidate`).
    2. `Evaluator` (focal locked oracle: `1.55` pt solid accent outer border, `2.8` pt white separation channel, `0.85` pt solid ink inner border, inverted solid accent header holding `2` and `[locked]`, subtitle `scores held-out`).
    3. `Selector` (`#F1F1EE` tint fill, `1.25` pt solid ink border, square badge `3`, subtitle `keeps or drops`).
    4. `Archive` (`#F1F1EE` tint fill, `1.05` pt solid ink border, `6.5` pt left edge filled with analytically clipped 45-degree diagonal hatch lines at `step = 5.0` pt and `sw = 0.85` pt bounded by a `0.85` pt solid ink vertical rule, square badge `4`, subtitle `stores all tries`).
  - *Per-stage audit questions (`y = 205.0` to `229.0` pt):* Centered directly beneath each stage box below a short `0.90` pt light-gray attachment tick (unboxed `8.0` pt italic ink): *Can it alter the scorer?*, *Held out and replayable?*, *Fixed rule or cherry-pick?*, and *Are losers logged too?*, each keeping `>= 7.8` pt horizontal clearance from adjacent routing shafts.
  - *Discard path (`y = 199.5` to `264.0` pt):* A `1.05` pt dashed dark-gray orthogonal U-channel (`dash="4.2,2.4"`) drops from the lower right of `Selector` (`x = 255.8` pt) to `y = 240.5` pt and turns up into the lower left of `Archive` (`x = 291.4` pt), labeled directly below *Discard pile* (bold) / `logged as result`.
  - *Feedback return loop (`y = 165.0` to `274.0` pt):* A `1.30` pt solid accent clockwise path leaves the right edge of `Archive`, drops along the right margin channel (`x = 361.8` pt) to `y = 274.0` pt, runs left across the diagram behind an opaque white knockout pill reading `prior tries inform next proposal`, and turns up into the lower left of `Generator` (`x = 16.0` pt, `64.1` pt bare vertical final shaft).
  - *Bottom control lane (`y = 300.0` to `334.0` pt):* Flush full-width white rounded strip (`1.15` pt dotted ink border, `dash="1.6,2.2"`) with a shaded dotted `[control]` tag, heading `Equal-budget random search`, subtitle `Scored by the same evaluator; logged in the same archive`, and dotted vertical divider at `x = 250.0` pt separating its paired audit compartment *Did search beat a shuffle?*. Two `1.05` pt vertical dotted ink arrows rise from the lane top into `Evaluator` (`x = 107.6` pt, labeled `same evaluator`) and `Archive` (`x = 347.6` pt, labeled `same archive`), pausing cleanly beneath the solid return loop via opaque white knockout bridges (`21.5` pt bare dotted shafts below and `> 64` pt above).
  - *Legend and footer (`y = 343.0` to `378.0` pt):* Light-gray rule above a single-row five-item monochrome-safe key (`Locked evaluator`, `Archive (all tries)`, `Kept / return`, `Discard`, `Control`), followed by the italic footer `All four items belong in the campaign result: evaluator, budget, control, and discards.`
- **The one thing to see:** The discard pile, the locked evaluator, and the equal-budget random control are inside the loop's result, not optional cleanup outside it.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch15_invention_loop.py`. Do not redraw or relabel; change the generator.
"""

# Arrow geometry constants matching theme.markers():
# viewBox="0 0 10 10", refX="9", refY="5", markerWidth="7", markerUnits="userSpaceOnUse"
# -> arrowhead tip sits 0.7 pt ahead of path endpoint; base sits 6.3 pt behind endpoint.
TIP_AHEAD = 0.7
HEAD_BACK = 6.3
MIN_BARE_SHAFT = 12.0


def rounded_left_strip(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Filled rectangle rounded only on its left corners."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x + r:.2f},{y:.2f} L{x + w:.2f},{y:.2f} L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} Q{x:.2f},{y + h:.2f} {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def rounded_right_strip(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Filled rectangle rounded only on its right corners."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x:.2f},{y:.2f} L{x + w - r:.2f},{y:.2f} "
        f"Q{x + w:.2f},{y:.2f} {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h - r:.2f} Q{x + w:.2f},{y + h:.2f} {x + w - r:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def rounded_top_strip(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Filled rectangle rounded only on its top corners."""
    r = min(r, w / 2.0, h)
    d = (
        f"M{x + r:.2f},{y:.2f} L{x + w - r:.2f},{y:.2f} "
        f"Q{x + w:.2f},{y:.2f} {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree NE-SW hatch lines inside (x, y, w, h)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    # Perpendicular line spacing = step -> offset step along x+y is step * sqrt(2).
    diag_step = step * math.sqrt(2.0)
    c_min = x + y
    c_max = x + w + y + h
    out: list[str] = []
    k = 1
    while True:
        c = c_min + k * diag_step * 0.5
        if c >= c_max - 0.6:
            break
        k += 2
        pts: list[tuple[float, float]] = []
        # Intersect x' + y' = c with box edges.
        y_left = c - x
        if y <= y_left <= y + h:
            pts.append((x, y_left))
        y_right = c - (x + w)
        if y <= y_right <= y + h:
            pts.append((x + w, y_right))
        x_top = c - y
        if x < x_top < x + w:
            pts.append((x_top, y))
        x_bot = c - (y + h)
        if x < x_bot < x + w:
            pts.append((x_bot, y + h))
        if len(pts) == 2:
            (x1, y1), (x2, y2) = pts
            if math.hypot(x2 - x1, y2 - y1) >= 1.4:
                out.append(line(x1, y1, x2, y2, stroke=stroke, sw=sw))
    return out


def audit_header(cx: float, baseline_y: float) -> list[str]:
    """Small inverted Q square stamp paired with 'Audit question' eyebrow."""
    # Stamp 11.0 x 11.2 pt + 3.5 pt gap + 'Audit question' (~54.0 pt) = 68.5 pt total.
    start_x = cx - 34.25
    box_y = baseline_y - 8.1
    return [
        rect(start_x, box_y, 11.0, 11.2, fill=INK, stroke="none", sw=0, rx=1.8),
        text(start_x + 5.5, box_y + 7.5, "Q", size=8.0, weight="bold", fill=PAPER),
        text(start_x + 14.5, baseline_y, "Audit question", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"),
    ]


def h_arrow(
    x_left_ink: float,
    x_right_ink: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.10,
    marker: str = "arrow",
    tail_clear: float = 0.85,
    tip_clear: float = 0.82,
) -> str:
    """Rightward horizontal arrow verifying clear margins and bare shaft >= 12 pt."""
    x1 = x_left_ink + tail_clear
    x_tip = x_right_ink - tip_clear
    x2 = x_tip - TIP_AHEAD
    bare = (x2 - HEAD_BACK) - x1
    assert bare >= MIN_BARE_SHAFT, f"horizontal arrow bare shaft too short: {bare:.2f} pt"
    return line(x1, y, x2, y, stroke=stroke, sw=sw, marker=marker)


def stage_badge(x: float, y: float, num: str, fill: str) -> list[str]:
    """Square monochrome stage-order badge anchored inside a stage box corner."""
    return [
        rect(x, y, 11.4, 11.4, fill=fill, stroke=INK, sw=0.85, rx=2.0),
        text(x + 5.7, y + 8.4, num, size=8.0, weight="bold", fill=INK),
    ]


def draw() -> str:
    body: list[str] = []
    ml = 4.6
    mr = 4.6
    lw = W - ml - mr  # 358.0 pt (x = 4.6 .. 362.6)
    div_x = 250.0  # shared audit-compartment divider for top Budget and bottom Control bars
    audit_cx = (div_x + (ml + lw)) / 2.0  # 306.3 pt

    # Opaque pure-white backdrop for KDP print and HTML consistency.
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ------------------------------------------------------------------
    # Band 1: Title header
    # ------------------------------------------------------------------
    body.append(text(ml, 17.5, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            ml,
            29.2,
            "One bounded campaign pairs four core stages, discards, and a matched-budget control.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ml, 35.5, ml + lw, 35.5, stroke=GRAY_LIGHT, sw=0.85))

    # ------------------------------------------------------------------
    # Band 2: Top pre-declared Budget envelope bar (y = 43.0 .. 76.0)
    # ------------------------------------------------------------------
    bud_y, bud_h = 43.0, 33.0
    bud_r = 3.5
    body.append(rect(ml, bud_y, lw, bud_h, fill=TINT, stroke="none", sw=0, rx=bud_r))
    body.append(rounded_left_strip(ml, bud_y, 4.2, bud_h, bud_r, INK))
    body.append(rounded_right_strip(div_x, bud_y, (ml + lw) - div_x, bud_h, bud_r, PAPER))
    body.append(line(div_x, bud_y + 0.5, div_x, bud_y + bud_h - 0.5, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(ml, bud_y, lw, bud_h, fill="none", stroke=INK, sw=1.15, rx=bud_r))

    # Left budget copy
    body.append(rect(14.0, 47.0, 35.2, 12.2, fill=INK, stroke="none", sw=0, rx=2.0))
    body.append(text(31.6, 55.8, "Budget", size=8.0, weight="bold", fill=PAPER))
    body.append(text(54.8, 55.8, "declared before launch", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(
        text(
            14.0,
            69.2,
            "Fixed evals, wall clock, or cost split with control",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    # Right budget audit question
    body.extend(audit_header(audit_cx, 55.6))
    body.append(text(audit_cx, 69.2, "What was spent in total?", size=8.0, style="italic", fill=INK))

    # ------------------------------------------------------------------
    # Geometry for the four middle-row core loop boxes
    # ------------------------------------------------------------------
    bw = 69.0
    bh = 66.0
    gap = 22.8
    by = 132.0
    by_bot = by + bh  # 198.0
    by_mid = by + bh / 2.0  # 165.0
    bx = [9.6 + i * (bw + gap) for i in range(4)]  # [9.6, 101.4, 193.2, 285.0]
    bcx = [x + bw / 2.0 for x in bx]  # [44.1, 135.9, 227.7, 319.5]
    sw_box = [1.05, 1.55, 1.25, 1.05]

    # ------------------------------------------------------------------
    # Band 3: Upper exit lane (Kept -> Same integration gate)
    # ------------------------------------------------------------------
    body.append(
        text(bx[0], 113.5, "Core loop stages (left to right)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start")
    )
    body.append(line(125.0, 110.8, 217.5, 110.8, stroke=GRAY_LIGHT, sw=0.85))

    gate_x = 260.0
    gate_w = (ml + lw) - gate_x  # 102.6 pt
    gate_y = 88.0
    gate_h = 29.0
    gate_mid_y = gate_y + gate_h / 2.0  # 102.5
    gate_sw = 1.35
    body.append(rect(gate_x, gate_y, gate_w, gate_h, fill=PAPER, stroke="none", sw=0, rx=3.5))
    body.append(rounded_left_strip(gate_x, gate_y, 3.8, gate_h, 3.5, ACCENT))
    body.append(rect(gate_x, gate_y, gate_w, gate_h, fill="none", stroke=ACCENT, sw=gate_sw, rx=3.5))
    gate_tx = gate_x + 3.8 + (gate_w - 3.8) / 2.0  # 313.2 pt
    body.append(text(gate_tx, 100.3, "Same integration gate", size=8.2, weight="bold", fill=INK))
    body.append(text(gate_tx, 110.8, "normal change gate", size=8.0, fill=GRAY_DARK))

    # Solid accent elbow exiting top of Selector -> left edge of Same integration gate
    kept_x = bcx[2]  # 227.7
    kept_y1 = by - sw_box[2] / 2.0 - 0.88  # 130.50 (0.88 pt clear of Selector outer ink)
    kept_x_tip = gate_x - gate_sw / 2.0 - 0.85  # 258.48 (0.85 pt clear of Gate outer ink)
    kept_x2 = kept_x_tip - TIP_AHEAD  # 257.78
    kept_r = 3.5
    assert (kept_y1 - (gate_mid_y + kept_r)) >= MIN_BARE_SHAFT
    assert ((kept_x2 - HEAD_BACK) - (kept_x + kept_r)) >= MIN_BARE_SHAFT
    kept_d = (
        f"M{kept_x:.2f},{kept_y1:.2f} "
        f"L{kept_x:.2f},{gate_mid_y + kept_r:.2f} "
        f"Q{kept_x:.2f},{gate_mid_y:.2f} {kept_x + kept_r:.2f},{gate_mid_y:.2f} "
        f"L{kept_x2:.2f},{gate_mid_y:.2f}"
    )
    body.append(path(kept_d, stroke=ACCENT, sw=1.35, marker="arrow-accent"))
    body.append(text(242.5, gate_mid_y - 5.2, "Kept", size=8.0, weight="bold", fill=ACCENT))

    # ------------------------------------------------------------------
    # Lower vertical dotted control arrows (drawn before solid return loop
    # so opaque PAPER knockout bridges cross beneath the solid return line)
    # ------------------------------------------------------------------
    ctrl_y = 300.0
    ctrl_h = 34.0
    ctrl_sw = 1.15
    ret_y = 274.0
    ctrl_eval_x = 107.6
    ctrl_arch_x = 347.6
    ctrl_tail_y = ctrl_y - ctrl_sw / 2.0 - 0.92  # 298.50

    eval_bot_ink = by_bot + sw_box[1] / 2.0  # 198.775
    arch_bot_ink = by_bot + sw_box[3] / 2.0  # 198.525
    ctrl_eval_y2 = eval_bot_ink + 0.85 + TIP_AHEAD  # 200.325
    ctrl_arch_y2 = arch_bot_ink + 0.85 + TIP_AHEAD  # 200.075
    assert (ctrl_tail_y - (ret_y + 3.0)) >= MIN_BARE_SHAFT
    assert ((ret_y - 3.0) - (ctrl_eval_y2 + HEAD_BACK)) >= MIN_BARE_SHAFT
    assert ((ret_y - 3.0) - (ctrl_arch_y2 + HEAD_BACK)) >= MIN_BARE_SHAFT

    body.append(
        line(
            ctrl_eval_x,
            ctrl_tail_y,
            ctrl_eval_x,
            ctrl_eval_y2,
            stroke=INK,
            sw=1.05,
            dash="1.6,2.2",
            marker="arrow",
        )
    )
    body.append(
        line(
            ctrl_arch_x,
            ctrl_tail_y,
            ctrl_arch_x,
            ctrl_arch_y2,
            stroke=INK,
            sw=1.05,
            dash="1.6,2.2",
            marker="arrow",
        )
    )
    body.append(text(ctrl_eval_x + 4.8, 290.8, "same evaluator", size=8.0, fill=INK, anchor="start"))
    body.append(text(ctrl_arch_x - 4.8, 290.8, "same archive", size=8.0, fill=INK, anchor="end"))

    # Opaque PAPER knockout bridges where solid accent return line crosses dotted control stems.
    for cross_x in (ctrl_eval_x, ctrl_arch_x):
        body.append(rect(cross_x - 3.6, ret_y - 3.1, 7.2, 6.2, fill=PAPER, stroke="none", sw=0))

    # ------------------------------------------------------------------
    # Lower dashed Discard pile path (Selector bottom-right -> Archive bottom-left)
    # ------------------------------------------------------------------
    sel_bot_ink = by_bot + sw_box[2] / 2.0  # 198.625
    disc_x1 = 255.8
    disc_x2 = 291.4
    disc_y_start = sel_bot_ink + 0.88  # 199.505
    disc_y_bot = 240.5
    disc_y_end = arch_bot_ink + 0.85 + TIP_AHEAD  # 200.075
    disc_r = 3.5
    assert (disc_y_bot - disc_r - disc_y_start) >= MIN_BARE_SHAFT
    assert (disc_x2 - disc_x1 - 2 * disc_r) >= MIN_BARE_SHAFT
    assert (disc_y_bot - disc_r - (disc_y_end + HEAD_BACK)) >= MIN_BARE_SHAFT

    disc_d = (
        f"M{disc_x1:.2f},{disc_y_start:.2f} "
        f"L{disc_x1:.2f},{disc_y_bot - disc_r:.2f} "
        f"Q{disc_x1:.2f},{disc_y_bot:.2f} {disc_x1 + disc_r:.2f},{disc_y_bot:.2f} "
        f"L{disc_x2 - disc_r:.2f},{disc_y_bot:.2f} "
        f"Q{disc_x2:.2f},{disc_y_bot:.2f} {disc_x2:.2f},{disc_y_bot - disc_r:.2f} "
        f"L{disc_x2:.2f},{disc_y_end:.2f}"
    )
    body.append(path(disc_d, stroke=GRAY_DARK, sw=1.05, dash="4.2,2.4", marker="arrow-gray"))
    disc_mid_x = (disc_x1 + disc_x2) / 2.0  # 273.6
    body.append(text(disc_mid_x, 252.2, "Discard pile", size=8.0, weight="bold", fill=GRAY_DARK))
    body.append(text(disc_mid_x, 261.8, "logged as result", size=8.0, fill=GRAY_DARK))

    # ------------------------------------------------------------------
    # Solid accent clockwise feedback return loop (Archive -> Generator)
    # ------------------------------------------------------------------
    arch_right_ink = bx[3] + bw + sw_box[3] / 2.0  # 354.525
    gen_bot_ink = by_bot + sw_box[0] / 2.0  # 198.525
    ret_x_start = arch_right_ink + 0.88  # 355.405
    ret_x_rail = 361.8
    ret_x_end = 16.0
    ret_y_end = gen_bot_ink + 0.85 + TIP_AHEAD  # 200.075
    ret_r = 3.5
    assert (ret_y - ret_r - (ret_y_end + HEAD_BACK)) >= MIN_BARE_SHAFT

    ret_d = (
        f"M{ret_x_start:.2f},{by_mid:.2f} "
        f"L{ret_x_rail - 2.6:.2f},{by_mid:.2f} "
        f"Q{ret_x_rail:.2f},{by_mid:.2f} {ret_x_rail:.2f},{by_mid + 2.6:.2f} "
        f"L{ret_x_rail:.2f},{ret_y - ret_r:.2f} "
        f"Q{ret_x_rail:.2f},{ret_y:.2f} {ret_x_rail - ret_r:.2f},{ret_y:.2f} "
        f"L{ret_x_end + ret_r:.2f},{ret_y:.2f} "
        f"Q{ret_x_end:.2f},{ret_y:.2f} {ret_x_end:.2f},{ret_y - ret_r:.2f} "
        f"L{ret_x_end:.2f},{ret_y_end:.2f}"
    )
    body.append(path(ret_d, stroke=ACCENT, sw=1.30, marker="arrow-accent"))

    # Opaque PAPER knockout pill for feedback loop annotation.
    pill_cx = 227.6
    pill_w = 114.0
    pill_h = 13.0
    assert (pill_cx - pill_w / 2.0) - (ctrl_eval_x + 3.6) >= MIN_BARE_SHAFT
    assert (ctrl_arch_x - 3.6) - (pill_cx + pill_w / 2.0) >= MIN_BARE_SHAFT
    body.append(
        rect(pill_cx - pill_w / 2.0, ret_y - pill_h / 2.0, pill_w, pill_h, fill=PAPER, stroke="none", sw=0, rx=2.0)
    )
    body.append(text(pill_cx, ret_y + 2.7, "prior tries inform next proposal", size=8.0, fill=INK))

    # ------------------------------------------------------------------
    # Band 4: Four core loop stage boxes (y = 132.0 .. 198.0)
    # ------------------------------------------------------------------
    # 1. Generator
    body.append(rect(bx[0], by, bw, bh, fill=PAPER, stroke=INK, sw=sw_box[0], rx=4.0))
    body.extend(stage_badge(bx[0] + 5.0, by + 5.0, "1", TINT))
    body.append(text(bcx[0], by + 29.8, "Generator", size=8.8, weight="bold", fill=INK))
    body.append(text(bcx[0], by + 43.2, "proposes", size=8.0, fill=GRAY_DARK))
    body.append(text(bcx[0], by + 53.4, "candidate", size=8.0, fill=GRAY_DARK))

    # 2. Evaluator (focal locked oracle: double border + inverted accent header + [locked] tag)
    ev_x = bx[1]
    inset = 2.8
    in_x, in_y = ev_x + inset, by + inset
    in_w, in_h = bw - 2 * inset, bh - 2 * inset  # 63.4 x 60.4 pt
    hdr_h = 15.8
    body.append(rect(ev_x, by, bw, bh, fill=PAPER, stroke=ACCENT, sw=sw_box[1], rx=4.0))
    body.append(rect(in_x, in_y, in_w, in_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(rounded_top_strip(in_x, in_y, in_w, hdr_h, 2.0, ACCENT))
    body.append(line(in_x, in_y + hdr_h, in_x + in_w, in_y + hdr_h, stroke=INK, sw=0.85))
    body.append(rect(in_x, in_y, in_w, in_h, fill="none", stroke=INK, sw=0.85, rx=2.0))
    body.append(text(in_x + 4.8, in_y + 10.6, "2", size=8.0, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(in_x + in_w - 4.0, in_y + 10.6, "[locked]", size=8.0, weight="bold", fill=PAPER, anchor="end"))
    body.append(text(bcx[1], by + 31.8, "Evaluator", size=8.8, weight="bold", fill=INK))
    body.append(text(bcx[1], by + 44.5, "scores", size=8.0, fill=GRAY_DARK))
    body.append(text(bcx[1], by + 54.4, "held-out", size=8.0, fill=GRAY_DARK))

    # 3. Selector (tinted body, slightly heavier solid border)
    body.append(rect(bx[2], by, bw, bh, fill=TINT, stroke=INK, sw=sw_box[2], rx=4.0))
    body.extend(stage_badge(bx[2] + 5.0, by + 5.0, "3", PAPER))
    body.append(text(bcx[2], by + 29.8, "Selector", size=8.8, weight="bold", fill=INK))
    body.append(text(bcx[2], by + 43.2, "keeps or", size=8.0, fill=GRAY_DARK))
    body.append(text(bcx[2], by + 53.4, "drops", size=8.0, fill=GRAY_DARK))

    # 4. Archive (tinted body + 6.5 pt analytically hatched left stripe, step >= 5.0, sw >= 0.85)
    ar_x = bx[3]
    stripe_w = 6.5
    body.append(rect(ar_x, by, bw, bh, fill=TINT, stroke="none", sw=0, rx=4.0))
    body.append(rounded_left_strip(ar_x, by, stripe_w, bh, 4.0, PAPER))
    body.extend(clip_diag_hatch(ar_x + 0.9, by + 1.8, stripe_w - 1.3, bh - 3.6, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(ar_x + stripe_w, by + 0.5, ar_x + stripe_w, by_bot - 0.5, stroke=INK, sw=0.85))
    body.append(rect(ar_x, by, bw, bh, fill="none", stroke=INK, sw=sw_box[3], rx=4.0))
    ar_tx = ar_x + stripe_w + (bw - stripe_w) / 2.0  # 322.75 pt
    body.extend(stage_badge(ar_x + stripe_w + 4.4, by + 5.0, "4", PAPER))
    body.append(text(ar_tx, by + 29.8, "Archive", size=8.8, weight="bold", fill=INK))
    body.append(text(ar_tx, by + 43.2, "stores", size=8.0, fill=GRAY_DARK))
    body.append(text(ar_tx, by + 53.4, "all tries", size=8.0, fill=GRAY_DARK))

    # Forward clockwise inter-stage arrows (each bare shaft >= 12.75 pt)
    for i in range(3):
        left_ink = bx[i] + bw + sw_box[i] / 2.0
        right_ink = bx[i + 1] - sw_box[i + 1] / 2.0
        body.append(h_arrow(left_ink, right_ink, by_mid, stroke=INK, sw=1.10, marker="arrow"))

    # ------------------------------------------------------------------
    # Band 5: Audit questions directly beneath each stage (unboxed italic)
    # ------------------------------------------------------------------
    questions = [
        (bcx[0], "Can it alter", "the scorer?", sw_box[0]),
        (bcx[1] + 1.6, "Held out and", "replayable?", sw_box[1]),
        (bcx[2] - 1.4, "Fixed rule or", "cherry-pick?", sw_box[2]),
        (bcx[3], "Are losers", "logged too?", sw_box[3]),
    ]
    for qx, ql1, ql2, bsw in questions:
        tick_top = by_bot + bsw / 2.0 + 1.0
        body.append(line(qx, tick_top, qx, 204.5, stroke=GRAY_LIGHT, sw=0.90))
        body.append(text(qx, 213.8, ql1, size=8.0, style="italic", fill=INK))
        body.append(text(qx, 223.8, ql2, size=8.0, style="italic", fill=INK))

    # ------------------------------------------------------------------
    # Band 6: Bottom dotted Control lane (y = 300.0 .. 334.0)
    # ------------------------------------------------------------------
    body.append(rect(ml, ctrl_y, lw, ctrl_h, fill=PAPER, stroke=INK, sw=ctrl_sw, rx=3.5, dash="1.6,2.2"))
    body.append(line(div_x, ctrl_y + 1.2, div_x, ctrl_y + ctrl_h - 1.2, stroke=GRAY_DARK, sw=0.85, dash="1.6,2.2"))

    # Left control tag and description
    body.append(rect(12.6, 304.2, 41.2, 12.2, fill=TINT, stroke=INK, sw=0.85, rx=2.0, dash="1.6,1.8"))
    body.append(text(33.2, 313.0, "[control]", size=8.0, weight="bold", fill=INK))
    body.append(text(59.4, 313.0, "Equal-budget random search", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            12.6,
            326.8,
            "Scored by the same evaluator; logged in the same archive",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    # Right control audit question
    body.extend(audit_header(audit_cx, 313.0))
    body.append(text(audit_cx, 326.8, "Did search beat a shuffle?", size=8.0, style="italic", fill=INK))

    # ------------------------------------------------------------------
    # Band 7: Divider, single-row monochrome-safe legend, and footer
    # ------------------------------------------------------------------
    body.append(line(ml, 343.0, ml + lw, 343.0, stroke=GRAY_LIGHT, sw=0.85))

    leg_y = 349.6
    leg_h = 9.6
    leg_mid = leg_y + leg_h / 2.0
    leg_bl = 357.1

    # 1. Locked evaluator swatch (double border + solid top header strip)
    lx = ml
    body.append(rect(lx, leg_y, 13.0, leg_h, fill=PAPER, stroke=ACCENT, sw=1.20, rx=1.4))
    body.append(rect(lx + 2.1, leg_y + 2.1, 8.8, 2.7, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(lx + 2.1, leg_y + 2.1, 8.8, 5.4, fill="none", stroke=INK, sw=0.85))
    body.append(text(lx + 17.0, leg_bl, "Locked evaluator", size=8.0, fill=INK, anchor="start"))

    # 2. Archive swatch (tinted box + left hatched stripe, step = 5.0, sw = 0.85)
    lx = 95.5
    body.append(rect(lx, leg_y, 13.0, leg_h, fill=TINT, stroke="none", sw=0, rx=1.4))
    body.append(rect(lx + 0.5, leg_y + 0.5, 5.2, leg_h - 1.0, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx + 0.6, leg_y + 0.6, 5.0, leg_h - 1.2, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(lx + 5.7, leg_y + 0.4, lx + 5.7, leg_y + leg_h - 0.4, stroke=INK, sw=0.85))
    body.append(rect(lx, leg_y, 13.0, leg_h, fill="none", stroke=INK, sw=0.95, rx=1.4))
    body.append(text(lx + 17.0, leg_bl, "Archive (all tries)", size=8.0, fill=INK, anchor="start"))

    # 3. Kept / return line swatch (bold solid accent)
    lx = 185.0
    body.append(line(lx, leg_mid, lx + 14.0, leg_mid, stroke=ACCENT, sw=1.35))
    body.append(text(lx + 18.0, leg_bl, "Kept or return", size=8.0, fill=INK, anchor="start"))

    # 4. Discard path swatch (three symmetric dashes, zero trailing speck)
    lx = 264.0
    body.append(line(lx, leg_mid, lx + 14.0, leg_mid, stroke=GRAY_DARK, sw=1.05, dash="3.2,2.2"))
    body.append(text(lx + 18.0, leg_bl, "Discard", size=8.0, fill=INK, anchor="start"))

    # 5. Control lane swatch (four symmetric dots, zero trailing speck)
    lx = 320.0
    body.append(line(lx, leg_mid, lx + 13.0, leg_mid, stroke=INK, sw=1.10, dash="1.6,2.2"))
    body.append(text(lx + 17.0, leg_bl, "Control", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            ml,
            370.5,
            "All four items belong in the campaign result: evaluator, budget, control, and discards.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found inside SVG source"
    return out


def main() -> int:
    dest = FIGURES / "ch15" / "fig-15-2-invention-loop"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            title=TITLE,
            height=H,
            height_in=H / PT_PER_IN,
            caption=CAPTION,
            alt=ALT,
        ),
        encoding="utf-8",
    )
    print(f"ch15_invention_loop: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
