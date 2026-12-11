#!/usr/bin/env python3
"""Draw Figure 15-5: The smallest honest auto-research loop and added isolation.

Chapter 15 two-zone architectural boundary diagram (Section 15.6.3, s06-auto-research.md)
built using tools/figures/theme.py:
- Outer dashed hardening enclosure ("Added hardening for an honest loop", dashed ACCENT
  frame on opaque TINT backdrop with an inverted ACCENT/INK "Outer wrappers" badge) wrapping
  two horizontal zones split by a full-width horizontal double-dashed isolation boundary wall
  (two parallel 1.55 pt dashed INK rules enclosing an opaque PAPER seam channel, capped on
  the left by a double-bordered horizontal pill reading "Isolation boundary: OS wall"):
  - Upper zone ("Public four-file loop shape (March 2026)", clean opaque PAPER card framed
    by a 1.15 pt solid INK border, "Template" badge, italic "Agent-accessible workspace"
    tag):
    - Row 1 (propose and edit): Instruction file (File 1: read-only text; steers edits and
      rules) -> Coding agent (inverted Loop actor badge on TINT; proposes one edit) ->
      Editable training file (File 2: write; bold frame with analytically clipped diagonal-
      hatched left write stripe; only writable code file).
    - Row 2 (timed run, decision gate, commit/reset outcome group, and run log): Fixed
      5-min wall clock (Fixed budget; excl. startup and compile) sits below Editable training
      file; chamfered octagonal decision gate Metric better? routes Yes (solid ACCENT arrow)
      to Keep commit (advance branch; solid ACCENT frame and left weight bar) and No (dashed
      GRAY_DARK arrow) to Reset to prior ((git reset); dashed GRAY_DARK frame on TINT). Both
      outcome cards sit inside a light grouping frame that returns upward (next trial) to
      Coding agent and emit separate solid INK log arrows leftward into Untracked run log
      (File 4: log; all runs: kept, reset, and failed).
  - Horizontal double-dashed isolation boundary wall crossing zone carrying three explicit
    interactions toward the sealed evaluator below:
    - Blocked direct write stub: dashed GRAY_DARK downward shaft stopping at a perpendicular
      solid INK stop bar above a circular filled INK X emblem centered on the wall, with an
      opaque PAPER knockout label reading "Edit blocked".
    - Gated return portal (Score only): vertical solid INK arrow framed by solid INK lintel
      bars carrying scores upward from the sealed evaluator directly into Metric better?
      through a bordered PAPER knockout pill.
    - Gated execution portal (Run candidate): vertical solid ACCENT arrow framed by solid INK
      lintel bars routing each timed candidate run downward from Fixed 5-min wall clock to
      the sealed evaluator through a bordered PAPER knockout pill.
  - Lower zone (added external wrappers, vertically aligned side by side beneath the wall):
    - Left: wrap 2 Control arm (PAPER fill, solid ACCENT frame, TINT header strip over a
      dotted INK rule, dotted inner left accent line, inverted wrap 2 badge): Equal-budget
      random search baseline (parallel arm, matched cap; same clock and metric; logs full
      discard pile), connected rightward to the sealed evaluator by paired bare-shaft arrows
      (solid eval arrow out, dashed score arrow back).
    - Right: wrap 1 Sealed evaluator (opaque TINT filled with analytically clipped 45-degree
      diagonal pure-vector GRAY_LIGHT hatching at step = 6.0 pt and sw = 0.85 pt, heavy 1.45
      pt solid INK frame, inverted white-on-INK header bar holding a pure-vector padlock icon
      and inverted wrap 1 badge). Centered inside the hatched apron sits the template's
      Fixed prep and eval file (opaque PAPER card with a 1.15 pt dashed GRAY_DARK border and
      dashed pill "File 3: policy read-only" flagging its instruction-only status in the
      unwrapped template, paired below a rule with "OS or container read-only mount" and
      "Instruction text alone cannot lock it").
- Single-row monochrome-safe legend decoding five print-safe visual cues (Isolation wall,
  Sealed eval, Policy / reset, Keep / run, Edit blocked) and a bordered two-line source and
  scope note without ledger IDs.

Structural diagram (zero training metrics plotted; source recorded in caption and spec Data).
Complies with Amazon KDP paperback print rules: 367.2 pt width (5.10 in text block), 486.0 pt
height (<= 545.0 pt), pure vector, zero rasters, zero <pattern> fills, Linux Biolinum O
>= 8.0 pt everywhere, every non-zero stroke >= 0.85 pt (> 0.80 pt > KDP 0.75 pt floor), zero
em dashes (U+2014) anywhere in SVG source, bare arrow shafts >= 12.0 pt stopping 0.70 pt clear
of box edges, PAPER knockout halos where labels or arrows cross lines, and redundant non-color
encodings for black-ink paperback printing.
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
    rect,
    svg,
    text,
)

WIDTH_PT = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
HEIGHT_PT = 486.0  # fits one 7 x 10 in KDP paperback page with caption (<= 545.0 pt)

EDGE_GAP = 0.70  # arrows start and stop 0.70 pt clear of box borders
HEAD_LEN = 5.60  # filled triangular arrowhead length
HEAD_HALF_W = 2.95  # filled triangular arrowhead half-width
SHAFT_TUCK = 0.85  # tuck shaft into arrowhead base to prevent anti-alias seam
MIN_STROKE_PT = 0.80

TITLE = "Smallest honest auto-research loop and added isolation"
SUBTITLE = "March 2026 public four-file shape inside external isolation and random-control wrappers"

CAPTION = (
    "Figure 15-5. The four-file layout of the March 2026 public auto-research repository "
    "inside the external evaluator isolation and random-search control wrappers."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (also reused as SVG <desc>).
ALT = (
    "Two-zone architectural boundary diagram enclosed inside a light gray dashed accent outer "
    "frame labeled Outer wrappers, Added hardening for an honest loop, required beyond template. "
    "The upper zone is a solid black-bordered white rectangle labeled Template, Public four-file "
    "loop shape, March 2026, agent-accessible workspace. Across its top row, solid black arrows "
    "run left to right from Instruction file, marked File 1: read-only text, steers edits and "
    "rules, along an arrow labeled rules to a shaded Coding agent box marked Loop actor, proposes "
    "one edit, along an arrow labeled edit to Editable training file, marked File 2: write with a "
    "diagonal-hatched left stripe, noting it is the only writable code file. From Editable "
    "training file, a solid downward arrow labeled run trial enters Fixed 5-min wall clock, "
    "marked Fixed budget, excluding startup and compile. To its left sit a chamfered octagonal "
    "decision gate asking Metric better, a light-framed pair of outcome boxes, and on the far "
    "left a shaded Untracked run log box marked File 4: log for all runs: kept, reset, and "
    "failed. From Metric better, a solid accent arrow labeled Yes points left to Keep commit, "
    "framed in solid accent with a bold left bar to advance the branch, and a dashed gray arrow "
    "labeled No points left to Reset to prior, framed in dashed gray over light tint noting git "
    "reset. Both Keep commit and Reset to prior emit solid black arrows labeled log into "
    "Untracked run log, while a solid black arrow labeled next trial rises from the outcome group "
    "back to Coding agent. Separating the upper workspace from the lower hardening wrappers is a "
    "full-width horizontal double-dashed black isolation boundary wall with a white center seam, "
    "capped on the left by a double-bordered white pill reading Isolation boundary: OS wall. On "
    "the right half of the wall sit three crossings aligned above the sealed evaluator: a dashed "
    "gray downward stub stopping at a horizontal black bar and circular black X mark on the wall "
    "above a white knockout label reading Edit blocked; a lintel-framed gated portal passing a "
    "solid black upward arrow labeled Score only into Metric better; and a lintel-framed gated "
    "portal passing a solid accent downward arrow labeled Run candidate down from Fixed 5-min "
    "wall clock. Beneath the wall sit two side-by-side wrapper cards of equal height. On the left, "
    "wrap 2, Control arm has a solid accent border, a tinted header over a dotted black rule, and "
    "a dotted inner left line, presenting an equal-budget random search baseline run as a "
    "parallel arm with a matched cap, the same clock and metric, and a full discard log; a solid "
    "arrow labeled eval enters the sealed evaluator and a dashed arrow labeled score returns. On "
    "the right, wrap 1, Sealed evaluator is a solid black-bordered box filled with light gray "
    "tint and 45-degree diagonal vector hatching topped by an inverted black header bar with a "
    "white padlock icon. Nested inside the hatched apron sits an opaque white card with a dashed "
    "gray border labeled Fixed prep and eval file and tagged File 3: policy read-only, stating "
    "beneath a rule that an OS or container read-only mount locks it because instruction text "
    "alone cannot lock it. At the bottom, a single-row legend decodes Isolation wall, Sealed "
    "eval, Policy or reset, Keep or run, and Edit blocked, above a bordered two-line note stating "
    "that the figure shows the structural layout of the March 2026 public four-file template with "
    "external wrappers, plots zero training metrics, notes template text alone cannot lock File "
    "3, and directs readers to the sources in the caption."
)

SPEC = """# Figure 15-5: {title}

- **Figure ID:** fig-15-5 (`figures/ch15/fig-15-5-honest-research-loop.svg`)
- **Title:** {title}
- **Kind:** two-zone architectural boundary diagram (outer dashed hardening enclosure split horizontally by a full-width double-dashed isolation wall with a diagonally hatched sealed evaluator zone, gated lintel crossings, blocked direct-write stop mark, and all horizontal sentence-case labels at least 8.0 pt; `docs/04-format.md`, Figures)
- **Section:** 15.6.3 (The Smallest Honest Loop, `s06-auto-research.md`)
- **Purpose:** show the minimal four-artifact file-level auto-research loop and mark explicitly which protections live only in instruction text versus which must be wrapped externally outside the agent write path
- **Data:** `X-07` (structural layout of the March 2026 public repository at commit `228791fb499a`, paired with Chapter 15 external isolation and equal-budget control wrappers; zero training metrics plotted)
- **Elements:** opaque white backdrop at full 5.10 in (367.2 pt) text width by 486.0 pt height; header with 10.0 pt bold title, 8.0 pt subtitle, and full-width 0.95 pt solid black rule. Outer hardening enclosure (359.2 by 377.5 pt, rx 6.0, opaque tint fill, 1.25 pt dashed accent border with dash 6.5,3.2) bearing an inverted white-on-accent `Outer wrappers` badge outlined in black, bold label `Added hardening for an honest loop`, and italic tag `Required beyond template`. Upper zone inside the enclosure (343.2 by 194.0 pt, rx 4.5, opaque white fill, 1.15 pt solid black border) labeled with a `Template` pill, bold `Public four-file loop shape (March 2026)`, and italic `Agent-accessible workspace`: Row 1 links `Instruction file` (`File 1: read-only text`; `Steers edits and rules`) via `rules` arrow to shaded `Coding agent` (inverted black `Loop actor` pill; `Proposes one edit`) via `edit` arrow to `Editable training file` (`File 2: write`, 1.40 pt solid black border, analytically clipped diagonal-hatched 5.5 pt left write stripe at 5.0 pt step and 0.85 pt stroke; `Only writable code file`). Row 2 sends `run trial` downward from `Editable training file` to `Fixed 5-min wall clock` (`Fixed budget`; `Excl. startup and compile`), and on the return path routes scores into a chamfered octagonal `Metric better?` gate (1.30 pt solid black border) branching left via solid accent `Yes` arrow to `Keep commit` (`Advance branch`, 1.40 pt solid accent frame with 3.6 pt solid accent left bar) and via dashed dark-gray `No` arrow to `Reset to prior` (`(git reset)`, 1.10 pt dashed dark-gray frame on tint). Both outcome cards sit inside a 0.90 pt light-gray grouping frame sending one solid `next trial` arrow upward to `Coding agent`, and each emits its own solid 0.95 pt black `log` arrow (with white knockout halo across the grouping frame) leftward into `Untracked run log` (`File 4: log`; `All runs: kept, reset, and failed`). A 58.0 pt horizontal moat beneath the upper zone carries a full-width double-dashed isolation boundary wall (two parallel 1.55 pt dashed black rules spaced 4.8 pt apart enclosing an opaque white seam channel), capped on the left by a double-bordered white pill `Isolation boundary: OS wall` and carrying three interactions aligned with the sealed evaluator below: (1) a 19.5 pt dashed dark-gray downward stub stopping at a 1.85 pt horizontal black stop bar above a circular black `X` emblem centered on the wall, with a white knockout pill `Edit blocked` below; (2) a lintel-framed gated aperture passing a solid 1.45 pt black upward arrow with white bordered pill `Score only` into `Metric better?`; and (3) a lintel-framed gated aperture passing a solid 1.55 pt accent downward arrow with accent-bordered white pill `Run candidate` from `Fixed 5-min wall clock` to the sealed evaluator. Lower zone holds two equal-height (94.0 pt) wrapper cards: left `wrap 2` `Control arm` (129.0 pt wide, opaque white fill, 1.45 pt solid accent border, tinted header over a 0.95 pt dotted black rule, dotted inner left accent line, inverted `wrap 2` pill; `Equal-budget random search baseline`, `Parallel arm, matched cap`, `Same clock and metric`, `Logs full discard pile`), wired to `wrap 1` via parallel 28.6 pt arrows (solid `eval` right, dashed `score` left); right `wrap 1` `Sealed evaluator` (170.2 pt wide, opaque tint overlaid with analytically clipped 45-degree diagonal pure-vector light-gray hatching at 6.0 pt step and 0.85 pt stroke, heavy 1.45 pt solid black frame, inverted white-on-black header bar with pure-vector padlock icon and inverted `wrap 1` pill), framing an opaque white inner card (`Fixed prep and eval file`, 149.2 by 59.5 pt, 1.15 pt dashed dark-gray border, dashed pill `File 3: policy read-only`, thin light-gray rule, bold accent `OS or container read-only mount`, italic `Instruction text alone cannot lock it`). Below the outer enclosure and a 0.85 pt light-gray divider sit a single-row five-item monochrome-safe legend (`Isolation wall`, `Sealed eval`, `Policy / reset`, `Keep / run`, `Edit blocked`) and a 0.85 pt dark-gray bordered two-line note summarizing structural scope without ledger IDs and pointing to the sources in the caption.
- **The one thing to see:** Instruction-level do-not-modify text and a missing random baseline leave a minimal four-file template incomplete until an external read-only evaluator boundary and an equal-budget control arm wrap it.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch15_honest_loop.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector triangular arrowhead with zero stroke."""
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
    halo: bool = False,
    halo_fill: str = PAPER,
    halo_pad: float = 4.2,
) -> list[str]:
    """Emit an axis-aligned arrow from (x1, y1) to tip (x2, y2), asserting bare shaft >= 12.0 pt."""
    assert sw >= MIN_STROKE_PT, f"arrow stroke below {MIN_STROKE_PT} pt: {sw}"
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
            out.append(rect(min(x1, x2), y1 - halo_pad / 2.0, abs(dx), halo_pad, fill=halo_fill, stroke="none", sw=0))
        out.append(line(x1, y1, sx2, y2, stroke=stroke, sw=sw, dash=dash))
    else:
        direction = "down" if dy > 0 else "up"
        sign = 1.0 if dy > 0 else -1.0
        sy2 = y2 - sign * (HEAD_LEN - SHAFT_TUCK)
        if halo:
            out.append(rect(x1 - halo_pad / 2.0, min(y1, y2), halo_pad, abs(dy), fill=halo_fill, stroke="none", sw=0))
        out.append(line(x1, y1, x2, sy2, stroke=stroke, sw=sw, dash=dash))
    out.append(arrow_head(x2, y2, direction, stroke))
    return out


def top_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Path data for a rectangle with rounded top corners and crisp square bottom corners."""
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


def left_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Path data for a left accent strip with rounded left corners and square right corners."""
    r = min(r, w, h / 2.0)
    return (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"Q{x:.2f},{y + h:.2f} {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )


def chamfer_box(x: float, y: float, w: float, h: float, c: float, fill: str, stroke: str, sw: float) -> str:
    """Emit a crisp symmetrical chamfered octagon for a decision gate."""
    pts = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]
    d = "M" + " L".join(f"{px:.2f},{py:.2f}" for px, py in pts) + " Z"
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def _clip_line_to_rounded_rect(
    u1: float,
    u2: float,
    c: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float] | None:
    """Trim interval [u1, u2] on y = c - x to stay inside rounded rect [0, w] x [0, h]."""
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


def pill(
    cx: float,
    cy: float,
    w: float,
    h: float,
    label: str,
    fill: str = TINT,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    text_fill: str = INK,
    weight: str = "normal",
    dash: str = "",
    rx: float = 1.9,
) -> list[str]:
    """Draw a centered horizontal rounded pill badge with live >= 8.0 pt text."""
    x = cx - w / 2.0
    y = cy - h / 2.0
    out = [rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)]
    out.append(text(cx, cy + 2.65, label, size=8.0, weight=weight, fill=text_fill, anchor="middle"))
    return out


def padlock_icon(cx: float, cy: float, fg: str = PAPER, bg: str = INK) -> list[str]:
    """Draw a tiny pure-vector padlock icon centered on (cx, cy) with all strokes >= 0.85 pt."""
    body_w, body_h = 7.8, 5.5
    bx = cx - body_w / 2.0
    by = cy - 0.5
    sr = 2.35
    shackle_d = (
        f"M{cx - sr:.2f},{by + 0.3:.2f} "
        f"L{cx - sr:.2f},{by - 1.55:.2f} "
        f"A{sr:.2f},{sr:.2f} 0 0 1 {cx + sr:.2f},{by - 1.55:.2f} "
        f"L{cx + sr:.2f},{by + 0.3:.2f}"
    )
    return [
        f'<path d="{shackle_d}" fill="none" stroke="{fg}" stroke-width="1.15" stroke-linecap="butt"/>',
        rect(bx, by, body_w, body_h, fill=fg, stroke="none", sw=0, rx=1.0),
        f'<circle cx="{cx:.2f}" cy="{by + 2.3:.2f}" r="1.05" fill="{bg}" stroke="none"/>',
        rect(cx - 0.48, by + 2.6, 0.96, 1.85, fill=bg, stroke="none", sw=0),
    ]


def cross_mark(cx: float, cy: float, half: float = 2.3, stroke: str = PAPER, sw: float = 1.25) -> list[str]:
    """Draw a diagonal X mark centered on (cx, cy)."""
    assert sw >= MIN_STROKE_PT, f"cross mark stroke below {MIN_STROKE_PT} pt: {sw}"
    return [
        f'<line x1="{cx - half:.2f}" y1="{cy - half:.2f}" x2="{cx + half:.2f}" y2="{cy + half:.2f}" '
        f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>',
        f'<line x1="{cx - half:.2f}" y1="{cy + half:.2f}" x2="{cx + half:.2f}" y2="{cy - half:.2f}" '
        f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>',
    ]


def draw() -> str:
    """Assemble the complete SVG source for Figure 15-5."""
    W = WIDTH_PT
    H = HEIGHT_PT
    mx = 4.0
    right = W - mx
    cw = right - mx  # 359.2 pt

    body: list[str] = []

    # ── Opaque white paper backdrop ──────────────────────────────────────────
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header block ─────────────────────────────────────────────────────────
    body.append(text(mx, 16.8, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 29.0, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 36.2, right, 36.2, stroke=INK, sw=0.95))

    # ── Outer hardening enclosure ────────────────────────────────────────────
    ox, oy, ow, oh = mx, 44.0, cw, 377.5
    body.append(rect(ox, oy, ow, oh, fill=TINT, stroke=ACCENT, sw=1.25, rx=6.0, dash="6.5,3.2"))
    # Top banner inside outer hardening frame
    body.extend(pill(12.0 + 34.0, 55.2, 68.0, 12.6, "Outer wrappers", fill=ACCENT, stroke=INK, sw=0.85, text_fill=PAPER, weight="bold", rx=1.8))
    body.append(text(86.0, 58.0, "Added hardening for an honest loop", size=8.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(355.2, 58.0, "Required beyond template", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # ── Upper Zone: Public four-file loop shape (March 2026) ─────────────────
    ux, uy, uw, uh = 12.0, 66.0, 343.2, 194.0  # x: 12.0..355.2, y: 66.0..260.0
    body.append(rect(ux, uy, uw, uh, fill=PAPER, stroke=INK, sw=1.15, rx=4.5))
    body.append(line(ux, 84.8, ux + uw, 84.8, stroke=GRAY_LIGHT, sw=0.85))
    body.extend(pill(19.0 + 22.0, 75.4, 44.0, 12.0, "Template", fill=TINT, stroke=INK, sw=0.85, text_fill=INK, weight="bold", rx=1.8))
    body.append(text(68.5, 78.2, "Public four-file loop shape (March 2026)", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(348.2, 78.2, "Agent-accessible workspace", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # ── Upper Zone Row 1: Instruction file -> Coding agent -> Editable file ──
    r1_y, r1_h = 95.0, 50.0
    r1_cy = r1_y + r1_h / 2.0  # 120.0

    # Card A: Instruction file (File 1)
    ax, aw = 19.0, 90.0  # 19.0..109.0, cx=64.0
    acx = ax + aw / 2.0
    body.append(rect(ax, r1_y, aw, r1_h, fill=PAPER, stroke=INK, sw=1.00, rx=3.0))
    body.extend(pill(acx, r1_y + 11.4, 78.0, 12.2, "File 1: read-only text", fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(text(acx, r1_y + 29.5, "Instruction file", size=8.4, weight="bold", fill=INK))
    body.append(text(acx, r1_y + 40.8, "Steers edits and rules", size=8.0, fill=GRAY_DARK))

    # Card B: Coding agent (Loop actor)
    bx, bw = 130.0, 88.0  # 130.0..218.0, cx=174.0
    bcx = bx + bw / 2.0
    body.append(rect(bx, r1_y, bw, r1_h, fill=TINT, stroke=INK, sw=1.25, rx=3.0))
    body.extend(pill(bcx, r1_y + 11.4, 52.0, 12.2, "Loop actor", fill=INK, stroke="none", sw=0, text_fill=PAPER, weight="bold"))
    body.append(text(bcx, r1_y + 29.5, "Coding agent", size=8.4, weight="bold", fill=INK))
    body.append(text(bcx, r1_y + 40.8, "Proposes one edit", size=8.0, fill=GRAY_DARK))

    # Card C: Editable training file (File 2, diagonal-hatched left write stripe)
    cx_box, cw_box = 239.0, 109.2  # 239.0..348.2
    stripe_w = 6.0
    ccx = cx_box + stripe_w + (cw_box - stripe_w) / 2.0  # 296.6
    body.append(rect(cx_box, r1_y, cw_box, r1_h, fill=PAPER, stroke="none", sw=0, rx=3.0))
    body.append(f'<path d="{left_rounded_rect_path(cx_box, r1_y, stripe_w, r1_h, 3.0)}" fill="{TINT}" stroke="none"/>')
    body.extend(rounded_diag_hatch(cx_box, r1_y, stripe_w, r1_h, rx=2.5, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.65, min_len=1.0))
    body.append(line(cx_box + stripe_w, r1_y + 0.5, cx_box + stripe_w, r1_y + r1_h - 0.5, stroke=INK, sw=0.85))
    body.append(rect(cx_box, r1_y, cw_box, r1_h, fill="none", stroke=INK, sw=1.40, rx=3.0))
    body.extend(pill(ccx, r1_y + 11.4, 56.0, 12.2, "File 2: write", fill=PAPER, stroke=INK, sw=1.00, text_fill=INK, weight="bold"))
    body.append(text(ccx, r1_y + 29.5, "Editable training file", size=8.3, weight="bold", fill=INK))
    body.append(text(ccx, r1_y + 40.8, "Only writable code file", size=8.0, fill=GRAY_DARK))

    # Row 1 arrows: A -> B ("rules") and B -> C ("edit")
    body.extend(straight_arrow(ax + aw + EDGE_GAP, r1_cy, bx - EDGE_GAP, r1_cy, stroke=INK, sw=1.15))
    body.append(text((ax + aw + bx) / 2.0, r1_cy - 6.0, "rules", size=8.0, fill=GRAY_DARK))
    body.extend(straight_arrow(bx + bw + EDGE_GAP, r1_cy, cx_box - EDGE_GAP, r1_cy, stroke=INK, sw=1.15))
    body.append(text((bx + bw + cx_box) / 2.0, r1_cy - 6.0, "edit", size=8.0, fill=GRAY_DARK))

    # ── Upper Zone Row 2: Run log <- Keep/Reset <- Metric better? | 5-min clock
    # Col 1: Untracked run log (File 4)
    lx, ly, lw, lh = 19.0, 171.0, 64.0, 79.0  # 19.0..83.0, y: 171.0..250.0
    lcx = lx + lw / 2.0
    body.append(rect(lx, ly, lw, lh, fill=TINT, stroke=INK, sw=1.00, rx=3.0))
    body.extend(pill(lcx, ly + 11.4, 46.0, 12.0, "File 4: log", fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text(lcx, ly + 29.5, "Untracked", size=8.2, weight="bold", fill=INK))
    body.append(text(lcx, ly + 39.2, "run log", size=8.2, weight="bold", fill=INK))
    body.append(line(lx + 8.0, ly + 44.5, lx + lw - 8.0, ly + 44.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(lcx, ly + 54.4, "All runs:", size=8.0, fill=GRAY_DARK))
    body.append(text(lcx, ly + 63.6, "kept, reset,", size=8.0, fill=GRAY_DARK))
    body.append(text(lcx, ly + 72.8, "and failed", size=8.0, fill=GRAY_DARK))

    # Col 2: Outcome grouping frame holding Keep commit & Reset to prior
    gx, gy, gw, gh = 103.5, 168.0, 81.0, 85.0  # 103.5..184.5, y: 168.0..253.0
    body.append(rect(gx, gy, gw, gh, fill=PAPER, stroke=GRAY_LIGHT, sw=0.90, rx=3.5))

    kx, kw, kh = 108.0, 72.0, 32.0  # 108.0..180.0
    ky = 173.0  # 173.0..205.0, cy=189.0
    k_bar = 3.6
    kcx = kx + k_bar + (kw - k_bar) / 2.0
    body.append(rect(kx, ky, kw, kh, fill=PAPER, stroke="none", sw=0, rx=2.5))
    body.append(f'<path d="{left_rounded_rect_path(kx, ky, k_bar, kh, 2.5)}" fill="{ACCENT}" stroke="none"/>')
    body.append(rect(kx, ky, kw, kh, fill="none", stroke=ACCENT, sw=1.40, rx=2.5))
    body.append(text(kcx, ky + 13.5, "Keep commit", size=8.1, weight="bold", fill=INK))
    body.append(text(kcx, ky + 24.4, "Advance branch", size=8.0, fill=GRAY_DARK))

    ry = 216.0  # 216.0..248.0, cy=232.0
    rcx = kx + kw / 2.0
    body.append(rect(kx, ry, kw, kh, fill=TINT, stroke=GRAY_DARK, sw=1.10, rx=2.5, dash="4.0,2.4"))
    body.append(text(rcx, ry + 13.5, "Reset to prior", size=8.1, weight="bold", fill=INK))
    body.append(text(rcx, ry + 24.4, "(git reset)", size=8.0, style="italic", fill=GRAY_DARK))

    # Return arrow from Outcome group top -> Coding agent bottom ("next trial")
    ret_x = 148.0
    body.extend(straight_arrow(ret_x, gy - EDGE_GAP, ret_x, r1_y + r1_h + EDGE_GAP, stroke=INK, sw=1.10))
    body.append(text(ret_x + 5.2, (gy + r1_y + r1_h) / 2.0 + 2.6, "next trial", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Two horizontal solid log arrows from Keep and Reset -> Untracked run log (with PAPER halo crossing gx)
    log_y1 = ky + kh / 2.0  # 189.0
    log_y2 = ry + kh / 2.0  # 232.0
    body.extend(straight_arrow(kx - EDGE_GAP, log_y1, lx + lw + EDGE_GAP, log_y1, stroke=INK, sw=0.95, halo=True, halo_pad=4.4))
    body.append(text(94.2, log_y1 - 5.2, "log", size=8.0, fill=GRAY_DARK))
    body.extend(straight_arrow(kx - EDGE_GAP, log_y2, lx + lw + EDGE_GAP, log_y2, stroke=INK, sw=0.95, halo=True, halo_pad=4.4))
    body.append(text(94.2, log_y2 - 5.2, "log", size=8.0, fill=GRAY_DARK))

    # Col 3: Metric better? chamfered octagonal decision gate
    mx_g, my_g, mw_g, mh_g = 205.0, 188.0, 56.0, 45.0  # 205.0..261.0, cx=233.0, y: 188.0..233.0
    mcx = mx_g + mw_g / 2.0  # 233.0
    body.append(chamfer_box(mx_g, my_g, mw_g, mh_g, c=5.5, fill=PAPER, stroke=INK, sw=1.30))
    body.append(text(mcx, my_g + 19.6, "Metric", size=8.1, weight="bold", fill=INK))
    body.append(text(mcx, my_g + 29.8, "better?", size=8.1, weight="bold", fill=INK))

    # Yes (solid ACCENT) and No (dashed GRAY_DARK) arrows from Metric better? -> Keep / Reset
    yes_y = 197.0
    no_y = 224.0
    body.extend(straight_arrow(mx_g - EDGE_GAP, yes_y, kx + kw + EDGE_GAP, yes_y, stroke=ACCENT, sw=1.40, halo=True, halo_pad=4.4))
    body.append(text(194.2, yes_y - 5.6, "Yes", size=8.0, weight="bold", fill=ACCENT))
    body.extend(straight_arrow(mx_g - EDGE_GAP, no_y, kx + kw + EDGE_GAP, no_y, stroke=GRAY_DARK, sw=1.10, dash="3.4,2.0", halo=True, halo_pad=4.4))
    body.append(text(194.2, no_y + 10.6, "No", size=8.0, weight="bold", fill=GRAY_DARK))

    # Col 4: Fixed 5-min wall clock
    tx, ty, tw, th = 273.0, 171.0, 75.2, 67.0  # 273.0..348.2, cx=310.6, y: 171.0..238.0
    tcx = tx + tw / 2.0  # 310.6
    body.append(rect(tx, ty, tw, th, fill=PAPER, stroke=INK, sw=1.00, rx=3.0))
    body.extend(pill(tcx, ty + 11.4, 56.0, 12.0, "Fixed budget", fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(text(tcx, ty + 30.0, "Fixed 5-min", size=8.2, weight="bold", fill=INK))
    body.append(text(tcx, ty + 39.8, "wall clock", size=8.2, weight="bold", fill=INK))
    body.append(text(tcx, ty + 51.3, "Excl. startup", size=8.0, fill=GRAY_DARK))
    body.append(text(tcx, ty + 60.5, "and compile", size=8.0, fill=GRAY_DARK))

    # Downward arrow: Editable training file -> Fixed 5-min wall clock ("run trial")
    body.extend(straight_arrow(tcx, r1_y + r1_h + EDGE_GAP, tcx, ty - EDGE_GAP, stroke=INK, sw=1.15))
    body.append(text(tcx + 5.2, (r1_y + r1_h + ty) / 2.0 + 2.6, "run trial", size=8.0, fill=GRAY_DARK, anchor="start"))

    # ── Double-dashed horizontal isolation boundary wall (moat y = 260..318) ─
    wall_yc = 289.0
    wall_half_sep = 2.4
    wy_top = wall_yc - wall_half_sep  # 286.6
    wy_bot = wall_yc + wall_half_sep  # 291.4
    p2_x = mcx  # 233.0 (Score only UP portal)
    p1_x = tcx  # 310.6 (Run candidate DOWN portal)
    portal_hw = 7.5
    wall_x0 = ux  # 12.0
    wall_x1 = ux + uw  # 355.2

    wall_spans = [
        (wall_x0, 18.0, ""),
        (144.0, 183.1, "5.48,2.93"),
        (196.9, p2_x - portal_hw, "5.11,2.73"),
        (p2_x + portal_hw, p1_x - portal_hw, "6.13,3.28"),
        (p1_x + portal_hw, wall_x1, "5.20,2.78"),
    ]
    for sx0, sx1, sdash in wall_spans:
        body.append(rect(sx0, wy_top - 0.5, sx1 - sx0, 2.0 * wall_half_sep + 1.0, fill=PAPER, stroke="none", sw=0))
        body.append(line(sx0, wy_top, sx1, wy_top, stroke=INK, sw=1.55, dash=sdash))
        body.append(line(sx0, wy_bot, sx1, wy_bot, stroke=INK, sw=1.55, dash=sdash))

    # Clean white aperture channels & solid INK lintel bars framing Portals 1 and 2
    lintel_y0 = wall_yc - 6.0
    lintel_y1 = wall_yc + 6.0
    for px in (p2_x, p1_x):
        body.append(rect(px - portal_hw, lintel_y0, 2.0 * portal_hw, lintel_y1 - lintel_y0, fill=PAPER, stroke="none", sw=0))
        body.append(line(px - portal_hw, lintel_y0, px - portal_hw, lintel_y1, stroke=INK, sw=1.50))
        body.append(line(px + portal_hw, lintel_y0, px + portal_hw, lintel_y1, stroke=INK, sw=1.50))

    # Double-bordered isolation wall label pill on the left span
    wp_x, wp_w, wp_h = 18.0, 126.0, 18.8
    wp_y = wall_yc - wp_h / 2.0
    body.append(rect(wp_x, wp_y, wp_w, wp_h, fill=PAPER, stroke=INK, sw=1.40, rx=3.2))
    body.append(rect(wp_x + 2.4, wp_y + 2.4, wp_w - 4.8, wp_h - 4.8, fill="none", stroke=INK, sw=0.85, rx=1.8))
    body.append(text(wp_x + wp_w / 2.0, wall_yc + 2.7, "Isolation boundary: OS wall", size=8.0, weight="bold", fill=INK))

    # ── Lower Zone: Wrap 2 (Random-search control) & Wrap 1 (Sealed evaluator)
    zy, zh = 318.0, 94.0  # 318.0..412.0
    hdr_h = 17.5

    # Wrap 2 (left): Parallel equal-budget random-search control arm
    w2x, w2w = 19.0, 129.0  # 19.0..148.0
    body.append(rect(w2x, zy, w2w, zh, fill=PAPER, stroke="none", sw=0, rx=4.0))
    body.append(f'<path d="{top_rounded_rect_path(w2x, zy, w2w, hdr_h, 4.0)}" fill="{TINT}" stroke="none"/>')
    body.append(line(w2x + 0.8, zy + hdr_h, w2x + w2w - 0.8, zy + hdr_h, stroke=INK, sw=0.95, dash="1.6,2.2"))
    # Distinct vertical dotted inner keyline along left margin (grayscale cue for control arm)
    body.append(line(w2x + 4.4, zy + hdr_h + 4.0, w2x + 4.4, zy + zh - 4.2, stroke=INK, sw=1.10, dash="1.5,2.4"))
    body.append(rect(w2x, zy, w2w, zh, fill="none", stroke=ACCENT, sw=1.45, rx=4.0))
    body.extend(pill(w2x + 6.5 + 17.0, zy + hdr_h / 2.0, 34.0, 11.8, "wrap 2", fill=ACCENT, stroke=INK, sw=0.85, text_fill=PAPER, weight="bold", rx=1.8))
    body.append(text(w2x + 45.8, zy + hdr_h / 2.0 + 2.8, "Control arm", size=8.2, weight="bold", fill=INK, anchor="start"))

    w2cx = w2x + 4.4 + (w2w - 4.4) / 2.0  # 85.7
    body.append(text(w2cx, zy + 33.0, "Equal-budget random", size=8.2, weight="bold", fill=INK))
    body.append(text(w2cx, zy + 43.2, "search baseline", size=8.2, weight="bold", fill=INK))
    body.append(line(w2x + 14.0, zy + 49.8, w2x + w2w - 10.0, zy + 49.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(w2cx, zy + 61.0, "Parallel arm, matched cap", size=8.0, fill=GRAY_DARK))
    body.append(text(w2cx, zy + 71.6, "Same clock and metric", size=8.0, fill=GRAY_DARK))
    body.append(text(w2cx, zy + 82.2, "Logs full discard pile", size=8.0, fill=GRAY_DARK))

    # Wrap 1 (right): Hatched sealed evaluator restricted zone
    w1x, w1w = 178.0, 170.2  # 178.0..348.2, cx=263.1
    w1cx = w1x + w1w / 2.0
    body.append(rect(w1x, zy, w1w, zh, fill=TINT, stroke="none", sw=0, rx=4.0))
    body.extend(rounded_diag_hatch(w1x, zy, w1w, zh, rx=4.0, step=6.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.75))
    # Inverted white-on-INK header strip with pure-vector padlock icon & wrap 1 pill
    body.append(f'<path d="{top_rounded_rect_path(w1x, zy, w1w, hdr_h, 4.0)}" fill="{INK}" stroke="none"/>')
    body.extend(padlock_icon(w1x + 11.8, zy + hdr_h / 2.0 + 0.3, fg=PAPER, bg=INK))
    body.extend(pill(w1x + 21.0 + 17.0, zy + hdr_h / 2.0, 34.0, 11.8, "wrap 1", fill=ACCENT, stroke=PAPER, sw=0.85, text_fill=PAPER, weight="bold", rx=1.8))
    body.append(text(w1x + 60.2, zy + hdr_h / 2.0 + 2.8, "Sealed evaluator", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(rect(w1x, zy, w1w, zh, fill="none", stroke=INK, sw=1.45, rx=4.0))

    # Inner template card nested inside the hatched sealed apron: Fixed prep and eval file (File 3)
    ex, ey, ew, eh = 188.5, zy + 26.0, 149.2, 59.5  # 188.5..337.7, y: 344.0..403.5
    body.append(rect(ex, ey, ew, eh, fill=PAPER, stroke=GRAY_DARK, sw=1.15, rx=2.6, dash="4.4,2.5"))
    body.extend(pill(w1cx, ey + 10.8, 88.0, 11.8, "File 3: policy read-only", fill=TINT, stroke=GRAY_DARK, sw=0.85, dash="3.0,1.9"))
    body.append(text(w1cx, ey + 28.0, "Fixed prep and eval file", size=8.4, weight="bold", fill=INK))
    body.append(line(ex + 10.0, ey + 33.4, ex + ew - 10.0, ey + 33.4, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(w1cx, ey + 44.1, "OS or container read-only mount", size=8.0, weight="bold", fill=ACCENT))
    body.append(text(w1cx, ey + 54.0, "Instruction text alone cannot lock it", size=8.0, style="italic", fill=GRAY_DARK))

    # Paired horizontal arrows connecting Wrap 2 <-> Wrap 1 (30.0 pt gap -> 23.0 pt bare shafts)
    ev_y = zy + 40.0  # 358.0
    sc_y = zy + 66.0  # 384.0
    gap_cx = (w2x + w2w + w1x) / 2.0  # 163.0
    body.extend(straight_arrow(w2x + w2w + EDGE_GAP, ev_y, w1x - EDGE_GAP, ev_y, stroke=INK, sw=1.10))
    body.append(text(gap_cx, ev_y - 5.6, "eval", size=8.0, fill=INK))
    body.extend(straight_arrow(w1x - EDGE_GAP, sc_y, w2x + w2w + EDGE_GAP, sc_y, stroke=GRAY_DARK, sw=1.05, dash="3.4,2.0"))
    body.append(text(gap_cx, sc_y + 10.8, "score", size=8.0, fill=GRAY_DARK))

    # ── Boundary-crossing arrows & blocked direct-write emblem ───────────────
    # Blocked direct write attempt stub from agent workspace bottom toward sealed evaluator
    blk_x = 190.0
    stop_y = 280.2
    body.append(line(blk_x, uy + uh + EDGE_GAP, blk_x, stop_y, stroke=GRAY_DARK, sw=1.25, dash="3.0,2.0"))
    body.append(line(blk_x - 6.8, stop_y, blk_x + 6.8, stop_y, stroke=INK, sw=1.85))
    body.append(f'<circle cx="{blk_x:.2f}" cy="{wall_yc:.2f}" r="6.90" fill="{PAPER}" stroke="none"/>')
    body.append(f'<circle cx="{blk_x:.2f}" cy="{wall_yc:.2f}" r="5.40" fill="{INK}" stroke="none"/>')
    body.extend(cross_mark(blk_x, wall_yc, half=2.35, stroke=PAPER, sw=1.25))
    body.extend(pill(blk_x, 306.8, 53.0, 11.6, "Edit blocked", fill=PAPER, stroke="none", sw=0, text_fill=INK, weight="bold", rx=1.8))

    # Portal 2: Score only (UP from Wrap 1 top -> Metric better? bottom)
    body.extend(straight_arrow(p2_x, zy - EDGE_GAP, p2_x, my_g + mh_g + EDGE_GAP, stroke=INK, sw=1.45, halo=False))
    body.extend(pill(p2_x, 270.4, 48.0, 13.4, "Score only", fill=PAPER, stroke=INK, sw=0.85, text_fill=INK, weight="bold", rx=2.0))

    # Portal 1: Run candidate (DOWN from Fixed 5-min clock bottom -> Wrap 1 top)
    body.extend(straight_arrow(p1_x, ty + th + EDGE_GAP, p1_x, zy - EDGE_GAP, stroke=ACCENT, sw=1.55, halo=False))
    body.extend(pill(p1_x, 270.4, 63.0, 13.4, "Run candidate", fill=PAPER, stroke=ACCENT, sw=1.00, text_fill=INK, weight="bold", rx=2.0))

    # ── Single-row monochrome-safe legend (5 swatches) ───────────────────────
    body.append(line(mx, 429.8, right, 429.8, stroke=GRAY_LIGHT, sw=0.85))
    leg_yc = 440.2
    leg_ty = 442.9
    sw_h = 9.8
    sw_y = leg_yc - sw_h / 2.0

    # 1. Double-dashed isolation wall
    lx1 = mx
    body.append(line(lx1, leg_yc - 2.1, lx1 + 15.0, leg_yc - 2.1, stroke=INK, sw=1.40, dash="4.4,2.2"))
    body.append(line(lx1, leg_yc + 2.1, lx1 + 15.0, leg_yc + 2.1, stroke=INK, sw=1.40, dash="4.4,2.2"))
    body.append(text(lx1 + 19.0, leg_ty, "Isolation wall", size=8.0, fill=INK, anchor="start"))

    # 2. Hatched sealed evaluator
    lx2 = 81.5
    body.append(rect(lx2, sw_y, 14.0, sw_h, fill=TINT, stroke="none", sw=0, rx=1.4))
    body.extend(rounded_diag_hatch(lx2, sw_y, 14.0, sw_h, rx=1.4, step=5.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.65))
    body.append(rect(lx2, sw_y, 14.0, sw_h, fill="none", stroke=INK, sw=0.95, rx=1.4))
    body.append(text(lx2 + 18.0, leg_ty, "Sealed eval", size=8.0, fill=INK, anchor="start"))

    # 3. Dashed gray policy-only lock or reset
    lx3 = 150.5
    body.append(rect(lx3, sw_y, 14.0, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=1.00, rx=1.4, dash="3.2,1.8"))
    body.append(text(lx3 + 18.0, leg_ty, "Policy / reset", size=8.0, fill=INK, anchor="start"))

    # 4. Solid accent candidate run or kept commit
    lx4 = 225.5
    body.append(line(lx4, leg_yc, lx4 + 12.2, leg_yc, stroke=ACCENT, sw=1.50))
    body.append(arrow_head(lx4 + 16.0, leg_yc, "right", ACCENT, length=4.6, half_w=2.5))
    body.append(text(lx4 + 20.0, leg_ty, "Keep / run", size=8.0, fill=INK, anchor="start"))

    # 5. Blocked direct edit
    lx5 = 294.5
    body.append(line(lx5, leg_yc, lx5 + 8.4, leg_yc, stroke=GRAY_DARK, sw=1.20, dash="2.6,1.7"))
    body.append(f'<circle cx="{lx5 + 12.8:.2f}" cy="{leg_yc:.2f}" r="4.40" fill="{INK}" stroke="none"/>')
    body.extend(cross_mark(lx5 + 12.8, leg_yc, half=1.95, stroke=PAPER, sw=1.10))
    body.append(text(lx5 + 21.0, leg_ty, "Edit blocked", size=8.0, fill=INK, anchor="start"))

    # ── Compact bordered two-line scope & source note ────────────────────────
    sn_y, sn_h = 450.5, 28.5
    body.append(rect(mx, sn_y, cw, sn_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.5))
    body.append(
        f'<text x="{mx + 7.5:.2f}" y="{sn_y + 11.5:.2f}" font-family="Linux Biolinum O" font-size="8.0" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">Note:</tspan> '
        f'Structural layout of the March 2026 public four-file template (Files 1 to 4) wrapped externally;</text>'
    )
    body.append(
        text(
            mx + 7.5,
            sn_y + 22.0,
            "zero training metrics plotted. Prompt text alone cannot lock File 3. See the sources in the caption.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def _self_check(src_svg_text: str) -> None:
    """Assert geometry, typography, stroke, raster, pattern, and alt-text invariants."""
    assert abs(WIDTH_PT - 367.2) < 0.2, f"unexpected width: {WIDTH_PT}"
    assert HEIGHT_PT <= 545.0, f"height exceeds 545.0 pt ceiling: {HEIGHT_PT}"
    assert "\u2014" not in src_svg_text, "SVG source must not contain em dashes"
    assert "<image" not in src_svg_text, "SVG source must not contain raster <image> elements"
    assert "<pattern" not in src_svg_text, "SVG source must not use <pattern> fills"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    assert "\u2014" not in ALT, "Alt text must not contain em dashes"
    assert not re.search(r"\b[RXL]-\d+\b", src_svg_text), "SVG source must not embed ledger IDs"

    fonts = [float(v) for v in re.findall(r'font-size="([0-9.]+)"', src_svg_text)]
    assert fonts and min(fonts) >= MIN_PT, f"font-size below {MIN_PT} pt: {min(fonts) if fonts else None}"

    families = set(re.findall(r'font-family="([^"]+)"', src_svg_text))
    assert families == {"Linux Biolinum O"}, f"unexpected font families: {families}"

    strokes = [float(v) for v in re.findall(r'stroke-width="([0-9.]+)"', src_svg_text) if float(v) > 0.0]
    assert strokes and min(strokes) >= MIN_STROKE_PT, f"non-zero stroke below {MIN_STROKE_PT} pt: {min(strokes)}"


def main() -> int:
    dest = FIGURES / "ch15" / "fig-15-5-honest-research-loop"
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
    print(f"ch15_honest_loop: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
