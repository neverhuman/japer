#!/usr/bin/env python3
"""Draw Figure 7-4: An authority grant.

Blank twelve-line authority grant form excerpted from the Appendix B template
(Section 7.7.1), built strictly data-free (no numbers, dates, dollar amounts,
or chapter numbers inside the graphic) using tools/figures/theme.py:

  1. Authority grant
  2. For contract; signed by
  3. Worker identity; ends
  4. Touch, read
  5. Touch, write that can be undone
  6. Touch, effects that cannot be undone, and who approves each
  7. Spend: cap, unit, and who may raise it
  8. Decide without asking
  9. May not
 10. Stop and ask when
 11. Stop control held by
 12. Signature

Designed for the 5.10 in (367.2 pt) printed text block and monochrome KDP print:
every label is horizontal Linux Biolinum O at >= 8.0 pt, every non-zero stroke
is >= 0.80 pt, zero raster images are emitted, and color is never the sole
carrier of meaning (paired with inverted polarity, double borders, geometric
effect-class markers, and pure-vector diagonal hatching).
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

TITLE = "An authority grant"

ALT = (
    "A blank form titled authority grant, excerpted from the template in Appendix B, "
    "in twelve lines. Outer brackets on the left group the rows below the title into "
    "bound to, may do, limits, and one signer. Its first line is a dark header bar reading "
    "authority grant with a bordered tag reading excerpt of Appendix B template. The next "
    "two lines hold blank split fields for the contract it belongs to and the person who "
    "signs it, then the worker identity it applies to and when it ends. Three touch lines "
    "follow, marked from top to bottom by an open circle, a half-filled circle, and a solid "
    "diamond: read, write that can be undone, and effects that cannot be undone beside who "
    "approves each. The third touch line, for effects that cannot be undone, is set apart "
    "as a taller double-bordered row with a dark left bar so it stands out on a line of its "
    "own. A spend line holds three blank sub-fields for cap, unit, and who may raise it. "
    "Blank lines follow for decide without asking, may not marked with a diagonally hatched "
    "left rail, stop and ask when, and stop control held by, and a single full-width "
    "signature line ends the form. A horizontal key below the form defines the four visual "
    "markers, and a note states that the excerpt holds twelve lines from Appendix B with no "
    "field filled. No field carries any number, date, amount, or sample value."
)

SPEC = """# Figure 7-4: {title}

- **Figure ID:** fig-07-4
- **Title:** {title}
- **Kind:** diagram, blank form excerpted from the Appendix B authority-grant template at the twelve-line excerpt limit (docs/04-format.md, Figures)
- **Section:** 7.7.1 (What the Worker May Touch, Spend, and Decide)
- **Purpose:** show the blank twelve-line authority grant form excerpted from Appendix B, drawn strictly data-free with no numbers, dates, dollar amounts, or chapter numbers inside the frame
- **Data:** none; blank teaching form excerpted from the planned Appendix B template (records/ch07.plan.md, Section 12 ruling 3; word-for-word parity to be kept with Appendix B)
- **Elements:** clean white opaque backdrop at full 5.10 in (367.2 pt) text width; outer solid-framed twelve-line blank form flanked on the left by four crisp horizontal sentence-case grouping brackets (Bound to, May do, Limits, and One signer). Line 1 is a solid accent header bar (framed in black) carrying bold white inverted text reading Authority grant paired with a white black-bordered tag reading Excerpt of Appendix B template. Lines 2 and 3 form two vertically aligned 50/50 split rows: For contract beside Signed by, and Worker identity beside Ends. Lines 4 through 6 present the three touch classes with stacked monochrome-safe markers: Line 4, open circle, Touch, read; Line 5, half-filled circle, Touch, write that can be undone; Line 6, set apart as a taller focal row enclosed in double horizontal black borders with a dark solid accent left rail, a tinted label strip, a crisp internal vertical rule, and a solid diamond marker, pairing Touch, effects that cannot be undone with Who approves each. Line 7 splits into three sub-fields (aligning the right split with Lines 2 and 3): Spend: cap, Unit, and Who may raise it. Line 8 provides a full-width blank row for Decide without asking. Line 9 opens the limits block with a pure-vector diagonally hatched left rail (step 5.0 pt, stroke 0.80 pt) for May not. Lines 10 and 11 provide full-width blank rows for Stop and ask when and Stop control held by. Line 12 closes the form beneath a heavier horizontal divider with a single full-width Signature row and solid ink baseline. Every fillable field holds only empty writing space above a single subtle baseline, carrying zero filled values, digits, dates, currency symbols, or chapter numbers. Beneath the form sit a single-row legend decoding the open circle (Read), half-filled circle (Undoable write), solid diamond (Cannot be undone (own line)), and hatched swatch (Forbidden), followed by a one-line footer noting that the graphic is a blank twelve-line excerpt of the template in Appendix B with no field filled.
- **The one thing to see:** A grant is what the worker may touch, spend, and decide, plus what is forbidden and when to stop, under one signature, and effects that cannot be undone get a line of their own.
- **Caption:** Figure 7-4. An authority grant: what the worker may touch, spend, and decide, and when it must stop and ask.
- **Alt text:** {alt}
- **Source:** `tools/figures/ch07_grant.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.80,
) -> list[str]:
    """Emit analytically clipped 45-degree vector hatch segments inside (x, y, w, h)."""
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * 0.6
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 0.8 and abs(y2 - y1) >= 0.8:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def left_bracket(
    x_spine: float,
    y1: float,
    y2: float,
    tip: float = 4.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> str:
    """Draw a square left-margin grouping bracket spanning y1..y2, opening right."""
    d = (
        f"M{x_spine + tip:.2f},{y1:.2f} "
        f"L{x_spine:.2f},{y1:.2f} "
        f"L{x_spine:.2f},{y2:.2f} "
        f"L{x_spine + tip:.2f},{y2:.2f}"
    )
    return path(d, stroke=stroke, sw=sw)


def marker_read(cx: float, cy: float, r: float = 3.1) -> list[str]:
    """Open white circle indicating read-only scope."""
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="0.95"/>'
    ]


def marker_reversible(cx: float, cy: float, r: float = 3.1) -> list[str]:
    """Half-filled circle indicating writes that can be undone."""
    semi = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0,0 {cx:.2f},{cy + r:.2f} Z"
    )
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="none"/>',
        f'<path d="{semi}" fill="{INK}" stroke="none"/>',
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.95"/>',
    ]


def marker_irreversible(cx: float, cy: float, r: float = 3.6) -> list[str]:
    """Solid diamond indicating effects that cannot be undone."""
    pts = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return [f'<path d="{pts}" fill="{ACCENT}" stroke="{INK}" stroke-width="1.05"/>']


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in <= 5.50 in max)
    H = 464.0  # <= 555.0 pt ceiling, leaving room for caption on 7 x 10 in page

    # Horizontal grid
    x_lbl = 52.5   # right-aligned outer grouping labels (6.0..52.5 -> 46.5 pt zone)
    x_brk = 56.5   # grouping bracket spine (tips reach 60.5; 3.5 pt clear of frame)
    fx = 64.0      # form outer frame left edge
    fr = W - 6.0   # 361.2 pt, form outer frame right edge
    fw = fr - fx   # 297.2 pt

    rail_w = 5.0
    tx = fx + 12.0       # 76.0 pt uniform inner label left edge
    pad_r = 10.0
    rx = fr - pad_r      # 351.2 pt uniform writing baseline right edge
    mid_half = fx + fw * 0.50  # 212.6 pt shared vertical grid (Lines 2, 3, and 7)
    mid_irrev = fx + 184.0     # 248.0 pt vertical split inside Line 6
    split_spend = fx + 86.0    # 150.0 pt cap / unit split inside Line 7

    ix = tx + 3.2   # 79.2 pt marker center inside Touch rows
    itx = tx + 12.5  # 88.5 pt label start inside Touch rows

    # Vertical row heights — strictly 12 lines matching the Appendix B excerpt limit
    heights = [
        27.0,  # Line 1:  Authority grant (header bar)
        33.0,  # Line 2:  For contract; signed by
        33.0,  # Line 3:  Worker identity; ends
        32.0,  # Line 4:  Touch, read
        33.0,  # Line 5:  Touch, write that can be undone
        47.0,  # Line 6:  Touch, effects that cannot be undone, and who approves each
        34.0,  # Line 7:  Spend: cap, unit, and who may raise it
        33.0,  # Line 8:  Decide without asking
        34.0,  # Line 9:  May not
        37.0,  # Line 10: Stop and ask when
        33.0,  # Line 11: Stop control held by
        38.0,  # Line 12: Signature
    ]
    assert len(heights) == 12

    ys = [8.0]
    for h in heights:
        ys.append(ys[-1] + h)
    y_top = ys[0]
    y_bot = ys[-1]  # 422.0 pt
    form_h = y_bot - y_top

    lbl_sz = 8.3
    lbl_dy = 11.8  # label baseline offset from row top

    body: list[str] = []

    # Clean opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # Crisp paper backing behind the entire 12-line form
    body.append(rect(fx, y_top, fw, form_h, fill=PAPER, stroke="none", sw=0))

    # ── Line 1: Authority grant (solid accent header bar, inverted bold title) ──
    y1_top, y1_bot = ys[0], ys[1]
    body.append(rect(fx, y1_top, fw, heights[0], fill=ACCENT, stroke="none", sw=0))
    body.append(
        text(
            tx,
            y1_top + 17.2,
            "Authority grant",
            size=10.8,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )
    # High-contrast white tag so small 8 pt secondary label stays razor-sharp in B&W print
    pill_w = 117.0
    pill_h = 14.0
    pill_x = fr - 8.0 - pill_w
    pill_y = y1_top + (heights[0] - pill_h) / 2.0
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=0.80, rx=1.8))
    body.append(
        text(
            pill_x + pill_w / 2.0,
            pill_y + 9.35,
            "Excerpt of Appendix B template",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(line(fx, y1_bot, fr, y1_bot, stroke=INK, sw=1.20))

    # ── Line 2: For contract | Signed by ───────────────────────────────────────
    y2_top, y2_bot = ys[1], ys[2]
    body.append(text(tx, y2_top + lbl_dy, "For contract", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y2_bot - 7.0, mid_half - pad_r, y2_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(mid_half, y2_top, mid_half, y2_bot, stroke=GRAY_DARK, sw=0.80))
    body.append(text(mid_half + 10.0, y2_top + lbl_dy, "Signed by", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(mid_half + 10.0, y2_bot - 7.0, rx, y2_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, y2_bot, fr, y2_bot, stroke=GRAY_DARK, sw=0.80))

    # ── Line 3: Worker identity | Ends ─────────────────────────────────────────
    y3_top, y3_bot = ys[2], ys[3]
    body.append(text(tx, y3_top + lbl_dy, "Worker identity", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y3_bot - 7.0, mid_half - pad_r, y3_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(mid_half, y3_top, mid_half, y3_bot, stroke=GRAY_DARK, sw=0.80))
    body.append(text(mid_half + 10.0, y3_top + lbl_dy, "Ends", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(mid_half + 10.0, y3_bot - 7.0, rx, y3_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    # Group boundary: Bound to -> May do
    body.append(line(fx, y3_bot, fr, y3_bot, stroke=INK, sw=1.20))

    # ── Line 4: Touch, read ────────────────────────────────────────────────────
    y4_top, y4_bot = ys[3], ys[4]
    y4_lbl = y4_top + lbl_dy
    body.extend(marker_read(ix, y4_lbl - 2.7))
    body.append(text(itx, y4_lbl, "Touch, read", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y4_bot - 7.0, rx, y4_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, y4_bot, fr, y4_bot, stroke=GRAY_DARK, sw=0.80))

    # ── Line 5: Touch, write that can be undone ────────────────────────────────
    y5_top, y5_bot = ys[4], ys[5]
    y5_lbl = y5_top + lbl_dy
    body.extend(marker_reversible(ix, y5_lbl - 2.7))
    body.append(
        text(itx, y5_lbl, "Touch, write that can be undone", size=lbl_sz, weight="bold", fill=INK, anchor="start")
    )
    body.append(line(tx, y5_bot - 7.0, rx, y5_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))

    # ── Line 6: Touch, effects that cannot be undone | Who approves each ───────
    # Distinct double-ruled row with solid accent left rail, tinted label band,
    # pure white writing zone, and filled diamond so irreversible effects stand out
    # effortlessly in both color and monochrome print.
    y6_top, y6_bot = ys[5], ys[6]
    dbl_gap = 2.8
    y6_in_top = y6_top + dbl_gap
    y6_in_bot = y6_bot - dbl_gap
    y6_in_h = y6_in_bot - y6_in_top

    # Subtle tinted label strip across upper header portion (writing area stays white PAPER)
    body.append(rect(fx + rail_w, y6_in_top, fw - rail_w, 16.0, fill=TINT, stroke="none", sw=0))
    # Dark solid accent left rail with crisp black interior seam
    body.append(rect(fx, y6_in_top, rail_w, y6_in_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(fx + rail_w, y6_in_top, fx + rail_w, y6_in_bot, stroke=INK, sw=0.85))
    # Double top and bottom borders separated by clean white daylight
    body.append(line(fx, y6_top, fr, y6_top, stroke=INK, sw=1.25))
    body.append(line(fx, y6_in_top, fr, y6_in_top, stroke=INK, sw=0.85))
    body.append(line(fx, y6_in_bot, fr, y6_in_bot, stroke=INK, sw=0.85))
    body.append(line(fx, y6_bot, fr, y6_bot, stroke=INK, sw=1.25))
    # Internal vertical split separating effects from named approver per effect
    body.append(line(mid_irrev, y6_in_top, mid_irrev, y6_in_bot, stroke=INK, sw=0.90))

    y6_lbl = y6_in_top + 11.1
    body.extend(marker_irreversible(ix, y6_lbl - 2.7))
    body.append(
        text(
            itx,
            y6_lbl,
            "Touch, effects that cannot be undone",
            size=lbl_sz,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(line(tx, y6_in_bot - 7.8, mid_irrev - pad_r, y6_in_bot - 7.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mid_irrev + 9.5,
            y6_lbl,
            "Who approves each",
            size=lbl_sz,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(line(mid_irrev + 9.5, y6_in_bot - 7.8, rx, y6_in_bot - 7.8, stroke=GRAY_LIGHT, sw=0.85))

    # ── Line 7: Spend: cap | Unit | Who may raise it ───────────────────────────
    y7_top, y7_bot = ys[6], ys[7]
    body.append(text(tx, y7_top + lbl_dy, "Spend: cap", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y7_bot - 7.0, split_spend - pad_r, y7_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(split_spend, y7_top, split_spend, y7_bot, stroke=GRAY_DARK, sw=0.80))

    body.append(text(split_spend + 9.5, y7_top + lbl_dy, "Unit", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(split_spend + 9.5, y7_bot - 7.0, mid_half - pad_r, y7_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(mid_half, y7_top, mid_half, y7_bot, stroke=GRAY_DARK, sw=0.80))

    body.append(
        text(mid_half + 10.0, y7_top + lbl_dy, "Who may raise it", size=lbl_sz, weight="bold", fill=INK, anchor="start")
    )
    body.append(line(mid_half + 10.0, y7_bot - 7.0, rx, y7_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, y7_bot, fr, y7_bot, stroke=GRAY_DARK, sw=0.80))

    # ── Line 8: Decide without asking ──────────────────────────────────────────
    y8_top, y8_bot = ys[7], ys[8]
    body.append(
        text(tx, y8_top + lbl_dy, "Decide without asking", size=lbl_sz, weight="bold", fill=INK, anchor="start")
    )
    body.append(line(tx, y8_bot - 7.0, rx, y8_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    # Group boundary: May do -> Limits
    body.append(line(fx, y8_bot, fr, y8_bot, stroke=INK, sw=1.20))

    # ── Line 9: May not (diagonally hatched left rail marks prohibition) ───────
    y9_top, y9_bot = ys[8], ys[9]
    body.append(rect(fx, y9_top, rail_w, heights[8], fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(fx, y9_top, rail_w, heights[8], step=5.0, stroke=INK, sw=0.80))
    body.append(line(fx + rail_w, y9_top, fx + rail_w, y9_bot, stroke=INK, sw=0.85))
    body.append(text(tx, y9_top + lbl_dy, "May not", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y9_bot - 7.0, rx, y9_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, y9_bot, fr, y9_bot, stroke=GRAY_DARK, sw=0.80))

    # ── Line 10: Stop and ask when ─────────────────────────────────────────────
    y10_top, y10_bot = ys[9], ys[10]
    body.append(text(tx, y10_top + lbl_dy, "Stop and ask when", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y10_bot - 7.5, rx, y10_bot - 7.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fx, y10_bot, fr, y10_bot, stroke=GRAY_DARK, sw=0.80))

    # ── Line 11: Stop control held by ──────────────────────────────────────────
    y11_top, y11_bot = ys[10], ys[11]
    body.append(
        text(tx, y11_top + lbl_dy, "Stop control held by", size=lbl_sz, weight="bold", fill=INK, anchor="start")
    )
    body.append(line(tx, y11_bot - 7.0, rx, y11_bot - 7.0, stroke=GRAY_LIGHT, sw=0.85))
    # Group boundary: Limits -> One signer
    body.append(line(fx, y11_bot, fr, y11_bot, stroke=INK, sw=1.25))

    # ── Line 12: Signature ─────────────────────────────────────────────────────
    y12_top, y12_bot = ys[11], ys[12]
    body.append(text(tx, y12_top + lbl_dy, "Signature", size=lbl_sz, weight="bold", fill=INK, anchor="start"))
    body.append(line(tx, y12_bot - 9.0, rx, y12_bot - 9.0, stroke=INK, sw=0.90))

    # Crisp outer document border drawn last so corners join cleanly over row seams
    body.append(rect(fx, y_top, fw, form_h, fill="none", stroke=INK, sw=1.40))

    # ── Left-margin horizontal grouping brackets (outside the 12-line frame) ───
    groups = [
        (ys[1], ys[3], "Bound to", GRAY_DARK, 0.85),
        (ys[3], ys[8], "May do", GRAY_DARK, 0.85),
        (ys[8], ys[11], "Limits", GRAY_DARK, 0.85),
        (ys[11], ys[12], "One signer", INK, 0.95),
    ]
    inset = 3.6
    for gy1, gy2, glabel, gcol, gsw in groups:
        body.append(left_bracket(x_brk, gy1 + inset, gy2 - inset, tip=4.0, stroke=gcol, sw=gsw))
        gmid = (gy1 + gy2) / 2.0
        body.append(
            text(x_lbl, gmid + 2.6, glabel, size=8.0, weight="bold", fill=gcol, anchor="end")
        )

    # ── Compact single-row monochrome-safe legend beneath the form ─────────────
    leg_cy = y_bot + 14.5
    leg_bl = leg_cy + 2.6

    body.extend(marker_read(fx + 3.2, leg_cy, r=2.9))
    body.append(text(fx + 9.5, leg_bl, "Read", size=8.0, fill=INK, anchor="start"))

    body.extend(marker_reversible(fx + 47.0, leg_cy, r=2.9))
    body.append(text(fx + 53.3, leg_bl, "Undoable write", size=8.0, fill=INK, anchor="start"))

    body.extend(marker_irreversible(fx + 125.8, leg_cy, r=3.3))
    body.append(text(fx + 132.6, leg_bl, "Cannot be undone (own line)", size=8.0, fill=INK, anchor="start"))

    sw_x = fx + 250.8
    sw_s = 8.0
    sw_y = leg_cy - sw_s / 2.0
    body.append(rect(sw_x, sw_y, sw_s, sw_s, fill=PAPER, stroke=INK, sw=0.80))
    body.extend(clip_diag_hatch(sw_x, sw_y, sw_s, sw_s, step=5.0, stroke=INK, sw=0.80))
    body.append(text(sw_x + sw_s + 4.0, leg_bl, "Forbidden", size=8.0, fill=INK, anchor="start"))

    # ── One-line footer note (zero digits, zero chapter numbers) ───────────────
    body.append(
        text(
            fx,
            y_bot + 30.5,
            "Blank twelve-line excerpt of the template in Appendix B; no field is filled.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch07" / "fig-07-4-authority-grant"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch07_grant: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
