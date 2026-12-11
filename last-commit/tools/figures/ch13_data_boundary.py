#!/usr/bin/env python3
"""Draw Figure 13-6: Trust-boundary workflow for compiling a private table inside a firewall.

Chapter 13 trust-boundary architecture diagram (Section 13.10.2, s10-data-that-cannot-move.md)
built using tools/figures/theme.py:
- Two side-by-side zones separated by a distinct vertical double-dashed trust-boundary wall
  (two parallel 1.60 pt dashed INK rules spanning the full diagram height with an opaque white
  seam channel, topped by a double-bordered horizontal header pill reading
  "Owner firewall: trust boundary"):
  - Left zone ("Inside owner boundary", hatched restricted zone): opaque TINT base overlaid
    with pure-vector 45-degree diagonal GRAY_LIGHT hatching (step = 6.5 pt, sw = 0.85 pt,
    analytically clipped to the rounded frame; zero <pattern> rasterization), 1.25 pt solid
    INK frame, and an inverted white-on-INK header bar bearing a pure-vector padlock icon.
    Shows Raw private table (with inverted "Stays inside" badge and a dashed blocked-egress
    stub terminating on a perpendicular stop bar and sealed X emblem at the wall), feeding
    Split before fitting, which forks strictly BEFORE compilation into:
    (a) training branch: Training split -> 1. Compile (fit-only) -> 2. Inspect artifact;
    (b) isolated lower evaluation lane separated by a dashed divider ("Isolated: never
        connected to step 1"): direct unbroken rail down the left edge into Untouched real
        held-out split (with "Sealed" badge, zero path to step 1) -> 4. Score on real rows
        -> double-bordered Promote or HOLD gate decision box.
  - Right zone ("Outside boundary", external builder): clean unshaded opaque PAPER fill with
    a 1.15 pt dashed GRAY_DARK border and matching dashed header bar. Opposite the raw table
    and split gate sits a dashed TINT panel ("No raw-row access") listing the three artifacts
    that never cross the wall, aligned above step 3 ("Sample and train candidate"), which
    contains two sub-steps (Sample synthetic rows, Train candidate model) connected by a
    solid downward arrow.
- Two explicit gated portal crossings breach the double-dashed wall between solid INK lintel
  bars, paired with opaque PAPER bordered knockout banners and directional badge icons:
  - Upper exit (ACCENT 1.60 pt solid arrow): "Compact compiled program (no raw rows, approved)"
    from step 2 into step 3.
  - Lower return (INK 1.50 pt solid arrow): "Trained candidate model (approved return)" from
    step 3 directly back into step 4.
- Single-row monochrome-safe legend matching the four encodings and a bordered two-line scope
  note clarifying that the workflow applies to tabular schemas only and is not formal
  differential privacy without a separate mechanism.

Architectural diagram (Data: none; zero byte counts, scores, or ledger IDs inside artwork).
Complies with Amazon KDP paperback print rules: 367.2 pt width (5.10 in text block),
526.0 pt height (<= 545.0 pt), pure vector, zero rasters, Linux Biolinum O >= 8.0 pt
everywhere, every non-zero stroke >= 0.85 pt (> 0.80 pt > KDP 0.75 pt floor), zero em dashes
in visible text or SVG source, bare arrow shafts >= 12.0 pt stopping 0.70 pt clear of box
edges, and redundant non-color encodings for black-ink print.
"""

from __future__ import annotations

import math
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

WIDTH_PT = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
HEIGHT_PT = 526.0  # fits one 7 x 10 in KDP page with caption (<= 545.0 pt)

EDGE_GAP = 0.70  # arrows start and stop 0.70 pt clear of box edges
HEAD_LEN = 5.60  # filled triangular arrowhead length
HEAD_HALF_W = 2.95  # filled triangular arrowhead half-width
SHAFT_TUCK = 0.85  # overlap shaft inside triangle base to prevent anti-alias seam
MIN_STROKE_PT = 0.80

TITLE = "Trust-boundary workflow for compiling a private table inside a firewall"
SUBTITLE = "Split real data before fitting; keep raw rows inside and score returned models there"

CAPTION = (
    "Figure 13-6. Trust-boundary workflow for compiling a private table inside a firewall "
    "and scoring returned models on real held-out rows."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (also reused as SVG <desc>).
ALT = (
    "A two-zone trust-boundary architecture diagram split vertically by a thick double-dashed "
    "wall topped by a double-bordered horizontal pill labeled Owner firewall: trust boundary. "
    "The left zone, framed in solid black over a light gray tint filled with diagonal hatching "
    "and titled Inside owner boundary, restricted zone, raw rows stay, holds a box labeled "
    "Raw private table with a dark Stays inside badge. A dashed arrow to the right of Raw "
    "private table stops at a vertical bar and circular cross mark on the boundary wall, "
    "facing a shaded dashed box on the outside labeled No raw-row access listing Raw private "
    "table, Training split, and Held-out real split. Below Raw private table, a solid arrow "
    "points down to a rounded gate labeled Split before fitting, which forks strictly before "
    "compilation. The training branch goes down into Training split, then to step 1, Compile "
    "(fit-only), covering schema, fitted summaries, and checks, and rightward to step 2, "
    "Inspect artifact, covering the invariant gate and zero raw rows. From step 2, an "
    "approved solid accent arrow passes rightward through a gated opening in the double-dashed "
    "wall beneath a bordered white banner labeled Compact compiled program (no raw rows, "
    "approved). The right zone, unshaded white inside a dashed gray border and titled Outside "
    "boundary, external builder, routes that artifact down into step 3, Sample and train "
    "candidate, which stacks two sub-steps, Sample synthetic rows from compiled program and "
    "Train candidate model outside owner firewall, noting it uses the compiled artifact only. "
    "From step 3, a solid black arrow returns leftward through a lower gated opening in the "
    "double-dashed wall above a bordered white banner labeled Trained candidate model "
    "(approved return). Inside the lower part of the left zone, separated beneath steps 1 and "
    "2 by a dashed horizontal divider labeled Isolated: never connected to step 1, an unbroken "
    "solid arrow drops straight down the far-left edge from Split before fitting into a wide "
    "box labeled Untouched real held-out split with a Sealed badge, stating real rows are "
    "never exposed to step 1. That held-out split feeds down into step 4, Score on real rows "
    "(TSTR vs. baseline), where it meets the returning trained candidate model and sends a "
    "solid leftward arrow into a double-bordered decision box labeled Promote or HOLD, gate "
    "decision inside boundary. Beneath the zones, a single-row legend decodes four print-safe "
    "styles for restricted zone, trust boundary, approved crossing, and blocked egress. A "
    "bordered scope note at the bottom states: Tabular schema workflow only. Keeping raw rows "
    "inside is not formal differential privacy without a separate mechanism."
)

SPEC = """# Figure 13-6: {title}

- **Figure ID:** fig-13-6 (`figures/ch13/fig-13-6-data-that-cannot-move.svg`)
- **Title:** {title}
- **Kind:** trust-boundary architecture diagram (two-zone workflow split by a double-dashed vertical boundary wall with diagonal vector hatching, gated artifact crossings, and all horizontal sentence-case labels at least 8.0 pt; exhibit: *data that cannot move*; `docs/04-format.md`, Figures)
- **Section:** 13.10.2 (Compiling a Table Into a Small Program, `s10-data-that-cannot-move.md`)
- **Purpose:** show that raw tabular data is split *before* compilation (fieldbook EX05), neither raw split crosses the owner firewall, only inspected artifacts traverse gated openings in the wall, and the returned candidate model is scored inside on untouched real rows
- **Data:** none (general vendor-neutral architectural diagram conceptually modeled on `R-DP-04` and fieldbook `EX05`; zero byte counts, scores, or ledger IDs inside the artwork)
- **Elements:** opaque white backdrop at full 5.10 in (367.2 pt) text width by 526.0 pt height; header with bold 10.0 pt title, 8.0 pt subtitle, and full-width 0.90 pt black horizontal rule; double-bordered horizontal pill reading `Owner firewall: trust boundary` capping a vertical double-dashed wall (two parallel 1.60 pt dashed black rules at 4.6 pt center spacing inside a white seam channel). Two flanking 401.5 pt tall rounded zone frames: (1) left zone `Inside owner boundary` (222.0 pt wide, solid 1.25 pt black frame over opaque light-gray tint overlaid with analytically clipped 45-degree diagonal pure-vector light-gray hatching at 6.5 pt step and 0.85 pt stroke, inverted black header bar with pure-vector padlock icon), holding `Raw private table` (inverted `Stays inside` badge plus a dashed blocked-egress stub stopping at a perpendicular bar and circular black `X` emblem on the wall), `Split before fitting` rounded gate pill forking before compilation into `Training split`, step `1` `Compile (fit-only)` (inverted accent badge, accent solid frame; schema, fitted summaries, checks), and step `2` `Inspect artifact` (inverted accent badge, accent solid frame; invariant gate, zero raw rows); beneath a dashed horizontal divider labeled `Isolated: never connected to step 1`, an unbroken far-left solid vertical arrow leads directly from `Split before fitting` into `Untouched real held-out split` (`Sealed` badge, `Real rows never exposed to step 1`), feeding step `4` `Score on real rows` (`TSTR vs. baseline`) and leftward into a double-bordered `Promote or HOLD` decision box; (2) right zone `Outside boundary` (`External builder`, 122.8 pt wide, unshaded white fill inside a 1.15 pt dashed dark-gray border with matching dashed header bar), holding a flush-aligned dashed tint `No raw-row access` card listing the three blocked items (`Raw private table`, `Training split`, `Held-out real split`) above step `3` `Sample and train candidate` (inverted black badge, containing two stacked tint sub-boxes `Sample synthetic rows from compiled program` and `Train candidate model outside owner firewall` plus `Uses compiled artifact only`). Two gated portal openings framed by solid black lintel bars cross the double-dashed wall with unobstructed solid arrows, inline direction arrowheads, and opaque white bordered knockout banners centered on the wall: rightward 1.60 pt accent arrow beneath `Compact compiled program (no raw rows, approved)` from step 2 to step 3, and leftward 1.50 pt black arrow above `Trained candidate model (approved return)` from step 3 to step 4. Below a light-gray divider sit a single-row monochrome-safe legend (`Restricted zone`, `Trust boundary`, `Approved crossing`, `Blocked egress`) and a 0.85 pt dark-gray bordered scope note reading `Scope note: Tabular schema workflow only. Keeping raw rows inside is not formal differential privacy without a separate mechanism.`
- **The one thing to see:** The real table splits *before* compilation, raw rows remain inside the hatched owner boundary, and the compiled artifact is judged strictly by scoring the returned model inside on untouched real rows.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_data_boundary.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector triangle with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_head(tx: float, ty: float, direction: str, fill: str, length: float = HEAD_LEN, half_w: float = HEAD_HALF_W) -> str:
    """Draw a filled triangular arrowhead whose tip sits at (tx, ty)."""
    if direction == "right":
        pts = [(tx - length, ty - half_w), (tx - length, ty + half_w), (tx, ty)]
    elif direction == "left":
        pts = [(tx + length, ty - half_w), (tx + length, ty + half_w), (tx, ty)]
    elif direction == "down":
        pts = [(tx - half_w, ty - length), (tx + half_w, ty - length), (tx, ty)]
    elif direction == "up":
        pts = [(tx - half_w, ty + length), (tx + half_w, ty + length), (tx, ty)]
    else:
        raise ValueError(f"unknown direction: {direction!r}")
    return filled_triangle(pts, fill)


def straight_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.15,
    halo: bool = False,
    halo_pad: float = 3.8,
) -> list[str]:
    """Emit an axis-aligned arrow from (x1, y1) to tip (x2, y2), asserting bare shaft >= 12.0 pt."""
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    bare = dist - HEAD_LEN
    assert bare >= 12.0, f"bare arrow shaft too short: {bare:.2f} pt for ({x1},{y1})->({x2},{y2})"
    out: list[str] = []
    if abs(dx) >= abs(dy):
        direction = "right" if dx > 0 else "left"
        sign = 1.0 if dx > 0 else -1.0
        sx2 = x2 - sign * (HEAD_LEN - SHAFT_TUCK)
        if halo:
            hx = min(x1, x2)
            out.append(rect(hx, y1 - halo_pad / 2.0, abs(dx), halo_pad, fill=PAPER, stroke="none", sw=0))
        out.append(line(x1, y1, sx2, y2, stroke=stroke, sw=sw))
    else:
        direction = "down" if dy > 0 else "up"
        sign = 1.0 if dy > 0 else -1.0
        sy2 = y2 - sign * (HEAD_LEN - SHAFT_TUCK)
        if halo:
            hy = min(y1, y2)
            out.append(rect(x1 - halo_pad / 2.0, hy, halo_pad, abs(dy), fill=PAPER, stroke="none", sw=0))
        out.append(line(x1, y1, x2, sy2, stroke=stroke, sw=sw))
    out.append(arrow_head(x2, y2, direction, stroke))
    return out


def ortho_arrow(
    pts: list[tuple[float, float]],
    stroke: str = INK,
    sw: float = 1.25,
    halo_segments: set[int] | None = None,
    halo_w: float = 4.4,
) -> list[str]:
    """Emit a crisp orthogonal polyline arrow terminating at pts[-1], asserting each leg >= 12.0 pt."""
    assert len(pts) >= 2
    halo_segments = halo_segments or set()
    out: list[str] = []
    for idx in range(len(pts) - 1):
        ax, ay = pts[idx]
        bx, by = pts[idx + 1]
        seg_len = math.hypot(bx - ax, by - ay)
        is_last = idx == len(pts) - 2
        bare = seg_len - (HEAD_LEN if is_last else 0.0)
        assert bare >= 12.0, f"ortho leg {idx} bare length too short: {bare:.2f} pt"
        if idx in halo_segments:
            ext_a = 0.0 if idx == 0 else halo_w / 2.0
            ext_b = 0.0 if is_last else halo_w / 2.0
            if abs(bx - ax) >= abs(by - ay):
                if bx >= ax:
                    x0, x1 = ax - ext_a, bx + ext_b
                else:
                    x0, x1 = bx - ext_b, ax + ext_a
                out.append(rect(x0, ay - halo_w / 2.0, x1 - x0, halo_w, fill=PAPER, stroke="none", sw=0))
            else:
                if by >= ay:
                    y0, y1 = ay - ext_a, by + ext_b
                else:
                    y0, y1 = by - ext_b, ay + ext_a
                out.append(rect(ax - halo_w / 2.0, y0, halo_w, y1 - y0, fill=PAPER, stroke="none", sw=0))
    px, py = pts[-2]
    tx, ty = pts[-1]
    dx, dy = tx - px, ty - py
    if abs(dx) >= abs(dy):
        direction = "right" if dx > 0 else "left"
        end_pt = (tx - (1.0 if dx > 0 else -1.0) * (HEAD_LEN - SHAFT_TUCK), ty)
    else:
        direction = "down" if dy > 0 else "up"
        end_pt = (tx, ty - (1.0 if dy > 0 else -1.0) * (HEAD_LEN - SHAFT_TUCK))
    draw_pts = pts[:-1] + [end_pt]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in draw_pts)
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="miter"/>')
    out.append(arrow_head(tx, ty, direction, stroke))
    return out


def _clip_line_to_rounded_rect(
    u1: float,
    u2: float,
    c: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float] | None:
    """Trim parameter interval [u1, u2] on y = c - x to stay inside rounded rect [0, w] x [0, h]."""
    if r <= 0.0:
        return (u1, u2) if u2 > u1 else None
    corners = [
        (r, r, True, True),
        (w - r, r, False, True),
        (r, h - r, True, False),
        (w - r, h - r, False, False),
    ]
    lo, hi = u1, u2
    r2 = r * r
    for cx, cy, is_left, is_top in corners:
        sx_lo, sx_hi = (0.0, r) if is_left else (w - r, w)
        sy_lo, sy_hi = (0.0, r) if is_top else (h - r, h)
        qx_lo = max(lo, sx_lo, c - sy_hi)
        qx_hi = min(hi, sx_hi, c - sy_lo)
        if qx_hi <= qx_lo:
            continue
        d = c - cy
        a = 2.0
        b = -2.0 * (cx + d)
        k = cx * cx + d * d - r2
        disc = b * b - 4.0 * a * k
        if disc <= 0.0:
            if qx_lo <= lo + 1e-9:
                lo = qx_hi
            elif qx_hi >= hi - 1e-9:
                hi = qx_lo
            else:
                return None
        else:
            root = math.sqrt(disc)
            in_lo = max(qx_lo, (-b - root) / (2.0 * a))
            in_hi = min(qx_hi, (-b + root) / (2.0 * a))
            if in_hi <= in_lo:
                if qx_lo <= lo + 1e-9:
                    lo = qx_hi
                elif qx_hi >= hi - 1e-9:
                    hi = qx_lo
                else:
                    return None
            else:
                if qx_lo <= lo + 1e-9:
                    lo = max(lo, in_lo)
                if qx_hi >= hi - 1e-9:
                    hi = min(hi, in_hi)
        if hi <= lo:
            return None
    return (lo, hi)


def rounded_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    rx: float = 0.0,
    step: float = 6.5,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
    inset: float = 0.75,
    min_len: float = 1.2,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal pure-vector hatch lines inside a rounded rect."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= MIN_STROKE_PT, f"hatch stroke below {MIN_STROKE_PT} pt: {sw}"
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    ir = max(0.0, rx - inset)
    if iw <= 0.5 or ih <= 0.5:
        return []
    out: list[str] = []
    c = step * 0.5
    while c < iw + ih:
        clipped = _clip_line_to_rounded_rect(max(0.0, c - ih), min(iw, c), c, iw, ih, ir)
        if clipped is not None:
            a_u, b_u = clipped
            x1, y1 = ix + a_u, iy + (c - a_u)
            x2, y2 = ix + b_u, iy + (c - b_u)
            if math.hypot(x2 - x1, y2 - y1) >= min_len:
                out.append(line(x1, y1, x2, y2, stroke=stroke, sw=sw))
        c += step
    return out


def step_badge(x: float, y: float, num: str, fill: str = ACCENT) -> list[str]:
    """Draw a square inverted monochrome-safe numeral badge (1 through 4)."""
    w, h = 13.5, 13.0
    return [
        rect(x, y, w, h, fill=fill, stroke=INK, sw=0.85, rx=2.0),
        text(x + w / 2.0, y + 9.2, num, size=8.0, weight="bold", fill=PAPER, anchor="middle"),
    ]


def padlock_icon(x: float, y: float, color: str = PAPER, cutout: str = INK) -> list[str]:
    """Draw a crisp pure-vector closed padlock anchored at top-left (x, y), size ~9.4 x 11.4 pt."""
    cx = x + 4.7
    shackle = f"M{cx - 2.5:.2f},{y + 5.2:.2f} L{cx - 2.5:.2f},{y + 3.1:.2f} A2.5,2.5 0 0 1 {cx + 2.5:.2f},{y + 3.1:.2f} L{cx + 2.5:.2f},{y + 5.2:.2f}"
    return [
        path(shackle, stroke=color, sw=1.25, fill="none"),
        rect(x, y + 4.9, 9.4, 6.4, fill=color, stroke="none", sw=0, rx=1.3),
        f'<circle cx="{cx:.2f}" cy="{y + 7.7:.2f}" r="1.15" fill="{cutout}" stroke="none"/>',
        rect(cx - 0.55, y + 8.1, 1.1, 1.9, fill=cutout, stroke="none", sw=0),
    ]


def cross_mark(cx: float, cy: float, half: float, stroke: str = INK, sw: float = 1.25) -> list[str]:
    """Draw a crisp pure-vector X mark centered at (cx, cy)."""
    return [
        f'<line x1="{cx - half:.2f}" y1="{cy - half:.2f}" x2="{cx + half:.2f}" y2="{cy + half:.2f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>',
        f'<line x1="{cx - half:.2f}" y1="{cy + half:.2f}" x2="{cx + half:.2f}" y2="{cy - half:.2f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>',
    ]


def dir_badge(x: float, y: float, direction: str, fill: str) -> list[str]:
    """Draw a compact inverted rounded badge with a crisp pure-vector horizontal arrow inside."""
    w, h = 13.5, 13.0
    cy = y + h / 2.0
    out = [rect(x, y, w, h, fill=fill, stroke=INK, sw=0.85, rx=2.0)]
    if direction == "right":
        out.append(line(x + 2.7, cy, x + 7.4, cy, stroke=PAPER, sw=1.35))
        out.append(arrow_head(x + 11.1, cy, "right", PAPER, length=4.2, half_w=2.45))
    else:
        out.append(line(x + 10.8, cy, x + 6.1, cy, stroke=PAPER, sw=1.35))
        out.append(arrow_head(x + 2.4, cy, "left", PAPER, length=4.2, half_w=2.45))
    return out


def wall_portal(wall_x1: float, wall_x2: float, y_mid: float, gap_h: float = 8.4) -> list[str]:
    """Open a clean white gated doorway across the double-dashed wall, framed by INK lintel bars."""
    wx_l = wall_x1 - 2.6
    wx_r = wall_x2 + 2.6
    half = gap_h / 2.0
    return [
        rect(wx_l - 0.8, y_mid - half, (wx_r - wx_l) + 1.6, gap_h, fill=PAPER, stroke="none", sw=0),
        line(wx_l, y_mid - half, wx_r, y_mid - half, stroke=INK, sw=1.15),
        line(wx_l, y_mid + half, wx_r, y_mid + half, stroke=INK, sw=1.15),
    ]


def draw() -> str:
    W = WIDTH_PT
    H = HEIGHT_PT
    mx = 4.0
    right = W - mx  # 363.2 pt
    cw = right - mx  # 359.2 pt

    # Horizontal zone and firewall geometry
    lz_x, lz_w = mx, 222.0  # left restricted zone: 4.0 .. 226.0
    lz_r = lz_x + lz_w
    wall_x1, wall_x2 = 230.9, 235.5  # double-dashed trust-boundary wall (4.6 pt center spacing)
    wall_cx = (wall_x1 + wall_x2) / 2.0  # 233.2
    rz_x = 240.4  # right external zone: 240.4 .. 363.2
    rz_w = right - rz_x  # 122.8 pt

    # Vertical span of zones and wall
    zone_y = 58.0
    zone_bot = 459.5
    zone_h = zone_bot - zone_y  # 401.5 pt
    wall_top = 53.0
    wall_bot = 464.0

    # Opaque PAPER backdrop (required for KDP print safety; zero stroke).
    body: list[str] = [rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 14.2, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 25.4, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 32.0, right, 32.0, stroke=INK, sw=0.90))

    # ── Left zone: Inside owner boundary (hatched restricted zone) ───────────
    body.append(rect(lz_x, zone_y, lz_w, zone_h, fill=TINT, stroke="none", sw=0, rx=5.0))
    body.extend(
        rounded_diag_hatch(
            lz_x,
            zone_y,
            lz_w,
            zone_h,
            rx=5.0,
            step=6.5,
            stroke=GRAY_LIGHT,
            sw=0.85,
            inset=0.85,
        )
    )
    body.append(rect(lz_x, zone_y, lz_w, zone_h, fill="none", stroke=INK, sw=1.25, rx=5.0))

    # Left zone inverted header strip
    lh_x, lh_y, lh_w, lh_h = 12.0, 63.5, 204.0, 24.0
    body.append(rect(lh_x, lh_y, lh_w, lh_h, fill=INK, stroke=INK, sw=0.90, rx=3.0))
    body.extend(padlock_icon(lh_x + 7.5, lh_y + 6.1, color=PAPER, cutout=INK))
    body.append(text(lh_x + 22.5, lh_y + 10.6, "Inside owner boundary", size=8.3, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(lh_x + 22.5, lh_y + 20.0, "Restricted zone: raw rows stay", size=8.0, fill=TINT, anchor="start"))

    # ── Right zone: Outside boundary (clean unshaded paper) ──────────────────
    body.append(rect(rz_x, zone_y, rz_w, zone_h, fill=PAPER, stroke=GRAY_DARK, sw=1.15, rx=5.0, dash="5.0,3.0"))

    # Right zone dashed header strip
    rh_x, rh_y, rh_w, rh_h = 246.0, 63.5, 109.2, 24.0
    rcx = rh_x + rh_w / 2.0  # 300.6
    body.append(rect(rh_x, rh_y, rh_w, rh_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=3.0, dash="3.8,2.2"))
    body.append(text(rcx, rh_y + 10.6, "Outside boundary", size=8.3, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rcx, rh_y + 20.0, "External builder", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Vertical double-dashed trust-boundary wall ───────────────────────────
    body.append(rect(lz_r + 1.0, wall_top, (rz_x - lz_r) - 2.0, wall_bot - wall_top, fill=PAPER, stroke="none", sw=0))
    body.append(line(wall_x1, wall_top, wall_x1, wall_bot, stroke=INK, sw=1.60, dash="6.0,3.0"))
    body.append(line(wall_x2, wall_top, wall_x2, wall_bot, stroke=INK, sw=1.60, dash="6.0,3.0"))
    # Bottom anchor cap matching the architectural section-wall projection
    body.append(line(wall_x1 - 2.5, wall_bot, wall_x2 + 2.5, wall_bot, stroke=INK, sw=1.25))

    # Top double-bordered horizontal firewall cap pill (sentence case)
    fp_w, fp_h = 136.0, 15.8
    fp_x = wall_cx - fp_w / 2.0  # 165.2 .. 301.2
    fp_y = 37.2
    body.append(rect(fp_x, fp_y, fp_w, fp_h, fill=PAPER, stroke=INK, sw=1.25, rx=3.0))
    body.append(
        rect(fp_x + 2.2, fp_y + 2.2, fp_w - 4.4, fp_h - 4.4, fill="none", stroke=GRAY_DARK, sw=0.85, rx=1.4, dash="3.6,2.0")
    )
    body.append(text(wall_cx, fp_y + 10.6, "Owner firewall: trust boundary", size=8.1, weight="bold", fill=INK, anchor="middle"))

    # ── Row 1: Raw private table + blocked egress vs. No raw-row access ──────
    raw_x, raw_y, raw_w, raw_h = 12.0, 93.5, 196.0, 33.0  # right edge 208.0
    raw_cy = raw_y + raw_h / 2.0  # 110.0
    body.append(rect(raw_x, raw_y, raw_w, raw_h, fill=PAPER, stroke=INK, sw=1.35, rx=3.5))
    body.append(text(raw_x + 8.0, raw_y + 13.8, "Raw private table", size=8.5, weight="bold", fill=INK, anchor="start"))
    # Inverted monochrome "Stays inside" badge
    sb_w, sb_h = 54.0, 13.0
    sb_x, sb_y = raw_x + raw_w - sb_w - 7.0, raw_y + 4.8
    body.append(rect(sb_x, sb_y, sb_w, sb_h, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(sb_x + sb_w / 2.0, sb_y + 9.2, "Stays inside", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(raw_x + 8.0, raw_y + 25.8, "Source table with sensitive records", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # Dashed blocked-egress stub stopping cleanly at a perpendicular bar ahead of the circular X emblem
    stub_x1 = raw_x + raw_w + EDGE_GAP  # 208.7
    stub_x2 = 223.8  # bare dashed stub length = 15.1 pt (>= 12.0 pt)
    assert stub_x2 - stub_x1 >= 12.0
    body.append(rect(stub_x1, raw_cy - 6.8, (wall_cx - stub_x1), 13.6, fill=PAPER, stroke="none", sw=0))
    body.append(line(stub_x1, raw_cy, stub_x2, raw_cy, stroke=GRAY_DARK, sw=1.25, dash="3.0,2.0"))
    body.append(line(stub_x2, raw_cy - 5.6, stub_x2, raw_cy + 5.6, stroke=INK, sw=1.40))
    # Opaque knockout ring + solid black disc with white X directly on the wall seam
    body.append(f'<circle cx="{wall_cx:.2f}" cy="{raw_cy:.2f}" r="7.5" fill="{PAPER}" stroke="none"/>')
    body.append(f'<circle cx="{wall_cx:.2f}" cy="{raw_cy:.2f}" r="6.2" fill="{INK}" stroke="none"/>')
    body.extend(cross_mark(wall_cx, raw_cy, half=2.8, stroke=PAPER, sw=1.35))

    # Opposite card in right zone: flush top (93.5) with Raw private table, flush bottom (166.5) with Split gate
    nr_x, nr_y, nr_w, nr_h = rh_x, 93.5, rh_w, 73.0
    body.append(rect(nr_x, nr_y, nr_w, nr_h, fill=TINT, stroke=GRAY_DARK, sw=0.95, rx=3.5, dash="2.4,2.2"))
    body.append(text(rcx, nr_y + 13.6, "No raw-row access", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(line(nr_x + 7.5, nr_y + 19.2, nr_x + nr_w - 7.5, nr_y + 19.2, stroke=GRAY_DARK, sw=0.85, dash="2.2,2.0"))
    body.append(text(nr_x + 8.5, nr_y + 30.8, "Never crosses wall:", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    for idx, item in enumerate(["Raw private table", "Training split", "Held-out real split"]):
        iy = nr_y + 42.6 + idx * 11.4
        body.extend(cross_mark(nr_x + 11.2, iy - 2.6, half=2.3, stroke=INK, sw=1.15))
        body.append(text(nr_x + 17.5, iy, item, size=8.0, fill=INK, anchor="start"))

    # ── Row 2: Split before fitting gate ─────────────────────────────────────
    sp_x, sp_y, sp_w, sp_h = 39.0, 146.0, 144.0, 20.5  # center x = 111.0
    sp_cx = sp_x + sp_w / 2.0  # 111.0
    sp_cy = sp_y + sp_h / 2.0  # 156.25
    body.extend(straight_arrow(sp_cx, raw_y + raw_h + EDGE_GAP, sp_cx, sp_y - EDGE_GAP, stroke=INK, sw=1.20, halo=True))
    body.append(rect(sp_x, sp_y, sp_w, sp_h, fill=PAPER, stroke=INK, sw=1.35, rx=10.2))
    body.append(text(sp_cx, sp_y + 13.2, "Split before fitting", size=8.4, weight="bold", fill=INK, anchor="middle"))

    # ── Upper inside branch: Training split -> 1. Compile -> 2. Inspect ──────
    c1_x, c1_w = 32.0, 83.0  # 32.0 .. 115.0 (center 73.5)
    c1_cx = c1_x + c1_w / 2.0  # 73.5
    c2_x, c2_w = 135.0, 81.0  # 135.0 .. 216.0 (center 175.5)
    c2_cx = c2_x + c2_w / 2.0  # 175.5

    # Training split box aligned straight above Step 1
    tr_y, tr_h = 186.0, 21.5
    body.extend(straight_arrow(c1_cx, sp_y + sp_h + EDGE_GAP, c1_cx, tr_y - EDGE_GAP, stroke=INK, sw=1.15, halo=True))
    body.append(rect(c1_x, tr_y, c1_w, tr_h, fill=PAPER, stroke=GRAY_DARK, sw=1.10, rx=3.0))
    body.append(text(c1_cx, tr_y + 13.6, "Training split", size=8.2, weight="bold", fill=INK, anchor="middle"))

    # Step 1: Compile (fit-only)
    st_y, st_h = 227.0, 52.0  # bottom 279.0
    st_cy = st_y + st_h / 2.0  # 253.0
    body.extend(straight_arrow(c1_cx, tr_y + tr_h + EDGE_GAP, c1_cx, st_y - EDGE_GAP, stroke=INK, sw=1.15, halo=True))
    body.append(rect(c1_x, st_y, c1_w, st_h, fill=PAPER, stroke=ACCENT, sw=1.30, rx=3.5))
    body.extend(step_badge(c1_x + 6.0, st_y + 5.6, "1", fill=ACCENT))
    body.append(text(c1_x + 23.0, st_y + 14.3, "Compile", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(c1_x + 23.0, st_y + 23.4, "(fit-only)", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(c1_x + 6.0, st_y + 28.5, c1_x + c1_w - 6.0, st_y + 28.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c1_x + 6.0, st_y + 38.2, "Schema, fitted", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(c1_x + 6.0, st_y + 47.4, "summaries, checks", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Arrow Step 1 -> Step 2
    body.extend(straight_arrow(c1_x + c1_w + EDGE_GAP, st_cy, c2_x - EDGE_GAP, st_cy, stroke=INK, sw=1.15, halo=True))

    # Step 2: Inspect artifact
    body.append(rect(c2_x, st_y, c2_w, st_h, fill=PAPER, stroke=ACCENT, sw=1.30, rx=3.5))
    body.extend(step_badge(c2_x + 6.0, st_y + 5.6, "2", fill=ACCENT))
    body.append(text(c2_x + 23.0, st_y + 14.3, "Inspect", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(c2_x + 23.0, st_y + 23.4, "artifact", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(line(c2_x + 6.0, st_y + 28.5, c2_x + c2_w - 6.0, st_y + 28.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c2_x + 6.0, st_y + 38.2, "Invariant gate,", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(c2_x + 6.0, st_y + 47.4, "zero raw rows", size=8.0, fill=GRAY_DARK, anchor="start"))

    # ── Approved Crossing #1: Step 2 -> Step 3 across double-dashed wall ─────
    x1_y = 208.0
    body.extend(wall_portal(wall_x1, wall_x2, x1_y, gap_h=7.4))
    body.extend(
        ortho_arrow(
            [
                (c2_cx, st_y - EDGE_GAP),
                (c2_cx, x1_y),
                (rcx, x1_y),
                (rcx, st_y - EDGE_GAP),
            ],
            stroke=ACCENT,
            sw=1.60,
            halo_segments={0, 1},
            halo_w=4.6,
        )
    )
    # Re-stamp wall portal lintels cleanly above the white segment halo so doorway stays razor crisp
    body.append(line(wall_x1 - 2.6, x1_y - 3.7, wall_x2 + 2.6, x1_y - 3.7, stroke=INK, sw=1.15))
    body.append(line(wall_x1 - 2.6, x1_y + 3.7, wall_x2 + 2.6, x1_y + 3.7, stroke=INK, sw=1.15))
    # Inline rightward arrowhead centered cleanly in the open horizontal span inside the right zone
    body.append(arrow_head(273.0, x1_y, "right", ACCENT, length=5.0, half_w=2.75))

    # Opaque bordered knockout banner centered squarely over the firewall above Crossing #1
    b1_w, b1_h = 138.0, 26.0
    b1_x = wall_cx - b1_w / 2.0  # 164.2 .. 302.2 (49.2 pt clear of Training split)
    b1_y = 172.8  # 6.3 pt below Split gate and No raw-row access; 5.5 pt above upper lintel bar
    body.append(rect(b1_x - 1.5, b1_y - 1.2, b1_w + 3.0, b1_h + 2.4, fill=PAPER, stroke="none", sw=0, rx=3.8))
    body.append(rect(b1_x, b1_y, b1_w, b1_h, fill=PAPER, stroke=ACCENT, sw=1.25, rx=3.0))
    body.extend(dir_badge(b1_x + 5.2, b1_y + 6.5, "right", fill=ACCENT))
    body.append(
        text(b1_x + 22.8, b1_y + 11.2, "Compact compiled program", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(b1_x + 22.8, b1_y + 20.9, "(no raw rows, approved)", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # ── Right zone: Step 3 — Sample synthetic rows and train candidate ───────
    s3_x, s3_y, s3_w, s3_h = rh_x, st_y, rh_w, 155.0  # 227.0 .. 382.0
    body.append(rect(s3_x, s3_y, s3_w, s3_h, fill=PAPER, stroke=INK, sw=1.30, rx=4.0))
    body.extend(step_badge(s3_x + 6.5, s3_y + 7.0, "3", fill=INK))
    body.append(text(s3_x + 24.0, s3_y + 15.6, "Sample and train", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(s3_x + 24.0, s3_y + 24.8, "candidate", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(line(s3_x + 6.5, s3_y + 31.0, s3_x + s3_w - 6.5, s3_y + 31.0, stroke=GRAY_LIGHT, sw=0.85))

    sub_x, sub_w, sub_h = s3_x + 6.5, s3_w - 13.0, 38.0  # w = 96.2 pt
    s3a_y = s3_y + 40.0  # 267.0 .. 305.0
    s3b_y = s3a_y + sub_h + 20.5  # 325.5 .. 363.5
    body.append(rect(sub_x, s3a_y, sub_w, sub_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.5))
    body.append(text(rcx, s3a_y + 15.6, "Sample synthetic rows", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rcx, s3a_y + 27.0, "from compiled program", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.extend(straight_arrow(rcx, s3a_y + sub_h + EDGE_GAP, rcx, s3b_y - EDGE_GAP, stroke=INK, sw=1.15))

    body.append(rect(sub_x, s3b_y, sub_w, sub_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.5))
    body.append(text(rcx, s3b_y + 15.6, "Train candidate model", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rcx, s3b_y + 27.0, "outside owner firewall", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(text(rcx, s3_y + s3_h - 7.8, "Uses compiled artifact only", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Horizontal anti-leakage divider inside restricted zone ───────────────
    iso_y = 290.5
    body.append(line(28.5, iso_y, lz_r - 7.0, iso_y, stroke=GRAY_DARK, sw=0.90, dash="3.0,2.5"))
    iso_w, iso_h = 118.0, 12.6
    iso_cx = 124.0
    body.append(rect(iso_cx - iso_w / 2.0, iso_y - iso_h / 2.0, iso_w, iso_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(
        text(iso_cx, iso_y + 2.7, "Isolated: never connected to step 1", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle")
    )

    # ── Lower inside branch: Untouched real held-out split -> 4. Score -> Gate
    ho_x, ho_y, ho_w, ho_h = 12.0, 302.0, 204.0, 31.0  # bottom 333.0
    rail_x = 21.0
    # Unbroken held-out drop rail down far-left gutter from Split before fitting straight into held-out split
    body.extend(
        ortho_arrow(
            [
                (sp_x - EDGE_GAP, sp_cy),
                (rail_x, sp_cy),
                (rail_x, ho_y - EDGE_GAP),
            ],
            stroke=INK,
            sw=1.30,
            halo_segments={0, 1},
            halo_w=4.6,
        )
    )

    body.append(rect(ho_x, ho_y, ho_w, ho_h, fill=PAPER, stroke=INK, sw=1.40, rx=3.5))
    body.append(text(ho_x + 8.0, ho_y + 13.0, "Untouched real held-out split", size=8.2, weight="bold", fill=INK, anchor="start"))
    sl_w, sl_h = 37.5, 12.8
    sl_x, sl_y = ho_x + ho_w - sl_w - 7.0, ho_y + 4.4
    body.append(rect(sl_x, sl_y, sl_w, sl_h, fill=TINT, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(sl_x + sl_w / 2.0, sl_y + 9.0, "Sealed", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        text(ho_x + 8.0, ho_y + 24.4, "Real rows never exposed to step 1", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # Step 4: Score on real rows (right lower card)
    ev_y, ev_h = 352.5, 45.0  # bottom 397.5
    ev_cy = ev_y + ev_h / 2.0  # 375.0
    s4_x, s4_w = 122.0, 94.0  # 122.0 .. 216.0 (center 169.0)
    s4_cx = s4_x + s4_w / 2.0  # 169.0
    body.extend(straight_arrow(s4_cx, ho_y + ho_h + EDGE_GAP, s4_cx, ev_y - EDGE_GAP, stroke=INK, sw=1.20, halo=True))
    body.append(rect(s4_x, ev_y, s4_w, ev_h, fill=PAPER, stroke=ACCENT, sw=1.30, rx=3.5))
    body.extend(step_badge(s4_x + 6.0, ev_y + 5.2, "4", fill=ACCENT))
    body.append(text(s4_x + 23.0, ev_y + 13.6, "Score on", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(s4_x + 23.0, ev_y + 22.6, "real rows", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(line(s4_x + 6.0, ev_y + 27.6, s4_x + s4_w - 6.0, ev_y + 27.6, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(s4_x + 6.0, ev_y + 38.0, "TSTR vs. baseline", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Terminal gate decision box: Promote or HOLD (double solid border)
    pm_x, pm_w = 12.0, 89.0  # 12.0 .. 101.0 (center 56.5)
    pm_cx = pm_x + pm_w / 2.0  # 56.5
    body.extend(straight_arrow(s4_x - EDGE_GAP, ev_cy, pm_x + pm_w + EDGE_GAP, ev_cy, stroke=INK, sw=1.25, halo=True))
    body.append(rect(pm_x, ev_y, pm_w, ev_h, fill=PAPER, stroke=ACCENT, sw=1.85, rx=3.5))
    body.append(rect(pm_x + 2.6, ev_y + 2.6, pm_w - 5.2, ev_h - 5.2, fill="none", stroke=INK, sw=0.85, rx=1.7))
    body.append(text(pm_cx, ev_y + 16.4, "Promote or HOLD", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(pm_cx, ev_y + 27.8, "Gate decision", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(pm_cx, ev_y + 37.0, "inside boundary", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Approved Crossing #2: Step 3 -> Step 4 across double-dashed wall ─────
    x2_y = 416.5
    body.extend(wall_portal(wall_x1, wall_x2, x2_y, gap_h=7.4))
    body.extend(
        ortho_arrow(
            [
                (rcx, s3_y + s3_h + EDGE_GAP),
                (rcx, x2_y),
                (s4_cx, x2_y),
                (s4_cx, ev_y + ev_h + EDGE_GAP),
            ],
            stroke=INK,
            sw=1.50,
            halo_segments={1, 2},
            halo_w=4.6,
        )
    )
    body.append(line(wall_x1 - 2.6, x2_y - 3.7, wall_x2 + 2.6, x2_y - 3.7, stroke=INK, sw=1.15))
    body.append(line(wall_x1 - 2.6, x2_y + 3.7, wall_x2 + 2.6, x2_y + 3.7, stroke=INK, sw=1.15))
    # Inline leftward arrowhead centered cleanly in the open horizontal span inside the left zone
    body.append(arrow_head(195.0, x2_y, "left", INK, length=5.0, half_w=2.75))

    # Opaque bordered knockout banner centered squarely over the firewall below Crossing #2
    b2_w, b2_h = 132.0, 26.0
    b2_x = wall_cx - b2_w / 2.0  # 167.2 .. 299.2
    b2_y = 425.7  # 5.5 pt below lower lintel bar; 7.8 pt above zone bottom 459.5
    body.append(rect(b2_x - 1.5, b2_y - 1.2, b2_w + 3.0, b2_h + 2.4, fill=PAPER, stroke="none", sw=0, rx=3.8))
    body.append(rect(b2_x, b2_y, b2_w, b2_h, fill=PAPER, stroke=INK, sw=1.25, rx=3.0))
    body.extend(dir_badge(b2_x + 5.2, b2_y + 6.5, "left", fill=INK))
    body.append(
        text(b2_x + 22.8, b2_y + 11.2, "Trained candidate model", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(b2_x + 22.8, b2_y + 20.9, "(approved return)", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # ── Single-row monochrome-safe legend ────────────────────────────────────
    body.append(line(mx, 470.5, right, 470.5, stroke=GRAY_LIGHT, sw=0.85))
    leg_yc = 481.5
    leg_ty = 484.2
    sw_h = 10.0
    sw_y = leg_yc - sw_h / 2.0

    # Swatch 1: Hatched restricted zone
    lx1 = mx
    body.append(rect(lx1, sw_y, 15.0, sw_h, fill=TINT, stroke="none", sw=0, rx=1.5))
    body.extend(rounded_diag_hatch(lx1, sw_y, 15.0, sw_h, rx=1.5, step=5.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.75))
    body.append(rect(lx1, sw_y, 15.0, sw_h, fill="none", stroke=INK, sw=0.95, rx=1.5))
    body.append(text(lx1 + 19.5, leg_ty, "Restricted zone", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Double-dashed trust boundary wall (4.2 + 2.4 + 4.2 = 10.8 pt symmetric dashes)
    lx2 = 94.0
    body.append(line(lx2 + 4.8, leg_yc - 5.4, lx2 + 4.8, leg_yc + 5.4, stroke=INK, sw=1.40, dash="4.2,2.4"))
    body.append(line(lx2 + 9.2, leg_yc - 5.4, lx2 + 9.2, leg_yc + 5.4, stroke=INK, sw=1.40, dash="4.2,2.4"))
    body.append(text(lx2 + 15.5, leg_ty, "Trust boundary", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Approved artifact crossing
    lx3 = 184.0
    body.append(line(lx3, leg_yc, lx3 + 13.8, leg_yc, stroke=ACCENT, sw=1.50))
    body.append(arrow_head(lx3 + 17.8, leg_yc, "right", ACCENT, length=4.8, half_w=2.6))
    body.append(text(lx3 + 22.3, leg_ty, "Approved crossing", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: Blocked raw-row egress
    lx4 = 290.0
    body.append(line(lx4, leg_yc, lx4 + 8.6, leg_yc, stroke=GRAY_DARK, sw=1.20, dash="2.8,1.8"))
    body.append(f'<circle cx="{lx4 + 13.0:.2f}" cy="{leg_yc:.2f}" r="4.5" fill="{INK}" stroke="none"/>')
    body.extend(cross_mark(lx4 + 13.0, leg_yc, half=2.0, stroke=PAPER, sw=1.10))
    body.append(text(lx4 + 21.8, leg_ty, "Blocked egress", size=8.0, fill=INK, anchor="start"))

    # ── Bordered two-line scope note strip ───────────────────────────────────
    sn_y, sn_h = 492.5, 28.0
    body.append(rect(mx, sn_y, cw, sn_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.5))
    body.append(
        f'<text x="{mx + 7.5:.2f}" y="{sn_y + 11.4:.2f}" font-family="Linux Biolinum O" font-size="8.0" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Scope note:</tspan> '
        f'Tabular schema workflow only. Keeping raw rows inside is not formal</text>'
    )
    body.append(
        text(
            mx + 7.5,
            sn_y + 21.8,
            "differential privacy without a separate mechanism.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def _self_check(src_svg_text: str) -> None:
    """Assert core typography, stroke, privacy-hygiene, and alt-text invariants."""
    assert abs(WIDTH_PT - 367.2) < 0.2, f"unexpected width: {WIDTH_PT}"
    assert HEIGHT_PT <= 545.0, f"figure exceeds 545.0 pt ceiling: {HEIGHT_PT}"
    assert "\u2014" not in src_svg_text, "SVG source must not contain em dashes"
    assert "<image" not in src_svg_text, "SVG source must not contain raster <image> elements"
    assert "<pattern" not in src_svg_text, "SVG source must not use <pattern> fills"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    assert "\u2014" not in ALT, "Alt text must not contain em dashes"

    fonts = [float(v) for v in re.findall(r'font-size="([0-9.]+)"', src_svg_text)]
    assert fonts and min(fonts) >= MIN_PT, f"font-size below {MIN_PT} pt: {min(fonts) if fonts else None}"

    strokes = [float(v) for v in re.findall(r'stroke-width="([0-9.]+)"', src_svg_text) if float(v) > 0.0]
    assert strokes and min(strokes) >= MIN_STROKE_PT, f"non-zero stroke below {MIN_STROKE_PT} pt: {min(strokes)}"


def main() -> int:
    dest = FIGURES / "ch13" / "fig-13-6-data-that-cannot-move"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    _self_check(content)
    src.write_text(content, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch13_data_boundary: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
