#!/usr/bin/env python3
"""Draw Figure 19-2: Four containment rings outside the model.

Chapter 19 nested architectural boundary diagram (Section 19.3, Containment)
for The Last Commit, rendered via tools/figures/theme.py at full printed text
width (5.10 in = 367.2 pt):
- Advisory Core 0 (innermost, NOT a security boundary): opaque white fill,
  1.10 pt dotted dark-gray border, dotted white badge, and dotted advisory tag.
- Ring 1 (Tool and grant gate): opaque light-tint fill, 1.20 pt solid ink
  border, and inverted white-on-ink badge marking the first enforcement wall.
- Ring 2 (Workspace and process jail): opaque white fill, 1.20 pt dashed ink
  border, and dashed white badge.
- Ring 3 (Network, file system, and secrets): opaque light-tint fill layered
  with analytically clipped pure-vector 45-degree diagonal hatching (light-gray
  lines at 6.0 pt perpendicular spacing, 1.05 pt stroke, zero <pattern> tags),
  1.35 pt dash-dot ink border, opaque white bordered label card aligned with
  Ring 2's outer edges, and dash-dot light-gray badge.
- Local-host profile stop bracket anchored cleanly beneath Ring 3's outer left
  and right edges inside Ring 4, centered on a tinted stadium pill noting that
  a trusted-local profile stops at Ring 2/3 (not a VM).
- Ring 4 (Host or VM isolation boundary, outermost): opaque white fill, heavy
  double solid border (outer 2.00 pt accent + 2.75 pt white channel + inner
  0.90 pt ink keyline), and inverted white-on-accent badge framed in ink.
- Full-width outward double-headed arrow beneath Ring 4 with filled triangular
  vector heads and an opaque white knockout halo (bare visible shafts > 60 pt
  on each side).
- Full-width tinted reference-mediator strip anchored by a flush-rounded accent
  left rail, framing the three external mediator properties (tamper proof,
  always invoked, small enough to verify).
- Single-row grayscale-safe border/fill swatch legend and one-line italic
  conceptual footer.

Conceptual boundary model (Data: none; stack-specific controls are documented
separately in Chapter 19). Complies with Amazon KDP paperback rules: pure
vector, zero raster <image> elements, opaque white backdrop, Linux Biolinum O
only (>= 8.0 pt), every non-zero stroke >= 0.85 pt, zero em dashes in visible
text or SVG source, and redundant non-color encodings for B&W print.

    python3 tools/figures/ch19_containment_rings.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 494.0  # 6.86 in, strictly <= 545.0 pt KDP single-page ceiling with caption
MX = 4.0
RIGHT = W - MX
LIVE_W = RIGHT - MX  # 359.2 pt
CENTER_X = W / 2.0  # 183.6 pt

TITLE = "Four containment rings outside the model"
SUBTITLE = "Prompts advise; nested external barriers restrict what arbitrary model output can reach"
CAPTION = (
    "Figure 19-2. Four nested external containment rings around an untrusted model core, "
    "paired with the boundary where a local-host profile stops."
)

# Strictly zero double quotes, curly braces, ledger IDs, or em dashes in ALT / <desc>.
ALT = (
    "Five nested rounded rectangles stacked so Core 0 sits near the top and Rings 1 "
    "through 4 wrap around its top, left, and right sides while stepping outward down "
    "the diagram, above an outward arrow, a mediator property bar, and a swatch legend. "
    "Core 0, the innermost white rectangle with a dotted dark gray border and a dotted "
    "Core 0 badge, is titled Model and prompt text with an Advisory only tag. It states "
    "that prompts are not a security boundary, arbitrary output is assumed, and untrusted "
    "text and operator prompts share one context. "
    "Ring 1, enclosing Core 0 in a light tinted box with a solid black border and an "
    "inverted black Ring 1 badge, is titled Tool and grant gate and tagged First "
    "enforcement wall. It covers allowlisted actions, read-only default, expiry, and hard "
    "stop, blocking disallowed tool calls and broad standing credentials. "
    "Ring 2, enclosing Ring 1 in a white box with a dashed black border and a dashed white "
    "Ring 2 badge, is titled Workspace and process jail and tagged Local runtime boundary. "
    "It covers per-task checkout, non-root execution, and pull-request-only egress, "
    "blocking writes outside the task workspace and direct branch push. "
    "Ring 3, enclosing Ring 2 in a light tinted box filled with diagonal light gray vector "
    "hatching and bordered with a dash-dot black line, holds an opaque white bordered label "
    "card with a dash-dot light gray Ring 3 badge titled Network, file system, and secrets "
    "and tagged Egress and key boundary. It covers deny-by-default egress, scoped file "
    "access, and no ambient keys, blocking unlisted outbound calls and secret reads while "
    "noting overt versus covert exit channels. "
    "Directly beneath Ring 3 inside Ring 4, an upward solid black bracket anchored to "
    "Ring 3 holds a tinted pill stating Local-host stop: trusted-local ends at Ring 2 or 3, "
    "not a VM. "
    "Ring 4, the outermost white box framed by a heavy double solid border with an outer "
    "teal frame, white channel, inner black keyline, and an inverted teal Ring 4 badge, "
    "is titled Host or VM isolation boundary and tagged Separate kernel or host. It covers "
    "a dedicated VM or separate machine isolating the host kernel and notes that if "
    "omitted, trusted-local stops at Ring 2 or 3, leaving a hostile host out of scope. "
    "Beneath Ring 4, a full-width horizontal double-headed black arrow interrupted by a "
    "white halo reads Stronger containment outward: removing a ring widens reach. "
    "Below the arrow, a shaded horizontal bar with a solid teal left stripe states that "
    "external enforcement holds whatever the model emits and frames three mediator "
    "properties in separate white tiles: 1. Tamper proof, 2. Always invoked, and "
    "3. Small enough to verify. "
    "A single-row legend at the bottom matches five bordered swatches to Core dotted, "
    "R1 solid tint, R2 dashed, R3 hatched, and R4 double, followed by an italic note "
    "stating that this is a conceptual boundary model and stack-specific controls appear "
    "separately in the chapter text."
)

SPEC = """# Figure 19-2: {title}

- **Figure ID:** fig-19-2 (`figures/ch19/fig-19-2-containment-rings.svg`)
- **Title:** {title}
- **Kind:** nested architectural boundary diagram (five concentric rounded rectangles with left-aligned horizontal sentence-case bands; `docs/04-format.md`, Figures)
- **Section:** 19.3 (Containment, after `19.3.3` opener; cross-referenced in `19.3.1` and `19.3.2`)
- **Purpose:** Separate advisory prose instructions inside the model core from four nested external containment rings, showing what each ring blocks, which profile omits host or VM isolation, and what remains outside a local boundary.
- **Data:** none (conceptual boundary model; stack-specific controls are treated separately in Chapter 19 prose and the Engine Room box; lineage traces `L-Ch19-2` for exit channels and `L-Ch19-3` for external reference validation mechanism properties; cross-referenced conceptually beside `R-AD-03` and `R-JY-08`).
- **Elements:** Opaque white (`#FFFFFF`) pure-vector backdrop sized at {w:.1f} pt wide by {h:.1f} pt tall ({w_in:.2f} in by {h_in:.2f} in, clearing the 545.0 pt single-page Amazon KDP height limit with caption room). Header band containing bold 10.6 pt title (`{title}`), right-aligned 8.0 pt tinted pill (`Nested boundaries`, 0.85 pt dark-gray solid border), 8.1 pt dark-gray subtitle (`{subtitle}`), and a full-width 1.10 pt solid ink rule. Below the rule sit five nested rounded rectangles wrapped concentrically along their top, left, and right walls while opening downward in reading order from `Core 0` to `Ring 4`, encoded redundantly with nesting depth, unique pill badge styling, monotonically stepped border weight and dash geometry, and alternating surface fills or diagonal vector hatching for B&W KDP legibility: (0) innermost `Core 0` (`275.2` by `52.0` pt, `rx = 3.0`, white fill, `1.10` pt dotted dark-gray border `1.4,2.4`, dotted white `Core 0` badge, bold title `Model and prompt text`, right dotted `Advisory only` tag, `0.85` pt dotted light-gray hairline divider, stating that it is not a security boundary, arbitrary output is assumed, and untrusted text and operator prompts share one context); (1) `Ring 1` (`294.2` by `112.5` pt, `rx = 4.0`, light-tint `#F1F1EE` fill, `1.20` pt solid ink border, inverted white-on-ink `Ring 1` badge, bold title `Tool and grant gate`, right cue `First enforcement wall`, describing allowlisted actions, read-only default, expiry, and hard stop, blocking disallowed tool calls and broad standing credentials); (2) `Ring 2` (`313.2` by `173.0` pt, `rx = 5.0`, white fill, `1.20` pt dashed ink border `6.4,3.2`, dashed white `Ring 2` badge, bold title `Workspace and process jail`, right cue `Local runtime boundary`, describing per-task checkout, non-root process, and PR-only egress, blocking writes outside the task workspace and direct branch push); (3) `Ring 3` (`334.2` by `250.5` pt, `rx = 6.0`, light-tint fill with analytically clipped pure-vector 45-degree diagonal light-gray `#C9C9C6` hatching at `6.0` pt perpendicular spacing and `1.05` pt stroke, `1.35` pt dash-dot ink border `9.0,2.5,1.6,2.5`, containing an opaque white rounded label card aligned with Ring 2's outer edges at `313.2` by `50.0` pt framed in `0.85` pt solid ink, dash-dot light-gray `#C9C9C6` `Ring 3` badge, bold title `Network, file system, and secrets`, right cue `Egress and key boundary`, describing deny-by-default egress, scoped file access, and no ambient keys, blocking unlisted outbound calls and secret reads while noting overt vs. covert exits); an upward `1.05` pt solid ink local-host stop bracket tucked cleanly beneath Ring 3's outer left and right edges (vertical ticks stopping `1.3` pt clear of Ring 3's outer painted border) joined to a centered tinted stadium pill (`0.95` pt solid ink border, reading `Local-host stop: trusted-local ends at Ring 2/3 (not a VM)`); and (4) outermost `Ring 4` (`359.2` by `338.5` pt, white fill, double solid border pairing an outer `2.00` pt accent `#16697A` frame at `rx = 7.5`, a `2.75` pt pure-white separation channel, and an inner `0.90` pt ink keyline inset `4.2` pt at `rx = 4.5`, inverted white-on-accent `Ring 4` badge framed in `0.85` pt ink, bold title `Host or VM isolation boundary`, right cue `Separate kernel or host`, describing a dedicated VM or separate machine isolating the host kernel and noting that if omitted, trusted-local stops at Ring 2/3 leaving a hostile host out of scope). Beneath Ring 4 sits a full-width `1.15` pt solid ink horizontal double-headed outward arrow (`x = 4.0` to `363.2` pt) with pure filled triangular vector heads around an opaque white knockout halo reading `Stronger containment outward: removing a ring widens reach` (bare visible arrow shaft `62.6` pt on each side). Below the arrow sits a full-width rounded light-tint strip (`40.5` pt tall, `1.00` pt solid ink border) anchored by a flush-rounded `4.2` pt solid accent left rail with an `0.85` pt inner ink divider, stating `External enforcement holds whatever the model emits. Three mediator properties:` above three framed white horizontal tiles (`0.85` pt solid ink borders): `1. Tamper proof`, `2. Always invoked`, and `3. Small enough to verify`. Below a `0.85` pt solid light-gray divider sit a five-swatch single-row monochrome-safe legend (`Core: dotted`, `R1: solid tint`, `R2: dashed`, `R3: hatched`, `R4: double`, with `5.2` pt perpendicular spacing and `0.95` pt light-gray hatch strokes on the hatched swatch) and an italic 8.0 pt conceptual footer (`Conceptual boundary model; stack-specific controls are separated in the chapter text.`). All text uses horizontal `Linux Biolinum O` (`8.0` to `10.6` pt), every non-zero stroke is `0.85` to `2.00` pt, and zero em dashes, `<pattern>` fills, transparency attributes, or raster images appear.
- **The one thing to see:** Containment begins outside the dotted prompt box; removing or collapsing an outer ring leaves every threat above it reachable when an agent follows hostile text.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch19_containment_rings.py`. Do not redraw or relabel; change the generator.
"""


def rich_text(
    x: float,
    y: float,
    spans: list[tuple[str, str, str, str]],
    size: float = 8.0,
    anchor: str = "start",
) -> str:
    """Emit one <text> element containing mixed weight/style/fill <tspan> runs.

    Each tuple is (content, weight, style, fill). Any leading/trailing whitespace on a
    segment is placed safely via separate text output with xml:space="preserve" avoided
    on trimmed tags; rsvg-convert honors spaces kept immediately outside bold spans.
    """
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {spans!r}"
    parts: list[str] = []
    for content, weight, style, fill in spans:
        attrs = f'font-weight="{weight}" font-style="{style}" fill="{fill}"'
        parts.append(f"<tspan {attrs}>{escape(content)}</tspan>")
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'text-anchor="{anchor}" xml:space="preserve">{"".join(parts)}</text>'
    )


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure-vector filled triangular arrowhead with stroke=none."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a pure-vector filled strip rounded strictly on the top-left and bottom-left corners."""
    r = min(r, w, h / 2.0)
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def _clip_diag_to_rounded_rect(
    u1: float,
    u2: float,
    c: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float] | None:
    """Clip x-parameter interval [u1, u2] on line y = c - x to rounded rect [0, w] x [0, h]."""
    if r <= 0.0:
        return (u1, u2) if u2 > u1 else None
    corners = (
        (r, r, True, True),
        (w - r, r, False, True),
        (r, h - r, True, False),
        (w - r, h - r, False, False),
    )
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
    perp_step: float = 6.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.75,
    holes: list[tuple[float, float, float, float, float]] | None = None,
    phase: float | None = None,
    min_len: float = 1.4,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal vector hatch lines (y = c - x).

    Perpendicular distance between adjacent strokes equals perp_step (>= 5.0 pt for
    KDP print clarity), and strokes are pure <path> segments (never <pattern> fills)
    so rendering stays deterministic and crisp across rsvg-convert and pdftocairo.
    """
    assert perp_step >= 5.0, f"hatch perpendicular step below 5.0 pt: {perp_step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    ix = x + inset
    iy = y + inset
    iw = w - 2.0 * inset
    ih = h - 2.0 * inset
    ir = max(0.0, rx - inset)
    if iw <= 0.5 or ih <= 0.5:
        return []

    stride = perp_step * math.sqrt(2.0)
    c = stride * 0.5 if phase is None else phase
    inscribed_cuts: list[tuple[float, float, float, float]] = []
    if holes:
        for hx, hy, hw, hh, hr in holes:
            # Leave a small opaque margin overlapping behind each rounded cutout's fill.
            pad = hr + 0.6
            inscribed_cuts.append((hx - ix + pad, hy - iy + 1.0, hw - 2.0 * pad, hh - 2.0))
            inscribed_cuts.append((hx - ix + 1.0, hy - iy + pad, hw - 2.0, hh - 2.0 * pad))

    out: list[str] = []
    min_du = min_len / math.sqrt(2.0)
    while c < iw + ih:
        u1 = max(0.0, c - ih)
        u2 = min(iw, c)
        clipped = _clip_diag_to_rounded_rect(u1, u2, c, iw, ih, ir)
        if clipped is not None:
            segs = [clipped]
            for rx0, ry0, rw, rh in inscribed_cuts:
                if rw <= 0.0 or rh <= 0.0:
                    continue
                cut_lo = max(rx0, c - (ry0 + rh))
                cut_hi = min(rx0 + rw, c - ry0)
                segs = _subtract_interval(segs, cut_lo, cut_hi)
                if not segs:
                    break
            for lo, hi in segs:
                if hi - lo >= min_du:
                    out.append(line(ix + lo, iy + c - lo, ix + hi, iy + c - hi, stroke=stroke, sw=sw))
        c += stride
    return out


def draw_badge(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    fill: str,
    stroke: str,
    text_fill: str,
    sw: float = 0.85,
    dash: str = "",
    style: str = "normal",
    weight: str = "bold",
    rx: float = 2.2,
) -> list[str]:
    """Emit a crisp horizontal pill/badge with centered 8.0 pt Linux Biolinum O label."""
    assert sw >= 0.80, f"badge stroke below 0.80 pt: {sw}"
    cy_base = y + h * 0.5 + 2.65
    return [
        rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash),
        text(x + w * 0.5, cy_base, label, size=8.0, weight=weight, fill=text_fill, style=style),
    ]


def build_svg() -> str:
    body: list[str] = []

    # Opaque pure-white backdrop (no border stroke).
    body.append(f'<rect x="0" y="0" width="{W:.1f}" height="{H:.1f}" fill="{PAPER}" stroke="none"/>')

    # --- Header band ---
    body.append(text(MX, 16.2, TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    pill_w, pill_h = 76.0, 14.4
    body.extend(
        draw_badge(
            RIGHT - pill_w,
            6.0,
            pill_w,
            pill_h,
            "Nested boundaries",
            fill=TINT,
            stroke=GRAY_DARK,
            text_fill=GRAY_DARK,
            sw=0.85,
            weight="normal",
        )
    )
    body.append(text(MX, 29.2, SUBTITLE, size=8.1, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(line(MX, 35.8, RIGHT, 35.8, stroke=INK, sw=1.10))

    # --- Nested rectangle coordinates (outermost Ring 4 inward to advisory Core 0) ---
    # Ring 4: heavy double solid frame (outer 2.00 pt ACCENT + 2.75 pt white channel + inner 0.90 pt INK).
    r4_x, r4_y, r4_w, r4_h, r4_rx = 4.0, 44.5, 359.2, 338.5, 7.5
    r4_inset = 4.2
    r4i_x = r4_x + r4_inset
    r4i_y = r4_y + r4_inset
    r4i_w = r4_w - 2.0 * r4_inset  # 350.8 pt
    r4i_h = r4_h - 2.0 * r4_inset  # 330.1 pt
    r4i_rx = 4.5

    # Ring 3: light-tint diagonally hatched apron + dash-dot 1.35 pt INK border.
    r3_x, r3_y, r3_w, r3_h, r3_rx = 16.5, 57.5, 334.2, 250.5, 6.0
    # Opaque label card inside Ring 3's bottom band (flush with Ring 2 horizontal span).
    r3c_x, r3c_y, r3c_w, r3c_h, r3c_rx = 27.0, 249.5, 313.2, 50.0, 3.0

    # Ring 2: white paper fill + dashed 1.20 pt INK border.
    r2_x, r2_y, r2_w, r2_h, r2_rx = 27.0, 68.5, 313.2, 173.0, 5.0

    # Ring 1: light-tint fill + solid 1.20 pt INK border (first external enforcement wall).
    r1_x, r1_y, r1_w, r1_h, r1_rx = 36.5, 78.0, 294.2, 112.5, 4.0

    # Core 0: white paper fill + dotted 1.10 pt GRAY_DARK border (advisory only, NOT a boundary).
    c0_x, c0_y, c0_w, c0_h, c0_rx = 46.0, 87.5, 275.2, 52.0, 3.0

    # --- Paint outer-to-inner nested frames ---
    # Ring 4 outer accent frame + fill, then inner ink keyline.
    body.append(rect(r4_x, r4_y, r4_w, r4_h, fill=PAPER, stroke=ACCENT, sw=2.00, rx=r4_rx))
    body.append(rect(r4i_x, r4i_y, r4i_w, r4i_h, fill="none", stroke=INK, sw=0.90, rx=r4i_rx))

    # Ring 3 opaque tint base, analytically clipped 45-degree hatch (excluding Ring 2 & label card), then dash-dot rim.
    body.append(f'<rect x="{r3_x:.2f}" y="{r3_y:.2f}" width="{r3_w:.2f}" height="{r3_h:.2f}" rx="{r3_rx}" fill="{TINT}" stroke="none"/>')
    body.extend(
        rounded_diag_hatch(
            r3_x,
            r3_y,
            r3_w,
            r3_h,
            rx=r3_rx,
            perp_step=6.0,
            stroke=GRAY_LIGHT,
            sw=1.05,
            inset=0.80,
            holes=[
                (r2_x, r2_y, r2_w, r2_h, r2_rx),
                (r3c_x, r3c_y, r3c_w, r3c_h, r3c_rx),
            ],
        )
    )
    body.append(rect(r3_x, r3_y, r3_w, r3_h, fill="none", stroke=INK, sw=1.35, rx=r3_rx, dash="9.0,2.5,1.6,2.5"))

    # Ring 3 opaque white label card.
    body.append(rect(r3c_x, r3c_y, r3c_w, r3c_h, fill=PAPER, stroke=INK, sw=0.85, rx=r3c_rx))

    # Ring 2 opaque white box + dashed ink rim.
    body.append(rect(r2_x, r2_y, r2_w, r2_h, fill=PAPER, stroke=INK, sw=1.20, rx=r2_rx, dash="6.4,3.2"))

    # Ring 1 opaque light-tint box + solid ink rim.
    body.append(rect(r1_x, r1_y, r1_w, r1_h, fill=TINT, stroke=INK, sw=1.20, rx=r1_rx))

    # Core 0 opaque white box + dotted dark-gray rim.
    body.append(rect(c0_x, c0_y, c0_w, c0_h, fill=PAPER, stroke=GRAY_DARK, sw=1.10, rx=c0_rx, dash="1.4,2.4"))

    # --- Text labels inside each layer (left-aligned within each band) ---
    badge_h = 14.5

    # Core 0 content
    c0_lx = c0_x + 9.5  # 55.5
    c0_rx_edge = c0_x + c0_w - 9.5  # 311.7
    body.extend(
        draw_badge(
            c0_lx,
            94.0,
            35.5,
            badge_h,
            "Core 0",
            fill=PAPER,
            stroke=GRAY_DARK,
            text_fill=GRAY_DARK,
            sw=0.95,
            dash="1.4,2.0",
        )
    )
    body.append(text(c0_lx + 41.5, 104.0, "Model and prompt text", size=9.0, weight="bold", fill=INK, anchor="start"))
    adv_w = 56.0
    body.extend(
        draw_badge(
            c0_rx_edge - adv_w,
            94.3,
            adv_w,
            13.9,
            "Advisory only",
            fill=PAPER,
            stroke=GRAY_DARK,
            text_fill=GRAY_DARK,
            sw=0.85,
            dash="1.4,2.0",
            style="italic",
            weight="normal",
        )
    )
    body.append(line(c0_lx, 112.4, c0_rx_edge, 112.4, stroke=GRAY_LIGHT, sw=0.85, dash="1.4,2.4"))
    body.append(
        rich_text(
            c0_lx,
            122.6,
            [
                ("Not a security boundary:", "bold", "normal", INK),
                (" arbitrary output is assumed.", "normal", "normal", INK),
            ],
            size=8.1,
        )
    )
    body.append(
        text(
            c0_lx,
            132.8,
            "Untrusted text and operator prompts share one context.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Ring 1 content (aligned flush with Core 0 outer horizontal edges)
    r1_lx = c0_x  # 46.0
    r1_rx_edge = c0_x + c0_w  # 321.2
    body.extend(
        draw_badge(
            r1_lx,
            147.0,
            34.5,
            badge_h,
            "Ring 1",
            fill=INK,
            stroke=INK,
            text_fill=PAPER,
            sw=0.85,
        )
    )
    body.append(text(r1_lx + 40.5, 157.0, "Tool and grant gate", size=9.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(r1_rx_edge, 156.9, "First enforcement wall", size=8.0, style="italic", fill=INK, anchor="end"))
    body.append(
        text(
            r1_lx,
            172.6,
            "Allowlisted actions, read-only default, expiry, and hard stop.",
            size=8.1,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        rich_text(
            r1_lx,
            182.8,
            [
                ("Blocks:", "bold", "normal", GRAY_DARK),
                (" disallowed tool calls and broad standing credentials.", "normal", "normal", GRAY_DARK),
            ],
            size=8.0,
        )
    )

    # Ring 2 content (aligned flush with Ring 1 outer horizontal edges)
    r2_lx = r1_x  # 36.5
    r2_rx_edge = r1_x + r1_w  # 330.7
    body.extend(
        draw_badge(
            r2_lx,
            198.0,
            34.5,
            badge_h,
            "Ring 2",
            fill=PAPER,
            stroke=INK,
            text_fill=INK,
            sw=1.00,
            dash="4.0,2.0",
        )
    )
    body.append(
        text(r2_lx + 40.5, 208.0, "Workspace and process jail", size=9.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(r2_rx_edge, 207.9, "Local runtime boundary", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )
    body.append(
        text(
            r2_lx,
            223.6,
            "Per-task checkout, non-root process, and PR-only egress.",
            size=8.1,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        rich_text(
            r2_lx,
            233.8,
            [
                ("Blocks:", "bold", "normal", GRAY_DARK),
                (" writes outside the task workspace and direct branch push.", "normal", "normal", GRAY_DARK),
            ],
            size=8.0,
        )
    )

    # Ring 3 content (inside opaque white label card)
    r3_lx = r3c_x + 9.0  # 36.0
    r3_rx_edge = r3c_x + r3c_w - 9.0  # 331.2
    body.extend(
        draw_badge(
            r3_lx,
            256.0,
            34.5,
            badge_h,
            "Ring 3",
            fill=GRAY_LIGHT,
            stroke=INK,
            text_fill=INK,
            sw=0.95,
            dash="4.8,1.8,1.2,1.8",
        )
    )
    body.append(
        text(r3_lx + 40.5, 266.0, "Network, file system, and secrets", size=9.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(r3_rx_edge, 265.9, "Egress and key boundary", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )
    body.append(
        text(
            r3_lx,
            281.4,
            "Deny-by-default egress, scoped file access, and no ambient keys.",
            size=8.1,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        rich_text(
            r3_lx,
            291.6,
            [
                ("Blocks:", "bold", "normal", GRAY_DARK),
                (" unlisted outbound calls and secret reads; overt vs. covert exits noted.", "normal", "normal", GRAY_DARK),
            ],
            size=8.0,
        )
    )

    # --- Upward local-host profile stop bracket anchored to Ring 3 outer left/right edges ---
    brk_top = r3_y + r3_h + 2.0  # 310.0 (1.325 pt clear of Ring 3 outer painted bottom 308.675)
    brk_mid = 319.8
    brk_pill_w = 244.0
    brk_pill_h = 15.2
    brk_pill_x = CENTER_X - brk_pill_w * 0.5  # 61.6
    brk_pill_y = brk_mid - brk_pill_h * 0.5  # 312.2
    r3_right = r3_x + r3_w  # 350.7
    body.append(
        f'<path d="M{r3_x:.2f},{brk_top:.2f} L{r3_x:.2f},{brk_mid:.2f} L{brk_pill_x:.2f},{brk_mid:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="1.05" stroke-linejoin="miter"/>'
    )
    body.append(
        f'<path d="M{r3_right:.2f},{brk_top:.2f} L{r3_right:.2f},{brk_mid:.2f} '
        f'L{brk_pill_x + brk_pill_w:.2f},{brk_mid:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="1.05" stroke-linejoin="miter"/>'
    )
    body.append(
        rect(brk_pill_x, brk_pill_y, brk_pill_w, brk_pill_h, fill=TINT, stroke=INK, sw=0.95, rx=brk_pill_h * 0.5)
    )
    body.append(
        rich_text(
            CENTER_X,
            brk_mid + 2.65,
            [
                ("Local-host stop:", "bold", "normal", INK),
                (" trusted-local ends at Ring 2/3 (not a VM)", "normal", "normal", INK),
            ],
            size=8.0,
            anchor="middle",
        )
    )

    # Ring 4 content (inside Ring 4 inner keyline, below stop bracket)
    r4_lx = 18.0
    r4_rx_edge = W - 18.0  # 349.2
    body.extend(
        draw_badge(
            r4_lx,
            334.5,
            34.5,
            badge_h,
            "Ring 4",
            fill=ACCENT,
            stroke=INK,
            text_fill=PAPER,
            sw=0.85,
        )
    )
    body.append(
        text(r4_lx + 40.5, 344.5, "Host or VM isolation boundary", size=9.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(r4_rx_edge, 344.4, "Separate kernel or host", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )
    body.append(
        text(
            r4_lx,
            360.0,
            "Dedicated VM or separate machine isolating the host kernel.",
            size=8.1,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        rich_text(
            r4_lx,
            370.2,
            [
                ("If omitted:", "bold", "normal", GRAY_DARK),
                (" trusted-local stops at Ring 2/3, leaving a hostile host out of scope.", "normal", "normal", GRAY_DARK),
            ],
            size=8.0,
        )
    )

    # --- Full-width outward double-headed arrow beneath Ring 4 ---
    arr_y = 397.5
    head_len = 7.0
    head_half_h = 3.2
    # Pure filled triangular vector arrowheads anchored to Ring 4 outer edges (x = 4.0 and x = 363.2).
    body.append(
        line(MX + head_len - 0.6, arr_y, RIGHT - head_len + 0.6, arr_y, stroke=INK, sw=1.15)
    )
    body.append(
        filled_triangle(
            [(MX, arr_y), (MX + head_len, arr_y - head_half_h), (MX + head_len, arr_y + head_half_h)],
            INK,
        )
    )
    body.append(
        filled_triangle(
            [(RIGHT, arr_y), (RIGHT - head_len, arr_y - head_half_h), (RIGHT - head_len, arr_y + head_half_h)],
            INK,
        )
    )
    halo_w, halo_h = 220.0, 13.6
    halo_x = CENTER_X - halo_w * 0.5  # 73.6 (bare shaft each side = 73.6 - 11.0 = 62.6 pt >= 12 pt)
    body.append(
        f'<rect x="{halo_x:.2f}" y="{arr_y - halo_h * 0.5:.2f}" width="{halo_w:.2f}" height="{halo_h:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    body.append(
        text(
            CENTER_X,
            arr_y + 2.65,
            "Stronger containment outward: removing a ring widens reach",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )

    # --- External mediator properties strip ---
    med_x, med_y, med_w, med_h, med_rx = MX, 410.0, LIVE_W, 40.5, 3.0
    rail_w = 4.2
    body.append(f'<rect x="{med_x:.2f}" y="{med_y:.2f}" width="{med_w:.2f}" height="{med_h:.2f}" rx="{med_rx}" fill="{TINT}" stroke="none"/>')
    body.append(left_rounded_bar(med_x, med_y, rail_w, med_h, med_rx, ACCENT))
    body.append(line(med_x + rail_w, med_y + 0.4, med_x + rail_w, med_y + med_h - 0.4, stroke=INK, sw=0.85))
    body.append(rect(med_x, med_y, med_w, med_h, fill="none", stroke=INK, sw=1.00, rx=med_rx))
    body.append(
        rich_text(
            med_x + rail_w + 8.0,
            med_y + 13.4,
            [
                ("External enforcement holds whatever the model emits.", "bold", "normal", INK),
                (" Three mediator properties:", "normal", "normal", GRAY_DARK),
            ],
            size=8.1,
        )
    )
    chip_y = med_y + 19.6
    chip_h = 15.2
    chips = [
        (16.2, 100.0, "1.", " Tamper proof"),
        (123.2, 106.0, "2.", " Always invoked"),
        (236.2, 118.8, "3.", " Small enough to verify"),
    ]
    for cx, cw, num, prop in chips:
        body.append(rect(cx, chip_y, cw, chip_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.2))
        body.append(
            rich_text(
                cx + cw * 0.5,
                chip_y + chip_h * 0.5 + 2.7,
                [(num, "bold", "normal", ACCENT), (prop, "normal", "normal", INK)],
                size=8.1,
                anchor="middle",
            )
        )

    # --- Separator rule & compact single-row monochrome-safe swatch legend ---
    body.append(line(MX, 458.5, RIGHT, 458.5, stroke=GRAY_LIGHT, sw=0.85))

    sw_w, sw_h = 18.0, 10.4
    leg_y = 464.5
    leg_base = leg_y + sw_h * 0.5 + 2.6
    leg_gap_txt = 4.2
    legend_items = [
        ("core", "Core: dotted", 41.2),
        ("r1", "R1: solid tint", 41.6),
        ("r2", "R2: dashed", 35.8),
        ("r3", "R3: hatched", 38.9),
        ("r4", "R4: double", 34.5),
    ]
    total_leg_w = sum(sw_w + leg_gap_txt + tw for _, _, tw in legend_items)
    inter_gap = (LIVE_W - total_leg_w) / (len(legend_items) - 1)
    cur_x = MX
    for kind, lbl, tw in legend_items:
        if kind == "core":
            body.append(rect(cur_x, leg_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, rx=1.4, dash="1.4,2.0"))
        elif kind == "r1":
            body.append(rect(cur_x, leg_y, sw_w, sw_h, fill=TINT, stroke=INK, sw=1.15, rx=1.4))
        elif kind == "r2":
            body.append(rect(cur_x, leg_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.15, rx=1.4, dash="4.4,2.2"))
        elif kind == "r3":
            body.append(
                f'<rect x="{cur_x:.2f}" y="{leg_y:.2f}" width="{sw_w:.2f}" height="{sw_h:.2f}" '
                f'rx="1.4" fill="{TINT}" stroke="none"/>'
            )
            body.extend(
                rounded_diag_hatch(
                    cur_x,
                    leg_y,
                    sw_w,
                    sw_h,
                    rx=1.4,
                    perp_step=5.2,
                    stroke=GRAY_LIGHT,
                    sw=0.95,
                    inset=0.65,
                    phase=4.4,
                    min_len=1.0,
                )
            )
            body.append(
                rect(cur_x, leg_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.15, rx=1.4, dash="5.0,1.6,1.2,1.6")
            )
        elif kind == "r4":
            body.append(rect(cur_x, leg_y, sw_w, sw_h, fill=PAPER, stroke=ACCENT, sw=1.40, rx=1.6))
            body.append(rect(cur_x + 2.6, leg_y + 2.6, sw_w - 5.2, sw_h - 5.2, fill="none", stroke=INK, sw=0.85, rx=0.4))
        body.append(text(cur_x + sw_w + leg_gap_txt, leg_base, lbl, size=8.0, fill=GRAY_DARK, anchor="start"))
        cur_x += sw_w + leg_gap_txt + tw + inter_gap

    # --- One-line conceptual footer ---
    body.append(
        text(
            MX,
            486.8,
            "Conceptual boundary model; stack-specific controls are separated in the chapter text.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    doc = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in doc, "em dash found in SVG output"
    return doc


def main() -> int:
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "disallowed char in ALT"
    assert "\u2014" not in ALT and "\u2014" not in CAPTION, "em dash in ALT or CAPTION"

    out_dir = FIGURES / "ch19"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / "fig-19-2-containment-rings.src.svg"
    spec_md = out_dir / "fig-19-2-containment-rings.spec.md"

    src_svg.write_text(build_svg(), encoding="utf-8")
    spec_text = SPEC.format(
        title=TITLE,
        subtitle=SUBTITLE,
        w=W,
        h=H,
        w_in=W / PT_PER_IN,
        h_in=H / PT_PER_IN,
        caption=CAPTION,
        alt=ALT,
    )
    spec_md.write_text(spec_text, encoding="utf-8")
    finish(src_svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
