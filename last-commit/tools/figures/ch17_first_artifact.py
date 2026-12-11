#!/usr/bin/env python3
"""Draw Figure 17-4: The first-artifact test and forbidden-feedback boundary.

Chapter 17 four-stage left-to-right protocol flow diagram with a vertical twin
double-dashed isolation barrier (Section 17.6.2, s06-the-first-artifact-test.md),
built with tools/figures/theme.py:
- Header with bold title, dashed "Unrun protocol" pill, single-line subtitle, and
  full-width solid header rule, followed by four aligned numbered stage header bars
  (1. Inputs, 2. Five test arms, 3. Evaluator, 4. Replay).
- Stage 1 (Inputs): offset double-sheet sealed card ("Unseen task families", padlock
  glyph, "Frozen manifest", "Whole-family split") coupled by a circular "+" joiner to
  "Declared budgets" ("Train, infer, eval calls, wall clock, human hrs, logged first").
  A vertical fan-out manifold routes both inputs rightward to all five test arms, and
  an orthogonal bottom dashed rail carries the same frozen manifest and declared
  budgets directly into Independent replay at far right.
- Stage 2 (Five test arms, pre-commit side):
  - Upper zero-feedback band:
    - Arm 1 (highlighted primary arm: ACCENT fill, heavy 1.70 pt INK border, white
      bold text): "1. Single shot" ("First pass, 1 call", "No retries"), emitting
      downward into a solid black double-lined diamond seal ("SHA-256 hash", "Hashed
      pre-eval") positioned strictly left of the forbidden-feedback boundary.
    - Arm 2 (white baseline card, thin GRAY_DARK border): "2. Retrieval or selection"
      ("1 lookup, 0 calls").
  - Lower declared-feedback baseline band: shaded TINT dashed enclosure labeled
    "Declared run-time feedback permitted" holding three thin-bordered white baseline
    cards: "3. Best-of-many" ("k samples, gate"), "4. Agent loop" ("m steps, steered"),
    and "5. Person" ("Normal tooling").
- Vertical forbidden-feedback boundary corridor splitting Stage 2 from Stage 3:
  - Double-bordered top plaque ("Forbidden-feedback boundary") capping two parallel
    bold 1.75 pt dashed INK lines enclosing an opaque PAPER seam channel, closed below
    Arm 2 by a matching double-bordered footing plaque ("Zero verifier calls back").
  - Three right-to-left dashed return arrows from Protected evaluator ("Verifier calls",
    "Test scores", "Compiler errors") terminate at vertical solid INK stop bars next to
    filled circular INK white-X emblems centered directly on the twin dashed barrier.
  - Two lintel-framed one-way forward portals cross the sealed barrier left-to-right:
    a bold solid 1.85 pt ACCENT arrow ("Committed bytes (incl. failures)") from the
    SHA-256 hash diamond and a solid 1.15 pt GRAY_DARK arrow ("Lookup pick") from Arm 2.
  - Below the barrier footing (along a subtle dotted reference drop-line), the Arms 3
    to 5 baseline group sends a solid "Final candidate" arrow into Protected evaluator
    and trades paired dashed arrows ("Trial run" and "Score back") exclusively with a
    separate dashed "Trial harness" chamber billed to Arms 3 to 5.
- Stage 3 (Evaluator, sealed judge):
  - "Protected evaluator": opaque TINT filled with analytically clipped 45-degree
    diagonal pure-vector GRAY_LIGHT hatching (step = 6.0 pt, sw = 0.85 pt), heavy
    1.45 pt INK frame, inverted white-on-INK header bar holding a pure-vector padlock
    icon, an inner opaque PAPER slate ("Scored on the same bytes:") holding three
    redundant-encoded metric cards matching Figure 17-3 (1. Delivery with square icon
    and solid rule; 2. Novelty with hollow circle icon and dashed rule; 3. Held-out
    utility with triangle icon and dotted rule), plus a framed denominator callout
    ("All failures stay in denominator").
  - Physically separated lower dashed compartment "Trial harness" ("Checks during
    search; billed to Arms 3 to 5").
- Stage 4 (Replay): solid-bordered white card "Independent replay" fed rightward by
  "Logs" from Protected evaluator and upward along the bottom rail by the frozen
  manifest and declared budgets; features a double-ring replay checkmark emblem, rerun
  summary ("Third-party rerun on frozen manifest; checks SHA-256"), and a dashed tinted
  record pill ("E-7 record (not run)").
- Single-row five-item monochrome-safe legend and bordered two-line scope note directing
  readers to the sources in the caption.

Structural protocol diagram (zero measured outcomes plotted; references listed in
caption and spec Data). Complies with Amazon KDP paperback rules: 367.2 pt width
(5.10 in printed text block), 532.0 pt height (<= 545.0 pt), opaque PAPER backdrop,
pure vector, zero rasters, zero <pattern> fills, Linux Biolinum O >= 8.0 pt everywhere,
every non-zero stroke >= 0.85 pt (> 0.80 pt > KDP 0.75 pt floor), zero em dashes
(U+2014), bare arrow shafts >= 12.0 pt stopping 0.70 pt clear of box edges, PAPER
knockout halos behind labels crossing lines, and monochrome-safe redundant encodings.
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
HEIGHT_PT = 532.0  # fits one 7 x 10 in KDP paperback page with caption (<= 545.0 pt)

EDGE_GAP = 0.70  # arrows start and stop 0.70 pt clear of borders
HEAD_LEN = 5.00  # filled triangular arrowhead length
HEAD_HALF_W = 2.75  # filled triangular arrowhead half-width
SHAFT_TUCK = 0.80  # tuck shaft into arrowhead base to prevent anti-alias hairline
MIN_STROKE_PT = 0.80

TITLE = "The first-artifact test and forbidden-feedback boundary"
SUBTITLE = (
    "First emitted bytes are hashed left of the wall; all runs, "
    "including failures, cross to one shared evaluator"
)

CAPTION = (
    "Figure 17-4. Structure of the first-artifact test, placing hash commitment of the "
    "first candidate strictly ahead of the forbidden-feedback boundary, shared evaluation "
    "of three metrics, and independent replay (E-7, B-10)."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (reused as SVG <desc>).
ALT = (
    "Four-stage left-to-right protocol diagram titled The first-artifact test and "
    "forbidden-feedback boundary, tagged Unrun protocol. Stage 1 on the far left holds "
    "an offset stacked box labeled Unseen task families with a padlock icon, marked "
    "Frozen manifest and Whole-family split, joined by a plus badge to a box below "
    "labeled Declared budgets listing train, inference, evaluation calls, wall clock, "
    "and human hours logged first. A vertical bus fans both inputs rightward into Stage 2, "
    "holding five stacked test arms on the pre-commit side. At the top in dark teal-accent "
    "fill with a heavy black border and white bold text sits 1. Single shot, first pass, "
    "1 call, no retries, pointing down through an emit arrow into a solid black double-lined "
    "diamond labeled SHA-256 hash and Hashed pre-eval strictly left of the isolation wall. "
    "Below it sits a thin-bordered white box labeled 2. Retrieval or selection, 1 lookup, "
    "0 calls. Separating these two zero-feedback arms from Stage 3 is a bold vertical "
    "double-dashed barrier topped by a double-bordered plaque labeled Forbidden-feedback "
    "boundary and closed underneath Arm 2 by a double-bordered footing plaque labeled "
    "Zero verifier calls back. Three right-to-left dashed return arrows emerging from "
    "Protected evaluator, labeled Verifier calls, Test scores, and Compiler errors, stop "
    "at vertical black bars beside solid black circular X emblems centered directly on "
    "the double-dashed barrier. Two lintel-framed one-way forward arrows cross left to "
    "right: a bold solid accent arrow labeled Committed bytes including failures runs from "
    "the SHA-256 hash diamond, and a thin solid gray arrow labeled Lookup pick runs from "
    "Arm 2. Beneath the barrier footing, a shaded dashed enclosure labeled Declared "
    "run-time feedback permitted groups three thin-bordered white baseline cards: "
    "3. Best-of-many with k samples and gate selection, 4. Agent loop with m steered "
    "steps, and 5. Person using normal tooling. This baseline group sends a solid Final "
    "candidate arrow into Protected evaluator and exchanges paired dashed arrows labeled "
    "Trial run and Score back only with a separate dashed lower box labeled Trial harness, "
    "billed to Arms 3 to 5. Stage 3 features a shaded, diagonally hatched Protected "
    "evaluator box with a heavy black border and inverted black header carrying a padlock "
    "icon. Its white inner slate, labeled Scored on the same bytes, lists 1. Delivery with "
    "a square badge and solid outline, 2. Novelty with a hollow circle badge and dashed "
    "outline, and 3. Held-out utility with a triangle badge and dotted outline, above a "
    "framed callout stating All failures stay in denominator. A solid arrow labeled Logs "
    "leads right from Protected evaluator into Stage 4, a solid-bordered white box labeled "
    "Independent replay carrying a double-ring checkmark badge, text describing a "
    "third-party rerun on the frozen manifest that checks SHA-256, and a dashed tinted "
    "pill reading E-7 record, not run. An orthogonal dashed rail along the bottom carries "
    "the same frozen manifest and declared budgets from Stage 1 up into Independent replay. "
    "A single-row monochrome-safe legend decodes Single shot, Hash seal, Barrier, Blocked "
    "return, and Sealed eval above a bordered two-line note stating that this is a proposed "
    "unrun evaluation protocol with zero measured outcomes plotted and directing readers to "
    "the sources in the caption."
)

SPEC = """# Figure 17-4: {title}

- **Figure ID:** fig-17-4 (`figures/ch17/fig-17-4-first-artifact-test.svg`)
- **Title:** {title}
- **Kind:** four-stage left-to-right protocol flow diagram with vertical twin double-dashed isolation barrier, crossed-out return arrows, analytically clipped pure-vector diagonal hatching, and horizontal sentence-case labels in Linux Biolinum O at least 8.0 pt (`docs/04-format.md`, Figures)
- **Section:** 17.6.2 (A Forbidden-Feedback Boundary, `s06-the-first-artifact-test.md`)
- **Purpose:** specify protocol `E-7` visually by placing SHA-256 hash commitment of the first emitted artifact strictly ahead of the forbidden-feedback boundary into the protected evaluator, contrasting zero-feedback emission against four declared-budget baselines (`Table 17-1`), retaining every failed artifact in the denominator, and closing with an independent replay stage
- **Data:** none (proposed protocol structure for `E-7`, paired with `B-10` joint-evaluation discipline, `L-63c` algorithm-selection retrieval baseline, and `R-EZ-01` context in Section 17.6.4; zero measured outcomes plotted; unrun status as of December 11, 2026)
- **Elements:** opaque white backdrop (`367.2 pt` wide by `532.0 pt` tall); top header with `9.8 pt` bold title, dashed tinted `Unrun protocol` pill (`8.0 pt` bold), single-line `8.0 pt` subtitle, and full-width `1.00 pt` solid black rule; four aligned numbered `TINT` stage guide headers (`1. Inputs`, `2. Five test arms`, `3. Evaluator`, `4. Replay`). Stage 1 (`x = 4.0` to `59.5 pt`, offset back sheet peeking `+2.5 pt` right and `-2.5 pt` up) holds stacked sealed box `Unseen task families` (padlock glyph, `Frozen manifest`, `Whole-family split`) linked via a circular `+` coupler to `Declared budgets` (`Train, infer, eval calls, wall clock, human hrs, logged first`), feeding a vertical fan-out manifold (`x = 65.5 pt`) with five horizontal arrows (`12.8 pt` bare shafts, `0.70 pt` edge gaps) into Stage 2. Stage 2 (`x = 84.0` to `162.0 pt`, labeled `Pre-commit side`) stacks: Arm 1 `1. Single shot` (`#16697A` solid fill, heavy `1.70 pt` black border, inverted white text: `First pass, 1 call`, `No retries`), emitting downward via an `emit` arrow (`19.6 pt` bare shaft) into a solid black double-lined cryptographic diamond (`SHA-256 hash`, `Hashed pre-eval`) strictly left of the wall; Arm 2 `2. Retrieval or selection` (white card, `0.95 pt` dark-gray border, `1 lookup, 0 calls`); and below the barrier footing a shaded `#F1F1EE` dashed enclosure (`Declared run-time feedback permitted`) grouping `3. Best-of-many` (`k samples, gate`), `4. Agent loop` (`m steps, steered`), and `5. Person` (`Normal tooling`). The barrier corridor (`x = 162.0` to `217.0 pt`) centers a bold vertical twin double-dashed isolation wall at `x = 183.5 pt` (parallel `1.75 pt` dashed black lines at `180.5 pt` and `186.5 pt`, dash `5.2,2.6`, enclosing an opaque white seam channel), capped above by a double-bordered horizontal plaque (`Forbidden-feedback boundary`) and closed beneath Arm 2 by a double-bordered footing plaque (`Zero verifier calls back`), with a subtle `0.85 pt` dotted light-gray drop-line continuing below the footing. Crossing left to right through lintel-framed opaque white portals are a bold solid `1.85 pt` accent arrow (`Committed bytes (incl. failures)`, `51.0 pt` bare shaft) from the `SHA-256 hash` diamond and a solid `1.15 pt` dark-gray arrow (`Lookup pick`, `48.6 pt` bare shaft) from Arm 2. Pointing right to left from `Protected evaluator` are three dashed `1.25 pt` dark-gray blocked return arrows (`Verifier calls`, `Test scores`, `Compiler errors`; `18.5 pt` bare shafts) terminating at `1.90 pt` vertical solid black stop bars beside filled circular black `X` emblems centered on the double-dashed barrier with white knockout halos. Every crossing label rests on an opaque white knockout strip. Below the barrier footing, the Arms 3 to 5 group sends a solid `1.15 pt` dark-gray `Final candidate` arrow (`45.1 pt` bare shaft) into `Protected evaluator` and connects via paired dashed arrows (`Trial run` right, `Score back` left; `45.1 pt` bare shafts) solely to a separate dashed `Trial harness` compartment. Stage 3 (`x = 217.0` to `283.0 pt`, labeled `Sealed judge`) stacks `Protected evaluator` (opaque `#F1F1EE` filled with analytically clipped 45-degree diagonal pure-vector `#C9C9C6` hatching at `step = 6.0 pt` and `sw = 0.85 pt`, `1.45 pt` solid black frame, inverted white-on-black header with padlock icon, opaque white inner slate `Scored on the same bytes:` containing `1. Delivery` [square glyph, solid rule, `TINT`], `2. Novelty` [hollow circle glyph, dashed rule, white], and `3. Held-out utility` [triangle glyph, dotted rule, `TINT`], and accent-bordered callout `All failures stay in denominator`) above the physically detached dashed `Trial harness` box (`Checks during search; billed to Arms 3 to 5`). A solid `1.45 pt` black `Logs` arrow (`13.6 pt` bare shaft) enters Stage 4 (`x = 303.0` to `363.2 pt`), a `1.15 pt` solid-bordered white card `Independent replay` bearing a double-ring checkmark emblem, `Third-party rerun on frozen manifest; checks SHA-256`, and a dashed tinted pill `E-7 record (not run)`. An orthogonal `0.95 pt` dashed dark-gray rail along the bottom (`y = 456.5 pt`) carries `Same frozen manifest and declared budgets passed to independent replay` from Stage 1 upward into `Independent replay` (`115.8 pt` vertical arrow bare shaft). Beneath a `0.85 pt` light-gray divider sit a single-row five-item monochrome-safe legend (`Single shot`, `Hash seal`, `Barrier`, `Blocked return`, `Sealed eval`) and a `0.85 pt` dark-gray bordered two-line scope note without `R-*`/`X-*`/`L-*` ledger IDs, ending with `See the sources in the caption.`
- **The one thing to see:** The single-shot artifact is hash-committed left of the twin double-dashed barrier before the protected evaluator touches it, and zero verifier calls, test scores, or compiler errors may cross backward to select it.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch17_first_artifact.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector triangular arrowhead with no stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_head(
    tx: float,
    ty: float,
    direction: str,
    fill: str,
    length: float = HEAD_LEN,
    half_w: float = HEAD_HALF_W,
) -> str:
    """Draw a filled triangular arrowhead whose tip sits precisely at (tx, ty)."""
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
    dash: str = "",
    head_len: float = HEAD_LEN,
    head_half_w: float = HEAD_HALF_W,
    halo: bool = False,
    halo_fill: str = PAPER,
    halo_pad: float = 4.0,
) -> list[str]:
    """Emit an axis-aligned arrow from (x1, y1) to tip (x2, y2), asserting bare shaft >= 12 pt."""
    assert sw >= MIN_STROKE_PT, f"arrow stroke below {MIN_STROKE_PT} pt: {sw}"
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    bare = dist - head_len
    assert bare >= 12.0, f"bare arrow shaft too short: {bare:.2f} pt for ({x1},{y1})->({x2},{y2})"
    out: list[str] = []
    if abs(dx) >= abs(dy):
        direction = "right" if dx > 0 else "left"
        sign = 1.0 if dx > 0 else -1.0
        sx2 = x2 - sign * (head_len - SHAFT_TUCK)
        if halo:
            out.append(rect(min(x1, x2), y1 - halo_pad / 2.0, abs(dx), halo_pad, fill=halo_fill, stroke="none", sw=0))
        out.append(line(x1, y1, sx2, y2, stroke=stroke, sw=sw, dash=dash))
    else:
        direction = "down" if dy > 0 else "up"
        sign = 1.0 if dy > 0 else -1.0
        sy2 = y2 - sign * (head_len - SHAFT_TUCK)
        if halo:
            out.append(rect(x1 - halo_pad / 2.0, min(y1, y2), halo_pad, abs(dy), fill=halo_fill, stroke="none", sw=0))
        out.append(line(x1, y1, x2, sy2, stroke=stroke, sw=sw, dash=dash))
    out.append(arrow_head(x2, y2, direction, stroke, length=head_len, half_w=head_half_w))
    return out


def top_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Path for a rectangle with rounded top corners and square bottom corners."""
    r = min(r, w / 2.0, h)
    return (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"Q{x + w:.2f},{y:.2f} {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )


def diamond_path(cx: float, cy: float, rx: float, ry: float) -> str:
    """Path for a crisp axis-aligned diamond centered at (cx, cy)."""
    return (
        f"M{cx:.2f},{cy - ry:.2f} "
        f"L{cx + rx:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + ry:.2f} "
        f"L{cx - rx:.2f},{cy:.2f} Z"
    )


def cross_mark(cx: float, cy: float, half: float, stroke: str, sw: float) -> list[str]:
    """Emit a crisp diagonal X glyph centered at (cx, cy)."""
    assert sw >= MIN_STROKE_PT
    return [
        (
            f'<line x1="{cx - half:.2f}" y1="{cy - half:.2f}" '
            f'x2="{cx + half:.2f}" y2="{cy + half:.2f}" '
            f'stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
        ),
        (
            f'<line x1="{cx - half:.2f}" y1="{cy + half:.2f}" '
            f'x2="{cx + half:.2f}" y2="{cy - half:.2f}" '
            f'stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
        ),
    ]


def padlock(cx: float, top_y: float, stroke: str, body_fill: str, keyhole_fill: str, sw: float = 1.05) -> list[str]:
    """Emit a compact pure-vector closed padlock icon horizontally centered at cx."""
    assert sw >= MIN_STROKE_PT
    sr = 2.75
    shackle_bottom = top_y + 4.8
    arch_y = top_y + sr
    bw, bh = 8.8, 6.2
    bx = cx - bw / 2.0
    by = shackle_bottom - 0.3
    shackle = (
        f"M{cx - sr:.2f},{shackle_bottom:.2f} "
        f"L{cx - sr:.2f},{arch_y:.2f} "
        f"A{sr:.2f},{sr:.2f} 0 0,1 {cx + sr:.2f},{arch_y:.2f} "
        f"L{cx + sr:.2f},{shackle_bottom:.2f}"
    )
    return [
        path(shackle, stroke=stroke, sw=sw, fill="none"),
        rect(bx, by, bw, bh, fill=body_fill, stroke="none", sw=0, rx=1.1),
        f'<circle cx="{cx:.2f}" cy="{by + bh * 0.48:.2f}" r="1.15" fill="{keyhole_fill}" stroke="none"/>',
    ]


def double_ring_replay_badge(cx: float, cy: float) -> list[str]:
    """Emit a monochrome-safe double-ring emblem with a crisp replay checkmark inside."""
    r_out = 11.2
    r_in = 7.7
    check = f"M{cx - 3.3:.2f},{cy + 0.1:.2f} L{cx - 0.9:.2f},{cy + 2.6:.2f} L{cx + 3.6:.2f},{cy - 2.6:.2f}"
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r_out:.2f}" fill="{TINT}" stroke="{INK}" stroke-width="1.30"/>',
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r_in:.2f}" fill="{PAPER}" stroke="{ACCENT}" stroke-width="1.00"/>',
        (
            f'<path d="{check}" fill="none" stroke="{INK}" stroke-width="1.45" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    ]


def _clip_line_to_rounded_rect(
    u1: float,
    u2: float,
    c: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float] | None:
    """Clip interval [u1, u2] on y = c - x to stay inside rounded rectangle [0, w] x [0, h]."""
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
    step: float = 6.0,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
    inset: float = 0.75,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal pure-vector hatching (zero <pattern>)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= MIN_STROKE_PT, f"hatch stroke below {MIN_STROKE_PT} pt: {sw}"
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    ir = max(0.0, rx - inset)
    if iw <= 0.0 or ih <= 0.0:
        return []
    diag_step = step * math.sqrt(2.0)
    out: list[str] = []
    c = diag_step * 0.5
    while c < iw + ih:
        u1 = max(0.0, c - ih)
        u2 = min(iw, c)
        seg = _clip_line_to_rounded_rect(u1, u2, c, iw, ih, ir)
        if seg is not None:
            s1, s2 = seg
            if math.hypot(s2 - s1, s2 - s1) >= 1.5:
                out.append(line(ix + s1, iy + (c - s1), ix + s2, iy + (c - s2), stroke=stroke, sw=sw))
        c += diag_step
    return out


def knockout_label(
    cx: float,
    baselines: list[float],
    lines_spec: list[tuple[str, str, str]],
    box_w: float,
    size: float = 8.0,
    fill_bg: str = PAPER,
    pad_top: float = 6.3,
    pad_bot: float = 2.4,
    rx: float = 1.6,
) -> list[str]:
    """Draw centered horizontal label line(s) on an opaque knockout rectangle."""
    y_top = baselines[0] - pad_top
    y_bot = baselines[-1] + pad_bot
    out = [rect(cx - box_w / 2.0, y_top, box_w, y_bot - y_top, fill=fill_bg, stroke="none", sw=0, rx=rx)]
    for by, (label, weight, style) in zip(baselines, lines_spec, strict=True):
        out.append(text(cx, by, label, size=size, weight=weight, style=style, fill=INK, anchor="middle"))
    return out


def draw_blocked_return(
    y: float,
    x_eval_left: float,
    x_wall: float,
    label_cx: float,
    baselines: list[float],
    lines_spec: list[tuple[str, str, str]],
    label_w: float,
) -> list[str]:
    """Draw a right-to-left dashed return arrow stopped at a bar and circular black X on the wall."""
    out: list[str] = []
    x_stop = x_wall + 8.0  # perpendicular solid INK stop bar right of twin wall
    x_tip = x_stop + 1.3
    x_start = x_eval_left - EDGE_GAP
    out.extend(straight_arrow(x_start, y, x_tip, y, stroke=GRAY_DARK, sw=1.25, dash="3.2,1.9"))
    out.append(line(x_stop, y - 6.0, x_stop, y + 6.0, stroke=INK, sw=1.90))
    # Opaque knockout halo so the twin dashed barrier separates crisply from the circular X badge.
    out.append(f'<circle cx="{x_wall:.2f}" cy="{y:.2f}" r="6.50" fill="{PAPER}" stroke="none"/>')
    out.append(f'<circle cx="{x_wall:.2f}" cy="{y:.2f}" r="5.15" fill="{INK}" stroke="none"/>')
    out.extend(cross_mark(x_wall, y, half=2.20, stroke=PAPER, sw=1.40))
    out.extend(knockout_label(label_cx, baselines, lines_spec, box_w=label_w, size=8.0))
    return out


def draw_portal(x_wall: float, y: float, half_h: float, lintel_stroke: str, lintel_sw: float) -> list[str]:
    """Open an opaque white portal window through the twin dashed barrier framed by lintel bars."""
    assert lintel_sw >= MIN_STROKE_PT
    pw = 10.6
    px = x_wall - pw / 2.0
    return [
        rect(px, y - half_h, pw, 2.0 * half_h, fill=PAPER, stroke="none", sw=0),
        line(px - 0.6, y - half_h, px + pw + 0.6, y - half_h, stroke=lintel_stroke, sw=lintel_sw),
        line(px - 0.6, y + half_h, px + pw + 0.6, y + half_h, stroke=lintel_stroke, sw=lintel_sw),
    ]


def draw_double_plaque(
    cx: float,
    y: float,
    w: float,
    h: float,
    lines_spec: list[tuple[float, str, float]],
    fill: str = PAPER,
) -> list[str]:
    """Emit a centered double-bordered horizontal plaque for the isolation barrier caps."""
    x = cx - w / 2.0
    inset = 2.1
    out = [
        rect(x, y, w, h, fill=fill, stroke=INK, sw=1.40, rx=2.6),
        rect(x + inset, y + inset, w - 2.0 * inset, h - 2.0 * inset, fill="none", stroke=INK, sw=0.85, rx=1.4),
    ]
    for by, label, sz in lines_spec:
        out.append(text(cx, by, label, size=sz, weight="bold", fill=INK, anchor="middle"))
    return out


def draw() -> str:
    W, H = WIDTH_PT, HEIGHT_PT
    mx = 4.0
    cw = W - 2.0 * mx  # 359.2 pt (x = 4.0 to 363.2)

    # Four horizontal stage columns (all exact widths verified against Linux Biolinum O metrics).
    c1_x, c1_w = 4.0, 55.5  # front sheet 4.0..59.5; stacked back sheet peeks to 62.0
    c1_stack_right = 62.0
    c1_cx = c1_x + c1_w / 2.0

    bus_x = 65.5  # vertical distributor rail (arrows 65.5 -> 83.3 = 17.8 pt, bare shaft 12.8 pt)

    c2_x, c2_w = 84.0, 78.0  # five stacked arms: 84.0..162.0
    c2_right = c2_x + c2_w
    c2_cx = c2_x + c2_w / 2.0

    x_wall = 183.5  # twin double-dashed barrier centerline (rules at 180.5 and 186.5)
    wall_dx = 3.0
    lbl_cx = 189.5  # exact geometric midpoint of barrier corridor 162.0..217.0

    c3_x, c3_w = 217.0, 66.0  # protected evaluator + detached trial harness: 217.0..283.0
    c3_right = c3_x + c3_w
    c3_cx = c3_x + c3_w / 2.0

    c4_x, c4_w = 303.0, 60.2  # independent replay: 303.0..363.2 (gap 3: 283.0..303.0 = 20.0 pt)
    c4_cx = c4_x + c4_w / 2.0

    body: list[str] = []

    # ── Opaque white KDP page backdrop ───────────────────────────────────────
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header band ──────────────────────────────────────────────────────────
    body.append(text(mx, 21.0, TITLE, size=9.8, weight="bold", fill=INK, anchor="start"))

    pill_w, pill_h = 70.0, 14.8
    pill_x, pill_y = mx + cw - pill_w, 10.6
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=TINT, stroke=INK, sw=0.90, rx=7.4, dash="3.0,1.8"))
    body.append(text(pill_x + pill_w / 2.0, 20.4, "Protocol design", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(text(mx, 33.8, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 40.5, mx + cw, 40.5, stroke=INK, sw=1.00))

    # ── Aligned numbered stage header bars ───────────────────────────────────
    sh_y, sh_h = 47.5, 15.0
    stages = [
        (c1_x, c1_stack_right - c1_x, "1. Inputs"),
        (c2_x, c2_w, "2. Five test arms"),
        (c3_x, c3_w, "3. Evaluator"),
        (c4_x, c4_w, "4. Replay"),
    ]
    for sx, sw_, slabel in stages:
        body.append(rect(sx, sh_y, sw_, sh_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.85, rx=2.2))
        body.append(text(sx + sw_ / 2.0, sh_y + 10.1, slabel, size=8.0, weight="bold", fill=INK, anchor="middle"))

    # ── Zone cue captions beneath top barrier plaque ─────────────────────────
    body.append(text(c2_cx, 97.5, "Pre-commit side", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(c3_cx, 97.5, "Sealed judge", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Vertical forbidden-feedback boundary (twin double-dashed wall) ───────
    wall_top = 88.0
    wall_bot = 288.5
    # Subtle vertical dotted reference drop-line beneath the footing plaque separating Arms 3-5 corridor.
    body.append(line(x_wall, 310.8, x_wall, 441.0, stroke=GRAY_LIGHT, sw=0.85, dash="1.5,2.5"))
    # Opaque PAPER seam channel framed by twin bold 1.75 pt dashed INK lines.
    body.append(rect(x_wall - wall_dx, wall_top, 2.0 * wall_dx, wall_bot - wall_top, fill=PAPER, stroke="none", sw=0))
    body.append(line(x_wall - wall_dx, wall_top, x_wall - wall_dx, wall_bot, stroke=INK, sw=1.75, dash="5.2,2.6"))
    body.append(line(x_wall + wall_dx, wall_top, x_wall + wall_dx, wall_bot, stroke=INK, sw=1.75, dash="5.2,2.6"))

    # Top and bottom double-bordered barrier cap plaques.
    body.extend(
        draw_double_plaque(
            x_wall,
            69.8,
            132.0,
            18.4,
            [(81.7, "Forbidden-feedback boundary", 8.3)],
            fill=PAPER,
        )
    )
    body.extend(
        draw_double_plaque(
            x_wall,
            288.2,
            60.0,
            22.6,
            [(298.3, "Zero verifier", 8.0), (306.9, "calls back", 8.0)],
            fill=TINT,
        )
    )

    # ── Stage 1: Sealed unseen task families + Declared budgets ──────────────
    in_y, in_h = 166.0, 86.0
    # Offset back sheet signifying multiple unseen task families (no drop shadow).
    body.append(rect(c1_x + 2.5, in_y - 2.5, c1_w, in_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.6))
    # Front sealed card with tinted header bar holding a closed padlock glyph.
    body.append(rect(c1_x, in_y, c1_w, in_h, fill=PAPER, stroke=INK, sw=1.15, rx=2.6))
    body.append(path(top_rounded_rect_path(c1_x, in_y, c1_w, 38.0, 2.6), fill=TINT, stroke="none", sw=0))
    body.append(line(c1_x, in_y + 38.0, c1_x + c1_w, in_y + 38.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(c1_x, in_y, c1_w, in_h, fill="none", stroke=INK, sw=1.15, rx=2.6))
    body.extend(padlock(c1_cx, in_y + 4.8, stroke=INK, body_fill=INK, keyhole_fill=PAPER, sw=1.05))
    body.append(text(c1_cx, in_y + 24.4, "Unseen task", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c1_cx, in_y + 33.4, "families", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c1_cx, in_y + 49.6, "Frozen", size=8.0, fill=INK, anchor="middle"))
    body.append(text(c1_cx, in_y + 58.6, "manifest", size=8.0, fill=INK, anchor="middle"))
    body.append(line(c1_x + 7.0, in_y + 63.8, c1_x + c1_w - 7.0, in_y + 63.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(c1_cx, in_y + 73.2, "Whole-family", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(c1_cx, in_y + 81.4, "split", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Declared budgets companion card linked below with a circular "+" coupler badge.
    bg_y, bg_h = 270.0, 86.0
    body.append(line(c1_cx, in_y + in_h, c1_cx, bg_y, stroke=INK, sw=1.05))
    plus_cy = (in_y + in_h + bg_y) / 2.0
    body.append(f'<circle cx="{c1_cx:.2f}" cy="{plus_cy:.2f}" r="5.10" fill="{PAPER}" stroke="{INK}" stroke-width="1.00"/>')
    body.append(line(c1_cx - 2.6, plus_cy, c1_cx + 2.6, plus_cy, stroke=INK, sw=1.15))
    body.append(line(c1_cx, plus_cy - 2.6, c1_cx, plus_cy + 2.6, stroke=INK, sw=1.15))

    body.append(rect(c1_x, bg_y, c1_w, bg_h, fill=PAPER, stroke=INK, sw=1.05, rx=5.5))
    body.append(path(top_rounded_rect_path(c1_x, bg_y, c1_w, 25.5, 5.5), fill=TINT, stroke="none", sw=0))
    body.append(line(c1_x, bg_y + 25.5, c1_x + c1_w, bg_y + 25.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(c1_x, bg_y, c1_w, bg_h, fill="none", stroke=INK, sw=1.05, rx=5.5))
    body.append(text(c1_cx, bg_y + 11.6, "Declared", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c1_cx, bg_y + 20.6, "budgets", size=8.0, weight="bold", fill=INK, anchor="middle"))
    budget_lines = [
        (bg_y + 36.8, "Train, infer,", "normal", INK),
        (bg_y + 45.8, "eval calls,", "normal", INK),
        (bg_y + 54.8, "wall clock,", "normal", INK),
        (bg_y + 63.8, "human hrs", "normal", INK),
        (bg_y + 77.2, "logged first", "italic", GRAY_DARK),
    ]
    for by, bl, bst, bfill in budget_lines:
        body.append(text(c1_cx, by, bl, size=8.0, style=bst, fill=bfill, anchor="middle"))
    body.append(line(c1_x + 7.0, bg_y + 68.5, c1_x + c1_w - 7.0, bg_y + 68.5, stroke=GRAY_LIGHT, sw=0.85))

    # ── Stage 2: Five parallel test arms ─────────────────────────────────────
    # Arm 1: Highlighted Single shot (ACCENT fill, heavy 1.70 pt INK border, white text).
    a1_y, a1_h = 104.0, 38.0
    a1_mid = a1_y + a1_h / 2.0
    body.append(rect(c2_x, a1_y, c2_w, a1_h, fill=ACCENT, stroke=INK, sw=1.70, rx=3.0))
    body.append(text(c2_cx, a1_y + 13.4, "1. Single shot", size=8.4, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(c2_cx, a1_y + 23.4, "First pass, 1 call", size=8.0, fill=PAPER, anchor="middle"))
    body.append(text(c2_cx, a1_y + 32.6, "No retries", size=8.0, style="italic", fill=PAPER, anchor="middle"))

    # Downward emit arrow from Arm 1 into the SHA-256 hash diamond (strictly left of wall).
    d_cx, d_cy = c2_cx, 188.5
    d_rx, d_ry = 36.0, 20.5  # x spans 87.0..159.0 (21.5 pt clear of barrier rule at 180.5)
    body.extend(
        straight_arrow(c2_cx, a1_y + a1_h + EDGE_GAP, d_cx, d_cy - d_ry - EDGE_GAP, stroke=INK, sw=1.45)
    )
    body.append(text(c2_cx - 5.2, 156.6, "emit", size=8.0, style="italic", fill=INK, anchor="end"))

    # Solid black double-lined cryptographic seal diamond: SHA-256 hash.
    body.append(f'<path d="{diamond_path(d_cx, d_cy, d_rx, d_ry)}" fill="{INK}" stroke="none"/>')
    body.append(
        f'<path d="{diamond_path(d_cx, d_cy, d_rx - 3.6, d_ry - 2.1)}" '
        f'fill="none" stroke="{PAPER}" stroke-width="0.90"/>'
    )
    body.append(text(d_cx, d_cy - 1.4, "SHA-256", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(d_cx, d_cy + 8.0, "hash", size=8.0, fill=PAPER, anchor="middle"))
    body.append(text(d_cx, d_cy + d_ry + 10.6, "Hashed pre-eval", size=8.0, style="italic", fill=INK, anchor="middle"))

    # Arm 2: Retrieval or selection (zero verifier feedback baseline).
    a2_y, a2_h = 246.0, 35.5
    a2_mid = a2_y + a2_h / 2.0
    body.append(rect(c2_x, a2_y, c2_w, a2_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=2.4))
    body.append(text(c2_cx, a2_y + 11.4, "2. Retrieval", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c2_cx, a2_y + 20.2, "or selection", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c2_cx, a2_y + 30.2, "1 lookup, 0 calls", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Arms 3 to 5 shaded grouping enclosure: Declared run-time feedback permitted.
    grp_x, grp_y, grp_w, grp_h = 80.0, 317.5, 85.5, 123.5
    grp_right = grp_x + grp_w
    body.append(rect(grp_x, grp_y, grp_w, grp_h, fill=TINT, stroke=GRAY_DARK, sw=0.95, rx=3.5, dash="3.2,2.0"))
    body.append(text(c2_cx, grp_y + 11.2, "Declared run-time", size=8.0, style="italic", fill=INK, anchor="middle"))
    body.append(text(c2_cx, grp_y + 19.8, "feedback permitted", size=8.0, style="italic", fill=INK, anchor="middle"))

    lower_arms = [
        (343.0, "3. Best-of-many", "k samples, gate"),
        (376.0, "4. Agent loop", "m steps, steered"),
        (409.0, "5. Person", "Normal tooling"),
    ]
    arm_h_low = 27.5
    lower_mids: list[float] = []
    for ay, atitle, asub in lower_arms:
        lower_mids.append(ay + arm_h_low / 2.0)
        body.append(rect(c2_x, ay, c2_w, arm_h_low, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=2.2))
        body.append(text(c2_cx, ay + 11.6, atitle, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(c2_cx, ay + 21.8, asub, size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Stage 1 -> Stage 2 fan-out distributor manifold ──────────────────────
    body.append(line(c1_stack_right, in_y + in_h / 2.0, bus_x, in_y + in_h / 2.0, stroke=INK, sw=1.10))
    body.append(line(c1_x + c1_w, bg_y + bg_h / 2.0, bus_x, bg_y + bg_h / 2.0, stroke=GRAY_DARK, sw=0.95, dash="2.8,1.7"))
    body.append(line(bus_x, a1_mid, bus_x, lower_mids[-1], stroke=INK, sw=1.05))
    body.extend(straight_arrow(bus_x, a1_mid, c2_x - EDGE_GAP, a1_mid, stroke=INK, sw=1.35))
    body.extend(straight_arrow(bus_x, a2_mid, c2_x - EDGE_GAP, a2_mid, stroke=GRAY_DARK, sw=0.95))
    for lm in lower_mids:
        # Small PAPER halo breaks the dashed grouping edge cleanly behind each entering arrow.
        body.append(rect(grp_x - 1.4, lm - 2.2, 2.8, 4.4, fill=PAPER, stroke="none", sw=0))
        body.extend(straight_arrow(bus_x, lm, c2_x - EDGE_GAP, lm, stroke=GRAY_DARK, sw=0.95))

    # ── Barrier corridor: blocked return arrows and lintel-framed portals ────
    # 1. Blocked return: Verifier calls (right beside Single shot).
    body.extend(
        draw_blocked_return(
            y=118.5,
            x_eval_left=c3_x,
            x_wall=x_wall,
            label_cx=lbl_cx,
            baselines=[109.0],
            lines_spec=[("Verifier calls", "bold", "normal")],
            label_w=49.0,
        )
    )
    # 2. Blocked return: Test scores.
    body.extend(
        draw_blocked_return(
            y=147.0,
            x_eval_left=c3_x,
            x_wall=x_wall,
            label_cx=lbl_cx,
            baselines=[137.5],
            lines_spec=[("Test scores", "bold", "normal")],
            label_w=43.0,
        )
    )
    # Hero one-way forward portal: Committed bytes (incl. failures) from SHA-256 diamond.
    body.extend(draw_portal(x_wall, d_cy, half_h=5.2, lintel_stroke=INK, lintel_sw=1.40))
    body.extend(
        straight_arrow(
            d_cx + d_rx + EDGE_GAP,
            d_cy,
            c3_x - EDGE_GAP,
            d_cy,
            stroke=ACCENT,
            sw=1.85,
            head_len=5.60,
            head_half_w=3.05,
        )
    )
    body.extend(
        knockout_label(
            lbl_cx,
            [168.0, 176.5],
            [("Committed", "bold", "normal"), ("bytes", "bold", "normal")],
            box_w=45.0,
            size=8.0,
        )
    )
    body.extend(
        knockout_label(
            lbl_cx,
            [203.2],
            [("(incl. failures)", "normal", "normal")],
            box_w=48.0,
            size=8.0,
        )
    )
    # 3. Blocked return: Compiler errors.
    body.extend(
        draw_blocked_return(
            y=236.5,
            x_eval_left=c3_x,
            x_wall=x_wall,
            label_cx=lbl_cx,
            baselines=[219.2, 227.5],
            lines_spec=[("Compiler", "bold", "normal"), ("errors", "bold", "normal")],
            label_w=38.5,
        )
    )
    # Arm 2 one-way forward portal: Lookup pick.
    a2_arrow_y = 266.0
    body.extend(draw_portal(x_wall, a2_arrow_y, half_h=4.3, lintel_stroke=GRAY_DARK, lintel_sw=1.10))
    body.extend(straight_arrow(c2_right + EDGE_GAP, a2_arrow_y, c3_x - EDGE_GAP, a2_arrow_y, stroke=GRAY_DARK, sw=1.15))
    body.extend(
        knockout_label(
            lbl_cx,
            [257.2],
            [("Lookup pick", "normal", "normal")],
            box_w=44.0,
            size=8.0,
        )
    )

    # Lower corridor connectors (below barrier footing, Arms 3 to 5 baselines only).
    low_lbl_cx = (grp_right + c3_x) / 2.0  # 191.25 pt
    fc_y = 358.0
    body.extend(straight_arrow(grp_right + EDGE_GAP, fc_y, c3_x - EDGE_GAP, fc_y, stroke=GRAY_DARK, sw=1.15))
    body.extend(
        knockout_label(
            low_lbl_cx,
            [341.4, 349.8],
            [("Final", "normal", "normal"), ("candidate", "normal", "normal")],
            box_w=37.0,
            size=8.0,
        )
    )
    tr_y = 405.0
    body.extend(straight_arrow(grp_right + EDGE_GAP, tr_y, c3_x - EDGE_GAP, tr_y, stroke=GRAY_DARK, sw=1.00, dash="3.0,1.9"))
    body.extend(knockout_label(low_lbl_cx, [397.4], [("Trial run", "normal", "normal")], box_w=33.0, size=8.0))
    sb_y = 429.5
    body.extend(straight_arrow(c3_x - EDGE_GAP, sb_y, grp_right + EDGE_GAP, sb_y, stroke=GRAY_DARK, sw=1.05, dash="3.0,1.9"))
    body.extend(knockout_label(low_lbl_cx, [421.8], [("Score back", "normal", "normal")], box_w=39.5, size=8.0))

    # ── Stage 3: Protected evaluator (hatched sealed card) + Trial harness ───
    ev_y, ev_h = 104.0, 277.0  # 104.0..381.0
    ev_hdr_h = 36.0
    ev_rx = 3.5
    body.append(rect(c3_x, ev_y, c3_w, ev_h, fill=TINT, stroke="none", sw=0, rx=ev_rx))
    body.extend(
        rounded_diag_hatch(
            c3_x,
            ev_y + ev_hdr_h - 1.0,
            c3_w,
            ev_h - ev_hdr_h + 1.0,
            rx=ev_rx,
            step=6.0,
            stroke=GRAY_LIGHT,
            sw=0.85,
            inset=0.80,
        )
    )
    body.append(path(top_rounded_rect_path(c3_x, ev_y, c3_w, ev_hdr_h, ev_rx), fill=INK, stroke="none", sw=0))
    body.extend(padlock(c3_cx, ev_y + 4.4, stroke=PAPER, body_fill=PAPER, keyhole_fill=INK, sw=1.05))
    body.append(text(c3_cx, ev_y + 23.6, "Protected", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(c3_cx, ev_y + 32.2, "evaluator", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(rect(c3_x, ev_y, c3_w, ev_h, fill="none", stroke=INK, sw=1.45, rx=ev_rx))

    # Inner opaque PAPER scoring slate holding the three same-bytes checks.
    sl_x, sl_y, sl_w, sl_h = c3_x + 4.0, 152.0, c3_w - 8.0, 183.0  # 58.0 x 183.0 (152.0..335.0)
    body.append(rect(sl_x, sl_y, sl_w, sl_h, fill=PAPER, stroke=INK, sw=0.95, rx=2.4))
    body.append(text(c3_cx, sl_y + 12.2, "Scored on the", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(c3_cx, sl_y + 21.0, "same bytes:", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(line(sl_x + 4.0, sl_y + 26.8, sl_x + sl_w - 4.0, sl_y + 26.8, stroke=GRAY_LIGHT, sw=0.85))

    mc_x, mc_w = sl_x + 3.2, sl_w - 6.4  # 51.6 pt micro-cards
    checks = [
        (189.0, 35.5, TINT, "", "square", "1. Delivery", ["Builds, runs"]),
        (235.0, 35.5, PAPER, "2.8,1.7", "circle", "2. Novelty", ["vs. catalog"]),
        (281.0, 44.5, TINT, "1.1,1.6", "triangle", "3. Held-out", ["utility", "vs. controls"]),
    ]
    for cy_, ch_, cfill, cdash, glyph, ctitle, csubs in checks:
        body.append(rect(mc_x, cy_, mc_w, ch_, fill=cfill, stroke=INK, sw=0.90, rx=2.0, dash=cdash))
        # Centered distinct monochrome marker on top edge of each card (mirrors Figure 17-3).
        body.append(rect(c3_cx - 4.4, cy_ - 3.6, 8.8, 7.2, fill=PAPER, stroke="none", sw=0, rx=1.4))
        if glyph == "square":
            body.append(rect(c3_cx - 2.35, cy_ - 2.35, 4.70, 4.70, fill=INK, stroke="none", sw=0))
        elif glyph == "circle":
            body.append(f'<circle cx="{c3_cx:.2f}" cy="{cy_:.2f}" r="2.45" fill="{PAPER}" stroke="{INK}" stroke-width="1.05"/>')
        elif glyph == "triangle":
            tri = [(c3_cx, cy_ - 2.75), (c3_cx + 2.75, cy_ + 2.25), (c3_cx - 2.75, cy_ + 2.25)]
            body.append(filled_triangle(tri, INK))
        if len(csubs) == 1:
            body.append(text(c3_cx, cy_ + 15.6, ctitle, size=8.0, weight="bold", fill=INK, anchor="middle"))
            body.append(text(c3_cx, cy_ + 26.2, csubs[0], size=8.0, fill=GRAY_DARK, anchor="middle"))
        else:
            body.append(text(c3_cx, cy_ + 14.6, ctitle, size=8.0, weight="bold", fill=INK, anchor="middle"))
            body.append(text(c3_cx, cy_ + 23.9, csubs[0], size=8.0, weight="bold", fill=INK, anchor="middle"))
            body.append(text(c3_cx, cy_ + 34.8, csubs[1], size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Accent-bordered denominator rule card inside the hatched security apron.
    dn_y, dn_h = 343.0, 31.0
    body.append(rect(sl_x, dn_y, sl_w, dn_h, fill=PAPER, stroke=ACCENT, sw=1.10, rx=2.0))
    body.append(text(c3_cx, dn_y + 10.4, "All failures", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c3_cx, dn_y + 18.9, "stay in", size=8.0, fill=INK, anchor="middle"))
    body.append(text(c3_cx, dn_y + 27.3, "denominator", size=8.0, fill=INK, anchor="middle"))

    # Separate lower Trial harness chamber (serves Arms 3 to 5 baselines only).
    th_y, th_h = 390.0, 51.0
    body.append(rect(c3_x, th_y, c3_w, th_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=2.6, dash="3.2,2.0"))
    body.append(text(c3_cx, th_y + 12.8, "Trial harness", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c3_cx, th_y + 23.4, "Checks during", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(c3_cx, th_y + 32.8, "search; billed", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(c3_cx, th_y + 42.6, "to Arms 3 to 5", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Stage 3 -> Stage 4 output arrow ──────────────────────────────────────
    ev_mid_y = sl_y + sl_h / 2.0  # 243.5 pt
    body.extend(straight_arrow(c3_right + EDGE_GAP, ev_mid_y, c4_x - EDGE_GAP, ev_mid_y, stroke=INK, sw=1.45))
    body.append(text((c3_right + c4_x) / 2.0, ev_mid_y - 7.5, "Logs", size=8.0, fill=INK, anchor="middle"))

    # ── Stage 4: Independent replay ──────────────────────────────────────────
    rp_y, rp_h = sl_y, sl_h  # vertically aligned flush with inner scoring slate (152.0..335.0)
    body.append(rect(c4_x, rp_y, c4_w, rp_h, fill=PAPER, stroke=INK, sw=1.15, rx=3.5))
    body.extend(double_ring_replay_badge(c4_cx, rp_y + 24.0))
    body.append(text(c4_cx, rp_y + 48.2, "Independent", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c4_cx, rp_y + 57.6, "replay", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(line(c4_x + 6.0, rp_y + 65.2, c4_x + c4_w - 6.0, rp_y + 65.2, stroke=GRAY_LIGHT, sw=0.85))
    replay_lines = ["Third-party", "rerun on", "frozen", "manifest;", "checks", "SHA-256"]
    for idx, rline in enumerate(replay_lines):
        body.append(text(c4_cx, rp_y + 78.2 + idx * 9.3, rline, size=8.0, fill=GRAY_DARK, anchor="middle"))

    rec_w, rec_h = c4_w - 10.0, 31.5
    rec_x, rec_y = c4_cx - rec_w / 2.0, rp_y + rp_h - rec_h - 10.0
    body.append(rect(rec_x, rec_y, rec_w, rec_h, fill=TINT, stroke=INK, sw=0.95, rx=2.8, dash="3.0,1.8"))
    body.append(text(c4_cx, rec_y + 13.2, "E-7 record", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(c4_cx, rec_y + 23.4, "Fig. 17-5 pilot", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Bottom dashed rail carrying frozen manifest + budgets to replay ──────
    rail_y = 456.5
    body.append(line(c1_cx, bg_y + bg_h + EDGE_GAP, c1_cx, rail_y, stroke=GRAY_DARK, sw=0.95, dash="3.4,2.1"))
    body.append(line(c1_cx, rail_y, c4_cx, rail_y, stroke=GRAY_DARK, sw=0.95, dash="3.4,2.1"))
    body.extend(straight_arrow(c4_cx, rail_y, c4_cx, rp_y + rp_h + EDGE_GAP, stroke=GRAY_DARK, sw=0.95, dash="3.4,2.1"))
    rail_mid_x = (c1_cx + c4_cx) / 2.0
    body.append(rect(rail_mid_x - 121.0, rail_y - 5.5, 242.0, 11.0, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.append(
        text(
            rail_mid_x,
            rail_y + 2.7,
            "Same frozen manifest and declared budgets passed to independent replay",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # ── Single-row five-item monochrome-safe legend ──────────────────────────
    body.append(line(mx, 471.5, mx + cw, 471.5, stroke=GRAY_LIGHT, sw=0.85))
    leg_yc = 483.3
    leg_ty = 486.0
    sw_h = 8.4
    sw_y = leg_yc - sw_h / 2.0

    # 1. Single shot (filled ACCENT swatch with heavy INK outline)
    lx1 = 10.0
    body.append(rect(lx1, sw_y, 13.5, sw_h, fill=ACCENT, stroke=INK, sw=1.45, rx=1.5))
    body.append(text(lx1 + 17.5, leg_ty, "Single shot", size=8.0, fill=INK, anchor="start"))

    # 2. Hash seal (solid black diamond)
    lx2 = 82.0
    body.append(f'<path d="{diamond_path(lx2 + 5.6, leg_yc, 5.6, 4.4)}" fill="{INK}" stroke="none"/>')
    body.append(text(lx2 + 15.2, leg_ty, "Hash seal", size=8.0, fill=INK, anchor="start"))

    # 3. Barrier (twin parallel dashed INK lines)
    lx3 = 147.0
    body.append(line(lx3, leg_yc - 2.1, lx3 + 15.0, leg_yc - 2.1, stroke=INK, sw=1.45, dash="4.4,2.2"))
    body.append(line(lx3, leg_yc + 2.1, lx3 + 15.0, leg_yc + 2.1, stroke=INK, sw=1.45, dash="4.4,2.2"))
    body.append(text(lx3 + 19.0, leg_ty, "Barrier", size=8.0, fill=INK, anchor="start"))

    # 4. Blocked return (dashed gray stub + stop bar + circular black X)
    lx4 = 207.5
    body.append(line(lx4 + 9.2, leg_yc, lx4 + 18.6, leg_yc, stroke=GRAY_DARK, sw=1.20, dash="2.8,1.7"))
    body.append(line(lx4 + 9.0, leg_yc - 4.0, lx4 + 9.0, leg_yc + 4.0, stroke=INK, sw=1.55))
    body.append(f'<circle cx="{lx4 + 4.2:.2f}" cy="{leg_yc:.2f}" r="4.20" fill="{INK}" stroke="none"/>')
    body.extend(cross_mark(lx4 + 4.2, leg_yc, half=1.85, stroke=PAPER, sw=1.15))
    body.append(text(lx4 + 22.6, leg_ty, "Blocked return", size=8.0, fill=INK, anchor="start"))

    # 5. Sealed eval (TINT + 45-degree diagonal hatch + solid INK border)
    lx5 = 297.5
    body.append(rect(lx5, sw_y, 14.0, sw_h, fill=TINT, stroke="none", sw=0, rx=1.4))
    body.extend(rounded_diag_hatch(lx5, sw_y, 14.0, sw_h, rx=1.4, step=5.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.65))
    body.append(rect(lx5, sw_y, 14.0, sw_h, fill="none", stroke=INK, sw=0.95, rx=1.4))
    body.append(text(lx5 + 18.0, leg_ty, "Sealed eval", size=8.0, fill=INK, anchor="start"))

    # ── Bordered two-line scope and source note ──────────────────────────────
    sn_y, sn_h = 496.0, 29.5
    body.append(rect(mx, sn_y, cw, sn_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.5))
    body.append(
        f'<text x="{mx + 7.5:.2f}" y="{sn_y + 11.8:.2f}" font-family="Linux Biolinum O" font-size="8.0" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Note:</tspan> '
        f"Protocol schematic (4-arm pilot in Fig. 17-5; human arm &amp; replay open). Every candidate,</text>"
    )
    body.append(
        text(
            mx + 7.5,
            sn_y + 22.3,
            "including failed builds, enters the denominator. Log all budgets up front. See the sources in the caption.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def _self_check(src_svg_text: str) -> None:
    """Assert geometry, typography, stroke, raster, pattern, ledger, and alt-text invariants."""
    assert abs(WIDTH_PT - 367.2) < 0.2, f"unexpected width: {WIDTH_PT}"
    assert HEIGHT_PT <= 545.0, f"height exceeds 545.0 pt ceiling: {HEIGHT_PT}"
    assert "\u2014" not in src_svg_text, "SVG source must not contain em dashes"
    assert "<image" not in src_svg_text, "SVG source must not contain raster <image> elements"
    assert "<pattern" not in src_svg_text, "SVG source must not use <pattern> fills"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    assert "\u2014" not in ALT, "Alt text must not contain em dashes"
    assert not re.search(r"\b[RXL]-[A-Z0-9-]+\b", src_svg_text), "SVG source must not embed R/X/L ledger IDs"

    fonts = [float(v) for v in re.findall(r'font-size="([0-9.]+)"', src_svg_text)]
    assert fonts and min(fonts) >= MIN_PT, f"font-size below {MIN_PT} pt: {min(fonts) if fonts else None}"

    families = set(re.findall(r'font-family="([^"]+)"', src_svg_text))
    assert families == {"Linux Biolinum O"}, f"unexpected font families: {families}"

    strokes = [float(v) for v in re.findall(r'stroke-width="([0-9.]+)"', src_svg_text) if float(v) > 0.0]
    assert strokes and min(strokes) >= MIN_STROKE_PT, f"non-zero stroke below {MIN_STROKE_PT} pt: {min(strokes)}"


def main() -> int:
    dest = FIGURES / "ch17" / "fig-17-4-first-artifact-test"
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
    print(f"ch17_first_artifact: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
