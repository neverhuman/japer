#!/usr/bin/env python3
"""Draw Figure 14-5: Staged promotion from shadow traffic to production and rollback.

Horizontal stage-gate state diagram for Section 14.11 (placed after 14.11.1,
paired with Table 14-2) of *The Last Commit*, using tools/figures/theme.py.

Shows a single immutable policy bundle (digest D_new) spanning four left-to-right
stages split across an explicit pre-live / live-traffic boundary:
  - Pre-live zone (zero user impact):
      1. Offline qualify (fixture and fault suite; no live runs)
         -> Gate G (pass) ->
      2. Shadow traffic [S] (async replay, same checks, zero user risk),
         with a dashed self-loop above reading "hold / gather data".
      Both pre-live stages carry quiet dotted downward exits to a subordinate
      "Reject and archive" sink (failed check or terms; no live rollback needed).
  - Gate G (preset rule) crossing the vertical dashed live-traffic boundary.
  - Live-traffic zone (rollback-guarded):
      3. Bounded canary [C] (small slice, drift watch, bounded risk)
         -> Gate G (window clean) ->
      4. Tier-0 production [P] (bottom routing slot; escalate on failure).
      Both live stages drop thick dashed dark-gray rollback arrows through a
      knockout annotation ("Regression, drift, or incident / revert stops new
      runs, not completed effects") into "Prior bundle digest D_prev" (fast
      revert and spill to hosted tier, atomic rollback of the whole bundle).

Amazon KDP paperback compliance:
  - Width 367.2 pt exact (5.10 in printed text block); height 416.0 pt (<= 545.0 pt).
  - Opaque white PAPER backdrop rect (stroke="none", stroke-width="0").
  - Pure vector SVG paths; zero raster <image> elements.
  - Linux Biolinum O typeface only; every <text> element >= 8.0 pt; horizontal labels.
  - Zero Unicode em dashes (U+2014) in visible figure text or metadata.
  - Every non-zero stroke-width >= 0.85 pt (strictly above 0.80 pt and KDP's 0.75 pt floor).
  - B&W-safe redundant encodings: Stage 1 plain white card (0.95 pt border);
    Stage 2 shaded card (#E2E2DE, ~11.6% gray fill, 1.10 pt border, [S] pill);
    Stage 3 white card with clipped 45-degree diagonal hatch top and bottom strips
    (step = 5.0 pt, sw = 0.85 pt, 1.35 pt border, [C] pill); Stage 4 inverted
    ACCENT card (#16697A, ~67.8% gray in print, white bold text, 1.65 pt ink outer
    border plus 0.85 pt white inner keyline, [P] pill); distinct line styles for
    forward promotion (solid), shadow hold loop (medium dashed ink), live rollback
    (thick dashed dark gray), and pre-live reject (fine dotted dark gray).
  - Every arrow keeps visible bare shaft >= 12.0 pt, stopping 0.7 pt clear of edges.
  - Opaque PAPER knockout halos sit behind labels crossing vertical lines.
"""

from __future__ import annotations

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

# Subtle warm-neutral fills calibrated for KDP monochrome printing (>= 10% gray on shaded cards).
SHADE = "#E2E2DE"  # ~11.6% black luminance delta against pure white PAPER
SHADE_BAND = "#D2D2CD"  # ~17.8% gray header band for Stage 2

FIG_ID = "fig-14-5"
TITLE = "Staged promotion from shadow traffic to production and rollback"
CAPTION = (
    "Figure 14-5. Staged promotion flow from shadow evaluation through "
    "bounded canary to production traffic."
)
ALT = (
    "A horizontal left-to-right stage-gate state diagram spanned at the top by "
    "a banner and square bracket labeling the promoted unit as one complete policy "
    "bundle with digest D_new, containing weights, tokenizer, template, prompts, "
    "tools, canon, and checks. Beneath the bracket, a vertical dashed centerline "
    "divides the pre-live zone, labeled zero user impact, from the live-traffic "
    "zone, labeled rollback-guarded. Four equal stage cards run left to right, "
    "linked by solid forward arrows with diamond gate markers labeled G tapping "
    "each transition from above. Stage 1, a plain white card, is offline qualify "
    "for the fixture and fault suite with no live runs. Gate 1, labeled pass, "
    "leads to stage 2, a shaded card carrying an S badge, labeled shadow traffic "
    "for async replay and the same checks with zero user risk; a dashed self-loop "
    "arrow arches above stage 2 labeled hold or gather data. Gate 2, labeled "
    "preset rule, crosses the live-traffic boundary into stage 3, a white card "
    "with diagonal hatched top and bottom strips and a C badge, labeled bounded "
    "canary for a small slice and drift watch with bounded risk. Gate 3, labeled "
    "window clean, leads to stage 4, a dark inverted card with a heavy double "
    "border and a P badge, labeled tier-0 production for live traffic with "
    "escalation on failure. Below stages 1 and 2, thin dotted downward arrows "
    "pass through a white label reading failed check or terms, no live rollback "
    "needed, into a dotted box labeled reject and archive, hold out of live "
    "routing, zero user impact. Below stages 3 and 4, thick dashed dark-gray "
    "rollback arrows descend through a white framed knockout box reading "
    "rollback: regression, drift, or incident, revert stops new runs, "
    "not completed effects, into a bold dashed box with a dark left bar labeled "
    "prior bundle digest D_prev, fast revert and spill to hosted tier, atomic "
    "rollback of whole bundle. A single-row legend at the bottom defines promote, "
    "gate, hold loop, rollback, and reject, above a note that the bundle also "
    "pins retrieval config, routing, and budgets."
)

SPEC = """# Figure 14-5: {title}

- **Figure ID:** {fig_id} (`figures/ch14/fig-14-5-shadow-canary-promotion.svg`)
- **Title:** {title}
- **Kind:** Horizontal stage-gate state diagram with pre-live/live boundary, shadow hold loop, reject archive sink, and composite-bundle rollback target
- **Section:** 14.11 (Let a Better Model Earn Traffic; placed after 14.11.1, Shadow, canary, promotion, and paired with Table 14-2)
- **Purpose:** Show that a complete policy bundle (`D_new`) earns live traffic one gated stage at a time across offline qualification, shadow traffic, bounded canary, and tier-0 production, contrasting pre-live rejection (no user impact, no rollback needed) against live-stage rollback returning atomically to the prior bundle digest (`D_prev`) with spill to the hosted tier.
- **Data:** none (illustrative conceptual diagram with zero empirical counts, pass rates, benchmarks, or training results; protocol `E-4` is not run; complements canary-releasing credit `L-99`, installed-tuple qualification parallel `R-AD-09`, and Table 14-2's promotion decision matrix).
- **Elements:** Pure-vector diagram on an opaque white backdrop sized at {width:.1f} pt wide by {height:.1f} pt tall ({width_in:.2f} in by {height_in:.2f} in, leaving {headroom:.1f} pt below the 545.0 pt ceiling so figure and caption fit cleanly on one 7.00 x 10.00 in Amazon KDP paperback page). All typography uses `Linux Biolinum O` at 8.0 to 9.8 pt horizontal sentence case with zero Unicode em dashes; every non-zero stroke width is 0.85 to 1.65 pt; every arrow keeps visible bare shafts of at least 12.0 pt stopping 0.7 pt clear of borders. Header band (`x = 8.6..358.6 pt`) holds a 2.0 pt top ink rule, bold title, bordered `Illustrative` tag, subtitle, and 0.85 pt light-gray rule. Policy-bundle banner (`350.0 x 32.0 pt`, `TINT` fill, `1.00 pt` ink border, `3.8 pt` solid ink left bar, vertically centered bordered `Digest D_new` badge) identifies `Promoted unit: one policy bundle (re-qualified on every change)` listing `weights + tokenizer + template + prompts + tools + canon + checks`, joined by a full-width downward square bracket spanning all four stages. A zone strip splits the symmetric `350.0 pt` grid around the exact centerline (`x = 183.6 pt`) into `Pre-live: zero user impact` (`x = 8.6..170.6 pt`, `0.90 pt` dark-gray bar) and `Live traffic: rollback-guarded` (`x = 196.6..358.6 pt`, `1.50 pt` accent bar with square ink end caps and bold ink text), continued downward through open gaps by a `0.85 pt` dashed vertical divider. Four equal stage cards (`68.0 x 90.0 pt`, `26.0 pt` inter-card gaps, `13.0 pt` top visual-coding bands, aligned internal text baselines) use redundant grayscale-safe styling: Stage 1 `1. Offline qualify` (white card, `0.95 pt` ink border, `TINT` top band; fixture and fault suite, `No live runs`); Stage 2 `2. Shadow traffic` (`#E2E2DE` ~11.6% gray fill, `1.10 pt` ink border, `#D2D2CD` top band, white bordered `[S]` tag; async replay, same checks, `Zero user risk`, topped by a `1.10 pt` dashed ink self-loop arrow exiting at `x = 152.6 pt` and re-entering at `x = 120.6 pt` labeled `hold / gather data`); Stage 3 `3. Bounded canary` (white card, `1.35 pt` ink border, clipped 45-degree diagonal vector hatch top strip `13.0 pt` tall and bottom strip `5.4 pt` tall at `step = 5.0 pt` and `sw = 0.85 pt`, white bordered `[C]` tag; small slice, drift watch, `Bounded risk`); and Stage 4 `4. Tier-0 production` (`#16697A` accent fill matching ~67.8% gray in print, `1.65 pt` ink outer border plus `0.85 pt` white inset keyline, white bold text, white `[P]` tag; escalate on failure, `Live traffic`). Solid ink forward arrows (`sw = 1.25`, `1.35`, and `1.50 pt`; `18.8` to `19.0 pt` bare shafts) cross each `26.0 pt` gap at `y = 207.5 pt`, each governed from above by a centered white diamond gate (`rx = 9.2 pt`, `ry = 9.2 pt`, `1.20 pt` ink stroke) marked `G` with a `26.8 pt` vertical drop stem ending in a junction dot on the arrow shaft and gate criterion label directly above (`pass`, `preset rule`, and `window clean`). Beneath Stages 1 and 2, quiet fine-dotted `0.90 pt` dark-gray downward arrows pass behind an opaque white knockout halo (`Failed check or terms` / `no live rollback needed`, visible bare segments `20.3 pt` above and `20.1 pt` below) into a `162.0 x 50.0 pt` dotted-border box reading `Reject and archive`, `Hold out of live routing;`, `zero user impact`. Beneath Stages 3 and 4, thick dashed `1.35 pt` dark-gray rollback arrows (`4.6,2.4` dash, `6.2 pt` filled triangular heads) pass behind an opaque white framed knockout box (`0.85 pt` dark-gray border) reading `Rollback: regression, drift, or incident`, `revert stops new runs,`, `not completed effects` (visible bare segments `15.8 pt` above and `14.6 pt` below) into a `162.0 x 50.0 pt` rollback target card (`TINT` fill, `1.45 pt` dashed ink border, inset `4.2 pt` solid dark-gray left rail) reading `Prior bundle digest D_prev`, `Fast revert + spill to hosted tier`, and `Atomic rollback of whole bundle`. A hairline rule separates a single-row legend decoding `Promote`, `Gate`, `Hold loop`, `Rollback`, and `Reject` above a single-line footer noting that the bundle also pins retrieval config, routing, and budgets.
- **The one thing to see:** Promotion advances an entire policy bundle across gated stages: shadow holds without user risk and pre-live failures simply archive, while canary and tier-0 production retain fast atomic rollback to the prior bundle digest `D_prev`.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch14_promotion.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
assert "\u2014" not in ALT and "\u2014" not in CAPTION and "\u2014" not in TITLE, (
    "Metadata must not contain em dashes"
)

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in printed text block)
H = 416.0  # <= 545.0 pt ceiling; leaves 129.0 pt for caption on a 7 x 10 in page
GAP_CLEAR = 0.7  # exact edge clearance for arrow starts and tips

# Master horizontal grid (symmetric about exact midpoint CX_MID = 183.6 pt).
ML = 8.6
MR = W - ML  # 358.6
SPAN = MR - ML  # 350.0
CX_MID = W / 2.0  # 183.6

BOX_W = 68.0
GAP_W = 26.0
assert abs(4 * BOX_W + 3 * GAP_W - SPAN) < 1e-6

STAGE_X = [ML + i * (BOX_W + GAP_W) for i in range(4)]  # 8.6, 102.6, 196.6, 290.6
STAGE_CX = [x + BOX_W / 2.0 for x in STAGE_X]  # 42.6, 136.6, 230.6, 324.6
GATE_X = [STAGE_X[i] + BOX_W + GAP_W / 2.0 for i in range(3)]  # 89.6, 183.6, 277.6

HALF_W = 2 * BOX_W + GAP_W  # 162.0
LEFT_X0, LEFT_X1 = STAGE_X[0], STAGE_X[1] + BOX_W  # 8.6 .. 170.6
RIGHT_X0, RIGHT_X1 = STAGE_X[2], STAGE_X[3] + BOX_W  # 196.6 .. 358.6
LEFT_CX = (LEFT_X0 + LEFT_X1) / 2.0  # 89.6
RIGHT_CX = (RIGHT_X0 + RIGHT_X1) / 2.0  # 277.6


def filled_poly(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a closed unstroked filled polygon path."""
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    rest = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f'<path d="{head} {rest} Z" fill="{fill}" stroke="none" stroke-width="0"/>'


def stroked_poly(pts: list[tuple[float, float]], fill: str, stroke: str, sw: float) -> str:
    """Emit a closed stroked polygon path enforcing the >= 0.85 pt floor."""
    assert sw >= 0.85, f"stroke below 0.85 pt: {sw}"
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    rest = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f'<path d="{head} {rest} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def arrow_h(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.25,
    dash: str = "",
    head_len: float = 5.6,
    head_w: float = 5.0,
) -> list[str]:
    """Horizontal arrow from x1 to exact tip x2 with explicit triangular head."""
    assert sw >= 0.85, f"arrow stroke below 0.85 pt: {sw}"
    bare = abs(x2 - x1) - head_len
    assert bare >= 12.0, f"horizontal arrow bare shaft too short: {bare:.2f} pt"
    hw = head_w / 2.0
    if x2 > x1:
        bx = x2 - head_len
        sx = bx + (0.8 if not dash else 0.3)
        tri = [(bx, y - hw), (bx, y + hw), (x2, y)]
    else:
        bx = x2 + head_len
        sx = bx - (0.8 if not dash else 0.3)
        tri = [(bx, y - hw), (bx, y + hw), (x2, y)]
    return [line(x1, y, sx, y, stroke=stroke, sw=sw, dash=dash), filled_poly(tri, stroke)]


def arrow_head_down(cx: float, tip_y: float, fill: str, head_len: float = 5.8, head_w: float = 5.0) -> str:
    """Emit a downward-pointing filled triangular arrowhead terminating at tip_y."""
    hw = head_w / 2.0
    by = tip_y - head_len
    return filled_poly([(cx - hw, by), (cx + hw, by), (cx, tip_y)], fill)


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.85,
) -> list[str]:
    """Analytically clipped 45-degree diagonal vector hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.85, "hatch must maintain step >= 5.0 pt and sw >= 0.85 pt"
    out: list[str] = []
    # Diagonal projection spacing is step * sqrt(2) along axis so perpendicular distance equals step.
    axis_step = step * (2.0 ** 0.5)
    c = axis_step * 0.45
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 1.2 and abs(y2 - y1) >= 1.2:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += axis_step
    return out


def tag_pill(
    cx: float,
    cy: float,
    w: float,
    h: float,
    label: str,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.85,
    text_fill: str = INK,
    weight: str = "bold",
    size: float = 8.0,
    rx: float = 1.6,
) -> list[str]:
    """Centered bordered pill badge with vertical optical baseline alignment."""
    assert sw >= 0.85 and size >= 8.0
    return [
        rect(cx - w / 2.0, cy - h / 2.0, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx),
        text(cx, cy + size * 0.33, label, size=size, weight=weight, fill=text_fill, anchor="middle"),
    ]


def draw_header(body: list[str]) -> None:
    """Editorial top bar, title, illustrative badge, subtitle, and rule."""
    body.append(rect(ML, 5.0, SPAN, 2.0, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            ML,
            20.2,
            "Staged promotion from shadow traffic to production",
            size=9.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.extend(
        tag_pill(
            MR - 27.0,
            17.2,
            54.0,
            12.4,
            "Illustrative",
            fill=PAPER,
            stroke=GRAY_DARK,
            sw=0.85,
            text_fill=GRAY_DARK,
            weight="normal",
            size=8.0,
            rx=1.8,
        )
    )
    body.append(
        text(
            ML,
            32.0,
            "One policy bundle earns live traffic through gates; fast rollback guards every live stage",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ML, 37.8, MR, 37.8, stroke=GRAY_LIGHT, sw=0.85))


def draw_bundle_banner(body: list[str]) -> None:
    """Top policy-bundle box and full-width spanning bracket over Stages 1 to 4."""
    by, bh = 43.5, 32.0
    body.append(rect(ML, by, SPAN, bh, fill=TINT, stroke="none", sw=0))
    body.append(rect(ML + 0.5, by + 0.5, 3.8, bh - 1.0, fill=INK, stroke="none", sw=0))
    body.append(rect(ML, by, SPAN, bh, fill="none", stroke=INK, sw=1.00))
    body.append(
        text(
            ML + 10.6,
            by + 13.4,
            "Promoted unit: one policy bundle (re-qualified on every change)",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.extend(
        tag_pill(
            MR - 37.5,
            by + bh / 2.0,
            62.0,
            13.6,
            "Digest D_new",
            fill=PAPER,
            stroke=INK,
            sw=1.00,
            text_fill=INK,
            weight="bold",
            size=8.0,
            rx=1.2,
        )
    )
    body.append(
        text(
            ML + 10.6,
            by + 25.6,
            "weights + tokenizer + template + prompts + tools + canon + checks",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Spanning downward square bracket binding all four stages to D_new.
    brk_top = by + bh
    brk_mid = brk_top + 5.0
    brk_bot = brk_mid + 5.5
    body.append(line(CX_MID, brk_top, CX_MID, brk_mid, stroke=INK, sw=0.95))
    body.append(
        path(
            f"M{ML:.2f},{brk_bot:.2f} L{ML:.2f},{brk_mid:.2f} L{MR:.2f},{brk_mid:.2f} L{MR:.2f},{brk_bot:.2f}",
            stroke=INK,
            sw=0.95,
        )
    )


def draw_zone_bars(body: list[str]) -> None:
    """Pre-live vs. live-traffic exposure header brackets."""
    zy = 104.5
    # Pre-live zone (left half): lighter dark-gray bracket.
    body.append(
        text(
            LEFT_CX,
            zy - 4.2,
            "Pre-live: zero user impact",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    body.append(
        path(
            f"M{LEFT_X0:.2f},{zy - 3.6:.2f} L{LEFT_X0:.2f},{zy:.2f} "
            f"L{LEFT_X1:.2f},{zy:.2f} L{LEFT_X1:.2f},{zy - 3.6:.2f}",
            stroke=GRAY_DARK,
            sw=0.90,
        )
    )

    # Live-traffic zone (right half): heavier accent bracket + bold ink text + solid square end caps.
    body.append(
        text(
            RIGHT_CX,
            zy - 4.2,
            "Live traffic: rollback-guarded",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        path(
            f"M{RIGHT_X0:.2f},{zy - 4.2:.2f} L{RIGHT_X0:.2f},{zy:.2f} "
            f"L{RIGHT_X1:.2f},{zy:.2f} L{RIGHT_X1:.2f},{zy - 4.2:.2f}",
            stroke=ACCENT,
            sw=1.50,
        )
    )
    body.append(rect(RIGHT_X0 - 1.1, zy - 4.8, 2.2, 2.2, fill=INK, stroke="none", sw=0))
    body.append(rect(RIGHT_X1 - 1.1, zy - 4.8, 2.2, 2.2, fill=INK, stroke="none", sw=0))


def draw_shadow_self_loop(body: list[str], y_stage_top: float) -> None:
    """Dashed hold / gather-data self-loop rising above Stage 2 (Shadow traffic)."""
    x_in = STAGE_CX[1] - 16.0  # 120.6
    x_out = STAGE_CX[1] + 16.0  # 152.6
    y_start = y_stage_top - GAP_CLEAR  # 157.3
    y_top = 133.5
    r = 4.2
    head_len = 5.6
    y_shaft_end = y_start - head_len  # 151.7
    assert (y_start - (y_top + r)) >= 12.0, "self-loop rise leg below 12 pt"
    assert ((x_out - r) - (x_in + r)) >= 12.0, "self-loop top leg below 12 pt"
    assert (y_shaft_end - (y_top + r)) >= 12.0, "self-loop entry leg below 12 pt"

    d = (
        f"M{x_out:.2f},{y_start:.2f} "
        f"L{x_out:.2f},{y_top + r:.2f} "
        f"Q{x_out:.2f},{y_top:.2f} {x_out - r:.2f},{y_top:.2f} "
        f"L{x_in + r:.2f},{y_top:.2f} "
        f"Q{x_in:.2f},{y_top:.2f} {x_in:.2f},{y_top + r:.2f} "
        f"L{x_in:.2f},{y_shaft_end + 0.3:.2f}"
    )
    body.append(path(d, stroke=INK, sw=1.10, dash="3.2,2.0"))
    body.append(arrow_head_down(x_in, y_start, INK, head_len=head_len, head_w=4.8))
    body.append(
        text(
            STAGE_CX[1],
            126.8,
            "hold / gather data",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="middle",
        )
    )


def draw_stages(body: list[str], y0: float, h: float) -> None:
    """Draw the four B&W-distinct promotion stage cards."""
    band_h = 13.0
    y_band = y0 + band_h
    y_t1 = y_band + 16.8
    y_t2 = y_t1 + 10.2
    y_rule = y_t2 + 7.2
    y_b1 = y_rule + 11.4
    y_b2 = y_b1 + 9.6
    y_foot = y_b2 + 11.2

    # Stage 1: Offline qualify (plain white card, TINT top bar, 0.95 pt solid ink border).
    x1, cx1 = STAGE_X[0], STAGE_CX[0]
    body.append(rect(x1, y0, BOX_W, h, fill=PAPER, stroke=INK, sw=0.95))
    body.append(rect(x1 + 0.5, y0 + 0.5, BOX_W - 1.0, band_h - 0.5, fill=TINT, stroke="none", sw=0))
    body.append(line(x1, y_band, x1 + BOX_W, y_band, stroke=GRAY_DARK, sw=0.85))
    body.append(text(cx1, y_t1, "1. Offline", size=8.5, weight="bold", fill=INK))
    body.append(text(cx1, y_t2, "qualify", size=8.5, weight="bold", fill=INK))
    body.append(line(x1 + 10.0, y_rule, x1 + BOX_W - 10.0, y_rule, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(cx1, y_b1, "Fixture and", size=8.0, fill=INK))
    body.append(text(cx1, y_b2, "fault suite", size=8.0, fill=INK))
    body.append(text(cx1, y_foot, "No live runs", size=8.0, style="italic", fill=GRAY_DARK))

    # Stage 2: Shadow traffic (#E2E2DE shaded card, 1.10 pt ink border, [S] badge).
    x2, cx2 = STAGE_X[1], STAGE_CX[1]
    body.append(rect(x2, y0, BOX_W, h, fill=SHADE, stroke=INK, sw=1.10))
    body.append(rect(x2 + 0.55, y0 + 0.55, BOX_W - 1.1, band_h - 0.55, fill=SHADE_BAND, stroke="none", sw=0))
    body.append(line(x2, y_band, x2 + BOX_W, y_band, stroke=INK, sw=0.85))
    body.extend(tag_pill(x2 + BOX_W - 10.8, y0 + band_h / 2.0, 16.0, 10.0, "[S]", fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    body.append(text(cx2, y_t1, "2. Shadow", size=8.5, weight="bold", fill=INK))
    body.append(text(cx2, y_t2, "traffic", size=8.5, weight="bold", fill=INK))
    body.append(line(x2 + 10.0, y_rule, x2 + BOX_W - 10.0, y_rule, stroke=GRAY_DARK, sw=0.85))
    body.append(text(cx2, y_b1, "Async replay;", size=8.0, fill=INK))
    body.append(text(cx2, y_b2, "same checks", size=8.0, fill=INK))
    body.append(text(cx2, y_foot, "Zero user risk", size=8.0, style="italic", fill=INK))

    # Stage 3: Bounded canary (white card, clipped 45-deg hatched top & bottom strips, 1.35 pt border, [C] badge).
    x3, cx3 = STAGE_X[2], STAGE_CX[2]
    bot_hatch_h = 5.4
    body.append(rect(x3, y0, BOX_W, h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(x3 + 0.7, y0 + 0.7, BOX_W - 1.4, band_h - 0.7, step=5.0, stroke=INK, sw=0.85))
    body.append(line(x3, y_band, x3 + BOX_W, y_band, stroke=INK, sw=0.90))
    body.extend(
        clip_diag_hatch(x3 + 0.7, y0 + h - bot_hatch_h, BOX_W - 1.4, bot_hatch_h - 0.7, step=5.0, stroke=INK, sw=0.85)
    )
    body.append(line(x3, y0 + h - bot_hatch_h, x3 + BOX_W, y0 + h - bot_hatch_h, stroke=INK, sw=0.90))
    body.append(rect(x3, y0, BOX_W, h, fill="none", stroke=INK, sw=1.35))
    body.extend(tag_pill(x3 + BOX_W - 11.2, y0 + band_h / 2.0, 16.6, 10.0, "[C]", fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    body.append(text(cx3, y_t1, "3. Bounded", size=8.5, weight="bold", fill=INK))
    body.append(text(cx3, y_t2, "canary", size=8.5, weight="bold", fill=INK))
    body.append(line(x3 + 10.0, y_rule, x3 + BOX_W - 10.0, y_rule, stroke=GRAY_DARK, sw=0.85))
    body.append(text(cx3, y_b1, "Small slice;", size=8.0, fill=INK))
    body.append(text(cx3, y_b2, "drift watch", size=8.0, fill=INK))
    body.append(text(cx3, y_foot, "Bounded risk", size=8.0, style="italic", fill=GRAY_DARK))

    # Stage 4: Tier-0 production (inverted ACCENT fill, heavy 1.65 pt ink outer border + 0.85 pt white keyline, [P] badge).
    x4, cx4 = STAGE_X[3], STAGE_CX[3]
    inset = 2.4
    body.append(rect(x4, y0, BOX_W, h, fill=ACCENT, stroke=INK, sw=1.65))
    body.append(rect(x4 + inset, y0 + inset, BOX_W - 2 * inset, h - 2 * inset, fill="none", stroke=PAPER, sw=0.85))
    body.append(line(x4 + inset, y_band + 0.8, x4 + BOX_W - inset, y_band + 0.8, stroke=PAPER, sw=0.85))
    body.extend(tag_pill(x4 + BOX_W - 12.2, y0 + band_h / 2.0 + 0.8, 16.0, 9.6, "[P]", fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    body.append(text(cx4, y_t1, "4. Tier-0", size=8.5, weight="bold", fill=PAPER))
    body.append(text(cx4, y_t2, "production", size=8.5, weight="bold", fill=PAPER))
    body.append(line(x4 + 10.0, y_rule, x4 + BOX_W - 10.0, y_rule, stroke=PAPER, sw=0.85))
    body.append(text(cx4, y_b1, "Escalate on", size=8.0, fill=PAPER))
    body.append(text(cx4, y_b2, "failure", size=8.0, fill=PAPER))
    body.append(text(cx4, y_foot, "Live traffic", size=8.0, style="italic", fill=PAPER))


def draw_gates_and_arrows(body: list[str]) -> None:
    """Solid forward stage arrows, G diamond gates with drop stems, and gate criteria."""
    y_arrow = 207.5
    g_cy = 171.5
    rx, ry = 9.2, 9.2
    gate_specs = [
        (0, 1.25, 5.6, 5.0, ["pass"]),
        (1, 1.35, 5.6, 5.0, ["preset", "rule"]),
        (2, 1.50, 5.8, 5.2, ["window", "clean"]),
    ]

    for idx, sw, hlen, hw, lbl_lines in gate_specs:
        gx = GATE_X[idx]
        x_start = STAGE_X[idx] + BOX_W + GAP_CLEAR
        x_end = STAGE_X[idx + 1] - GAP_CLEAR
        # Forward horizontal solid arrow (18.8 - 19.0 pt bare shaft).
        body.extend(arrow_h(x_start, x_end, y_arrow, stroke=INK, sw=sw, head_len=hlen, head_w=hw))

        # Gate drop stem and junction node connecting diamond G to the transition arrow.
        body.append(line(gx, g_cy + ry, gx, y_arrow, stroke=INK, sw=0.95))
        body.append(f'<circle cx="{gx:.2f}" cy="{y_arrow:.2f}" r="2.05" fill="{INK}" stroke="none"/>')

        # Crisp diamond gate marker labeled G.
        pts = [(gx, g_cy - ry), (gx + rx, g_cy), (gx, g_cy + ry), (gx - rx, g_cy)]
        body.append(stroked_poly(pts, fill=PAPER, stroke=INK, sw=1.20))
        body.append(text(gx, g_cy + 2.7, "G", size=8.0, weight="bold", fill=INK, anchor="middle"))

        # Gate criterion stacked directly above the top diamond vertex.
        if len(lbl_lines) == 1:
            body.append(text(gx, g_cy - ry - 6.8, lbl_lines[0], size=8.0, weight="bold", fill=INK, anchor="middle"))
        else:
            body.append(text(gx, g_cy - ry - 15.8, lbl_lines[0], size=8.0, weight="bold", fill=INK, anchor="middle"))
            body.append(text(gx, g_cy - ry - 6.6, lbl_lines[1], size=8.0, weight="bold", fill=INK, anchor="middle"))


def draw_boundary_divider(body: list[str]) -> None:
    """Segmented vertical dashed divider at centerline x = 183.6 separating pre-live and live zones."""
    # Upper segment: below zone bars (104.5) to cleanly above "preset rule" top baseline (146.5 -> cap ~140.5).
    body.append(line(CX_MID, 108.0, CX_MID, 136.5, stroke=GRAY_DARK, sw=0.85, dash="2.4,2.6"))
    # Lower segment: cleanly below Gate 2 arrow (207.5) down to bottom of outcome boxes (370.0).
    body.append(line(CX_MID, 214.0, CX_MID, 370.0, stroke=GRAY_DARK, sw=0.85, dash="2.4,2.6"))


def draw_exits_and_rollback(body: list[str], y_stage_bot: float) -> None:
    """Subordinate pre-live reject path (left) and primary live rollback path to D_prev (right)."""
    y_box = y_stage_bot + 72.0  # 320.0
    box_h = 50.0
    y_start = y_stage_bot + GAP_CLEAR  # 248.7
    y_tip = y_box - GAP_CLEAR  # 319.3

    # ── Left: quiet fine-dotted reject / archive exit from Stages 1 and 2 ──────
    rej_hlen = 5.2
    rej_halo_y0, rej_halo_y1 = y_stage_bot + 21.0, y_stage_bot + 46.0  # 269.0 .. 294.0
    assert (rej_halo_y0 - y_start) >= 12.0, "reject upper shaft below 12 pt"
    assert ((y_tip - rej_hlen) - rej_halo_y1) >= 12.0, "reject lower shaft below 12 pt"

    for cx in (STAGE_CX[0], STAGE_CX[1]):
        body.append(line(cx, y_start, cx, y_tip - rej_hlen + 0.3, stroke=GRAY_DARK, sw=0.90, dash="1.4,2.4"))
        body.append(arrow_head_down(cx, y_tip, GRAY_DARK, head_len=rej_hlen, head_w=4.4))

    # Opaque PAPER knockout halo over both dotted lines.
    body.append(rect(LEFT_X0 + 8.0, rej_halo_y0, HALF_W - 16.0, rej_halo_y1 - rej_halo_y0, fill=PAPER, stroke="none", sw=0))
    body.append(text(LEFT_CX, rej_halo_y0 + 10.6, "Failed check or terms", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(LEFT_CX, rej_halo_y0 + 20.4, "no live rollback needed", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Subordinate bottom-left sink box.
    body.append(rect(LEFT_X0, y_box, HALF_W, box_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, dash="1.6,2.4"))
    body.append(text(LEFT_CX, y_box + 17.2, "Reject and archive", size=8.4, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(LEFT_CX, y_box + 29.4, "Hold out of live routing;", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(LEFT_CX, y_box + 39.6, "zero user impact", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Right: prominent thick dashed rollback arrows from Stages 3 and 4 ──────
    rb_hlen = 6.2
    rb_box_y0, rb_box_y1 = y_stage_bot + 16.5, y_stage_bot + 50.5  # 264.5 .. 298.5
    assert (rb_box_y0 - y_start) >= 12.0, "rollback upper shaft below 12 pt"
    assert ((y_tip - rb_hlen) - rb_box_y1) >= 12.0, "rollback lower shaft below 12 pt"

    for cx in (STAGE_CX[2], STAGE_CX[3]):
        body.append(line(cx, y_start, cx, y_tip - rb_hlen + 0.3, stroke=GRAY_DARK, sw=1.35, dash="4.6,2.4"))
        body.append(arrow_head_down(cx, y_tip, GRAY_DARK, head_len=rb_hlen, head_w=5.4))

    # Opaque PAPER framed knockout box carrying trigger and rollback scope semantics.
    body.append(
        rect(
            RIGHT_X0,
            rb_box_y0,
            HALF_W,
            rb_box_y1 - rb_box_y0,
            fill=PAPER,
            stroke=GRAY_DARK,
            sw=0.85,
        )
    )
    body.append(
        text(
            RIGHT_CX,
            rb_box_y0 + 10.8,
            "Rollback: regression, drift, or incident",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            RIGHT_CX,
            rb_box_y0 + 20.6,
            "revert stops new runs,",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    body.append(
        text(
            RIGHT_CX,
            rb_box_y0 + 29.6,
            "not completed effects",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # Prominent bottom-right rollback target box: Prior bundle digest D_prev.
    rail_pad = 2.2
    rail_w = 4.2
    rb_tx = RIGHT_X0 + rail_pad + rail_w + (HALF_W - rail_pad - rail_w) / 2.0
    body.append(rect(RIGHT_X0, y_box, HALF_W, box_h, fill=TINT, stroke="none", sw=0))
    body.append(
        rect(RIGHT_X0 + rail_pad, y_box + rail_pad, rail_w, box_h - 2 * rail_pad, fill=GRAY_DARK, stroke="none", sw=0)
    )
    body.append(rect(RIGHT_X0, y_box, HALF_W, box_h, fill="none", stroke=INK, sw=1.45, dash="4.4,2.4"))
    body.append(
        text(
            rb_tx,
            y_box + 17.2,
            "Prior bundle digest D_prev",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            rb_tx,
            y_box + 29.4,
            "Fast revert + spill to hosted tier",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            rb_tx,
            y_box + 39.6,
            "Atomic rollback of whole bundle",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )


def draw_legend_and_footer(body: list[str]) -> None:
    """Single-row monochrome-safe legend and concise source/scope footer."""
    body.append(line(ML, 379.5, MR, 379.5, stroke=GRAY_LIGHT, sw=0.85))
    ly = 392.2
    lbl_y = ly + 2.6

    # 1. Promote (solid forward arrow, 12.6 pt bare shaft).
    lx = ML
    body.extend(arrow_h(lx, lx + 17.6, ly, stroke=INK, sw=1.30, head_len=5.0, head_w=4.2))
    body.append(text(lx + 21.2, lbl_y, "Promote", size=8.0, fill=INK, anchor="start"))

    # 2. Gate (diamond marker).
    lx = 86.0
    gx, gr = lx + 5.2, 5.2
    g_pts = [(gx, ly - gr), (gx + gr, ly), (gx, ly + gr), (gx - gr, ly)]
    body.append(stroked_poly(g_pts, fill=PAPER, stroke=INK, sw=1.10))
    body.append(text(lx + 14.0, lbl_y, "Gate", size=8.0, fill=INK, anchor="start"))

    # 3. Hold loop (dashed ink arrow, 12.6 pt bare shaft).
    lx = 143.5
    body.extend(arrow_h(lx, lx + 17.6, ly, stroke=INK, sw=1.10, dash="3.0,1.9", head_len=5.0, head_w=4.2))
    body.append(text(lx + 21.2, lbl_y, "Hold loop", size=8.0, fill=INK, anchor="start"))

    # 4. Rollback (thick dashed dark-gray arrow, 12.8 pt bare shaft).
    lx = 231.0
    body.extend(arrow_h(lx, lx + 18.0, ly, stroke=GRAY_DARK, sw=1.35, dash="4.4,2.2", head_len=5.2, head_w=4.6))
    body.append(text(lx + 21.6, lbl_y, "Rollback", size=8.0, fill=INK, anchor="start"))

    # 5. Reject (fine dotted dark-gray arrow, 12.8 pt bare shaft).
    lx = 316.5
    body.extend(arrow_h(lx, lx + 17.6, ly, stroke=GRAY_DARK, sw=0.90, dash="1.4,2.2", head_len=4.8, head_w=4.0))
    body.append(text(lx + 21.2, lbl_y, "Reject", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            ML,
            407.8,
            "Illustrative conceptual flow. Policy bundle also pins retrieval config, routing, and budgets.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )


def draw() -> str:
    """Assemble the full SVG source string for Figure 14-5."""
    body: list[str] = [rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0)]
    y_stage_top = 158.0
    stage_h = 90.0
    draw_header(body)
    draw_bundle_banner(body)
    draw_zone_bars(body)
    draw_boundary_divider(body)
    draw_shadow_self_loop(body, y_stage_top)
    draw_stages(body, y_stage_top, stage_h)
    draw_gates_and_arrows(body)
    draw_exits_and_rollback(body, y_stage_top + stage_h)
    draw_legend_and_footer(body)
    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "SVG output must not contain em dashes"
    return out


def main() -> int:
    """Generate .src.svg, outlined .svg, print .pdf, and .spec.md for Figure 14-5."""
    dest = FIGURES / "ch14" / "fig-14-5-shadow-canary-promotion"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            alt=ALT,
            caption=CAPTION,
            width=W,
            height=H,
            width_in=W / PT_PER_IN,
            height_in=H / PT_PER_IN,
            headroom=545.0 - H,
        ),
        encoding="utf-8",
    )
    print(f"ch14_promotion: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
