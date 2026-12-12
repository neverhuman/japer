#!/usr/bin/env python3
"""Draw Figure 10-4: Frozen cohort funnel and four meanings of "completed".

Chapter 10 (Sections 10.7 Four Things Called "Completed", 10.8 Defining a Cohort
Before You Route, 10.9 Cost per Validated Outcome; paired with Appendix A)
pure-vector two-panel diagram built strictly with tools/figures/theme.py:
- Panel A (top): Frozen 30-order cohort funnel (illustrative reconciled ledger)
  tracing 38 arriving orders -> 8 excluded out of scope before intake ->
  30 frozen cohort roster -> exact mutually exclusive partition:
  24 validated + 3 declined + 2 reverted/reworked + 1 pending = 30 exact.
- Panel B (bottom): Four meanings of "completed" cascading from
  (1) Worker claims done -> (2) Self-reported pass -> (3) Independent check pass
  -> (4) 14-day Validated Outcome, feeding into the Cost per Validated Outcome
  denominator rule (all cohort costs in numerator; only closed Validated
  Outcomes in denominator).

Pure vector, Linux Biolinum O only (secondary labels >= 8.2-8.6 pt, strictly
>= 8.0 pt), every non-zero stroke >= 0.85 pt, zero em dashes, zero rasters,
zero opacity.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch10_cohort_accounting.py
"""

from __future__ import annotations

import math
import re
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
    path,
    rect,
    svg,
    text,
)

MIDDOT = "\u00b7"
DIV = "\u00f7"
ARROW = "\u2192"

FIG_ID = "fig-10-4"
SLUG = "fig-10-4-cohort-accounting"

TITLE = "Frozen 30-order cohort funnel and four meanings of completed"
DISPLAY_TITLE = "Cohort accounting and four meanings of completed"
BADGE = "ILLUSTRATIVE LEDGER"
SUBTITLE = f"Freeze the roster before routing  {MIDDOT}  reconcile every order  {MIDDOT}  count only closed validated outcomes"

CAPTION = (
    "Figure 10-4. Cohort accounting (illustrative reconciled ledger): Panel A traces "
    "38 arriving orders through pre-routing exclusions to a frozen 30-order roster "
    "whose dispositions sum strictly to 30; Panel B separates four events often called "
    "completed, showing why only 14-day validated outcomes enter the denominator of "
    "cost per validated outcome."
)

ALT = (
    "Two-panel pure-vector diagram titled Cohort accounting and four meanings of completed "
    "with a top-right badge reading ILLUSTRATIVE LEDGER. Panel A at the top shows a Frozen "
    "30-order cohort funnel. A top scaled intake bar for 38 arriving orders splits into 30 "
    "admitted to the frozen roster (78.9 percent, shaded) and 8 excluded out of scope by "
    "pre-routing rule (21.1 percent, diagonally hatched). Two guide lines funnel the 30 "
    "admitted orders across a bold Freeze line into a 100-percent reconciled disposition "
    "bar totaling 30 exact: 24 validated (80.0 percent, solid teal), 3 declined pre-dispatch "
    "(10.0 percent, white with heavy black border), 2 reverted or reworked inside the 14-day "
    "window (6.7 percent, diagonally hatched), and 1 pending with window still open (3.3 "
    "percent, solid gray). Four aligned summary cards below confirm the exact reconciliation "
    "24 plus 3 plus 2 plus 1 equals 30 frozen roster with 0 unjudged and 0 hidden. Panel B "
    "at the bottom stacks four distinct meanings of completed from top to bottom with "
    "downward arrows: 1 Worker claims done (process exited, activity only, not an outcome); "
    "2 Self-reported pass (fleet lead or worker label, self-judged only); 3 Independent "
    "check pass (protected gate green at Day 0, gate evidence only); and 4 14-day Validated "
    "Outcome (shipped, met contract, survived 14-day observation window, highlighted in "
    "solid teal with a checkmark and labeled COUNTS: 24). An arrow drops from step 4 into a "
    "bordered formula strip stating Cost per Validated Outcome equals total cohort cost "
    "(tokens, retries, declined, upkeep, and attention) divided by 24 closed validated outcomes."
)

SPEC = """# Figure 10-4: {title}

- **Figure ID:** {fig_id} (Figure 10-4)
- **Title:** {title}
- **Kind:** Two-panel accounting funnel and staged-definition diagram (illustrative reconciled teaching ledger)
- **Section:** 10.7 Four Things Called "Completed", 10.8 Defining a Cohort Before You Route, and 10.9 Cost per Validated Outcome (aligned with Appendix A)
- **Purpose:** Show in one exhibit how a frozen cohort reconciles every arriving order to an exact mutually exclusive sum (`38 -> 8 out of scope -> 30 frozen = 24 validated + 3 declined + 2 reverted/reworked + 1 pending = 30`) and why only the fourth meaning of "completed" (14-day Validated Outcome) enters the denominator of Cost per Validated Outcome.
- **Data:** Illustrative reconciled 30-order cohort numbers matching Chapter 10 and Appendix A (`38` arriving, `8` out of scope, `30` frozen roster = `24` validated + `3` declined + `2` reverted/reworked + `1` pending = `30` exact). Marked explicitly as `ILLUSTRATIVE LEDGER`.
- **Elements:** Opaque white `367.2 x 516.0 pt` backdrop (`5.10 x 7.17 in`); header with bold `10.5 pt` title, inverted top-right badge `ILLUSTRATIVE LEDGER`, `8.2 pt` subtitle, and `1.00 pt` ink rule. **Panel A (top):** inverted `A` badge and `8.8 pt` bold title `Frozen 30-order cohort funnel (exact mutually exclusive sum)`; Row 1 zero-based intake bar (`38` arriving = `30` tinted frozen roster + `8` hatched out of scope); converging trapezoid funnel guides across a dashed `ROSTER FROZEN BEFORE DISPATCH` divider into Row 2 full-width exact partition bar of the `30` frozen orders (`24` solid accent validated, `3` open white heavy-bordered declined, `2` diagonally hatched reverted/reworked, `1` gray pending); four aligned mini-cards detailing each disposition and a bold exact-reconciliation bar (`24 + 3 + 2 + 1 = 30 exact`). **Panel B (bottom):** divider, inverted `B` badge, and `8.8 pt` bold title `Four meanings of "completed" -> Cost per Validated Outcome`; four stacked horizontal stage cards connected by downward progression arrows distinguishing Step 1 (`Worker claims done`, activity only), Step 2 (`Self-reported pass`, self-judged), Step 3 (`Independent check pass`, Day-0 gate only), and Step 4 (`14-day Validated Outcome`, solid accent rail, checkmark badge, `COUNTS (24)`); downward arrow into a bordered unit-economics formula strip (`Cost per Validated Outcome = All cohort cost (tokens, retries, declined, upkeep, attention) / 24 Validated Outcomes`). Italic footer notes illustrative reconciled ledger scope. Every label horizontal `Linux Biolinum O` at `>= 8.0 pt` (secondary labels `8.1-8.6 pt`), every non-zero stroke `>= 0.85 pt`, zero rasters, zero opacity.
- **The one thing to see:** Honest fleet accounting freezes the roster before dispatch, accounts for every single order without hiding declines or later failures, and counts only closed 14-day validated outcomes when computing unit cost.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch10_cohort_accounting.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT
assert "{" not in ALT and "}" not in ALT
for _nm, _val in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def checkmark(cx: float, cy: float, size: float = 7.0, stroke: str = PAPER, sw: float = 1.4) -> str:
    x1, y1 = cx - 0.44 * size, cy + 0.04 * size
    x2, y2 = cx - 0.12 * size, cy + 0.36 * size
    x3, y3 = cx + 0.46 * size, cy - 0.34 * size
    d = f"M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} L{x3:.2f},{y3:.2f}"
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def clip_diag_hatch(
    x: float, y: float, w: float, h: float,
    step: float = 5.2, slope: int = 1, stroke: str = GRAY_DARK, sw: float = 0.85,
) -> list[str]:
    out: list[str] = []
    if w <= 0.8 or h <= 0.8:
        return out
    if slope == 1:
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if math.hypot(x2 - x1, y2 - y1) >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if math.hypot(x2 - x1, y2 - y1) >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def panel_tag(x: float, y: float, letter: str) -> list[str]:
    sz = 13.5
    return [
        rect(x, y, sz, sz, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + sz / 2.0, y + 10.1, letter, size=8.6, weight="bold", fill=PAPER, anchor="middle"),
    ]


def rich_text(
    x: float, y: float, spans: list[tuple[str, str]],
    size: float = 8.3, fill: str = INK, anchor: str = "start",
) -> str:
    assert size >= MIN_PT
    parts = []
    for content, wt in spans:
        if wt == "bold":
            parts.append(f'<tspan font-weight="bold">{escape(content)}</tspan>')
        else:
            parts.append(escape(content))
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" '
        f'font-size="{size}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'
    )


def draw() -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
    H = 516.0
    mx = 6.0
    right = W - mx  # 361.2 pt
    cw = right - mx  # 355.2 pt

    # Verify exact cohort reconciliation before drawing
    arriving = 38
    out_of_scope = 8
    roster = arriving - out_of_scope
    validated, declined, rev_rwk, pending = 24, 3, 2, 1
    assert roster == 30
    assert validated + declined + rev_rwk + pending == roster

    body: list[str] = [fill_rect(0.0, 0.0, W, H, PAPER)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 17.2, DISPLAY_TITLE, size=10.3, weight="bold", fill=INK, anchor="start"))
    bw, bh = 104.0, 15.2
    body.append(rect(right - bw, 5.2, bw, bh, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(right - bw / 2.0, 15.7, BADGE, size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx, 30.8, SUBTITLE, size=8.2, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.0, right, 38.0, stroke=INK, sw=1.00))

    # ================================================================ PANEL A
    # Frozen 30-order cohort funnel (38 -> 8 out of scope -> 30 exact)
    # ================================================================
    body.extend(panel_tag(mx, 44.0, "A"))
    body.append(
        text(
            mx + 18.0,
            54.2,
            "Frozen 30-order cohort funnel (38 arriving, 30 exact roster)",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Row 1: 38 arriving orders bar
    bar_x = mx
    bar_w = cw  # 355.2 pt
    y_in = 71.0
    h_in = 22.0
    w_in_30 = (roster / arriving) * bar_w  # 280.42 pt
    w_in_8 = bar_w - w_in_30               # 74.78 pt

    body.append(text(bar_x, y_in - 4.0, "Arriving intake: 38 orders", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(right, y_in - 4.0, "Pre-routing exclusion", size=8.1, style="italic", fill=GRAY_DARK, anchor="end"))

    # Admitted 30 segment (tinted solid)
    body.append(rect(bar_x, y_in, w_in_30, h_in, fill=TINT, stroke=INK, sw=1.00))
    body.append(text(bar_x + w_in_30 / 2.0, y_in + 14.0, "30 admitted to frozen roster (78.9%)", size=8.5, weight="bold", fill=INK))

    # Excluded 8 segment (hatched white)
    x_ex = bar_x + w_in_30
    body.append(fill_rect(x_ex, y_in, w_in_8, h_in, PAPER))
    body.extend(clip_diag_hatch(x_ex, y_in, w_in_8, h_in, step=5.2, slope=-1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(x_ex, y_in, w_in_8, h_in, fill="none", stroke=INK, sw=1.00))
    body.append(fill_rect(x_ex + 5.5, y_in + 4.2, w_in_8 - 11.0, 13.6, PAPER))
    body.append(text(x_ex + w_in_8 / 2.0, y_in + 13.8, "8 out of scope", size=8.1, weight="bold", fill=INK))

    # Funnel transition across ROSTER FROZEN line -> full-width 30-order partition
    y_frz = 112.0
    y_part = 128.0
    h_part = 24.0

    # Funnel trapezoid guides from [bar_x, bar_x + w_in_30] -> [bar_x, right]
    trap_d = (
        f"M{bar_x:.2f},{y_in + h_in:.2f} L{bar_x + w_in_30:.2f},{y_in + h_in:.2f} "
        f"L{right:.2f},{y_part:.2f} L{bar_x:.2f},{y_part:.2f} Z"
    )
    body.append(path(trap_d, fill=TINT, stroke="none", sw=0))
    body.append(line(bar_x, y_in + h_in, bar_x, y_part, stroke=GRAY_DARK, sw=0.90, dash="2.8,2.0"))
    body.append(line(bar_x + w_in_30, y_in + h_in, right, y_part, stroke=GRAY_DARK, sw=0.90, dash="2.8,2.0"))

    # Bold Freeze Rule label centered in funnel
    body.append(line(bar_x, y_frz, right, y_frz, stroke=ACCENT, sw=1.10, dash="4.0,2.2"))
    body.append(fill_rect(W / 2.0 - 94.0, y_frz - 6.2, 188.0, 12.2, PAPER))
    body.append(text(W / 2.0, y_frz + 2.8, "ROSTER FROZEN BEFORE DISPATCH (N = 30)", size=8.1, weight="bold", fill=ACCENT))

    # Row 2: 30-order exact partition bar (24 + 3 + 2 + 1 = 30)
    w_val = (validated / roster) * bar_w   # 284.16 pt
    w_dec = (declined / roster) * bar_w    # 35.52 pt
    w_rev = (rev_rwk / roster) * bar_w     # 23.68 pt
    w_pnd = bar_w - w_val - w_dec - w_rev  # 11.84 pt

    x0 = bar_x
    x1 = x0 + w_val
    x2 = x1 + w_dec
    x3 = x2 + w_rev

    # 24 Validated (solid ACCENT)
    body.append(rect(x0, y_part, w_val, h_part, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(text(x0 + w_val / 2.0, y_part + 15.0, "24 validated (80.0%)", size=8.8, weight="bold", fill=PAPER))

    # 3 Declined (open white, heavy INK border)
    body.append(rect(x1, y_part, w_dec, h_part, fill=PAPER, stroke=INK, sw=1.15))
    body.append(text(x1 + w_dec / 2.0, y_part + 15.0, "3", size=8.6, weight="bold", fill=INK))

    # 2 Reverted / reworked (tinted + diagonal hatch /)
    body.append(fill_rect(x2, y_part, w_rev, h_part, TINT))
    body.extend(clip_diag_hatch(x2, y_part, w_rev, h_part, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(x2, y_part, w_rev, h_part, fill="none", stroke=INK, sw=1.05))
    body.append(fill_rect(x2 + w_rev / 2.0 - 5.2, y_part + 5.2, 10.4, 13.6, PAPER))
    body.append(text(x2 + w_rev / 2.0, y_part + 15.0, "2", size=8.5, weight="bold", fill=INK))

    # 1 Pending (solid GRAY_LIGHT)
    body.append(rect(x3, y_part, w_pnd, h_part, fill=GRAY_LIGHT, stroke=INK, sw=1.05))
    body.append(text(x3 + w_pnd / 2.0, y_part + 15.0, "1", size=8.4, weight="bold", fill=INK))

    # Four aligned disposition breakdown cards directly below the bar
    cards_y = 169.0
    cards_h = 37.0
    gap = 5.0
    card_w = (cw - 3 * gap) / 4.0  # 85.05 pt

    seg_mids = [x0 + w_val / 2.0, x1 + w_dec / 2.0, x2 + w_rev / 2.0, x3 + w_pnd / 2.0]
    elbow_ys = [y_part + h_part + 4.5, y_part + h_part + 7.8, y_part + h_part + 11.1, y_part + h_part + 14.0]
    card_specs = [
        ("24 Validated", "Shipped & stayed", "14-day window", "val"),
        ("3 Declined", "Sent to human", "before dispatch", "dec"),
        ("2 Rev / reworked", "Later failures", "inside 14 days", "rev"),
        ("1 Pending", "Window open", "at cutoff", "pnd"),
    ]

    for i, (c_hdr, c_l1, c_l2, kind) in enumerate(card_specs):
        cx = mx + i * (card_w + gap)
        ccx = cx + card_w / 2.0
        # Distinct staggered elbow leaders from each bar segment center down into its card
        y_mid_conn = elbow_ys[i]
        body.append(
            path(
                f"M{seg_mids[i]:.2f},{y_part + h_part:.2f} L{seg_mids[i]:.2f},{y_mid_conn:.2f} "
                f"L{ccx:.2f},{y_mid_conn:.2f} L{ccx:.2f},{cards_y:.2f}",
                stroke=ACCENT if kind == "val" else GRAY_DARK, sw=0.85,
            )
        )
        body.append(rect(cx, cards_y, card_w, cards_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=1.6))
        # Top swatch bar encoding matching the bar above
        sw_h = 4.2
        if kind == "val":
            body.append(fill_rect(cx + 0.5, cards_y + 0.5, card_w - 1.0, sw_h, ACCENT))
        elif kind == "dec":
            body.append(rect(cx + 0.5, cards_y + 0.5, card_w - 1.0, sw_h, fill=PAPER, stroke=INK, sw=0.85))
        elif kind == "rev":
            body.append(fill_rect(cx + 0.5, cards_y + 0.5, card_w - 1.0, sw_h, TINT))
            body.extend(clip_diag_hatch(cx + 0.5, cards_y + 0.5, card_w - 1.0, sw_h, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
        else:
            body.append(fill_rect(cx + 0.5, cards_y + 0.5, card_w - 1.0, sw_h, GRAY_LIGHT))

        body.append(text(cx + 4.8, cards_y + 15.2, c_hdr, size=8.4, weight="bold", fill=ACCENT if kind == "val" else INK, anchor="start"))
        body.append(text(cx + 4.8, cards_y + 25.0, c_l1, size=8.1, fill=INK, anchor="start"))
        body.append(text(cx + 4.8, cards_y + 33.8, c_l2, size=8.0, fill=GRAY_DARK, anchor="start"))

    # Exact reconciliation footer line for Panel A
    rec_y = 211.0
    rec_h = 18.0
    body.append(rect(mx, rec_y, cw, rec_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=1.4))
    body.append(
        rich_text(
            W / 2.0,
            rec_y + 12.0,
            [
                ("Exact sum: ", "bold"),
                ("24 validated + 3 declined + 2 reverted/reworked + 1 pending = ", "normal"),
                ("30 frozen roster", "bold"),
                (" (0 hidden)", "normal"),
            ],
            size=8.2,
            anchor="middle",
        )
    )

    # Divider between Panel A and Panel B
    body.append(line(mx, 234.5, right, 234.5, stroke=GRAY_LIGHT, sw=0.90))

    # ================================================================ PANEL B
    # Four meanings of "completed" -> Cost per Validated Outcome
    # ================================================================
    body.extend(panel_tag(mx, 242.5, "B"))
    body.append(
        text(
            mx + 18.0,
            252.7,
            f"Four meanings of \"completed\"  {ARROW}  Cost per Validated Outcome",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    steps = [
        (
            "1",
            "Worker claims done",
            "Process exited cleanly; says nothing about correctness",
            "Activity only",
            False,
        ),
        (
            "2",
            "Self-reported pass",
            "Worker or fleet lead marked pass; self-judging unmeasured",
            "Self-judged",
            False,
        ),
        (
            "3",
            "Independent check pass",
            "Protected gate / oracle green at Day 0; not yet survived in prod",
            "Day-0 gate",
            False,
        ),
        (
            "4",
            "14-day Validated Outcome",
            "Shipped, contract met, survived observation window intact",
            "COUNTS (24)",
            True,
        ),
    ]

    sy = 264.0
    sh = 34.0
    sgap = 11.0
    for idx, (num, title_s, desc_s, pill_s, is_valid) in enumerate(steps):
        y = sy + idx * (sh + sgap)
        bg = TINT if is_valid else PAPER
        bdr = INK if is_valid else GRAY_DARK
        bsw = 1.25 if is_valid else 0.90
        body.append(rect(mx, y, cw, sh, fill=bg, stroke=bdr, sw=bsw, rx=2.0))
        if is_valid:
            body.append(fill_rect(mx + 0.6, y + 0.6, 4.2, sh - 1.2, ACCENT))

        # Left circular/square step badge
        bx = mx + 10.5
        by = y + 9.0
        bsz = 16.0
        if is_valid:
            body.append(rect(bx, by, bsz, bsz, fill=ACCENT, stroke=INK, sw=0.95, rx=2.0))
            body.append(checkmark(bx + bsz / 2.0, by + bsz / 2.0, size=7.6, stroke=PAPER, sw=1.50))
        else:
            body.append(rect(bx, by, bsz, bsz, fill=TINT, stroke=GRAY_DARK, sw=0.90, rx=2.0))
            body.append(text(bx + bsz / 2.0, by + 11.5, num, size=8.6, weight="bold", fill=INK))

        # Stage title & description
        tx = mx + 33.5
        body.append(text(tx, y + 13.8, title_s, size=8.7, weight="bold", fill=ACCENT if is_valid else INK, anchor="start"))
        body.append(text(tx, y + 26.2, desc_s, size=8.1, fill=INK if is_valid else GRAY_DARK, anchor="start"))

        # Right status pill
        pw, ph = 70.0, 15.0
        px = right - pw - 6.0
        py_p = y + (sh - ph) / 2.0
        if is_valid:
            body.append(rect(px, py_p, pw, ph, fill=ACCENT, stroke=INK, sw=0.95, rx=1.8))
            body.append(text(px + pw / 2.0, py_p + 10.5, pill_s, size=8.1, weight="bold", fill=PAPER))
        else:
            body.append(rect(px, py_p, pw, ph, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.8, dash="2.8,1.8" if idx < 2 else ""))
            body.append(text(px + pw / 2.0, py_p + 10.5, pill_s, size=8.0, weight="bold", fill=GRAY_DARK))

        # Downward connector arrow to next stage
        if idx < 3:
            ax = bx + bsz / 2.0
            body.append(line(ax, y + sh + 0.6, ax, y + sh + sgap - 1.2, stroke=INK if idx == 2 else GRAY_DARK, sw=1.05, marker="arrow" if idx == 2 else "arrow-gray"))

    # Downward arrow from Step 4 into Cost per Validated Outcome box
    y_step4_bot = sy + 3 * (sh + sgap) + sh  # 433.0
    fm_y = 446.0
    fm_h = 40.0
    body.append(line(mx + 18.5, y_step4_bot + 0.8, mx + 18.5, fm_y - 1.5, stroke=ACCENT, sw=1.30, marker="arrow-accent"))

    # Cost per Validated Outcome formula strip
    body.append(rect(mx, fm_y, cw, fm_h, fill=TINT, stroke=INK, sw=1.15, rx=2.0))
    body.append(fill_rect(mx + 0.6, fm_y + 0.6, 4.2, fm_h - 1.2, INK))
    body.append(
        rich_text(
            mx + 11.0,
            fm_y + 14.5,
            [
                ("Cost per Validated Outcome  =  ", "bold"),
                ("All cohort cost (tokens, retries, declined, upkeep)", "normal"),
            ],
            size=8.3,
        )
    )
    body.append(
        rich_text(
            126.0,
            fm_y + 28.8,
            [
                (f"{DIV}  24 closed 14-day Validated Outcomes", "bold"),
                ("  (Steps 1–3 excluded)", "normal"),
            ],
            size=8.3,
            fill=ACCENT,
        )
    )

    # ── Footer ───────────────────────────────────────────────────────────────
    body.append(line(mx, 493.5, right, 493.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            506.0,
            "Illustrative reconciled cohort (Ch. 10 & App. A). Track human attention and operating labor alongside spend.",
            size=8.1,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert "opacity=" not in src_text.lower(), "Transparency forbidden for KDP print"
    for m in re.finditer(r'font-family="([^"]+)"', src_text):
        assert m.group(1) == FONT, f"Non-Biolinum font found: {m.group(1)}"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= MIN_PT, f"Font size below {MIN_PT} pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    dest = FIGURES / "ch10" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch10_cohort_accounting: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
