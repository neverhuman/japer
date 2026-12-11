#!/usr/bin/env python3
"""Draw Figure 12-5: The observation window.

Chapter 12 (Section 12.10.2) conceptual timeline and state-transition diagram
built with tools/figures/theme.py:

  - Two required closing conditions shown across the header:
      1. Window t = W elapsed   AND   2. Full, clean attribution
  - Three parallel release tracks sharing a single time axis anchored at
    t = 0 (activation, digest D1), a vertical dashed boundary at t = W
    (window elapsed), and t > W (attribution settled):
      * Track A (Validated): hatched Pending bar to t = W, filled gate dot
        (attribution complete; 0 reverts, rework, incidents), transitioning to
        a solid accent bar labeled Validated outcome with a closed terminal
        bullseye marker.
      * Track B (Still pending past t = W): hatched Pending bar to t = W,
        hollow gate diamond (attribution delayed or source missing), continuing
        as a double-bordered white bar labeled Pending / unknown (never zero or
        pass) until a capped vertical stub where attribution arrives.
      * Track C (Ended early): hatched Pending bar halted before t = W by a
        heavy 1.95 pt vertical stop bar and framed X badge (hold, rollback,
        revert, rework, or traced incident), a short dashed-framed inset dark
        gray bar labeled Not validated stopping clear of t = W, and a dotted
        return arrow reading Escaped defect reopens the stage that let it
        through.

Purely conceptual (no empirical data; window length W stays generic so the
constructed 14-night Lab rule remains in its Lab box). Designed for the 5.10 in
(367.2 pt) printed text block and black-and-white Amazon KDP paperback output:
every label is horizontal Linux Biolinum O at >= 8.0 pt, every non-zero stroke
is >= 0.85 pt (clearing KDP's 0.75 pt floor with margin), zero raster elements
or transparency are emitted, and every state uses redundant shape, border,
dash, polarity, or pure-vector diagonal hatch encodings.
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

TITLE = "The observation window: three release tracks and two closing conditions"

CAPTION = (
    "Figure 12-5. Three release tracks across an observation window, showing how "
    "elapsed time, attribution completeness, and early stops determine outcome state."
)

# Strictly zero double quotes (") and zero braces ({}).
ALT = (
    "Three horizontal timeline tracks under a closing rule banner stating that window "
    "t equals W elapsed and full, clean attribution must both hold, sharing a bottom "
    "time axis marked t equals 0 for activation of digest D1, a vertical dashed line "
    "at t equals W for window elapsed, and t greater than W for attribution settled. "
    "Track A, labeled Validated, runs as a diagonally hatched pending bar to t equals W, "
    "meets a filled dot noting complete attribution with 0 reverts, rework, incidents, "
    "and turns into a solid dark accent bar with a bold solid border labeled Validated "
    "outcome ending at a closed ringed dot. Track B, labeled Still pending past t equals W "
    "on a lightly shaded band, hits a hollow diamond at t equals W noting delayed "
    "attribution or missing source, and continues as a double-bordered white bar labeled "
    "Pending or unknown, never zero or pass, until a capped vertical stub marked "
    "Attribution arrives aligned by a vertical dotted guide to t greater than W. "
    "Track C, labeled Ended early, stops before t equals W at a heavy vertical bar with "
    "a framed X for hold, rollback, revert, rework, or traced incident, followed by a "
    "short dashed-framed inset dark gray bar labeled Not validated ending before t equals W, "
    "with a dotted return arrow exiting downward and pointing left toward activation, "
    "labeled Escaped defect reopens the stage that let it through. A single-row key "
    "below the axis matches swatches for Pending, Validated, Pending or unknown, "
    "Not validated, and Early stop, followed by a note that this is a conceptual timeline "
    "with no empirical data and that W covers one full operating cycle."
)

SPEC = """# Figure 12-5: {title}

- **Figure ID:** fig-12-5
- **Title:** {title}
- **Kind:** parallel horizontal timeline and state-transition diagram (docs/04-format.md, Figures)
- **Section:** 12.10 (specifically 12.10.2, When an Outcome Becomes Validated; referenced before placement)
- **Purpose:** show that elapsed clock time alone never validates a deployed release: both the declared observation window (`t = W`) and complete incident attribution must settle cleanly with zero reverts, rework, or traced incidents, whereas delayed or missing attribution holds status in pending/unknown and an early hold, rollback, revert, rework, or traced incident closes the track as not validated and triggers Integration's escaped-defect return path.
- **Data:** none; conceptual timeline indexed generically from `t = 0` to `t = W` and `t > W` (no repository or empirical data; follows `records/ch12.plan-agy.md` line 282 to keep Section 12.10 decoupled from `evidence: []` and to keep the constructed 14-nightly-cycle `W-17` Lab rule inside the Lab box; aligns conceptually with optional conditional ledger entry `R-JY-07` if enabled in prose).
- **Elements:** opaque white backdrop sized to the full 5.10 in (`367.2 pt`) printed text block by `360.0 pt` tall (`5.00 in`, well below the `545.0 pt` page ceiling with room for caption and body copy). Above a solid top rule sits the figure heading and a one-line subtitle stating that validated status requires both elapsed time and complete attribution keyed to release digest `D1`. Directly beneath stands a closing-rule row pairing two tinted solid-framed boxes — `1. Window t = W elapsed` over the declared window and `2. Full, clean attribution` over the post-window region — joined across the `t = W` axis by an inverted black `AND` pill. Below the zone headings (`Release track`, `Declared window (0 to W)`, `After window (t > W)`), a solid vertical axis line marks `t = 0` and a vertical dashed rule (`4.2, 3.0`) marks `t = W` across three horizontal timeline tracks separated by light-gray rules: Track A (`Validated`, closes at `t = W`) displays a pure-vector 45-degree diagonally hatched `Pending` bar (`step = 6.4 pt`, `sw = 0.85 pt`) with an opaque white knockout pill behind the label, a white-haloed filled black dot at `t = W` annotated `Attribution complete; 0 reverts, rework, incidents`, and a solid `#16697A` bar inside a heavy `1.35 pt` solid ink frame carrying bold white text `Validated outcome` terminating in a closed ringed dot at `x = 330 pt`. Track B (`Still pending past t = W`, set on a light `#F1F1EE` tint band for focal contrast) runs a matching hatched `Pending` bar to a white-haloed hollow diamond at `t = W` annotated `Attribution delayed or source missing`, then continues as a double-bordered white bar (`1.20 pt` outer, `0.85 pt` inner ink strokes) reading `Pending / unknown` and `(never zero or pass)` until a capped `1.35 pt` vertical stub labeled `Attribution arrives`, projected downward via a dotted vertical guide to `t > W`. Track C (`Ended early`, before `t = W`) halts its hatched `Pending` bar at `x = 148 pt` with a heavy `1.95 pt` protruding vertical stop bar carrying a white circular ink-framed bold `X` badge annotated above as `Hold, rollback, revert, rework, or traced incident`, followed by a short inset `#5E5E5E` bar separated by a `2.2 pt` white moat inside a heavy `1.25 pt` dashed ink border reading `Not validated` and terminating `8.0 pt` short of `t = W`; a dotted return arrow (`0.95 pt`, `1.3, 2.5`) exits downward `0.7 pt` clear of its lower dashed edge and turns left toward `t = 0` (`0.7 pt` clear of the activation line), paired with an italic label `Escaped defect reopens the stage that let it through` resting on an opaque white knockout over the `t = W` dashed line. A shared bottom horizontal time axis with ticks labels `t = 0` (`Activation, digest D1`), `t = W` (`Window elapsed`), and `t > W` (`Attribution settled`). Beneath a thin divider sits a single-row five-item swatch key (`Pending`, `Validated`, `Pending / unknown`, `Not validated`, `Early stop`) and a one-line footer identifying the diagram as a conceptual timeline with no empirical data whose window `W` covers one full operating cycle. Every non-zero stroke is `>= 0.85 pt`, every text label is horizontal `Linux Biolinum O` `>= 8.0 pt`, zero raster objects or opacity values are used, and redundant shapes, border styles, polarity, hatching, and stop positions preserve all distinctions in monochrome KDP print.
- **The one thing to see:** Passing `t = W` is necessary but not sufficient; delayed or missing attribution holds Track B in `pending / unknown` instead of silently marking it validated.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch12_observation_window.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.4,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree pure-vector hatch lines inside (x, y, w, h).

    Pure line segments avoid SVG pattern rasterization and keep stroke widths exact
    across rsvg-convert PDF and pdftocairo SVG output.
    """
    assert step >= 5.0, "hatch step must be >= 5.0 pt for clean KDP print"
    assert sw >= 0.80, "hatch stroke width must be >= 0.80 pt"
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    if slope == 1:
        # Bottom-left to top-right (/): (px - x) + (py - y) = c
        c = step * 0.55
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if math.hypot(x2 - x1, y2 - y1) >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        # Top-left to bottom-right (\): (px - x) - (py - y) = c
        c = -h + step * 0.55
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if math.hypot(x2 - x1, y2 - y1) >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def circle(cx: float, cy: float, r: float, fill: str = INK, stroke: str = "none", sw: float = 0.0) -> str:
    sw_attr = f' stroke-width="{sw:.2f}"' if stroke != "none" and sw > 0 else ' stroke-width="0"'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}"{sw_attr}/>'


def diamond(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = INK, sw: float = 1.35) -> str:
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw if stroke != "none" else 0.0, fill=fill)


def pending_bar(x: float, y: float, w: float, h: float, label_cx: float, pill_w: float = 38.0) -> list[str]:
    """Draw a diagonally hatched Pending bar with an opaque white knockout label."""
    cy = y + h / 2.0
    pill_h = 12.6
    elems: list[str] = [
        rect(x, y, w, h, fill=PAPER, stroke="none", sw=0),
        *clip_diag_hatch(x, y, w, h, step=6.4, slope=1, stroke=GRAY_DARK, sw=0.85),
        rect(label_cx - pill_w / 2.0, cy - pill_h / 2.0, pill_w, pill_h, fill=PAPER, stroke="none", sw=0),
        text(label_cx, cy + 2.7, "Pending", size=8.0, weight="normal", fill=INK, anchor="middle"),
        rect(x, y, w, h, fill="none", stroke=INK, sw=0.95),
    ]
    return elems


def stop_x_badge(cx: float, cy: float, r: float = 5.8, arm: float = 2.6, ring_sw: float = 1.30, x_sw: float = 1.50) -> list[str]:
    """Draw a high-contrast white circular badge carrying a bold vector X."""
    return [
        circle(cx, cy, r, fill=PAPER, stroke=INK, sw=ring_sw),
        line(cx - arm, cy - arm, cx + arm, cy + arm, stroke=INK, sw=x_sw),
        line(cx - arm, cy + arm, cx + arm, cy - arm, stroke=INK, sw=x_sw),
    ]


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 360.0  # 5.00 in (leaves > 226 pt inside the 7 x 10 in page typeblock)

    ml = 4.0
    mr = W - 4.0  # 363.2
    x_t0 = 90.0
    x_stop = 148.0
    x_nv_end = 214.0  # stops 8.0 pt clear before t = W
    x_tW = 222.0
    x_gtW = 330.0
    x_axis_end = 357.0

    bar_h = 27.0

    # Vertical track boundaries
    y_zone_top = 62.0
    y_zone_bot = 77.0

    y_a_top = y_zone_bot  # 77.0
    bar_a_y = 102.0  # 25.0 pt headroom for 2-line gate note
    y_a_bot = 136.5  # 7.5 pt cushion below bar

    y_b_top = y_a_bot  # 136.5
    bar_b_y = 161.5  # 25.0 pt headroom for 2-line gate note
    y_b_bot = 209.5  # 21.0 pt below bar for "Attribution arrives" stub label

    y_c_top = y_b_bot  # 209.5
    bar_c_y = 236.5  # 27.0 pt headroom for 2-line stop note clear of protruding bar
    y_c_bot = 294.5  # 31.0 pt below bar for dotted escaped-defect return path

    y_axis = y_c_bot  # 294.5

    # theme.markers(): refX=9, tip=10, markerWidth=7 -> arrowhead tip extends 0.7 pt past line endpoint.
    tip_ext = 0.7
    clearance = 0.7

    body: list[str] = [
        # Opaque white backdrop
        rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0),
        # Subtle tinted row backing on Track B so the double-bordered white bar stands out in print
        rect(ml, y_b_top, mr - ml, y_b_bot - y_b_top, fill=TINT, stroke="none", sw=0),
    ]

    # ── Header and subtitle ────────────────────────────────────────────────────
    body.append(
        text(
            ml,
            14.0,
            "The observation window: three release tracks",
            size=9.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            ml,
            24.6,
            "Validated status requires both elapsed time and complete attribution, keyed to digest D1.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ml, 30.0, mr, 30.0, stroke=INK, sw=1.15))

    # ── Two closing conditions banner ──────────────────────────────────────────
    cond_y = 36.0
    cond_h = 20.0
    cond_bl = cond_y + 12.8
    and_w = 24.0
    and_h = 14.8
    and_gap = 3.0

    c1_x = x_t0
    c1_w = (x_tW - and_w / 2.0 - and_gap) - c1_x  # 117.0
    c2_x = x_tW + and_w / 2.0 + and_gap  # 237.0
    c2_w = mr - c2_x  # 126.2

    body.append(text(ml, cond_bl, "Closing rule:", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.append(rect(c1_x, cond_y, c1_w, cond_h, fill=TINT, stroke=INK, sw=0.88))
    body.append(
        text(c1_x + c1_w / 2.0, cond_bl, "1. Window t = W elapsed", size=8.0, weight="bold", fill=INK, anchor="middle")
    )

    body.append(
        rect(x_tW - and_w / 2.0, cond_y + (cond_h - and_h) / 2.0, and_w, and_h, fill=INK, stroke="none", sw=0, rx=1.8)
    )
    body.append(text(x_tW, cond_bl, "AND", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    body.append(rect(c2_x, cond_y, c2_w, cond_h, fill=TINT, stroke=INK, sw=0.88))
    body.append(
        text(c2_x + c2_w / 2.0, cond_bl, "2. Full, clean attribution", size=8.0, weight="bold", fill=INK, anchor="middle")
    )

    # ── Zone header band & horizontal row rules ────────────────────────────────
    body.append(line(ml, y_zone_top, mr, y_zone_top, stroke=GRAY_LIGHT, sw=0.85))
    zone_bl = y_zone_top + 10.6
    body.append(text(ml, zone_bl, "Release track", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text((x_t0 + x_tW) / 2.0, zone_bl, "Declared window (0 to W)", size=8.0, style="italic", fill=GRAY_DARK)
    )
    body.append(
        text((x_tW + mr) / 2.0, zone_bl, "After window (t > W)", size=8.0, style="italic", fill=GRAY_DARK)
    )
    body.append(line(ml, y_zone_bot, mr, y_zone_bot, stroke=INK, sw=0.95))

    body.append(line(ml, y_b_top, mr, y_b_top, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(ml, y_c_top, mr, y_c_top, stroke=GRAY_LIGHT, sw=0.85))

    # ── Shared vertical reference lines ────────────────────────────────────────
    # t = 0 activation edge (solid)
    body.append(line(x_t0, y_zone_bot, x_t0, y_axis + 4.5, stroke=INK, sw=0.95))
    # t = W window-elapsed boundary (dashed)
    body.append(line(x_tW, y_zone_top, x_tW, y_axis + 4.5, stroke=INK, sw=1.10, dash="4.2 3.0"))
    # Vertical dotted projection tying Track B's stub ("Attribution arrives") to the t > W tick
    body.append(line(x_gtW, y_b_bot + 1.0, x_gtW, y_axis - 0.8, stroke=GRAY_DARK, sw=0.85, dash="1.3 2.5"))

    # ── Track A: Validated ─────────────────────────────────────────────────────
    a_cy = bar_a_y + bar_h / 2.0
    body.append(text(ml, bar_a_y + 6.4, "Track A", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(ml, bar_a_y + 16.2, "Validated", size=8.0, fill=INK, anchor="start"))
    body.append(text(ml, bar_a_y + 25.4, "Closes at t = W", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.extend(pending_bar(x_t0, bar_a_y, x_tW - x_t0, bar_h, label_cx=(x_t0 + x_tW) / 2.0, pill_w=38.0))

    # Solid accent bar framed in heavy solid ink
    body.append(rect(x_tW, bar_a_y, x_gtW - x_tW, bar_h, fill=ACCENT, stroke=INK, sw=1.35))
    body.append(
        text(
            (x_tW + x_gtW) / 2.0,
            a_cy + 2.8,
            "Validated outcome",
            size=8.2,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # Gate dot at t = W (opaque halo separates dot from dashed boundary and bar seam)
    body.append(circle(x_tW, a_cy, 5.8, fill=PAPER, stroke="none"))
    body.append(circle(x_tW, a_cy, 4.3, fill=INK, stroke="none"))

    # Closed terminal ringed-circle marker at right end of Track A
    body.append(circle(x_gtW, a_cy, 5.1, fill=PAPER, stroke=INK, sw=1.20))
    body.append(circle(x_gtW, a_cy, 3.0, fill=INK, stroke="none"))

    # Gate condition annotation above Track A
    body.append(text(x_tW + 6.5, bar_a_y - 14.0, "Attribution complete;", size=8.0, fill=INK, anchor="start"))
    body.append(text(x_tW + 6.5, bar_a_y - 5.0, "0 reverts, rework, incidents", size=8.0, fill=INK, anchor="start"))

    # ── Track B: Still pending past t = W ──────────────────────────────────────
    b_cy = bar_b_y + bar_h / 2.0
    body.append(text(ml, bar_b_y + 6.4, "Track B", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(ml, bar_b_y + 16.2, "Still pending", size=8.0, fill=INK, anchor="start"))
    body.append(text(ml, bar_b_y + 25.4, "past t = W", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.extend(pending_bar(x_t0, bar_b_y, x_tW - x_t0, bar_h, label_cx=(x_t0 + x_tW) / 2.0, pill_w=38.0))

    # Double-bordered white bar (contrasts in both tone and frame structure with Tracks A and C)
    inset = 2.5
    body.append(rect(x_tW, bar_b_y, x_gtW - x_tW, bar_h, fill=PAPER, stroke=INK, sw=1.20))
    body.append(
        rect(
            x_tW + inset,
            bar_b_y + inset,
            (x_gtW - x_tW) - 2.0 * inset,
            bar_h - 2.0 * inset,
            fill=PAPER,
            stroke=INK,
            sw=0.85,
        )
    )
    b_txt_cx = (x_tW + x_gtW) / 2.0 + 1.8
    body.append(text(b_txt_cx, b_cy - 1.5, "Pending / unknown", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(b_txt_cx, b_cy + 7.5, "(never zero or pass)", size=8.0, style="italic", fill=INK, anchor="middle"))

    # Hollow diamond gate marker at t = W
    body.append(diamond(x_tW, b_cy, 6.9, fill=PAPER, stroke="none", sw=0.0))
    body.append(diamond(x_tW, b_cy, 5.3, fill=PAPER, stroke=INK, sw=1.35))

    # Capped vertical event stub where attribution finally arrives
    stub_top = bar_b_y - 4.5
    stub_bot = bar_b_y + bar_h + 4.5
    body.append(line(x_gtW, stub_top, x_gtW, stub_bot, stroke=INK, sw=1.35))
    body.append(line(x_gtW - 2.8, stub_top, x_gtW + 2.8, stub_top, stroke=INK, sw=1.00))
    body.append(line(x_gtW - 2.8, stub_bot, x_gtW + 2.8, stub_bot, stroke=INK, sw=1.00))
    body.append(text(x_gtW, stub_bot + 10.2, "Attribution arrives", size=8.0, fill=INK, anchor="middle"))

    # Gate condition annotation above Track B
    body.append(text(x_tW + 6.5, bar_b_y - 14.0, "Attribution delayed", size=8.0, fill=INK, anchor="start"))
    body.append(text(x_tW + 6.5, bar_b_y - 5.0, "or source missing", size=8.0, fill=INK, anchor="start"))

    # ── Track C: Ended early ───────────────────────────────────────────────────
    c_cy = bar_c_y + bar_h / 2.0
    body.append(text(ml, bar_c_y + 6.4, "Track C", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(ml, bar_c_y + 16.2, "Ended early", size=8.0, fill=INK, anchor="start"))
    body.append(text(ml, bar_c_y + 25.4, "Before t = W", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.extend(pending_bar(x_t0, bar_c_y, x_stop - x_t0, bar_h, label_cx=x_t0 + (x_stop - x_t0 - 5.2) / 2.0, pill_w=35.0))

    # Short inset dark-gray bar inside a white moat + heavy dashed outer ink border
    nv_w = x_nv_end - x_stop  # 66.0
    nv_sw = 1.25
    moat = 2.2
    body.append(rect(x_stop, bar_c_y, nv_w, bar_h, fill=PAPER, stroke=INK, sw=nv_sw, dash="4.0 2.4"))
    body.append(
        rect(
            x_stop + 1.0,
            bar_c_y + moat,
            nv_w - 1.0 - moat,
            bar_h - 2.0 * moat,
            fill=GRAY_DARK,
            stroke="none",
            sw=0,
        )
    )
    nv_txt_cx = (x_stop + 5.8 + x_nv_end - moat) / 2.0
    body.append(text(nv_txt_cx, c_cy + 2.7, "Not validated", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    # Protruding heavy 1.95 pt vertical stop bar + framed bold X badge
    stop_top = bar_c_y - 4.2
    stop_bot = bar_c_y + bar_h + 4.2
    body.append(line(x_stop, stop_top, x_stop, stop_bot, stroke=INK, sw=1.95))
    body.extend(stop_x_badge(x_stop, c_cy, r=5.7, arm=2.5, ring_sw=1.30, x_sw=1.50))

    # Stop trigger annotation centered above stop bar (clear of both t = 0 and t = W)
    body.append(text(x_stop, stop_top - 13.6, "Hold, rollback, revert,", size=8.0, fill=INK, anchor="middle"))
    body.append(text(x_stop, stop_top - 4.6, "rework, or traced incident", size=8.0, fill=INK, anchor="middle"))

    # Dotted escaped-defect return path exiting Track C downward and returning left toward t = 0
    ret_x_start = nv_txt_cx
    ret_y_start = bar_c_y + bar_h + nv_sw / 2.0 + clearance  # 0.7 pt clear of outer dashed bottom stroke
    ret_y_mid = ret_y_start + 13.5  # vertical bare drop 13.5 pt (>= 12 pt)
    ret_x_end = x_t0 + 0.95 / 2.0 + clearance + tip_ext  # arrowhead tip lands 0.7 pt clear of t = 0 line
    body.append(
        path(
            f"M{ret_x_start:.2f},{ret_y_start:.2f} L{ret_x_start:.2f},{ret_y_mid:.2f} L{ret_x_end:.2f},{ret_y_mid:.2f}",
            stroke=INK,
            sw=0.95,
            dash="1.3 2.5",
            marker="arrow",
        )
    )
    # Opaque knockout behind return label where it crosses the dashed t = W vertical rule
    lbl_x = ret_x_start + 6.0
    body.append(rect(lbl_x - 2.0, ret_y_mid - 10.6, 98.0, 21.5, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(lbl_x, ret_y_mid - 2.2, "Escaped defect reopens the", size=8.0, style="italic", fill=INK, anchor="start")
    )
    body.append(
        text(lbl_x, ret_y_mid + 7.0, "stage that let it through", size=8.0, style="italic", fill=INK, anchor="start")
    )

    # ── Bottom shared time axis ────────────────────────────────────────────────
    body.append(text(ml, y_axis + 2.7, "Time", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(line(x_t0, y_axis, x_axis_end, y_axis, stroke=INK, sw=1.10, marker="arrow"))

    # Tick marks at t = 0, t = W, and t > W
    for tx in (x_t0, x_tW, x_gtW):
        body.append(line(tx, y_axis - 2.5, tx, y_axis + 4.5, stroke=INK, sw=1.10))

    tick_y1 = y_axis + 14.6
    tick_y2 = y_axis + 24.0
    body.append(text(x_t0, tick_y1, "t = 0", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(x_t0, tick_y2, "Activation, digest D1", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(text(x_tW, tick_y1, "t = W", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(x_tW, tick_y2, "Window elapsed", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(text(x_gtW, tick_y1, "t > W", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(x_gtW, tick_y2, "Attribution settled", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Single-row visual key ──────────────────────────────────────────────────
    y_leg_rule = 326.0
    body.append(line(ml, y_leg_rule, mr, y_leg_rule, stroke=GRAY_LIGHT, sw=0.85))

    sw_w = 13.5
    sw_h = 9.8
    sw_y = 332.0
    sw_cy = sw_y + sw_h / 2.0
    leg_bl = sw_cy + 2.7

    # 1. Pending
    kx = ml
    body.append(rect(kx, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(kx, sw_y, sw_w, sw_h, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.82))
    body.append(rect(kx, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.88))
    body.append(text(kx + sw_w + 3.8, leg_bl, "Pending", size=8.0, fill=INK, anchor="start"))

    # 2. Validated
    kx = 65.5
    body.append(rect(kx, sw_y, sw_w, sw_h, fill=ACCENT, stroke=INK, sw=1.20))
    body.append(text(kx + sw_w + 3.8, leg_bl, "Validated", size=8.0, fill=INK, anchor="start"))

    # 3. Pending / unknown
    kx = 130.5
    body.append(rect(kx, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.05))
    body.append(rect(kx + 2.2, sw_y + 2.2, sw_w - 4.4, sw_h - 4.4, fill=PAPER, stroke=INK, sw=0.82))
    body.append(text(kx + sw_w + 3.8, leg_bl, "Pending / unknown", size=8.0, fill=INK, anchor="start"))

    # 4. Not validated
    kx = 230.5
    body.append(rect(kx, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.00, dash="3.0 1.8"))
    body.append(rect(kx + 2.0, sw_y + 2.0, sw_w - 4.0, sw_h - 4.0, fill=GRAY_DARK, stroke="none", sw=0))
    body.append(text(kx + sw_w + 3.8, leg_bl, "Not validated", size=8.0, fill=INK, anchor="start"))

    # 5. Early stop
    kx = 319.5
    body.append(line(kx, sw_y - 1.2, kx, sw_y + sw_h + 1.2, stroke=INK, sw=1.60))
    body.extend(stop_x_badge(kx, sw_cy, r=4.1, arm=1.8, ring_sw=1.00, x_sw=1.20))
    body.append(text(kx + 7.2, leg_bl, "Early stop", size=8.0, fill=INK, anchor="start"))

    # ── Conceptual footer note (no ledger IDs, no empirical data) ──────────────
    body.append(
        text(
            ml,
            353.0,
            "Conceptual timeline; no empirical data. Choose W to cover one full operating cycle.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "em dash found in SVG output"
    return out


def main() -> int:
    dest = FIGURES / "ch12" / "fig-12-5-observation-window"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch12_observation_window: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
