#!/usr/bin/env python3
"""Draw Figure 6-5: Score and decision.

Chapter 6 (sections 6.8.1 to 6.8.2) conceptual two-column and bottom-band diagram
built using tools/figures/theme.py:
- Left column (static inputs on files at rest):
  1. "Score: posture" (Repository): one number per repository, per revision, per
     auditor version, shown as an illustrative solid score line over revisions
     remaining strictly above a dashed stepped ratchet floor over diagonal hatching.
  2. "Capped finding": stark double-bordered trigger card with an exclamation octagon
     icon describing a serious rule violation that outvotes a good average.
  3. Quiet margin note stating that a posture score tracks trends and raising it
     cannot clear a capped finding on a change.
- Right column ("Decision: witness", Change):
  Single heavy-bordered tall frame scoped to one change at one revision, holding a
  shaded "Closed set of decisions" enclosure (generic, omitting the concrete enum
  carried by Figure 6-3) with "One outcome" above and an inverted double-framed
  "Block, whatever the score" card below separated by "or, if capped", linked by a
  downward arrow labeled "recorded with" to "Receipts the decision used".
- Cross-column arrows:
  - Dashed arrow with hollow arrowhead from the stepped ratchet floor directly into
    "One outcome", labeled "one input" above and "(optional)" below.
  - Heavy solid arrow with filled black arrowhead from "Capped finding" directly into
    "Block, whatever the score", labeled "hard cap" above and "overrides" below.
- Bottom band beneath a double-dashed static boundary ("code is not executed"):
  Diagonally hatched, dashed-bordered band containing an inset white panel marked
  with a barred-circle icon: "Run-time behavior: read by neither", paired with a
  bordered badge reading "Needs a behavioral check" (Chapter 11).

Pure vector, Linux Biolinum O only (>= 8.0 pt), every non-zero stroke >= 0.80 pt
(above the 0.75 pt KDP print floor), and redundant monochrome-safe encodings
(polarity inversion, fill tint, diagonal hatching, double borders, stroke weights,
solid vs. dashed lines, hollow vs. filled arrowheads, and geometric icons).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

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

FIG_ID = "fig-06-5"
TITLE = "Score and decision"
CAPTION = (
    "Figure 6-5. Score and decision side by side, with the score's floor and a capped "
    "finding feeding the decision, and run-time behavior beneath both."
)
ALT = (
    "Two-column conceptual diagram above a full-width horizontal band, separated by a "
    "double-dashed static boundary stating that code is not executed. The left column "
    "shows two stacked static inputs on files at rest. At the top, a box titled Score: "
    "posture, tagged Repository, states one number per repository, per revision, per "
    "auditor version, and plots an illustrative solid score line across revisions from "
    "older to newer staying above a dashed stepped ratchet floor over a diagonally "
    "hatched zone. Below it sits a double-bordered box titled Capped finding, marked "
    "with an exclamation octagon icon, noting a serious rule violation that outvotes a "
    "good average, followed by a quiet italic note explaining that a posture score "
    "tracks trends and raising it cannot clear a capped finding on a change. The right "
    "column is a tall heavy-bordered box titled Decision: witness, tagged Change, "
    "scoped to one change at one revision. Inside it, a shaded frame titled Closed set "
    "of decisions holds two cards separated by a dashed divider reading or, if capped: "
    "at the top, an open white box reading One outcome, chosen from a closed set with "
    "no soft yes and noting that the enum appears in Figure 6-3; at the bottom, an "
    "inverted solid black double-framed box with a stop-bar octagon icon reading Block, "
    "whatever the score. A downward arrow labeled recorded with connects the closed set "
    "frame to a shaded box titled Receipts the decision used, listing rules, findings, "
    "revision, and auditor version. Crossing horizontally between the columns, a dashed "
    "arrow with a hollow triangle head runs from the ratchet floor line directly into "
    "the One outcome box, labeled one input above and optional below. Beneath it, a "
    "heavy solid arrow with a filled black head runs from the Capped finding box directly "
    "into the Block, whatever the score box, labeled hard cap above and overrides below. "
    "Beneath both columns and below the double-dashed static boundary runs a diagonally "
    "hatched, dashed-bordered horizontal band holding an inset white panel marked with "
    "a barred-circle icon. It reads Run-time behavior: read by neither, stating that "
    "static rules never execute the service, beside a bordered badge reading Needs a "
    "behavioral check, runs the change, Chapter 11. A single-row legend at the bottom "
    "decodes the score line, ratchet floor, one input arrow, and hard-cap override "
    "arrow, above a note explaining that the diagram is conceptual with an illustrative "
    "score curve and no numeric gate threshold shown."
)

SPEC = """# Figure 6-5: {title}

- **Figure ID:** {fig_id}
- **Title:** {title}
- **Kind:** two-column schematic diagram with bottom boundary band (docs/04-format.md, Figures)
- **Section:** 6.8 Scoring and Deciding (6.8.1 to 6.8.2)
- **Purpose:** distinguish a repository posture score from a per-change gate decision, show how the score's ratchet floor serves as one optional input while a capped finding forces a block regardless of score, and mark run-time behavior as unseen by both static artifacts
- **Data:** none; generic conceptual teaching diagram (makes no empirical claim, uses an unnumbered illustrative curve with no concrete gate threshold, and omits the specific decision enum carried by Figure 6-3)
- **Elements:** full-width header with sentence-case title, concise subtitle, horizontal rule, and italic static-audit eyebrow line; two side-by-side columns sharing one horizontal top and bottom alignment above a static boundary. The left column stacks a solid-bordered Score: posture card (light gray header band tagged Repository, tinted scope strip stating one number per repository, per revision, and per auditor version, an unnumbered illustrative line plot showing a solid accent score line with circular revision markers staying strictly above a dashed black stepped ratchet floor over a tinted, diagonally hatched zone labeled via a white knockout pill, and horizontal Older, Revisions, and Newer axis labels), a double-bordered white Capped finding card marked with a solid black exclamation-octagon icon stating that a serious rule violation outvotes a good average, and a hairline-ruled italic note stating that raising a posture score tracks trends and cannot clear a capped finding on a change. The right column is a heavy-bordered Decision: witness card (inverted white-on-accent header band tagged Change, tinted scope strip scoped to one change at one revision, a shaded Closed set of decisions enclosure pairing an accent-railed white One outcome card stating chosen from a closed set with no soft yes and cross-referencing Figure 6-3 above a dashed divider reading or, if capped and an inverted white-on-black double-framed Block, whatever the score card carrying a white stop-bar octagon icon, followed by a downward arrow labeled recorded with into a tinted Receipts the decision used card naming rules, findings, revision, and auditor version). Across the 57.2 pt center channel, cleanly breaking the right column outer borders with knockout halos and stopping 0.7 pt clear of each target box, a dashed black arrow with a hollow white triangle arrowhead runs horizontally from a ringed anchor on the ratchet floor line into One outcome (labeled one input above and optional below), and a heavy solid black arrow with a filled black arrowhead runs horizontally from Capped finding into Block, whatever the score (labeled hard cap above and overrides below). Below both columns sits a full-width double-dashed horizontal static boundary interrupted by a framed white pill reading Static boundary — code is not executed. Beneath that boundary spans a full-width dashed-bordered, diagonally hatched Run-time behavior band enclosing an opaque white inset panel with a geometric barred-circle unobserved icon, text reading Run-time behavior: read by neither and noting that static rules never execute the service, and a bordered right-hand badge reading Needs a behavioral check (Runs the change, Chapter 11). A hairline separator, four-item horizontal legend row (score line, ratchet floor, one input arrow, hard-cap override arrow), and one-line conceptual note finish the figure. Polarity inversion, fill luminance, diagonal hatching, double borders, stroke weights, solid versus dashed lines, hollow versus filled arrowheads, and geometric icons keep every distinction legible in monochrome KDP print.
- **The one thing to see:** A score describes one repository at one revision under one auditor version; a decision settles one change, may take the score's floor as one input beside capped findings, and is recorded with the receipts it used.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch06_score.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.5,
    slope: int = 1,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.80,
    origin_x: float | None = None,
    origin_y: float | None = None,
) -> list[str]:
    """Emit analytically clipped diagonal pure-vector hatch lines inside (x, y, w, h).

    Optional (origin_x, origin_y) keeps diagonal phase seamless across abutting regions.
    slope=1 draws bottom-left to top-right (/); slope=-1 draws top-left to bottom-right (\\).
    """
    out: list[str] = []
    if w <= 0.4 or h <= 0.4:
        return out
    ox = x if origin_x is None else origin_x
    oy = y if origin_y is None else origin_y
    if slope == 1:
        c_min = (x - ox) + (y - oy)
        c_max = (x + w - ox) + (y + h - oy)
        k_start = math.floor(c_min / step)
        c = (k_start + 0.5) * step
        while c < c_max:
            local_c = c - (x - ox) - (y - oy)
            if 0.0 < local_c < w + h:
                x1 = max(0.0, local_c - h)
                y1 = local_c - x1
                x2 = min(w, local_c)
                y2 = local_c - x2
                if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
                    out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c_min = (x - ox) - (y + h - oy)
        c_max = (x + w - ox) - (y - oy)
        k_start = math.floor(c_min / step)
        c = (k_start + 0.5) * step
        while c < c_max:
            local_c = c - (x - ox) + (y - oy)
            if -h < local_c < w:
                x1 = max(0.0, local_c)
                y1 = x1 - local_c
                x2 = min(w, local_c + h)
                y2 = x2 - local_c
                if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
                    out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def circle(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = INK, sw: float = 0.85) -> str:
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def octagon_path(cx: float, cy: float, r: float) -> str:
    """Return closed SVG path for a flat-topped regular octagon centered at (cx, cy)."""
    pts: list[str] = []
    for i in range(8):
        ang = math.radians(22.5 + i * 45.0)
        px = cx + r * math.cos(ang)
        py = cy + r * math.sin(ang)
        pts.append(f"{px:.2f},{py:.2f}")
    return "M" + " L".join(pts) + " Z"


def icon_exclamation_octagon(cx: float, cy: float, r: float = 8.0) -> list[str]:
    """Solid INK octagon containing a crisp pure-vector white exclamation mark."""
    return [
        f'<path d="{octagon_path(cx, cy, r)}" fill="{INK}" stroke="none"/>',
        rect(cx - 1.15, cy - 4.35, 2.3, 5.45, fill=PAPER, stroke="none", sw=0, rx=0.6),
        circle(cx, cy + 3.15, 1.28, fill=PAPER, stroke="none", sw=0),
    ]


def icon_stop_octagon_inverted(cx: float, cy: float, r: float = 7.6) -> list[str]:
    """Solid white octagon containing a crisp dark horizontal stop bar (for dark cards)."""
    return [
        f'<path d="{octagon_path(cx, cy, r)}" fill="{PAPER}" stroke="none"/>',
        rect(cx - 4.5, cy - 1.45, 9.0, 2.9, fill=INK, stroke="none", sw=0, rx=0.5),
    ]


def icon_unobserved(cx: float, cy: float, r: float = 7.2) -> list[str]:
    """Geometric barred circle encoding that run-time behavior is unseen above."""
    d = r * 0.7071
    return [
        circle(cx, cy, r, fill=TINT, stroke=INK, sw=1.15),
        line(cx - d, cy + d, cx + d, cy - d, stroke=INK, sw=1.25),
    ]


def arrow_right(
    x_start: float,
    x_tip: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.25,
    dash: str = "",
    head_len: float = 7.0,
    head_w: float = 5.8,
    hollow: bool = False,
    head_sw: float = 0.95,
) -> list[str]:
    """Draw a rightward horizontal arrow with visible shaft >= 12 pt and exact tip placement."""
    base_x = x_tip - head_len
    shaft_len = base_x - x_start
    assert shaft_len >= 12.0, f"horizontal arrow shaft too short: {shaft_len:.2f} pt"
    shaft_end = base_x if (hollow or dash) else base_x + 1.1
    hw = head_w / 2.0
    elems = [line(x_start, y, shaft_end, y, stroke=stroke, sw=sw, dash=dash)]
    tri = f"M{base_x:.2f},{y - hw:.2f} L{x_tip:.2f},{y:.2f} L{base_x:.2f},{y + hw:.2f} Z"
    if hollow:
        elems.append(
            f'<path d="{tri}" fill="{PAPER}" stroke="{stroke}" stroke-width="{head_sw}" stroke-linejoin="round"/>'
        )
    else:
        elems.append(f'<path d="{tri}" fill="{stroke}" stroke="none"/>')
    return elems


def arrow_down(
    x: float,
    y_start: float,
    y_tip: float,
    stroke: str = INK,
    sw: float = 1.15,
    head_len: float = 6.2,
    head_w: float = 5.4,
) -> list[str]:
    """Draw a downward vertical arrow with visible shaft >= 12 pt and exact tip placement."""
    base_y = y_tip - head_len
    shaft_len = base_y - y_start
    assert shaft_len >= 12.0, f"vertical arrow shaft too short: {shaft_len:.2f} pt"
    hw = head_w / 2.0
    tri = f"M{x - hw:.2f},{base_y:.2f} L{x:.2f},{y_tip:.2f} L{x + hw:.2f},{base_y:.2f} Z"
    return [
        line(x, y_start, x, base_y + 1.0, stroke=stroke, sw=sw),
        f'<path d="{tri}" fill="{stroke}" stroke="none"/>',
    ]


def bullet_sq(x: float, baseline_y: float, fill: str = INK) -> str:
    """Tiny square bullet centered vertically beside 8 pt lowercase text."""
    s = 2.6
    return rect(x, baseline_y - 3.9, s, s, fill=fill, stroke="none", sw=0)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 476.0  # comfortably <= 555.0 pt page budget
    mx = 6.0
    right = W - mx  # 361.2 pt
    inner_w = right - mx  # 355.2 pt
    cx_all = W / 2.0  # 183.6 pt

    # Column geometry with a 57.2 pt bridge gutter for labeled arrows
    lx, lw = mx, 148.0
    lx2 = lx + lw  # 154.0 pt
    rx = 211.2
    rw = right - rx  # 150.0 pt
    rx2 = rx + rw  # 361.2 pt
    gx = (lx2 + rx) / 2.0  # 182.6 pt

    # Shared alignment elevations for the two horizontal arrows
    y_floor = 166.0
    y_cap = 252.0

    body: list[str] = []

    # Clean opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16.0, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            28.0,
            "Posture score beside a per-change gate verdict, both static",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 34.5, right, 34.5, stroke=INK, sw=0.85))
    body.append(
        text(
            mx,
            46.2,
            "Static audit — inspects files at rest without running the service",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Left column, top: Score: posture ─────────────────────────────────────
    col_top = 53.0
    hdr_h = 20.0
    scope_h = 37.0
    score_bot = 217.0
    score_h = score_bot - col_top

    body.append(rect(lx, col_top, lw, score_h, fill=PAPER, stroke=INK, sw=1.05))
    body.append(rect(lx, col_top, lw, hdr_h, fill=GRAY_LIGHT, stroke=INK, sw=1.05))
    body.append(text(lx + 7.0, col_top + 13.0, "Score: posture", size=8.8, weight="bold", fill=INK, anchor="start"))
    body.append(text(lx2 - 7.0, col_top + 12.8, "Repository", size=8.0, fill=INK, anchor="end"))

    scope_y = col_top + hdr_h
    body.append(rect(lx + 0.6, scope_y + 0.5, lw - 1.2, scope_h - 0.5, fill=TINT, stroke="none", sw=0))
    body.append(line(lx, scope_y + scope_h, lx2, scope_y + scope_h, stroke=GRAY_LIGHT, sw=0.80))
    body.append(text(lx + 7.0, scope_y + 10.8, "One number per:", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(bullet_sq(lx + 8.0, scope_y + 21.5))
    body.append(text(lx + 13.5, scope_y + 21.5, "repository", size=8.0, fill=INK, anchor="start"))
    body.append(bullet_sq(lx + 72.0, scope_y + 21.5))
    body.append(text(lx + 77.5, scope_y + 21.5, "revision", size=8.0, fill=INK, anchor="start"))
    body.append(bullet_sq(lx + 8.0, scope_y + 31.8))
    body.append(text(lx + 13.5, scope_y + 31.8, "auditor version", size=8.0, fill=INK, anchor="start"))

    # Illustrative line chart above a stepped ratchet floor
    px0, px1 = lx + 9.0, lx2 - 11.0  # 15.0 .. 143.0 (w = 128.0 pt)
    pw = px1 - px0
    py0, py1 = 126.5, 197.5  # h = 71.0 pt
    ph = py1 - py0

    def cx_t(t: float) -> float:
        return px0 + t * pw

    def cy_v(v: float) -> float:
        return py1 - v * ph

    body.append(text(px0 - 1.0, 122.0, "Score (illustrative)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Light horizontal reference gridline in upper chart zone
    body.append(line(px0, cy_v(0.76), px1, cy_v(0.76), stroke=GRAY_LIGHT, sw=0.80, dash="2,3"))

    # Stepped ratchet floor (monotonically non-decreasing)
    step_x = cx_t(0.38)  # 63.64 pt
    y_floor_early = cy_v(0.27)  # 178.33 pt
    body.append(rect(px0, y_floor_early, step_x - px0, py1 - y_floor_early, fill=TINT, stroke="none", sw=0))
    body.append(rect(step_x, y_floor, px1 - step_x, py1 - y_floor, fill=TINT, stroke="none", sw=0))
    body.extend(
        clip_diag_hatch(
            px0, y_floor_early, step_x - px0, py1 - y_floor_early,
            step=6.4, slope=-1, stroke=GRAY_LIGHT, sw=0.80, origin_x=px0, origin_y=py0,
        )
    )
    body.extend(
        clip_diag_hatch(
            step_x, y_floor, px1 - step_x, py1 - y_floor,
            step=6.4, slope=-1, stroke=GRAY_LIGHT, sw=0.80, origin_x=px0, origin_y=py0,
        )
    )

    # Solid L-axes drawn crisp over hatch clipping edges
    body.append(path(f"M{px0:.2f},{py0:.2f} L{px0:.2f},{py1:.2f} L{px1:.2f},{py1:.2f}", stroke=INK, sw=0.90))

    # Dashed stepped ratchet floor continuing cleanly into right-border ringed anchor
    anchor_r = 2.6
    floor_d = (
        f"M{px0:.2f},{y_floor_early:.2f} L{step_x:.2f},{y_floor_early:.2f} "
        f"L{step_x:.2f},{y_floor:.2f} L{lx2 - anchor_r:.2f},{y_floor:.2f}"
    )
    body.append(path(floor_d, stroke=INK, sw=1.35, dash="4.2,2.3"))

    # Opaque halo pill for "Ratchet floor" inside the hatched zone below y_floor
    rf_cx = (step_x + px1) / 2.0
    rf_w, rf_h = 56.0, 12.6
    rf_y = (y_floor + py1) / 2.0
    body.append(rect(rf_cx - rf_w / 2.0, rf_y - rf_h / 2.0, rf_w, rf_h, fill=PAPER, stroke="none", sw=0, rx=1.5))
    body.append(text(rf_cx, rf_y + 2.8, "Ratchet floor", size=8.0, fill=INK, anchor="middle"))

    # Score polyline strictly above the ratchet floor across six illustrative revisions
    series = [
        (0.06, 0.46),
        (0.23, 0.56),
        (0.40, 0.68),
        (0.58, 0.60),
        (0.76, 0.78),
        (0.93, 0.85),
    ]
    pts = [(cx_t(t), cy_v(v)) for t, v in series]
    for sx_pt, _ in pts:
        body.append(line(sx_pt, py1, sx_pt, py1 + 3.0, stroke=INK, sw=0.80))

    poly_d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    body.append(path(poly_d, stroke=ACCENT, sw=1.95))
    for i, (sx_pt, sy_pt) in enumerate(pts):
        if i == len(pts) - 1:
            body.append(circle(sx_pt, sy_pt, 3.8, fill=PAPER, stroke=INK, sw=0.90))
            body.append(circle(sx_pt, sy_pt, 2.1, fill=ACCENT, stroke="none", sw=0))
        else:
            body.append(circle(sx_pt, sy_pt, 2.3, fill=ACCENT, stroke=INK, sw=0.80))

    # Opaque halo pill behind "Score line" label in upper-left open pocket
    body.append(rect(px0 + 4.0, py0 + 8.0, 42.5, 11.4, fill=PAPER, stroke="none", sw=0, rx=1.5))
    body.append(text(px0 + 6.0, py0 + 16.5, "Score line", size=8.0, weight="bold", fill=ACCENT, anchor="start"))

    # Horizontal revision axis endpoints and label
    body.append(text(px0, py1 + 12.0, "Older", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text((px0 + px1) / 2.0, py1 + 12.0, "Revisions", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(px1, py1 + 12.0, "Newer", size=8.0, fill=GRAY_DARK, anchor="end"))

    # Ringed departure anchor sitting flush on Score: posture right border at y_floor
    body.append(circle(lx2, y_floor, anchor_r, fill=PAPER, stroke=INK, sw=1.05))

    # ── Left column, middle: Capped finding ──────────────────────────────────
    cap_h = 50.0
    cap_top = y_cap - cap_h / 2.0  # 227.0 pt
    body.append(rect(lx, cap_top, lw, cap_h, fill=PAPER, stroke=INK, sw=1.40))
    body.append(rect(lx + 2.8, cap_top + 2.8, lw - 5.6, cap_h - 5.6, fill=PAPER, stroke=INK, sw=0.80))
    body.extend(icon_exclamation_octagon(lx + 16.8, y_cap, r=8.0))
    cap_tx = lx + 30.5
    body.append(text(cap_tx, cap_top + 16.8, "Capped finding", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(cap_tx, cap_top + 28.4, "Serious rule violation;", size=8.0, fill=INK, anchor="start"))
    body.append(text(cap_tx, cap_top + 38.8, "outvotes a good average", size=8.0, fill=GRAY_DARK, anchor="start"))

    # ── Left column, bottom: quiet margin note (balances Receipts box height) ─
    rec_top = 300.0
    rec_h = 39.0
    body.append(line(lx + 4.0, rec_top + 2.5, lx + 4.0, rec_top + rec_h - 2.5, stroke=GRAY_LIGHT, sw=1.70))
    body.append(text(lx + 11.5, rec_top + 11.2, "A posture score tracks trends;", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(lx + 11.5, rec_top + 22.0, "raising it cannot clear a", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(lx + 11.5, rec_top + 32.8, "capped finding on a change.", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # ── Right column: Decision: witness ──────────────────────────────────────
    dec_bot = 345.5
    dec_h = dec_bot - col_top
    body.append(rect(rx, col_top, rw, dec_h, fill=PAPER, stroke=INK, sw=1.35))
    body.append(rect(rx, col_top, rw, hdr_h, fill=ACCENT, stroke=INK, sw=1.35))
    body.append(text(rx + 7.0, col_top + 13.0, "Decision: witness", size=8.8, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(rx2 - 7.0, col_top + 12.8, "Change", size=8.0, fill=PAPER, anchor="end"))

    # Scope strip matching left column height
    body.append(rect(rx + 0.7, scope_y + 0.5, rw - 1.4, scope_h - 0.5, fill=TINT, stroke="none", sw=0))
    body.append(line(rx, scope_y + scope_h, rx2, scope_y + scope_h, stroke=GRAY_LIGHT, sw=0.80))
    body.append(text(rx + 7.0, scope_y + 10.8, "Settles:", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(bullet_sq(rx + 8.0, scope_y + 21.5))
    body.append(text(rx + 13.5, scope_y + 21.5, "one change", size=8.0, fill=INK, anchor="start"))
    body.append(bullet_sq(rx + 8.0, scope_y + 31.8))
    body.append(text(rx + 13.5, scope_y + 31.8, "at one revision", size=8.0, fill=INK, anchor="start"))

    # Inner enclosure: Closed set of decisions (generic; enum stays in Figure 6-3)
    enc_x = rx + 7.0  # 218.2 pt
    enc_w = rw - 14.0  # 136.0 pt
    enc_top = 119.5
    enc_bot = 279.0
    enc_cx = enc_x + enc_w / 2.0  # 286.2 pt
    body.append(rect(enc_x, enc_top, enc_w, enc_bot - enc_top, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(text(enc_cx, enc_top + 12.0, "Closed set of decisions", size=8.0, weight="bold", fill=INK, anchor="middle"))

    sub_x = enc_x + 6.0  # 224.2 pt
    sub_w = enc_w - 12.0  # 124.0 pt

    # Sub-box 1: One outcome (centered vertically on y_floor = 166.0)
    out_h = 54.0
    out_top = y_floor - out_h / 2.0  # 139.0 pt
    body.append(rect(sub_x, out_top, sub_w, out_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(sub_x, out_top, 3.6, out_h, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(sub_x, out_top, sub_w, out_h, fill="none", stroke=INK, sw=0.95))
    out_cx = sub_x + 1.6 + (sub_w - 1.6) / 2.0
    body.append(text(out_cx, out_top + 13.2, "One outcome", size=8.4, weight="bold", fill=INK, anchor="middle"))
    body.append(text(out_cx, out_top + 24.5, "Chosen from a closed set;", size=8.0, fill=INK, anchor="middle"))
    body.append(text(out_cx, out_top + 35.0, "no soft yes", size=8.0, fill=INK, anchor="middle"))
    body.append(text(out_cx, out_top + 46.0, "(enum in Figure 6-3)", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Dashed divider between normal closed-set outcome and forced hard-cap block
    blk_h = 42.0
    blk_top = y_cap - blk_h / 2.0  # 231.0 pt
    div_y = (out_top + out_h + blk_top) / 2.0  # 212.0 pt
    body.append(line(sub_x + 1.5, div_y, sub_x + sub_w - 1.5, div_y, stroke=GRAY_DARK, sw=0.80, dash="2.5,2.5"))
    body.append(rect(enc_cx - 31.0, div_y - 6.6, 62.0, 13.2, fill=TINT, stroke="none", sw=0))
    body.append(text(enc_cx, div_y + 2.7, "or, if capped", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Sub-box 2: Block, whatever the score (inverted dark double-framed terminal box)
    body.append(rect(sub_x, blk_top, sub_w, blk_h, fill=INK, stroke=INK, sw=1.00))
    body.append(rect(sub_x + 2.6, blk_top + 2.6, sub_w - 5.2, blk_h - 5.2, fill="none", stroke=PAPER, sw=0.80))
    body.extend(icon_stop_octagon_inverted(sub_x + 16.8, y_cap, r=7.6))
    blk_tx = sub_x + 30.2
    body.append(text(blk_tx, y_cap - 2.3, "Block, whatever", size=8.5, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(blk_tx, y_cap + 8.9, "the score", size=8.5, weight="bold", fill=PAPER, anchor="start"))

    # Downward arrow linking Closed set of decisions to Receipts the decision used
    arr_down_x = rx + 51.0  # 262.2 pt
    body.extend(arrow_down(arr_down_x, enc_bot + 0.7, rec_top - 0.7, stroke=INK, sw=1.15, head_len=6.2, head_w=5.4))
    body.append(text(arr_down_x + 7.5, (enc_bot + rec_top) / 2.0 + 2.7, "recorded with", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Receipts the decision used card (light gray rail + divider distinct from ACCENT in B&W)
    body.append(rect(enc_x, rec_top, enc_w, rec_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(enc_x, rec_top, 4.0, rec_h, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(enc_x + 4.0, rec_top, enc_x + 4.0, rec_top + rec_h, stroke=GRAY_DARK, sw=0.80))
    body.append(rect(enc_x, rec_top, enc_w, rec_h, fill="none", stroke=INK, sw=0.95))
    rec_tx = enc_x + 9.0
    body.append(text(rec_tx, rec_top + 11.6, "Receipts the decision used", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(rec_tx, rec_top + 22.6, "Rules, findings, revision,", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(rec_tx, rec_top + 32.8, "and auditor version", size=8.0, fill=GRAY_DARK, anchor="start"))

    # ── Cross-column horizontal arrows (clean border knockouts, 0.7 pt stop) ─
    # Upper arrow: ratchet floor -> One outcome (dashed shaft, hollow arrowhead)
    body.append(rect(rx - 1.6, y_floor - 3.6, 3.2, 7.2, fill=PAPER, stroke="none", sw=0))
    body.append(rect(enc_x - 1.4, y_floor - 3.6, 2.8, 7.2, fill=TINT, stroke="none", sw=0))
    body.extend(
        arrow_right(
            lx2 + anchor_r + 0.7,
            sub_x - 0.7,
            y_floor,
            stroke=INK,
            sw=1.25,
            dash="4.0,2.4",
            head_len=7.0,
            head_w=6.0,
            hollow=True,
            head_sw=0.95,
        )
    )
    body.append(text(gx, y_floor - 6.8, "one input", size=8.1, fill=INK, anchor="middle"))
    body.append(text(gx, y_floor + 11.2, "(optional)", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Lower arrow: Capped finding -> Block, whatever the score (heavy solid + filled head)
    body.append(rect(rx - 1.6, y_cap - 4.0, 3.2, 8.0, fill=PAPER, stroke="none", sw=0))
    body.append(rect(enc_x - 1.4, y_cap - 4.0, 2.8, 8.0, fill=TINT, stroke="none", sw=0))
    body.extend(
        arrow_right(
            lx2 + 0.7,
            sub_x - 0.7,
            y_cap,
            stroke=INK,
            sw=2.15,
            dash="",
            head_len=7.6,
            head_w=6.4,
            hollow=False,
        )
    )
    body.append(text(gx, y_cap - 7.4, "hard cap", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(gx, y_cap + 11.6, "overrides", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Double-dashed static / run-time boundary ─────────────────────────────
    bnd_mid = 360.2
    body.append(line(mx, bnd_mid - 2.0, right, bnd_mid - 2.0, stroke=INK, sw=0.95, dash="5,3"))
    body.append(line(mx, bnd_mid + 2.0, right, bnd_mid + 2.0, stroke=INK, sw=0.95, dash="5,3"))
    pill_w, pill_h = 176.0, 15.6
    body.append(
        rect(
            cx_all - pill_w / 2.0,
            bnd_mid - pill_h / 2.0,
            pill_w,
            pill_h,
            fill=PAPER,
            stroke=INK,
            sw=0.85,
            rx=2.0,
        )
    )
    body.append(
        text(
            cx_all,
            bnd_mid + 2.8,
            "Static boundary — code is not executed",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )

    # ── Bottom band: Run-time behavior ───────────────────────────────────────
    band_y = 374.5
    band_h = 55.0
    body.append(rect(mx, band_y, inner_w, band_h, fill=TINT, stroke=GRAY_DARK, sw=1.15, dash="6,3"))
    body.extend(clip_diag_hatch(mx, band_y, inner_w, band_h, step=7.2, slope=1, stroke=GRAY_LIGHT, sw=0.80))
    # Re-stroke perimeter crisp over clipped hatch tips
    body.append(rect(mx, band_y, inner_w, band_h, fill="none", stroke=GRAY_DARK, sw=1.15, dash="6,3"))

    ins_pad = 7.8
    ins_x = mx + ins_pad
    ins_y = band_y + ins_pad
    ins_w = inner_w - 2.0 * ins_pad
    ins_h = band_h - 2.0 * ins_pad
    ins_cy = ins_y + ins_h / 2.0
    body.append(rect(ins_x, ins_y, ins_w, ins_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.extend(icon_unobserved(ins_x + 15.0, ins_cy, r=7.2))

    rt_tx = ins_x + 29.0
    body.append(
        f'<text x="{rt_tx:.2f}" y="{ins_cy - 3.3:.2f}" font-family="{FONT}" '
        f'font-size="8.6" fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Run-time behavior:</tspan> read by neither</text>'
    )
    body.append(
        text(
            rt_tx,
            ins_cy + 8.9,
            "Static rules never execute the service.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Right-hand callout badge inside run-time band
    bdg_w, bdg_h = 128.0, 28.0
    bdg_x = ins_x + ins_w - bdg_w - 6.5
    bdg_y = ins_cy - bdg_h / 2.0
    body.append(rect(bdg_x, bdg_y, bdg_w, bdg_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(bdg_x, bdg_y, 4.0, bdg_h, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(bdg_x + 4.0, bdg_y, bdg_x + 4.0, bdg_y + bdg_h, stroke=INK, sw=0.80))
    body.append(rect(bdg_x, bdg_y, bdg_w, bdg_h, fill="none", stroke=INK, sw=1.00))
    bdg_cx = bdg_x + 2.0 + (bdg_w - 2.0) / 2.0
    body.append(text(bdg_cx, ins_cy - 2.4, "Needs a behavioral check", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(bdg_cx, ins_cy + 8.3, "Runs the change (Chapter 11)", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Legend and conceptual footer note ────────────────────────────────────
    leg_rule_y = 439.0
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.80))
    ly = 450.5

    # Item 1: Score line
    body.append(line(mx, ly, mx + 16.0, ly, stroke=ACCENT, sw=1.95))
    body.append(circle(mx + 8.0, ly, 2.2, fill=ACCENT, stroke=INK, sw=0.80))
    body.append(text(mx + 20.5, ly + 2.7, "Score line", size=8.0, fill=INK, anchor="start"))

    # Item 2: Ratchet floor
    l2 = 88.0
    body.append(line(l2, ly, l2 + 17.5, ly, stroke=INK, sw=1.35, dash="4.0,2.2"))
    body.append(text(l2 + 22.0, ly + 2.7, "Ratchet floor", size=8.0, fill=INK, anchor="start"))

    # Item 3: One input arrow (visible shaft = 14.0 pt >= 12 pt)
    l3 = 183.0
    body.extend(arrow_right(l3, l3 + 20.0, ly, stroke=INK, sw=1.20, dash="3.8,2.2", head_len=6.0, head_w=5.0, hollow=True, head_sw=0.90))
    body.append(text(l3 + 24.5, ly + 2.7, "One input", size=8.0, fill=INK, anchor="start"))

    # Item 4: Hard-cap override arrow (visible shaft = 13.8 pt >= 12 pt)
    l4 = 269.0
    body.extend(arrow_right(l4, l4 + 20.0, ly, stroke=INK, sw=2.00, head_len=6.2, head_w=5.2, hollow=False))
    body.append(text(l4 + 24.5, ly + 2.7, "Hard-cap override", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            mx,
            467.8,
            "Conceptual diagram: illustrative score curve, no numeric gate threshold shown.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch06" / "fig-06-5-score-and-decision"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    spec_path = dest.with_name(dest.name + ".spec.md")
    spec_path.write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch06_score: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
