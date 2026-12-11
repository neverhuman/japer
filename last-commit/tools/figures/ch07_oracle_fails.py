#!/usr/bin/env python3
"""Draw Figure 7-3: Three ways a protected oracle stops being protected.

Chapter 7 (Section 7.6.2) conceptual diagram using tools/figures/theme.py:
Three balanced side-by-side panels carrying full-clause headings:
  1. The worker can read it  (downward dashed leak through five parallel channels)
  2. The worker can edit it  (upward solid bold write path into expected results)
  3. The worker wrote it     (upward dotted authorship origin; shared hatch stamp)
Directly beneath each panel sits a framed box stating the distinct fix that closes it.

Conceptual diagram with no empirical data; leak channels are teaching examples.
Designed for 5.10 in (367.2 pt) print text width, >= 8.0 pt Linux Biolinum O text,
>= 0.75 pt strokes, pure vector geometry, and grayscale print legibility.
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

TITLE = "Three ways a protected oracle stops being protected"

CAPTION = (
    "Figure 7-3. Three ways a protected oracle stops being protected: "
    "the worker can read it, can edit it, or wrote it."
)

ALT = (
    "Three panels side by side, labeled the worker can read it, the worker can edit it, "
    "and the worker wrote it. Each shows a box for the worker and a box for the oracle's "
    "hidden cases. In the first panel, an arrow carries the cases into the worker's view "
    "through five labeled channels: the prompt, a retrieval index, commit messages, "
    "generated documentation, and cached tool output. In the second, an arrow runs from "
    "the worker to the oracle's expected results. In the third, the oracle's cases name "
    "the worker as their author. Under each panel a line says what closes it: cases kept "
    "outside anything the worker's identity can read, no write path from the worker's "
    "identity to the oracle, and cases written by the holder, or drafted apart from the "
    "work and signed by the holder."
)

SPEC = """# Figure 7-3: {title}

- **Figure ID:** fig-07-3
- **Title:** {title}
- **Kind:** diagram, three panels (docs/04-format.md, Figures)
- **Section:** 7.6.2 (Three Ways Protection Fails)
- **Purpose:** show the three distinct ways a protected oracle loses protection, together with the five leak channels for reading and the distinct fix that closes each failure mode, so the prose in 7.6.2 does not repeat them as a list
- **Data:** none; conceptual diagram (definition of a protected oracle from the book spine; the five leak channels are teaching examples)
- **Elements:** full-width header and subtitle above a horizontal rule, followed by three equal-width side-by-side framed panels carrying solid dark inverted banners with full-clause headings: 1. The worker can read it, 2. The worker can edit it, and 3. The worker wrote it. Every panel aligns a double-bordered Oracle's hidden cases box (dark inverted white-on-accent header strip) at the top with a single-bordered Worker box (light-gray header strip) at the bottom across a shared vertical span. In Panel 1 (The worker can read it), a dashed downward arrow labeled leaks via enters a parallel bus feeding five framed horizontal channel boxes (The prompt, A retrieval index, Commit messages, Generated documentation, and Cached tool output), merges on the opposite rail, and exits via a dashed downward arrow labeled into view into the Worker box (Sees the hidden cases). In Panel 2 (The worker can edit it), a heavy solid upward arrow labeled edits rises from the Worker box (Can change the oracle) through an opaque centered callout card (Write path open: Alters the oracle's expected results, so the check passes) and passes through a clean gap in the oracle's double lower border directly to a bold-framed Expected results sub-box. In Panel 3 (The worker wrote it), the oracle's double lower border stays intact while a dotted upward origin arrow labeled drafted rises from the Worker box (Authored the cases) through a centered callout card (Same author: Cases carry the worker's own reading, even if locked later); a matching diagonally hatched stripe links the Worker box, the callout card header, and an internal Author: the worker stamp inside the oracle. Directly beneath each panel sits an aligned tinted fix box with a bold vertical accent bar on the left and a light-gray header labeled What closes it: Panel 1 reads Cases kept outside anything the worker's identity can read.; Panel 2 reads No write path from the worker's identity to the oracle.; Panel 3 reads Cases written by the holder, or drafted apart from the work and signed by the holder. A compact legend at the foot pairs the dashed leak arrow, heavy solid edit arrow, dotted origin arrow, and diagonally hatched shared-author swatch, above a single-line note identifying the diagram as conceptual and the leak channels as teaching examples. Distinct arrow styles, directions, border multiplicity, tone inversion, and pure-vector diagonal hatching preserve every distinction in black-and-white print.
- **The one thing to see:** Protection fails in three different ways, and each needs its own fix.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch07_oracle_fails.py`. Do not redraw or relabel; change the generator.
"""

LEAK_CHANNELS = [
    "The prompt",
    "A retrieval index",
    "Commit messages",
    "Generated documentation",
    "Cached tool output",
]

FIX_BLOCKS = [
    [
        "Cases kept outside",
        "anything the worker's",
        "identity can read.",
    ],
    [
        "No write path from",
        "the worker's identity",
        "to the oracle.",
    ],
    [
        "Cases written by the",
        "holder, or drafted apart",
        "from the work and",
        "signed by the holder.",
    ],
]

PANEL_TITLES = [
    "1. The worker can read it",
    "2. The worker can edit it",
    "3. The worker wrote it",
]

WORKER_NOTES = [
    "Sees the hidden cases",
    "Can change the oracle",
    "Authored the cases",
]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    slope: int = 1,
    stroke: str = INK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped diagonal pure-vector hatch segments inside (x, y, w, h).

    slope=1 runs bottom-left to top-right (/); slope=-1 runs top-left to bottom-right (\\).
    Minimum step >= 5.0 pt and stroke width >= 0.75 pt preserve crisp KDP print reproduction.
    """
    assert step >= 5.0, "hatch step below 5.0 pt"
    assert sw >= 0.75, "hatch stroke width below 0.75 pt"
    out: list[str] = []
    if w <= 0.6 or h <= 0.6:
        return out
    if slope == 1:
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 >= 0.6:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 >= 0.6:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def dot(cx: float, cy: float, r: float = 1.25, fill: str = INK) -> str:
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}"/>'


def draw_oracle_frame(px: float, pw: float, y: float, h: float) -> tuple[list[str], float, float]:
    """Draw the shared double-bordered Oracle's hidden cases box with inverted accent header."""
    inset_x = 6.0
    ox = px + inset_x
    ow = pw - 2.0 * inset_x
    gap = 2.2
    ix = ox + gap
    iy = y + gap
    iw = ow - 2.0 * gap
    ih = h - 2.0 * gap
    hdr_h = 16.8
    cx = px + pw / 2.0

    elems = [
        # Outer black frame and inner accent frame create a double border legible in B&W
        rect(ox, y, ow, h, fill=PAPER, stroke=INK, sw=1.15),
        rect(ix, iy, iw, ih, fill=PAPER, stroke=ACCENT, sw=0.85),
        rect(ix, iy, iw, hdr_h, fill=ACCENT, stroke=ACCENT, sw=0.85),
        text(cx, iy + 11.1, "Oracle's hidden cases", size=8.0, weight="bold", fill=PAPER, anchor="middle"),
    ]
    return elems, ox, ow


def draw_worker_box(
    px: float,
    pw: float,
    y: float,
    h: float,
    sublabel: str,
    hatched_stripe: bool = False,
) -> list[str]:
    """Draw the aligned single-bordered Worker box at the foot of each panel."""
    inset_x = 6.0
    wx = px + inset_x
    ww = pw - 2.0 * inset_x
    hdr_h = 16.5
    stripe_w = 8.0 if hatched_stripe else 0.0
    tx = wx + stripe_w + (ww - stripe_w) / 2.0

    elems: list[str] = [
        rect(wx, y, ww, h, fill=PAPER, stroke="none", sw=0),
        rect(wx + stripe_w, y, ww - stripe_w, hdr_h, fill=GRAY_LIGHT, stroke="none", sw=0),
        line(wx + stripe_w, y + hdr_h, wx + ww, y + hdr_h, stroke=INK, sw=0.85),
    ]
    if hatched_stripe:
        elems.append(rect(wx, y, stripe_w, h, fill=TINT, stroke="none", sw=0))
        elems.extend(clip_diag_hatch(wx, y, stripe_w, h, step=5.0, slope=1, stroke=INK, sw=0.85))
        elems.append(line(wx + stripe_w, y, wx + stripe_w, y + h, stroke=INK, sw=0.8))

    # Crisp outer border drawn last so inner fills and hatch termini sit flush inside it
    elems.append(rect(wx, y, ww, h, fill="none", stroke=INK, sw=1.0))
    elems.append(text(tx, y + 11.1, "Worker", size=8.2, weight="bold", fill=INK, anchor="middle"))
    elems.append(text(tx, y + hdr_h + 13.6, sublabel, size=8.0, fill=INK, anchor="middle"))
    return elems


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 454.0  # 6.31 in (leaves > 132 pt inside the 8.15 in typeblock for caption)
    mx = 3.6
    right = W - mx
    gap = 7.8
    pw = (right - mx - 2.0 * gap) / 3.0  # 114.8 pt per panel

    # Shared vertical anchors across all three panels
    p_top = 42.0
    p_hdr_h = 22.0
    p_bot = 336.0
    p_h = p_bot - p_top

    ora_y = 72.0
    ora_h = 59.0
    ora_bot = ora_y + ora_h  # 131.0

    wrk_y = 290.0
    wrk_h = 38.0

    fix_y = 342.5
    fix_h = 71.0
    fix_hdr_h = 16.0

    # theme.markers() defines refX=9, tip=10 at markerWidth=7 -> arrowhead tip extends 0.7 pt past endpoint.
    tip_ext = 0.7
    clearance = 0.7

    body: list[str] = [
        # Opaque white backdrop
        rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0),
        # Header
        text(mx, 14.5, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"),
        text(
            mx,
            26.6,
            "Protection fails in three distinct ways  ·  Each requires its own fix",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        ),
        line(mx, 33.5, right, 33.5, stroke=INK, sw=0.85),
    ]

    panel_xs = [mx + i * (pw + gap) for i in range(3)]

    for i, px in enumerate(panel_xs):
        cx = px + pw / 2.0
        # Outer panel frame and solid dark inverted full-clause heading banner
        body.append(rect(px, p_top, pw, p_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
        body.append(rect(px, p_top, pw, p_hdr_h, fill=INK, stroke=INK, sw=0.85))
        body.append(text(cx, p_top + 13.8, PANEL_TITLES[i], size=8.15, weight="bold", fill=PAPER, anchor="middle"))

        # Top box: Oracle's hidden cases
        ora_elems, _, _ = draw_oracle_frame(px, pw, ora_y, ora_h)
        body.extend(ora_elems)

        if i == 0:
            # Panel 1: The worker can read it
            sub_w = 90.0
            body.append(rect(cx - sub_w / 2.0, 95.5, sub_w, 28.0, fill=TINT, stroke=GRAY_LIGHT, sw=0.85))
            body.append(text(cx, 107.2, "Hidden inputs &", size=8.0, fill=INK, anchor="middle"))
            body.append(text(cx, 117.7, "expected results", size=8.0, fill=INK, anchor="middle"))

            # Top downward dashed arrow from oracle bottom to parallel leak manifold
            y_top_rail = 153.5
            arr1_y1 = ora_bot + 1.25  # clear outside outer 1.15 pt border
            arr1_y2 = y_top_rail - tip_ext - clearance - 0.4
            body.append(line(cx, arr1_y1, cx, arr1_y2, stroke=INK, sw=1.2, dash="4.0,2.2", marker="arrow"))
            body.append(text(cx + 6.0, 144.6, "leaks via", size=8.0, fill=GRAY_DARK, anchor="start"))

            # Five parallel labeled leak channel boxes wired between left source rail and right sink rail
            x_l = px + 4.4
            x_r = px + pw - 4.4
            pill_x = px + 7.6
            pill_w = pw - 15.2  # 99.6 pt
            pill_h = 17.6
            pill_gap = 4.4
            pill_y0 = 158.0
            mids: list[float] = []

            for k, ch_label in enumerate(LEAK_CHANNELS):
                py = pill_y0 + k * (pill_h + pill_gap)
                ym = py + pill_h / 2.0
                mids.append(ym)
                body.append(line(x_l, ym, pill_x, ym, stroke=INK, sw=0.85))
                body.append(line(pill_x + pill_w, ym, x_r, ym, stroke=INK, sw=0.85))
                body.append(rect(pill_x, py, pill_w, pill_h, fill=PAPER, stroke=INK, sw=0.8, rx=1.2))
                body.append(text(cx, py + 11.4, ch_label, size=8.0, fill=INK, anchor="middle"))

            y_bot_rail = pill_y0 + len(LEAK_CHANNELS) * pill_h + (len(LEAK_CHANNELS) - 1) * pill_gap + 4.5
            # Left source manifold rail (top split down to 5th channel)
            body.append(
                path(
                    f"M{cx:.2f},{y_top_rail:.2f} L{x_l:.2f},{y_top_rail:.2f} L{x_l:.2f},{mids[-1]:.2f}",
                    stroke=INK,
                    sw=0.85,
                    dash="3.5,2.1",
                )
            )
            # Right sink manifold rail (1st channel down to bottom merge)
            body.append(
                path(
                    f"M{x_r:.2f},{mids[0]:.2f} L{x_r:.2f},{y_bot_rail:.2f} L{cx:.2f},{y_bot_rail:.2f}",
                    stroke=INK,
                    sw=0.85,
                    dash="3.5,2.1",
                )
            )
            # Junction dots where inner branches split and rejoin
            for ym in mids[:-1]:
                body.append(dot(x_l, ym, r=1.2, fill=INK))
            for ym in mids[1:]:
                body.append(dot(x_r, ym, r=1.2, fill=INK))

            # Bottom downward dashed arrow from sink manifold into Worker box
            arr2_y1 = y_bot_rail
            arr2_y2 = wrk_y - 0.5 - tip_ext - clearance
            body.append(line(cx, arr2_y1, cx, arr2_y2, stroke=INK, sw=1.2, dash="4.0,2.2", marker="arrow"))
            body.append(text(cx + 6.0, 280.6, "into view", size=8.0, fill=GRAY_DARK, anchor="start"))

        elif i == 1:
            # Panel 2: The worker can edit it
            body.append(text(cx, 100.3, "Inputs", size=8.0, fill=GRAY_DARK, anchor="middle"))
            tgt_w = 88.0
            tgt_y = 104.5
            tgt_h = 19.0
            tgt_bot = tgt_y + tgt_h  # 123.5
            body.append(rect(cx - tgt_w / 2.0, tgt_y, tgt_w, tgt_h, fill=PAPER, stroke=INK, sw=1.25))
            body.append(text(cx, tgt_y + 12.2, "Expected results", size=8.0, weight="bold", fill=INK, anchor="middle"))

            # Clean opaque knockout where the edit arrow breaches the oracle's lower double border
            body.append(rect(cx - 5.6, ora_bot - 4.0, 11.2, 5.8, fill=PAPER, stroke="none", sw=0))

            # Heavy solid upward arrow from Worker straight to Expected results
            arr_y1 = wrk_y - 0.5 - clearance
            arr_y2 = tgt_bot + 0.65 + tip_ext + clearance
            body.append(line(cx, arr_y1, cx, arr_y2, stroke=INK, sw=1.65, marker="arrow"))
            body.append(text(cx + 6.5, 157.0, "edits", size=8.0, fill=GRAY_DARK, anchor="start"))

            # Centered opaque callout card
            cw, ch = 94.0, 65.6
            cy = 178.0
            cx0 = cx - cw / 2.0
            body.append(rect(cx0, cy, cw, ch, fill=PAPER, stroke=INK, sw=1.1))
            body.append(rect(cx0, cy, cw, 3.6, fill=INK, stroke="none", sw=0))
            body.append(text(cx, cy + 16.5, "Write path open", size=8.15, weight="bold", fill=INK, anchor="middle"))
            body.append(line(cx0 + 7.0, cy + 21.8, cx0 + cw - 7.0, cy + 21.8, stroke=GRAY_LIGHT, sw=0.85))
            body.append(text(cx, cy + 33.8, "Alters the oracle's", size=8.0, fill=INK, anchor="middle"))
            body.append(text(cx, cy + 44.2, "expected results", size=8.0, fill=INK, anchor="middle"))
            body.append(text(cx, cy + 55.2, "so the check passes", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

        else:
            # Panel 3: The worker wrote it
            body.append(text(cx, 100.3, "Cases & expected results", size=8.0, fill=GRAY_DARK, anchor="middle"))
            tag_w = 92.4
            tag_h = 19.0
            tag_x = cx - tag_w / 2.0
            tag_y = 104.5
            st_w = 8.0
            body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke="none", sw=0))
            body.extend(clip_diag_hatch(tag_x, tag_y, st_w, tag_h, step=5.0, slope=1, stroke=INK, sw=0.85))
            body.append(line(tag_x + st_w, tag_y, tag_x + st_w, tag_y + tag_h, stroke=INK, sw=0.8))
            body.append(rect(tag_x, tag_y, tag_w, tag_h, fill="none", stroke=INK, sw=1.0))
            tag_tx = tag_x + st_w + (tag_w - st_w) / 2.0
            body.append(text(tag_tx, tag_y + 12.2, "Author: the worker", size=8.0, weight="bold", fill=INK, anchor="middle"))

            # Dotted upward origin arrow stopping cleanly outside the intact double border
            arr_y1 = wrk_y - 0.5 - clearance
            arr_y2 = ora_bot + 0.6 + tip_ext + clearance
            body.append(line(cx, arr_y1, cx, arr_y2, stroke=INK, sw=1.35, dash="1.6,2.6", marker="arrow"))
            body.append(text(cx + 6.5, 157.0, "drafted", size=8.0, fill=GRAY_DARK, anchor="start"))

            # Centered opaque callout card with matching diagonally hatched top band
            cw, ch = 94.0, 65.6
            cy = 178.0
            cx0 = cx - cw / 2.0
            band_h = 6.0
            body.append(rect(cx0, cy, cw, ch, fill=PAPER, stroke="none", sw=0))
            body.append(rect(cx0, cy, cw, band_h, fill=TINT, stroke="none", sw=0))
            body.extend(clip_diag_hatch(cx0, cy, cw, band_h, step=5.0, slope=1, stroke=INK, sw=0.85))
            body.append(line(cx0, cy + band_h, cx0 + cw, cy + band_h, stroke=INK, sw=0.85))
            body.append(rect(cx0, cy, cw, ch, fill="none", stroke=INK, sw=1.0))
            body.append(text(cx, cy + 17.8, "Same author", size=8.15, weight="bold", fill=INK, anchor="middle"))
            body.append(line(cx0 + 7.0, cy + 22.8, cx0 + cw - 7.0, cy + 22.8, stroke=GRAY_LIGHT, sw=0.85))
            body.append(text(cx, cy + 34.4, "Cases carry the", size=8.0, fill=INK, anchor="middle"))
            body.append(text(cx, cy + 44.8, "worker's own reading", size=8.0, fill=INK, anchor="middle"))
            body.append(text(cx, cy + 55.6, "even if locked later", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

        # Bottom box inside panel: Worker
        body.extend(draw_worker_box(px, pw, wrk_y, wrk_h, WORKER_NOTES[i], hatched_stripe=(i == 2)))

        # Distinct aligned fix box directly underneath each panel
        bar_w = 3.2
        body.append(rect(px, fix_y, pw, fix_h, fill=TINT, stroke="none", sw=0))
        body.append(rect(px + bar_w, fix_y, pw - bar_w, fix_hdr_h, fill=GRAY_LIGHT, stroke="none", sw=0))
        body.append(line(px + bar_w, fix_y + fix_hdr_h, px + pw, fix_y + fix_hdr_h, stroke=INK, sw=0.85))
        body.append(rect(px, fix_y, bar_w, fix_h, fill=ACCENT, stroke="none", sw=0))
        body.append(line(px + bar_w, fix_y, px + bar_w, fix_y + fix_h, stroke=INK, sw=0.85))
        body.append(rect(px, fix_y, pw, fix_h, fill="none", stroke=INK, sw=0.95))
        body.append(text(px + bar_w + 5.6, fix_y + 10.8, "What closes it", size=8.0, weight="bold", fill=INK, anchor="start"))

        for li, fline in enumerate(FIX_BLOCKS[i]):
            body.append(
                text(
                    px + bar_w + 5.6,
                    fix_y + fix_hdr_h + 12.6 + li * 10.8,
                    fline,
                    size=8.0,
                    fill=INK,
                    anchor="start",
                )
            )

    # Compact visual encoding key (grayscale-safe patterns and arrow weights)
    sep_y = 421.5
    body.append(line(mx, sep_y, right, sep_y, stroke=GRAY_LIGHT, sw=0.85))
    leg_y = 432.5
    arr_len = 20.0  # > 12 pt bare shaft even excluding arrowhead triangle

    # 1. Dashed leak arrow
    lx = mx + 2.0
    body.append(line(lx, leg_y, lx + arr_len, leg_y, stroke=INK, sw=1.2, dash="4.0,2.2", marker="arrow"))
    body.append(text(lx + arr_len + 5.0, leg_y + 2.7, "Read leak", size=8.0, fill=INK, anchor="start"))

    # 2. Heavy solid edit arrow
    lx = mx + 86.0
    body.append(line(lx, leg_y, lx + arr_len, leg_y, stroke=INK, sw=1.65, marker="arrow"))
    body.append(text(lx + arr_len + 5.0, leg_y + 2.7, "Write path", size=8.0, fill=INK, anchor="start"))

    # 3. Dotted origin arrow
    lx = mx + 174.0
    body.append(line(lx, leg_y, lx + arr_len, leg_y, stroke=INK, sw=1.35, dash="1.6,2.6", marker="arrow"))
    body.append(text(lx + arr_len + 5.0, leg_y + 2.7, "Drafted origin", size=8.0, fill=INK, anchor="start"))

    # 4. Shared-author hatch swatch
    lx = mx + 281.0
    sw_w, sw_h = 12.0, 8.6
    sy = leg_y - sw_h / 2.0
    body.append(rect(lx, sy, sw_w, sw_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx, sy, sw_w, sw_h, step=5.0, slope=1, stroke=INK, sw=0.85))
    body.append(rect(lx, sy, sw_w, sw_h, fill="none", stroke=INK, sw=0.8))
    body.append(text(lx + sw_w + 4.8, leg_y + 2.7, "Shared author", size=8.0, fill=INK, anchor="start"))

    # Footer note
    body.append(
        text(
            mx,
            446.8,
            "Conceptual diagram; double frame marks the protected oracle. Leak channels are teaching examples.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch07" / "fig-07-3-three-ways-protection-fails"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw())
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(SPEC.format(title=TITLE, caption=CAPTION, alt=ALT))
    print(f"ch07_oracle_fails: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
