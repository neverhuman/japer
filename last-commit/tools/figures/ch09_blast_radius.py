#!/usr/bin/env python3
"""Draw Figure 9-3: Blast-radius rings from a task worktree to production surfaces.

Chapter 9 nested containment diagram (Section 9.6.2, s06-environments-and-sandboxes.md)
built using tools/figures/theme.py:
- Four concentric rounded rectangular rings keeping every label horizontal,
  sentence-case, and >= 8.0 pt in Linux Biolinum O at full text width (5.10 in = 367.2 pt):
  - Ring 4 (outermost): opaque paper with pure-vector 45-degree diagonal hatching
    (GRAY_LIGHT, step = 6.0 pt, sw = 0.90 pt, analytically clipped to the rounded outer
    frame and cut out behind Ring 3's opaque core), 1.15 pt dotted INK border, and a
    crisp opaque PAPER label card with a dotted-bordered Ring 4 badge.
  - Ring 3: opaque TINT fill, 1.15 pt dashed GRAY_DARK border, and a dashed-bordered
    PAPER Ring 3 badge.
  - Ring 2: opaque PAPER fill, single 1.25 pt solid GRAY_DARK border, and a GRAY_LIGHT
    Ring 2 badge.
  - Ring 1 (innermost core): opaque PAPER fill, heavy double solid border (outer 2.05 pt
    ACCENT + inner 0.85 pt INK keyline inset 2.8 pt), and an inverted white-on-ACCENT
    Ring 1 badge framed in INK.
- Architectural upward bracket anchored strictly to Ring 2's outer left and right edges,
  broken by an opaque PAPER pill reading "Worktree-only profile (trusted_local) stops here".
- Horizontal outward double-headed arrow spanning Ring 4's full width beneath the diagram,
  with pure filled vector arrowheads and an opaque PAPER knockout halo behind the label
  "Wider blast radius per mistaken or injected tool call".
- Compact single-row monochrome-safe legend matching the four ring styles and a two-line
  conceptual footer note.

Conceptual diagram (Data: none; makes no empirical claim; contextual to Section 9.6).
Complies with Amazon KDP paperback print rules (367.2 pt width, pure vector, zero rasters,
Linux Biolinum O >= 8.0 pt everywhere, every non-zero stroke >= 0.85 pt, zero em dashes in
visible text or SVG source, and redundant non-color encodings for grayscale print).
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

TITLE = "Blast-radius rings from a task worktree to production surfaces"
SUBTITLE = "Single-worker containment: each outer ring widens what one mistaken tool call can reach"

CAPTION = (
    "Figure 9-3. Nested blast-radius rings separating a task worktree "
    "from host and production surfaces."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (also reused as SVG <desc>).
ALT = (
    "Four nested rounded rectangles representing single-worker execution blast-radius "
    "rings from innermost to outermost. "
    "Ring 1, the innermost box framed by a heavy accent double solid border with an inner "
    "black keyline and an inverted dark accent badge, is Task Git worktree. "
    "It states one isolated checkout and branch per attempt, edits exit only as sealed "
    "commits or a pull request, and notes below a thin divider that it gives branch "
    "isolation only and shares the host kernel and sockets. "
    "Ring 2, enclosing Ring 1 on white paper with a single solid gray border and a light "
    "gray badge, is Scoped tools and local verification, noting per-run helper credentials "
    "revoked on exit and a detached check lane outside the candidate write path. "
    "An upward bracket anchored directly beneath the outer left and right edges of Ring 2 "
    "holds a bordered white label reading Worktree-only profile (trusted_local) stops here. "
    "Ring 3, enclosing Ring 2 and its stop bracket on a light gray tint fill with a dashed "
    "gray border and a dashed white badge, is Process boundary (jail, container, or microVM), "
    "bounding the host filesystem, kernel calls, privilege escalation, and resource limits, "
    "and failing closed on denial. "
    "Ring 4, the outermost rectangle filled with diagonal light gray vector hatching and "
    "outlined by a dotted black border, carries an opaque white rounded label card with a "
    "dotted white badge reading Network, secrets, and production, covering egress, shared "
    "credentials, live queues, and deploys, kept outside worker reach unless separately gated. "
    "Beneath Ring 4, a horizontal double-headed arrow spans the full outer width pointing "
    "outward in both directions from the nested core around the label Wider blast radius per "
    "mistaken or injected tool call. "
    "Below a light divider, a single-row legend decodes the four monochrome-safe styles "
    "(double border for core, solid border for tools, dashed tint for process, and hatched "
    "dotted box for external), followed by a two-line note stating that the graphic is a "
    "conceptual diagram in which a Git worktree bounds only Rings 1 and 2 while blocking "
    "host damage, secret exfiltration, and external writes requires distinct boundaries at Rings 3 and 4."
)

SPEC = """# Figure 9-3: {title}

- **Figure ID:** fig-09-3 (`fig-9-3`, `figures/ch09/fig-09-3-blast-radius-rings.svg`)
- **Title:** {title}
- **Kind:** nested containment diagram (four concentric rounded rectangular rings keeping all text horizontal and at least 8.0 pt; `docs/04-format.md`, Figures)
- **Section:** 9.6.2 (Designing for Blast Radius, `s06-environments-and-sandboxes.md`)
- **Purpose:** separate branch and local tool isolation (Rings 1 and 2) visually from process, kernel, or hypervisor containment (Ring 3) and network, secrets, and production access (Ring 4) so readers design single-worker isolation by blast radius
- **Data:** none; conceptual boundary diagram (makes no empirical claim; contextual companion to Section 9.6, where surrounding prose and Table 9-3 reference `R-AD-03`, `R-AD-10`, `R-AD-22`, and `R-JY-08`)
- **Elements:** opaque white backdrop at full 5.10 in (367.2 pt) text width by 398.0 pt height; header holding bold title, concise subtitle stating that each outer ring widens what one mistaken tool call can reach, and a full-width 0.85 pt black horizontal rule. Four centered nested rounded rectangles inset symmetrically by 14.0 pt on each side with monochrome-safe quadruple encoding (nesting order, distinct badge pill, distinct border weight/pattern, and distinct interior fill): Ring 4 (outermost, 359.2 by 279.0 pt, rx 9.0, pure-vector 45-degree diagonal light-gray hatch analytically clipped to the rounded frame at 6.0 pt step and 0.90 pt stroke over white paper, 1.15 pt dotted black border with dash 1.4,2.8) containing an opaque white rounded label card aligned with Ring 3's horizontal span (0.85 pt black border, dotted-bordered white `Ring 4` badge, title `Network, secrets, and production`, two-line note on egress, shared credentials, live queues, and deploys remaining outside worker reach unless separately gated); Ring 3 (331.2 by 205.5 pt, rx 7.2, opaque light-gray tint fill, 1.15 pt dashed dark-gray border with dash 6.2,3.2, dashed-bordered white `Ring 3` badge, title `Process boundary (jail, container, or microVM)`, two-line note on bounding host filesystem, kernel calls, privilege escalation, and resource limits, failing closed on denial); Ring 2 (303.2 by 128.0 pt, rx 5.5, opaque white paper fill, single 1.25 pt solid dark-gray border, light-gray `Ring 2` badge, title `Scoped tools and local verification`, two-line note on per-run helper credentials revoked on exit and a detached check lane outside the candidate write path); and Ring 1 (innermost core, 275.2 by 68.5 pt, rx 4.0, opaque white paper fill, double solid border pairing an outer 2.05 pt accent frame with an inner 0.85 pt black keyline inset 2.8 pt, inverted white-on-accent `Ring 1` badge with 0.85 pt black outline, title `Task Git worktree`, two-line note on one isolated checkout and branch per attempt with edits exiting only as sealed commits or a pull request, and below a thin 0.85 pt light-gray rule the italic line `Branch isolation only: shares host kernel and sockets.`). Directly beneath Ring 2 inside Ring 3's lower apron sits a crisp 1.05 pt solid black upward bracket anchored flush to Ring 2's outer left and right edges (vertical ticks stopping 1.5 pt clear of Ring 2's stroke), centered on a solid-bordered white pill reading `Worktree-only profile (trusted_local) stops here`. Beneath Ring 4, a full-width 1.15 pt solid black horizontal double-headed arrow with pure filled triangular heads points outward to both left and right edges of Ring 4 around an opaque white knockout halo carrying `Wider blast radius per mistaken or injected tool call` (bare shaft length 68.2 pt on each side). Below a 0.85 pt light-gray rule sit a single-row legend with four matched vector swatches (`Double: core`, `Solid: tools`, `Dashed tint: process`, `Hatched: external`) and a two-line conceptual footer note stating that a Git worktree bounds only Rings 1 and 2 while blocking host damage, secret exfiltration, and external writes requires distinct boundaries at Rings 3 and 4.
- **The one thing to see:** One isolated Git worktree bounds only Rings 1 and 2; blocking host damage, secret exfiltration, and external writes requires distinct boundaries at Rings 3 and 4.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch09_blast_radius.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector arrowhead with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def _clip_line_to_rounded_rect(
    u1: float,
    u2: float,
    c: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float] | None:
    """Trim parameter interval [u1, u2] on y = c - x (x = u) to stay inside rounded rect [0, w] x [0, h]."""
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
        # Restrict interval to the sub-segment lying inside this corner's r x r square.
        sx_lo, sx_hi = (0.0, r) if is_left else (w - r, w)
        sy_lo, sy_hi = (0.0, r) if is_top else (h - r, h)
        # On y = c - x, sy_lo <= c - x <= sy_hi  <=>  c - sy_hi <= x <= c - sy_lo.
        qx_lo = max(lo, sx_lo, c - sy_hi)
        qx_hi = min(hi, sx_hi, c - sy_lo)
        if qx_hi <= qx_lo:
            continue
        # Solve (x - cx)^2 + (c - x - cy)^2 <= r^2  <=>  2 x^2 - 2(cx + d)x + cx^2 + d^2 - r^2 <= 0.
        d = c - cy
        a = 2.0
        b = -2.0 * (cx + d)
        k = cx * cx + d * d - r2
        disc = b * b - 4.0 * a * k
        if disc <= 0.0:
            # Corner sub-segment lies completely outside the quarter-circle; trim that end.
            if qx_lo <= lo + 1e-9:
                lo = qx_hi
            elif qx_hi >= hi - 1e-9:
                hi = qx_lo
            else:
                return None
        else:
            root = math.sqrt(disc)
            ix_lo = (-b - root) / (2.0 * a)
            ix_hi = (-b + root) / (2.0 * a)
            in_lo = max(qx_lo, ix_lo)
            in_hi = min(qx_hi, ix_hi)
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


def _subtract_interval(
    segs: list[tuple[float, float]],
    cut_lo: float,
    cut_hi: float,
) -> list[tuple[float, float]]:
    """Subtract open interval (cut_lo, cut_hi) from a sorted list of segments."""
    if cut_hi <= cut_lo:
        return segs
    out: list[tuple[float, float]] = []
    for lo, hi in segs:
        if cut_hi <= lo or cut_lo >= hi:
            out.append((lo, hi))
        else:
            if lo < cut_lo:
                out.append((lo, cut_lo))
            if cut_hi < hi:
                out.append((cut_hi, hi))
    return out


def rounded_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    rx: float = 0.0,
    step: float = 6.0,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.90,
    inset: float = 0.65,
    hole: tuple[float, float, float, float, float] | None = None,
    min_len: float = 1.2,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal vector hatch lines inside a rounded rect.

    Pure line segments guarantee identical pure-vector rendering across rsvg-convert and
    pdftocairo with zero <pattern> rasterization. An optional inner rounded rectangle hole
    (hx, hy, hw, hh, hr) trims hidden interior segments while leaving generous overlap behind
    the hole's opaque rounded fill.
    """
    ix = x + inset
    iy = y + inset
    iw = w - 2.0 * inset
    ih = h - 2.0 * inset
    ir = max(0.0, rx - inset)
    if iw <= 0.5 or ih <= 0.5:
        return []

    out: list[str] = []
    c = step * 0.5
    while c < iw + ih:
        u1 = max(0.0, c - ih)
        u2 = min(iw, c)
        clipped = _clip_line_to_rounded_rect(u1, u2, c, iw, ih, ir)
        if clipped is not None:
            segs = [clipped]
            if hole is not None:
                hx, hy, hw, hh, hr = hole
                # Subtract two strictly inscribed axis-aligned rects inside the hole so
                # seams remain tucked beneath the opaque rounded inner ring with zero gap.
                pad = hr + 0.5
                rel_rects = [
                    (hx - ix + pad, hy - iy + 1.0, hw - 2.0 * pad, hh - 2.0),
                    (hx - ix + 1.0, hy - iy + pad, hw - 2.0, hh - 2.0 * pad),
                ]
                for rx0, ry0, rw0, rh0 in rel_rects:
                    if rw0 <= 0.0 or rh0 <= 0.0:
                        continue
                    c_lo = max(rx0, c - (ry0 + rh0))
                    c_hi = min(rx0 + rw0, c - ry0)
                    segs = _subtract_interval(segs, c_lo, c_hi)
            for a_u, b_u in segs:
                x1, y1 = ix + a_u, iy + (c - a_u)
                x2, y2 = ix + b_u, iy + (c - b_u)
                if math.hypot(x2 - x1, y2 - y1) >= min_len:
                    out.append(line(x1, y1, x2, y2, stroke=stroke, sw=sw))
        c += step
    return out


def ring_badge(
    x: float,
    y: float,
    label: str,
    fill: str,
    stroke: str,
    sw: float,
    text_fill: str,
    dash: str = "",
    w: float = 39.0,
    h: float = 13.8,
) -> list[str]:
    """Draw a compact monochrome-distinct pill badge identifying Ring 1 through Ring 4."""
    return [
        rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=2.5, dash=dash),
        text(x + w / 2.0, y + 9.6, label, size=8.0, weight="bold", fill=text_fill, anchor="middle"),
    ]


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in printed text block)
    H = 398.0  # comfortably fits one 7 x 10 in page with caption (<= 545.0 pt)
    mx = 4.0
    right = W - mx  # 363.2 pt
    cw = right - mx  # 359.2 pt
    cx = W / 2.0  # 183.6 pt

    # Opaque paper backdrop (required for KDP print safety; zero stroke).
    body: list[str] = [rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 14.8, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 26.6, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 33.5, right, 33.5, stroke=INK, sw=0.85))

    # ── Ring geometry (symmetric 14.0 pt horizontal nesting step) ────────────
    r4_x, r4_y, r4_w, r4_h, r4_rx = 4.0, 43.0, cw, 279.0, 9.0
    r3_x, r3_y, r3_w, r3_h, r3_rx = 18.0, 103.5, cw - 28.0, 205.5, 7.2
    r2_x, r2_y, r2_w, r2_h, r2_rx = 32.0, 151.5, cw - 56.0, 128.0, 5.5
    r1_x, r1_y, r1_w, r1_h, r1_rx = 46.0, 199.5, cw - 84.0, 68.5, 4.0

    r2_right = r2_x + r2_w  # 335.2
    r2_bot = r2_y + r2_h  # 279.5
    r4_bot = r4_y + r4_h  # 322.0

    # ── Ring 4 (outermost): network, secrets, and production ─────────────────
    # Opaque base + analytically clipped diagonal vector hatch + crisp dotted INK frame.
    body.append(rect(r4_x, r4_y, r4_w, r4_h, fill=PAPER, stroke="none", sw=0, rx=r4_rx))
    body.extend(
        rounded_diag_hatch(
            r4_x,
            r4_y,
            r4_w,
            r4_h,
            rx=r4_rx,
            step=6.0,
            stroke=GRAY_LIGHT,
            sw=0.90,
            inset=0.8,
            hole=(r3_x, r3_y, r3_w, r3_h, r3_rx),
        )
    )
    body.append(
        rect(r4_x, r4_y, r4_w, r4_h, fill="none", stroke=INK, sw=1.15, rx=r4_rx, dash="1.4,2.8")
    )

    # Crisp opaque white label card above hatched backdrop, horizontally aligned with Ring 3.
    p4_x, p4_y, p4_w, p4_h = r3_x, 51.5, r3_w, 44.5
    body.append(rect(p4_x, p4_y, p4_w, p4_h, fill=PAPER, stroke=INK, sw=0.85, rx=4.0))
    tx4 = p4_x + 10.0  # 28.0
    body.extend(
        ring_badge(tx4, 56.4, "Ring 4", fill=PAPER, stroke=INK, sw=1.0, text_fill=INK, dash="1.3,2.0")
    )
    body.append(
        text(tx4 + 46.0, 66.2, "Network, secrets, and production", size=8.8, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(
            tx4,
            79.6,
            "Egress, shared credentials, live queues, and deploys;",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx4,
            89.8,
            "outside worker reach unless separately gated.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Ring 3: process boundary (jail, container, or microVM) ───────────────
    body.append(
        rect(r3_x, r3_y, r3_w, r3_h, fill=TINT, stroke=GRAY_DARK, sw=1.15, rx=r3_rx, dash="6.2,3.2")
    )
    tx3 = r2_x  # 32.0 (step-aligned flush with Ring 2's left wall)
    body.extend(
        ring_badge(tx3, 110.4, "Ring 3", fill=PAPER, stroke=GRAY_DARK, sw=1.0, text_fill=INK, dash="3.4,1.8")
    )
    body.append(
        text(
            tx3 + 46.0,
            120.2,
            "Process boundary (jail, container, or microVM)",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx3,
            133.6,
            "Bounds host filesystem, kernel calls, privilege escalation,",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx3,
            143.8,
            "and resource limits; fails closed on denial.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Ring 2: scoped tools and local verification ──────────────────────────
    body.append(rect(r2_x, r2_y, r2_w, r2_h, fill=PAPER, stroke=GRAY_DARK, sw=1.25, rx=r2_rx))
    tx2 = r1_x  # 46.0 (step-aligned flush with Ring 1's left wall)
    body.extend(ring_badge(tx2, 158.4, "Ring 2", fill=GRAY_LIGHT, stroke=INK, sw=0.85, text_fill=INK))
    body.append(
        text(
            tx2 + 46.0,
            168.2,
            "Scoped tools and local verification",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx2,
            181.6,
            "Per-run helper credentials revoked on exit;",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx2,
            191.8,
            "detached check lane outside candidate write path.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Ring 1 (innermost core): task Git worktree ───────────────────────────
    # Double solid border (heavy ACCENT outer + crisp INK inner keyline) survives grayscale print.
    body.append(rect(r1_x, r1_y, r1_w, r1_h, fill=PAPER, stroke=ACCENT, sw=2.05, rx=r1_rx))
    inset_k = 2.8
    body.append(
        rect(
            r1_x + inset_k,
            r1_y + inset_k,
            r1_w - 2.0 * inset_k,
            r1_h - 2.0 * inset_k,
            fill="none",
            stroke=INK,
            sw=0.85,
            rx=max(1.0, r1_rx - 1.8),
        )
    )
    tx1 = r1_x + 13.0  # 59.0
    tx1_right = r1_x + r1_w - 13.0  # 308.2
    body.extend(ring_badge(tx1, 207.8, "Ring 1", fill=ACCENT, stroke=INK, sw=0.85, text_fill=PAPER))
    body.append(text(tx1 + 46.0, 217.6, "Task Git worktree", size=9.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(tx1, 231.2, "One isolated checkout and branch per attempt;", size=8.0, fill=INK, anchor="start")
    )
    body.append(
        text(
            tx1,
            241.5,
            "edits exit only as sealed commits or a pull request.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(line(tx1, 248.2, tx1_right, 248.2, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            tx1,
            258.5,
            "Branch isolation only: shares host kernel and sockets.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Upward bracket anchored strictly beneath Ring 2's outer edges ────────
    tick_top = r2_bot + 1.5  # 281.0 (clears Ring 2 stroke cleanly)
    brk_y = 292.2
    bp_w, bp_h = 202.0, 16.0
    bp_x = cx - bp_w / 2.0  # 82.6
    bp_r = bp_x + bp_w  # 284.6
    bp_y = brk_y - bp_h / 2.0  # 284.2 (4.7 pt below r2_bot; 8.8 pt above r3_bot = 309.0)
    # Left and right bracket rails (50.6 pt horizontal arm on each side)
    body.append(line(r2_x, tick_top, r2_x, brk_y, stroke=INK, sw=1.05))
    body.append(line(r2_x, brk_y, bp_x, brk_y, stroke=INK, sw=1.05))
    body.append(line(bp_r, brk_y, r2_right, brk_y, stroke=INK, sw=1.05))
    body.append(line(r2_right, brk_y, r2_right, tick_top, stroke=INK, sw=1.05))
    body.append(rect(bp_x, bp_y, bp_w, bp_h, fill=PAPER, stroke=INK, sw=0.95, rx=3.0))
    body.append(
        text(
            cx,
            brk_y + 2.6,
            "Worktree-only profile (trusted_local) stops here",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # ── Bottom outward blast-radius axis arrow spanning Ring 4 width ─────────
    axis_y = r4_bot + 15.0  # 337.0
    head_len = 7.4
    head_half_w = 2.8
    halo_w = 208.0
    halo_h = 13.0
    halo_l = cx - halo_w / 2.0  # 79.6
    halo_r = cx + halo_w / 2.0  # 287.6
    # Left outward shaft (bare visible shaft: 79.6 - (4.0 + 7.4) = 68.2 pt >= 12 pt)
    body.append(line(halo_l, axis_y, mx + head_len - 1.0, axis_y, stroke=INK, sw=1.15))
    body.append(
        filled_triangle(
            [(mx + head_len, axis_y - head_half_w), (mx + head_len, axis_y + head_half_w), (mx, axis_y)],
            INK,
        )
    )
    # Right outward shaft (bare visible shaft: (363.2 - 7.4) - 287.6 = 68.2 pt >= 12 pt)
    body.append(line(halo_r, axis_y, right - head_len + 1.0, axis_y, stroke=INK, sw=1.15))
    body.append(
        filled_triangle(
            [
                (right - head_len, axis_y - head_half_w),
                (right - head_len, axis_y + head_half_w),
                (right, axis_y),
            ],
            INK,
        )
    )
    # Opaque paper knockout halo behind axis caption
    body.append(rect(halo_l, axis_y - halo_h / 2.0, halo_w, halo_h, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(
            cx,
            axis_y + 2.7,
            "Wider blast radius per mistaken or injected tool call",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # ── Compact monochrome-safe legend ───────────────────────────────────────
    body.append(line(mx, 350.8, right, 350.8, stroke=GRAY_LIGHT, sw=0.85))
    leg_yc = 362.4
    leg_ty = 365.1
    sw_w, sw_h = 16.0, 10.6
    sw_y = leg_yc - sw_h / 2.0

    # Swatch 1: Ring 1 double solid
    lx1 = mx
    body.append(rect(lx1, sw_y, sw_w, sw_h, fill=PAPER, stroke=ACCENT, sw=1.8, rx=1.8))
    body.append(rect(lx1 + 2.5, sw_y + 2.5, sw_w - 5.0, sw_h - 5.0, fill="none", stroke=INK, sw=0.85, rx=0.6))
    body.append(text(lx1 + sw_w + 4.8, leg_ty, "Double: core", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Ring 2 single solid
    lx2 = 88.0
    body.append(rect(lx2, sw_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=1.25, rx=1.8))
    body.append(text(lx2 + sw_w + 4.8, leg_ty, "Solid: tools", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Ring 3 dashed tint
    lx3 = 169.0
    body.append(rect(lx3, sw_y, sw_w, sw_h, fill=TINT, stroke=GRAY_DARK, sw=1.15, rx=1.8, dash="3.8,2.0"))
    body.append(text(lx3 + sw_w + 4.8, leg_ty, "Dashed tint: process", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: Ring 4 hatched dotted (step >= 5.0 pt, sw >= 0.85 pt)
    lx4 = 281.0
    body.append(rect(lx4, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.extend(
        rounded_diag_hatch(lx4, sw_y, sw_w, sw_h, rx=1.8, step=5.2, stroke=GRAY_LIGHT, sw=0.90, inset=0.8)
    )
    body.append(rect(lx4, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.1, rx=1.8, dash="1.3,2.0"))
    body.append(text(lx4 + sw_w + 4.8, leg_ty, "Hatched: external", size=8.0, fill=INK, anchor="start"))

    # ── Two-line conceptual grounding note ───────────────────────────────────
    body.append(
        text(
            mx,
            379.0,
            "Conceptual diagram. A Git worktree bounds only Rings 1 and 2; blocking host damage,",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            389.2,
            "secret exfiltration, and external writes requires distinct boundaries at Rings 3 and 4.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch09" / "fig-09-3-blast-radius-rings"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    assert "\u2014" not in content, "SVG source must not contain em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    src.write_text(content, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch09_blast_radius: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
