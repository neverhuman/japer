#!/usr/bin/env python3
"""Draw Figure 18-3: Power measurement boundaries for an always-listening voice device.

Chapter 18 nested architectural boundary diagram (Section 18.5.2,
s05-speech-recognition-on-a-power-budget.md) built using tools/figures/theme.py:
- Four left-weighted nested rounded rectangular scopes keeping every label horizontal,
  sentence-case, and >= 8.0 pt in Linux Biolinum O at full text width (5.10 in = 367.2 pt):
  - Scope 4 (outermost): opaque PAPER base overlaid with analytically clipped pure-vector
    45-degree diagonal hatching (GRAY_LIGHT, step = 6.0 pt, sw = 0.85 pt; cutouts behind the
    label card and Scope 3), double solid INK border (outer 1.35 pt + inner 0.85 pt keyline
    inset 2.8 pt), and an opaque PAPER label card bearing a double-bordered badge 4 for
    "Whole device at battery or wall meter".
  - Scope 3: opaque unhatched PAPER fill, 1.15 pt dashed GRAY_DARK border (dash 6.0,3.0),
    and a dashed-bordered white badge 3 for "Full SoC package and rail".
  - Scope 2: opaque TINT fill (#F1F1EE), single 1.20 pt solid INK border, and a GRAY_LIGHT
    badge 2 framed in INK for "Process CPU energy" (plain JSR sleep-gate scope).
  - Scope 1 (innermost): heavy 1.75 pt solid ACCENT perimeter with an inverted solid ACCENT
    top-rounded header bar carrying an inverted white-on-INK badge 1 and bold white title
    for "CPU core energy registers" (plain JSR live-mode scope), over a crisp opaque PAPER
    body well separated by a 0.85 pt INK rule.
- Below Scope 4, an aligned architectural scale bar contrasts Scope 1's horizontal span
  (ACCENT upward-ticked bracket with opaque PAPER knockout halo) against a bold right-pointing
  INK stepped expansion arrow across the exposed right edges of Scopes 1 through 4 (bare
  visible shaft 61.5 pt >> 12.0 pt minimum), connected by short dashed projection ticks and
  labeled "Uncounted subsystems expand outward (1 to 4)".
- Below the expansion bar sits a four-cell TINT comparison-controls strip listing the four
  paired-comparison controls labeled A through D (distinct from boundary numerals 1 through 4):
  Device and thermal state, Mode (live vs. final), Named comparator, and Speech duty cycle.
- Compact single-row monochrome-safe legend matching all four nested styles and a two-line
  reference-diagram footer directing readers to the caption for ledger sources.

Reference diagram (Data: none; no numeric claim; ledger IDs live in the caption and spec Data
line rather than visible artwork). Complies with Amazon KDP paperback print rules (367.2 pt
width, 424.0 pt height <= 545.0 pt, pure vector, zero rasters, Linux Biolinum O >= 8.0 pt
everywhere, every non-zero stroke >= 0.85 pt, zero em dashes, bare arrow shafts >= 12.0 pt
stopping >= 0.70 pt clear of box edges, and redundant non-color encodings for black-ink print).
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

WIDTH_PT = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
HEIGHT_PT = 424.0  # fits one 7 x 10 in KDP page with caption (<= 545.0 pt)

TITLE = "Power measurement boundaries for an always-listening voice device"
SUBTITLE = "Each outer meter encloses inner layers and adds subsystems hidden from inner counters"

CAPTION = (
    "Figure 18-3. Four nested power measurement boundaries for an always-listening voice device, "
    "from CPU core energy registers to whole-device meter readings, with four controls required "
    "for paired comparison (reference scopes for R-VX-01, R-VX-04, and unrun E-6a)."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (also reused as SVG <desc>).
ALT = (
    "Four left-weighted nested rounded rectangles showing widening power measurement boundaries "
    "for an always-listening voice device from innermost to outermost. "
    "Scope 4, the outermost rectangle framed by a double solid black border over white paper "
    "filled with light gray diagonal hatching, holds a crisp white label card with a "
    "double-bordered badge 4 titled Whole device at battery or wall meter and a dashed tag "
    "reading Target: not yet run. It notes that Scope 4 adds microphone ADC, speaker amplifier, "
    "radio, battery conversion, and thermal losses, and is the only boundary that answers true "
    "battery life or wall-power questions. "
    "Scope 3, nested inside on unhatched white paper with a dashed dark gray border and a "
    "dashed white badge 3, is titled Full SoC package and rail with a dashed tag reading Board "
    "rail sensor. It notes that Scope 3 adds DRAM controller, shared caches, DSP, NPU, and SoC "
    "idle floor, capturing memory traffic while missing off-chip audio, radio, and losses. "
    "Scope 2, nested inside on a light gray tint fill with a single solid black border and a "
    "light gray badge 2, is titled Process CPU energy with a bordered white tag reading JSR "
    "sleep-gate scope. It notes that Scope 2 adds worker threads, sleep-gate wakeups, and OS "
    "scheduling, covering app-process CPU only with no whole-machine or battery claim. "
    "Scope 1, the innermost core framed by a heavy solid accent border with an inverted dark "
    "accent header bar, a dark badge 1, bold white title CPU core energy registers, and a white "
    "tag reading JSR live-mode scope over a white lower body well, notes idle-subtracted core "
    "counters for active core work only, excluding outer rails, idle, and radio. "
    "Because each outer scope steps farther outward on the right edge, short dashed vertical "
    "projection ticks align the right walls of Scopes 1 through 4 down to a horizontal scale bar "
    "below Scope 4. On the left, an accent upward-ticked bracket spans Scope 1 around a knockout "
    "label reading Measured by Scope 1 core counter. On the right, a bold black arrow points "
    "rightward across ticks for Scopes 2 and 3 to Scope 4 above bold text reading Uncounted "
    "subsystems expand outward (1 to 4). "
    "Beneath the scale bar, a four-cell light gray tinted strip titled Four controls required "
    "alongside the boundary for a paired comparison lists A. Device and thermal state (same chip, "
    "warm), B. Mode (live vs. final) (no cross-mode swap), C. Named comparator (equal elapsed "
    "audio), and D. Speech duty cycle (silence to dense). "
    "Below a light rule sit a single-row legend decoding the four grayscale-safe boundary styles "
    "(inverted bar for core, solid tint for process, dashed border for SoC rail, and double-bordered "
    "hatch for meter) and a two-line note stating that this is a reference diagram with no numeric "
    "claim, cuts inside Scope 1 leave outer DRAM, idle, radio, and audio costs unmeasured, and "
    "sources appear in the caption."
)

SPEC = """# Figure 18-3: {title}

- **Figure ID:** fig-18-3 (`figures/ch18/fig-18-3-power-boundary.svg`)
- **Title:** {title}
- **Kind:** nested architectural boundary diagram (four left-weighted nested rounded rectangles with stepped right-edge expansion axis and four-cell comparison-controls strip; all labels horizontal, sentence-case, and at least 8.0 pt; `docs/04-format.md`, Figures)
- **Section:** 18.5.2 (Measuring Honestly: Device Boundary, Mode, Comparator, Duty Cycle, `s05-speech-recognition-on-a-power-budget.md`)
- **Purpose:** contrast component-level CPU core energy registers and process CPU accounting against full SoC rail and whole-device battery or wall power so readers place any always-listening voice efficiency claim inside its true scope alongside the four required paired-comparison controls
- **Data:** none; reference boundary diagram (makes no numeric claim; names reference scopes contextual to Section 18.5, mapping Scope 1 to `R-VX-01`, Scope 2 to `R-VX-04`, and Scope 4 to unrun target `E-6a`; plain `JSR` naming; raw ledger IDs are kept in the caption and this `Data` line rather than visible artwork)
- **Elements:** opaque white backdrop at full 5.10 in (367.2 pt) text width by 424.0 pt height; header containing bold title (`10.0 pt`), subtitle (`8.0 pt`) noting that each outer meter encloses inner layers and adds hidden subsystems, and a full-width `0.90 pt` black rule. Four left-weighted nested rounded rectangles inset `9.0 to 9.2 pt` along the left and bottom margins and `22.0 to 22.4 pt` along the right staircase so every uncounted outer tier steps visibly rightward, encoded redundantly for grayscale print across nesting depth, border style/weight, interior fill/hatch, and badge treatment: Scope 4 (outermost, `359.2 by 244.5 pt`, `rx 5.2`, double solid black border pairing an outer `1.35 pt` frame with an inner `0.85 pt` keyline inset `2.8 pt`, opaque white base with analytically clipped pure-vector 45-degree diagonal light-gray hatching at `6.0 pt` step and `0.85 pt` stroke, zero `<pattern>` fill) containing an opaque white rounded label card (`336.0 by 46.5 pt`, `0.85 pt` black border, double-bordered white badge `4`, bold title `Whole device at battery or wall meter`, dashed tag `Target: not yet run`, and two lines covering mic ADC, speaker amp, radio, battery conversion, and thermal losses); Scope 3 (`322.0 by 169.5 pt`, `rx 4.2`, opaque unhatched white fill, `1.15 pt` dashed dark-gray border `6.0,3.0`, dashed white badge `3`, bold title `Full SoC package and rail`, dashed tag `Board rail sensor`, and two lines covering DRAM controller, shared caches, DSP, NPU, and SoC idle floor); Scope 2 (`291.0 by 109.5 pt`, `rx 3.6`, opaque light-gray tint fill `#F1F1EE`, single `1.20 pt` solid black border, light-gray badge `2`, bold title `Process CPU energy`, solid white tag `JSR sleep-gate scope`, and two lines covering worker threads, sleep-gate wakeups, and OS scheduling with no whole-machine claim); and Scope 1 (innermost, `260.0 by 49.5 pt`, `rx 3.0`, heavy `1.75 pt` solid accent perimeter with a full-width inverted solid accent top-rounded header bar carrying a white-on-black badge `1`, bold white title `CPU core energy registers`, and a high-contrast white tag `JSR live-mode scope`, separated by a `0.85 pt` black rule from an opaque white body well noting idle-subtracted core counters for active core work only). Short vertical `0.85 pt` dashed projection ticks tie Scope 1's left wall (`x = 34.0 pt`) and the right walls of Scopes 1 through 4 (`x = 294.0, 316.0, 338.0, 363.2 pt`) to a horizontal scale bar beneath Scope 4: on the left, a `0.95 pt` accent upward-ticked bracket spans Scope 1 (`x = 34.0 to 291.5 pt`) behind an opaque white knockout halo reading `Measured by Scope 1 core counter`; on the right, a `1.45 pt` solid black horizontal arrow with tick marks at Scopes 2 and 3 points rightward to Scope 4 (filled triangular head, `61.5 pt` visible bare shaft, `0.70 pt` clear of the origin bar) above bold text reading `Uncounted subsystems expand outward (1 to 4)`. Beneath the scale bar sits a bold lead-in (`Four controls required alongside the boundary for a paired comparison`) over a unified `359.2 by 38.5 pt` light-gray tinted strip (`1.00 pt` black outer border, `0.85 pt` dark-gray vertical dividers, four equal `89.8 pt` cells labeled `A` through `D` so controls stay distinct from boundary numbers `1` through `4`): `A. Device and thermal state` (`Same chip, warm`), `B. Mode (live vs. final)` (`No cross-mode swap`), `C. Named comparator` (`Equal elapsed audio`), and `D. Speech duty cycle` (`Silence to dense`). Below a `0.85 pt` light-gray divider sit a single-row legend with four matched pure-vector swatches (`Inverted: core`, `Solid tint: process`, `Dashed: SoC rail`, `Double hatch: meter`; hatch swatch at `5.2 pt` step and `0.85 pt` stroke) and a two-line reference footer directing readers to the sources in the caption.
- **The one thing to see:** Shrinking energy inside the innermost CPU core register boundary leaves outer DRAM, idle, radio, and audio-frontend costs unmeasured.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch18_power_boundary.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector arrowhead with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def top_rounded_rect_path(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded on the top corners only."""
    r = max(0.0, min(r, w / 2.0, h))
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"H{x + w - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"V{y + h:.2f} "
        f"H{x:.2f} "
        f"V{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def _clip_line_to_rounded_rect(
    u1: float,
    u2: float,
    c: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float] | None:
    """Trim [u1, u2] on y = c - x (x = u) to remain inside rounded rect [0, w] x [0, h]."""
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


def _subtract_interval(
    segs: list[tuple[float, float]],
    cut_lo: float,
    cut_hi: float,
) -> list[tuple[float, float]]:
    """Subtract open interval (cut_lo, cut_hi) from sorted non-overlapping segments."""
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
    sw: float = 0.85,
    inset: float = 0.8,
    holes: list[tuple[float, float, float, float, float]] | None = None,
    min_len: float = 1.4,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal vector hatch lines inside a rounded rect."""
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
            for hx, hy, hw, hh, hr in holes or []:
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


def scope_pill(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.85,
    text_fill: str = INK,
    dash: str = "",
) -> list[str]:
    """Emit a crisp right-aligned metadata tag pill inside a boundary header."""
    return [
        rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=2.2, dash=dash),
        text(x + w / 2.0, y + h / 2.0 + 2.6, label, size=8.0, fill=text_fill, anchor="middle"),
    ]


def num_badge(
    x: float,
    y: float,
    w: float,
    h: float,
    digit: str,
    fill: str,
    stroke: str,
    sw: float,
    text_fill: str,
    dash: str = "",
    double_inset: float = 0.0,
) -> list[str]:
    """Emit a monochrome-distinct numbered badge identifying Scopes 1 through 4."""
    parts = [rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=2.2, dash=dash)]
    if double_inset > 0.0:
        parts.append(
            rect(
                x + double_inset,
                y + double_inset,
                w - 2.0 * double_inset,
                h - 2.0 * double_inset,
                fill="none",
                stroke=stroke,
                sw=0.85,
                rx=max(0.6, 2.2 - double_inset * 0.7),
            )
        )
    parts.append(
        text(x + w / 2.0, y + h / 2.0 + 2.7, digit, size=8.0, weight="bold", fill=text_fill, anchor="middle")
    )
    return parts


def draw() -> str:
    W = WIDTH_PT
    H = HEIGHT_PT
    mx = 4.0
    right = W - mx  # 363.2 pt
    cw = right - mx  # 359.2 pt

    # Opaque paper backdrop (KDP print safety; zero stroke).
    body: list[str] = [rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0)]

    # Header
    body.append(text(mx, 14.8, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 26.2, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 33.2, right, 33.2, stroke=INK, sw=0.90))

    # Nested geometry: tight 9.0-9.2 pt left/bottom wrap, wide 22.0-22.4 pt right staircase.
    x4, y4, w4, h4, rx4 = 4.0, 41.5, cw, 244.5, 5.2
    key4 = 2.8  # inner keyline inset for Scope 4 double border
    r4 = x4 + w4  # 363.2
    bot4 = y4 + h4  # 286.0

    p4_x, p4_y, p4_w, p4_h, p4_rx = 16.0, 50.5, 336.0, 46.5, 3.0  # right edge 352.0

    x3, y3, w3, h3, rx3 = 16.0, 104.5, 322.0, 169.5, 4.2
    r3 = x3 + w3  # 338.0
    bot3 = y3 + h3  # 274.0

    x2, y2, w2, h2, rx2 = 25.0, 155.5, 291.0, 109.5, 3.6
    r2 = x2 + w2  # 316.0
    bot2 = y2 + h2  # 265.0

    x1, y1, w1, h1, rx1 = 34.0, 206.5, 260.0, 49.5, 3.0
    r1 = x1 + w1  # 294.0
    bot1 = y1 + h1  # 256.0
    hdr1_h = 21.2

    # Scope 4 (outermost): Whole device at battery or wall meter
    body.append(rect(x4, y4, w4, h4, fill=PAPER, stroke="none", sw=0, rx=rx4))
    body.extend(
        rounded_diag_hatch(
            x4,
            y4,
            w4,
            h4,
            rx=rx4,
            step=6.0,
            stroke=GRAY_LIGHT,
            sw=0.85,
            inset=key4 + 0.3,
            holes=[
                (p4_x, p4_y, p4_w, p4_h, p4_rx),
                (x3, y3, w3, h3, rx3),
            ],
        )
    )
    body.append(rect(x4, y4, w4, h4, fill="none", stroke=INK, sw=1.35, rx=rx4))
    body.append(
        rect(
            x4 + key4,
            y4 + key4,
            w4 - 2.0 * key4,
            h4 - 2.0 * key4,
            fill="none",
            stroke=INK,
            sw=0.85,
            rx=max(1.2, rx4 - key4 + 0.4),
        )
    )

    # Opaque label card inside Scope 4 top hatched margin
    body.append(rect(p4_x, p4_y, p4_w, p4_h, fill=PAPER, stroke=INK, sw=0.85, rx=p4_rx))
    tx4 = p4_x + 8.0  # 24.0
    body.extend(num_badge(tx4, 55.3, 20.0, 15.0, "4", PAPER, INK, 1.10, INK, double_inset=2.2))
    body.append(
        text(tx4 + 25.5, 65.6, "Whole device at battery or wall meter", size=8.7, weight="bold", fill=INK, anchor="start")
    )
    body.extend(
        scope_pill(p4_x + p4_w - 8.0 - 88.0, 55.9, 88.0, 13.8, "Target: not yet run", PAPER, INK, 0.85, INK, dash="3.0,2.0")
    )
    body.append(
        text(
            tx4,
            80.4,
            "+ Adds mic ADC, speaker amp, radio, battery conversion, and thermal losses.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx4,
            90.6,
            "Only boundary that answers true battery life or wall-power questions.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Scope 3: Full SoC package and rail
    body.append(rect(x3, y3, w3, h3, fill=PAPER, stroke=GRAY_DARK, sw=1.15, rx=rx3, dash="6.0,3.0"))
    tx3 = x2  # 25.0 (step-aligned with Scope 2 left wall)
    body.extend(num_badge(tx3, 111.5, 20.0, 14.5, "3", PAPER, GRAY_DARK, 1.05, INK, dash="3.2,1.8"))
    body.append(text(tx3 + 25.5, 121.5, "Full SoC package and rail", size=8.7, weight="bold", fill=INK, anchor="start"))
    body.extend(
        scope_pill(r3 - 9.0 - 82.0, 111.8, 82.0, 13.8, "Board rail sensor", PAPER, GRAY_DARK, 0.85, GRAY_DARK, dash="3.2,1.8")
    )
    body.append(
        text(
            tx3,
            136.3,
            "+ Adds DRAM controller, shared caches, DSP, NPU, and SoC idle floor.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx3,
            146.5,
            "Captures memory traffic; misses off-chip audio, radio, and losses.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Scope 2: Process CPU energy
    body.append(rect(x2, y2, w2, h2, fill=TINT, stroke=INK, sw=1.20, rx=rx2))
    tx2 = x1  # 34.0 (step-aligned with Scope 1 left wall)
    body.extend(num_badge(tx2, 162.5, 20.0, 14.5, "2", GRAY_LIGHT, INK, 0.90, INK))
    body.append(text(tx2 + 25.5, 172.5, "Process CPU energy", size=8.7, weight="bold", fill=INK, anchor="start"))
    body.extend(scope_pill(r2 - 9.0 - 94.0, 162.8, 94.0, 13.8, "JSR sleep-gate scope", PAPER, INK, 0.85, INK))
    body.append(
        text(
            tx2,
            187.3,
            "+ Adds worker threads, sleep-gate wakeups, and OS scheduling.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx2,
            197.5,
            "App-process CPU only; no whole-machine or battery claim.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Scope 1 (innermost): CPU core energy registers
    body.append(rect(x1, y1, w1, h1, fill=PAPER, stroke="none", sw=0, rx=rx1))
    body.append(top_rounded_rect_path(x1, y1, w1, hdr1_h, rx1, fill=ACCENT))
    body.append(line(x1, y1 + hdr1_h, r1, y1 + hdr1_h, stroke=INK, sw=0.85))
    body.append(rect(x1, y1, w1, h1, fill="none", stroke=ACCENT, sw=1.75, rx=rx1))

    tx1 = x1 + 9.0  # 43.0
    body.extend(num_badge(tx1, 210.1, 18.5, 14.0, "1", INK, PAPER, 0.85, PAPER))
    body.append(
        text(tx1 + 23.0, 219.9, "CPU core energy registers", size=8.6, weight="bold", fill=PAPER, anchor="start")
    )
    body.extend(scope_pill(r1 - 8.0 - 86.0, 210.3, 86.0, 13.6, "JSR live-mode scope", PAPER, INK, 0.85, INK))
    body.append(
        text(
            tx1,
            239.0,
            "Idle-subtracted core counters (active core work only).",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            tx1,
            249.4,
            "Narrowest scope; excludes outer rails, idle, and radio.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Aligned stepped outward-expansion bar directly beneath Scope 4
    axis_y = 298.5
    # Dashed projection witness lines stopping >= 0.9 pt clear of each scope's outer stroke.
    body.append(line(x1, bot1 + 1.9, x1, 292.6, stroke=ACCENT, sw=0.85, dash="2.2,2.0"))
    body.append(line(r1, bot1 + 1.9, r1, 294.0, stroke=GRAY_DARK, sw=0.85, dash="2.2,2.0"))
    body.append(line(r2, bot2 + 1.6, r2, 294.4, stroke=GRAY_DARK, sw=0.85, dash="2.2,2.0"))
    body.append(line(r3, bot3 + 1.6, r3, 294.4, stroke=GRAY_DARK, sw=0.85, dash="2.2,2.0"))
    body.append(line(r4, bot4 + 1.7, r4, 294.2, stroke=GRAY_DARK, sw=0.85, dash="2.2,2.0"))

    # Left upward-ticked bracket matching Scope 1's exact measured span
    brk_r = r1 - 2.5  # 291.5
    body.append(line(x1, 293.8, x1, axis_y, stroke=ACCENT, sw=0.95))
    body.append(line(x1, axis_y, brk_r, axis_y, stroke=ACCENT, sw=0.95))
    body.append(line(brk_r, axis_y, brk_r, 293.8, stroke=ACCENT, sw=0.95))
    brk_cx = (x1 + brk_r) / 2.0  # 162.75
    halo_w, halo_h = 132.0, 12.6
    body.append(rect(brk_cx - halo_w / 2.0, axis_y - halo_h / 2.0, halo_w, halo_h, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(brk_cx, axis_y + 2.7, "Measured by Scope 1 core counter", size=8.0, weight="bold", fill=ACCENT, anchor="middle")
    )

    # Rightward outward expansion arrow across right edges of Scopes 1 -> 2 -> 3 -> 4
    head_len = 7.0
    head_half_w = 3.1
    shaft_tuck = 1.0
    arr_x0 = r1 + 0.7  # 294.7 (stops 0.70 pt clear of origin bar at r1 = 294.0)
    arr_tip = r4  # 363.2
    head_base = arr_tip - head_len  # 356.2 (visible bare shaft: 356.2 - 294.7 = 61.5 pt >= 12 pt)
    body.append(line(r1, axis_y - 3.3, r1, axis_y + 3.3, stroke=INK, sw=1.10))
    body.append(line(arr_x0, axis_y, head_base + shaft_tuck, axis_y, stroke=INK, sw=1.45))
    body.append(line(r2, axis_y - 2.8, r2, axis_y + 2.8, stroke=INK, sw=0.90))
    body.append(line(r3, axis_y - 2.8, r3, axis_y + 2.8, stroke=INK, sw=0.90))
    body.append(
        filled_triangle(
            [(head_base, axis_y - head_half_w), (head_base, axis_y + head_half_w), (arr_tip, axis_y)],
            INK,
        )
    )
    body.append(
        text(r4, 311.0, "Uncounted subsystems expand outward (1 to 4)", size=8.0, weight="bold", fill=INK, anchor="end")
    )

    # Four required paired-comparison controls strip (labeled A to D, distinct from Scopes 1 to 4)
    body.append(
        text(
            mx,
            326.6,
            "Four controls required alongside the boundary for a paired comparison",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    sy, sh = 331.5, 38.5
    body.append(rect(mx, sy, cw, sh, fill=TINT, stroke=INK, sw=1.00, rx=2.6))
    cell_w = cw / 4.0  # 89.8 pt each
    controls = [
        ("A. Device and", "thermal state", "Same chip, warm"),
        ("B. Mode", "(live vs. final)", "No cross-mode swap"),
        ("C. Named", "comparator", "Equal elapsed audio"),
        ("D. Speech", "duty cycle", "Silence to dense"),
    ]
    for idx, (top_a, top_b, hint) in enumerate(controls):
        cx0 = mx + idx * cell_w
        ccx = cx0 + cell_w / 2.0
        if idx > 0:
            body.append(line(cx0, sy, cx0, sy + sh, stroke=GRAY_DARK, sw=0.85))
        body.append(text(ccx, sy + 11.0, top_a, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(ccx, sy + 20.5, top_b, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(line(cx0 + 6.0, sy + 24.4, cx0 + cell_w - 6.0, sy + 24.4, stroke=GRAY_LIGHT, sw=0.85))
        body.append(text(ccx, sy + 33.4, hint, size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Compact single-row monochrome-safe legend
    body.append(line(mx, 377.5, right, 377.5, stroke=GRAY_LIGHT, sw=0.85))
    leg_yc = 389.0
    leg_ty = 391.7
    sw_w, sw_h = 17.0, 11.4
    sw_y = leg_yc - sw_h / 2.0

    # Swatch 1: inverted accent header bar over white core
    lx1 = mx
    body.append(rect(lx1, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0, rx=1.6))
    body.append(top_rounded_rect_path(lx1, sw_y, sw_w, sw_h * 0.52, 1.6, fill=ACCENT))
    body.append(rect(lx1, sw_y, sw_w, sw_h, fill="none", stroke=ACCENT, sw=1.40, rx=1.6))
    body.append(text(lx1 + sw_w + 4.8, leg_ty, "Inverted: core", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: solid border with light tint fill
    lx2 = 86.0
    body.append(rect(lx2, sw_y, sw_w, sw_h, fill=TINT, stroke=INK, sw=1.15, rx=1.6))
    body.append(text(lx2 + sw_w + 4.8, leg_ty, "Solid tint: process", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: dashed border on unhatched white paper
    lx3 = 181.5
    body.append(rect(lx3, sw_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=1.10, rx=1.6, dash="3.8,2.0"))
    body.append(text(lx3 + sw_w + 4.8, leg_ty, "Dashed: SoC rail", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: double solid border with diagonal vector hatching (step >= 5.0, sw >= 0.85)
    lx4 = 272.0
    body.append(rect(lx4, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0, rx=1.6))
    body.extend(rounded_diag_hatch(lx4, sw_y, sw_w, sw_h, rx=1.6, step=5.2, stroke=GRAY_LIGHT, sw=0.85, inset=2.1))
    body.append(rect(lx4, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.05, rx=1.6))
    body.append(rect(lx4 + 2.2, sw_y + 2.2, sw_w - 4.4, sw_h - 4.4, fill="none", stroke=INK, sw=0.85, rx=0.5))
    body.append(text(lx4 + sw_w + 4.8, leg_ty, "Double hatch: meter", size=8.0, fill=INK, anchor="start"))

    # Two-line reference-diagram footer
    body.append(
        text(
            mx,
            406.0,
            "Reference diagram (no numeric claim). Cuts inside Scope 1 leave outer DRAM,",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            416.2,
            "idle, radio, and audio costs unmeasured. See the sources in the caption.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch18" / "fig-18-3-power-boundary"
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
    print(f"ch18_power_boundary: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
