#!/usr/bin/env python3
"""Draw Figure 10-2 (provisional number): The count behind the headline.

Chapter 10 signature exhibit built strictly from printable ledger numbers
(R-AD-07, R-AD-17, R-AD-18, R-AD-24) using tools/figures/theme.py:
- 351 judged task labels on October 18, 2026: 223 first judged on the cheapest tier
  (216 passed, 7 did not; 5 of the 7 later passed on the same tier) and 128 first
  judged elsewhere (78 mid tier, 50 other providers).
- Cheapest-tier first judgments by project: P1 61/61, P2 47/47, P3 39/41,
  P4 35/36, P5 33/36, with "a lead's own label, 1/2" drawn apart from the five
  projects.
- 95% Wilson interval 93.7-98.5%, labeled "sampling error only", plotted on a
  full 0-100% axis.
- Judge note, verbatim R-AD-07 warning label, and R-AD-17 last dashboard snapshot note (96.8 at 17:21:45 UTC).

Intentionally excludes held L-13/L-14 counts, the tie-sensitive non-pass split,
tie-sensitive mid-tier pass count, and log model names (D-24).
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

TITLE = "The count behind the headline"
ALT = (
    "Three-panel horizontal chart breaking down 351 judged task labels from October 18, 2026, "
    "where fleet leads judged their own fleet's work. "
    "Panel 1 shows a stacked bar from 0 to 351 by tier of first judgment: 223 task labels "
    "(63.5 percent) were first judged on the cheapest tier, split into 216 passed and "
    "7 that did not pass (with a note that 5 of the 7 later passed on the same tier), "
    "and 128 task labels (36.5 percent) were first judged elsewhere, split into 78 on the "
    "mid tier and 50 on other providers. "
    "Panel 2 shows horizontal stacked bars starting at 0 for the 223 cheapest-tier "
    "first judgments across five projects: P1 61 of 61, P2 47 of 47, P3 39 of 41, "
    "P4 35 of 36, and P5 33 of 36, followed after a dashed separator by a lead's own "
    "label at 1 of 2, drawn apart as not a sixth project. "
    "Panel 3 plots the cheapest-tier first-judgment pass share on a 0 to 100 percent "
    "axis: 216 of 223 (96.9 percent) with a 95 percent Wilson interval from 93.7 to "
    "98.5 percent, labeled sampling error only. "
    "A boxed warning label at the bottom quotes the source metric dictionary: "
    "Do not present as independently verified acceptance. "
    "A footer note records that the dashboard's last snapshot, at 17:21:45 UTC, read 96.8: "
    "the dashboard's own number, taken at a different instant from this count."
)

SPEC = """# Figure 10-2: {title}

- **Figure id:** 10-2 (provisional; rename cleanly if Chapter 10 renumbers exhibits)
- **Title:** {title}
- **Kind:** multi-panel horizontal bar and interval chart (docs/04-format.md, Figures)
- **Purpose:** show the full denominator, project breakdown, sampling interval, and warning label behind the headline cheapest-tier first-judgment count
- **Data:** the Admiralty repository (revision `56e97250b487`), `data/history/ledger/model_usage.csv`, `data/history/timeseries/history.csv`, and `docs/architecture/legacy-metric-dictionary.md`, October 18, 2026 (ledger entries R-AD-07, R-AD-17, R-AD-18, R-AD-24; `evidence/cohort-tally.json`; independent check `records/cohort-sensitivity-check-agy.md`). Prints ledger-approved counts only: omits held L-13/L-14 counts, the tie-sensitive non-pass split, tie-sensitive mid-tier pass counts, and model names (D-24).
- **Elements:** header naming the cohort size (351 judged task labels), date (October 18, 2026), and judge (fleet leads judged their own fleet's work); Panel 1, a stacked bar starting at zero partitioning all 351 judged task labels into cheapest tier passed (216, solid accent), cheapest tier did not pass (7, stark open white with bold dark border, annotated that 5 of the 7 later passed on the same tier), mid tier (78, tinted bar with 45-degree vector hatching), and other providers (50, light gray with -45-degree sparse vector hatching), bracketed above as 223 first judged on cheapest tier (63.5%) and 128 first judged elsewhere (36.5%); Panel 2, horizontal bars starting at zero for the five named projects (P1 61/61, P2 47/47, P3 39/41, P4 35/36, P5 33/36), separated by a dashed divider from "A lead's own label" (1/2, drawn apart as not a sixth project); Panel 3, a 0% to 100% scale showing 216 of 223 (96.9%) with a capped 95% Wilson interval from 93.7% to 98.5% labeled "sampling error only"; a shaded footer box carrying the source metric dictionary's single 7-word warning quotation ("Do not present as independently verified acceptance.", per docs/04-format.md:93, leaving the pre-unification `started` boundary to section 10.6 prose as a paraphrase); a two-line footer note recording the dashboard's last exported snapshot (96.8 at 17:21:45 UTC, a different instant from this count, per Ch 10 contract line 52 and R-AD-17). Solid dark accent, open white, and opposing pure-vector diagonal hatch directions ensure color is never the sole carrier of meaning in monochrome print.
- **The one thing to see:** The 216-of-223 cheapest-tier count covers roughly two-thirds of a single self-judged day's 351 judged task labels, excludes 128 first judged elsewhere, varies across projects (with 1/2 coming from a lead's own label, not a project), and carries a narrow sampling interval that leaves selection and self-judging unmeasured.
- **Alt text:** {alt}
- **Source:** `tools/figures/ch10_count.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 4.5,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.55,
) -> list[str]:
    """Emit analytically clipped diagonal vector hatch segments inside (x, y, w, h).

    Pure line segments avoid SVG <pattern> rasterization variance across PDF/SVG backends.
    slope=1 draws bottom-left to top-right (/); slope=-1 draws top-left to bottom-right (\\).
    """
    out: list[str] = []
    if w <= 0.4 or h <= 0.4:
        return out
    if slope == 1:
        # Lines of form (px - x) + (py - y) = c, for 0 < c < w + h
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if abs(x2 - x1) > 0.15 or abs(y2 - y1) > 0.15:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        # Lines of form (px - x) - (py - y) = c, for -h < c < w
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if abs(x2 - x1) > 0.15 or abs(y2 - y1) > 0.15:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def bracket_above(x1: float, x2: float, y: float, tip: float = 4.0, stroke: str = INK, sw: float = 0.75) -> str:
    d = f"M{x1:.2f},{y + tip:.2f} L{x1:.2f},{y:.2f} L{x2:.2f},{y:.2f} L{x2:.2f},{y + tip:.2f}"
    return path(d, stroke=stroke, sw=sw)


def swatch(x: float, y: float, size: float, kind: str) -> list[str]:
    elems: list[str] = []
    if kind == "pass":
        elems.append(rect(x, y, size, size, fill=ACCENT, stroke=INK, sw=0.75))
    elif kind == "nonpass":
        elems.append(rect(x, y, size, size, fill=PAPER, stroke=INK, sw=1.0))
    elif kind == "mid":
        elems.append(rect(x, y, size, size, fill=TINT, stroke=INK, sw=0.75))
        elems.extend(clip_diag_hatch(x, y, size, size, step=4.4, slope=1, stroke=GRAY_DARK, sw=0.75))
    elif kind == "other":
        elems.append(rect(x, y, size, size, fill=GRAY_LIGHT, stroke=INK, sw=0.75))
        elems.extend(clip_diag_hatch(x, y, size, size, step=5.4, slope=-1, stroke=GRAY_DARK, sw=0.75))
    return elems


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.1 in <= 5.5 in max)
    mx = 6.0
    right = W - mx
    body: list[str] = []

    # Clean paper backdrop
    H = 434.0
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            28.5,
            "351 judged task labels, October 18, 2026  ·  Fleet leads judged their own fleet's work",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 35.5, right, 35.5, stroke=INK, sw=0.75))

    # ── Panel 1: All 351 judged task labels, by tier of first judgment ───────
    p1_top = 50.0
    body.append(
        text(
            mx,
            p1_top,
            "1. All 351 judged task labels, by tier of first judgment",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    bar_x0 = mx + 2.0
    bar_w = right - mx - 4.0  # 351.2 pt -> ~1.0 pt per task
    bar_y = 74.0
    bar_h = 22.0
    total = 351.0

    def sx(n: float) -> float:
        return bar_x0 + (n / total) * bar_w

    x_pass = sx(216)
    x_cheap = sx(223)
    x_mid = sx(223 + 78)
    x_end = sx(351)

    # Top grouping brackets
    brk_y = 66.0
    body.append(bracket_above(bar_x0, x_cheap - 0.6, brk_y, tip=4.0, stroke=ACCENT, sw=0.8))
    body.append(
        text(
            (bar_x0 + x_cheap) / 2.0,
            brk_y - 3.2,
            "223 first judged on cheapest tier (63.5%)",
            size=8.0,
            weight="bold",
            fill=ACCENT,
            anchor="middle",
        )
    )
    body.append(bracket_above(x_cheap + 0.6, x_end, brk_y, tip=4.0, stroke=GRAY_DARK, sw=0.8))
    body.append(
        text(
            (x_cheap + x_end) / 2.0,
            brk_y - 3.2,
            "128 elsewhere (36.5%)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # Segments
    # Cheapest tier — passed (216)
    body.append(rect(bar_x0, bar_y, x_pass - bar_x0, bar_h, fill=ACCENT, stroke=INK, sw=0.75))
    body.append(
        text(
            (bar_x0 + x_pass) / 2.0,
            bar_y + 14.0,
            "216 passed",
            size=8.2,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    # Cheapest tier — did not pass (7)
    w_non = x_cheap - x_pass
    body.append(rect(x_pass, bar_y, w_non, bar_h, fill=PAPER, stroke=INK, sw=0.95))

    # Mid tier (78)
    w_mid = x_mid - x_cheap
    body.append(rect(x_cheap, bar_y, w_mid, bar_h, fill=TINT, stroke=INK, sw=0.75))
    body.extend(clip_diag_hatch(x_cheap, bar_y, w_mid, bar_h, step=5.6, slope=1, stroke=GRAY_DARK, sw=0.75))
    # Small opaque paper pill behind "78" so hatching never obscures the digits
    mid_cx = (x_cheap + x_mid) / 2.0
    body.append(rect(mid_cx - 10.0, bar_y + 5.2, 20.0, 11.6, fill=PAPER, stroke="none", sw=0, rx=1.5))
    body.append(text(mid_cx, bar_y + 14.0, "78", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Other providers (50)
    w_oth = x_end - x_mid
    body.append(rect(x_mid, bar_y, w_oth, bar_h, fill=GRAY_LIGHT, stroke=INK, sw=0.75))
    body.extend(clip_diag_hatch(x_mid, bar_y, w_oth, bar_h, step=6.6, slope=-1, stroke=GRAY_DARK, sw=0.75))
    oth_cx = (x_mid + x_end) / 2.0
    body.append(rect(oth_cx - 10.0, bar_y + 5.2, 20.0, 11.6, fill=PAPER, stroke="none", sw=0, rx=1.5))
    body.append(text(oth_cx, bar_y + 14.0, "50", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Crisp divider between cheapest tier (223) and elsewhere (128)
    body.append(line(x_cheap, bar_y - 1.5, x_cheap, bar_y + bar_h + 1.5, stroke=INK, sw=1.15))

    # Zero-based scale ticks beneath Panel 1 bar
    ax1_y = bar_y + bar_h
    for tick in (0, 100, 200, 300, 351):
        tx = sx(tick)
        body.append(line(tx, ax1_y, tx, ax1_y + 3.5, stroke=INK, sw=0.75))
        anc = "start" if tick == 0 else ("end" if tick == 351 else "middle")
        body.append(text(tx, ax1_y + 12.2, str(tick), size=8.0, fill=GRAY_DARK, anchor=anc))

    # Callout pointer for the 7 non-passing cheapest-tier tasks (routed right of the 200 tick)
    non_cx = (x_pass + x_cheap) / 2.0
    body.append(
        path(
            f"M{non_cx:.2f},{ax1_y + 0.5:.2f} L{non_cx:.2f},{ax1_y + 21.0:.2f} L{non_cx - 8.0:.2f},{ax1_y + 21.0:.2f}",
            stroke=INK,
            sw=0.75,
        )
    )
    body.append(
        text(
            non_cx - 11.0,
            ax1_y + 23.6,
            "7 did not pass (5 of the 7 later passed on the same tier)",
            size=8.0,
            fill=INK,
            anchor="end",
        )
    )

    # Compact horizontal swatch legend for Panel 1 (and Panel 2 pass/non-pass)
    leg_y = ax1_y + 33.5
    leg_items = [
        (bar_x0, "pass", "Passed (216)"),
        (bar_x0 + 78.0, "nonpass", "Did not pass (7)"),
        (bar_x0 + 170.0, "mid", "Mid tier (78)"),
        (bar_x0 + 250.0, "other", "Other providers (50)"),
    ]
    for lx, kind, label in leg_items:
        body.extend(swatch(lx, leg_y, 7.6, kind))
        body.append(text(lx + 11.0, leg_y + 6.7, label, size=8.0, fill=INK, anchor="start"))

    body.append(line(mx, leg_y + 14.5, right, leg_y + 14.5, stroke=GRAY_LIGHT, sw=0.75))

    # ── Panel 2: Cheapest-tier first judgments (223), by project ─────────────
    p2_top = leg_y + 28.0  # ~172 pt
    body.append(
        text(
            mx,
            p2_top,
            "2. The 223 cheapest-tier first judgments, by project",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    bx0 = 96.0
    bx1 = 278.0
    bw = bx1 - bx0  # 182 pt across 0..65 -> 2.8 pt per task
    max_n = 65.0

    def px(n: float) -> float:
        return bx0 + (n / max_n) * bw

    projects = [
        ("P1", 61, 61),
        ("P2", 47, 47),
        ("P3", 39, 41),
        ("P4", 35, 36),
        ("P5", 33, 36),
    ]

    row_y0 = p2_top + 10.0
    row_h = 11.8
    row_gap = 5.0
    rows_bot = row_y0 + len(projects) * row_h + (len(projects) - 1) * row_gap
    sep_y = rows_bot + 7.5
    lead_y = sep_y + 6.5
    ax2_y = lead_y + row_h + 6.0

    # Light vertical gridlines (zero-based)
    for tick in (0, 20, 40, 60):
        gx = px(tick)
        sw_g = 0.85 if tick == 0 else 0.75
        col_g = INK if tick == 0 else GRAY_LIGHT
        body.append(line(gx, row_y0 - 2.0, gx, ax2_y, stroke=col_g, sw=sw_g))

    def draw_proj_bar(
        y: float,
        label: str,
        passed: int,
        tot: int,
        note: str,
        halo_w: float = 0.0,
        italic_lbl: bool = False,
    ) -> None:
        w_p = px(passed) - bx0
        w_np = px(tot) - px(passed)
        body.append(
            text(
                bx0 - 7.0,
                y + 8.8,
                label,
                size=8.1,
                style="italic" if italic_lbl else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(rect(bx0, y, w_p, row_h, fill=ACCENT, stroke=INK, sw=0.75))
        if tot > passed:
            body.append(rect(bx0 + w_p, y, w_np, row_h, fill=PAPER, stroke=INK, sw=0.95))
        if halo_w > 0:
            body.append(rect(px(tot) + 3.5, y + 0.6, halo_w, row_h - 1.2, fill=PAPER, stroke="none", sw=0))
        body.append(
            text(
                px(tot) + 6.0,
                y + 8.8,
                note,
                size=8.0,
                fill=INK if not italic_lbl else GRAY_DARK,
                anchor="start",
            )
        )

    halo_widths = {
        "P1": 0.0,
        "P2": 53.0,
        "P3": 76.0,
        "P4": 76.0,
        "P5": 76.0,
    }
    for i, (name, passed, tot) in enumerate(projects):
        ry = row_y0 + i * (row_h + row_gap)
        diff = tot - passed
        suffix = "" if diff == 0 else f"  ({diff} not)"
        draw_proj_bar(ry, name, passed, tot, f"{passed}/{tot} passed{suffix}", halo_w=halo_widths[name])

    # Dashed separation between the five projects and the fleet lead's own label
    body.append(line(mx + 4.0, sep_y, right - 4.0, sep_y, stroke=GRAY_DARK, sw=0.75, dash="3,2.5"))
    draw_proj_bar(
        lead_y,
        "A lead's own label",
        1,
        2,
        "1/2 passed  (drawn apart; not a sixth project)",
        halo_w=154.0,
        italic_lbl=True,
    )

    # Bottom x-axis for Panel 2
    body.append(line(bx0, ax2_y, bx1, ax2_y, stroke=INK, sw=0.75))
    for tick in (0, 20, 40, 60):
        tx = px(tick)
        body.append(line(tx, ax2_y, tx, ax2_y + 3.2, stroke=INK, sw=0.75))
        body.append(text(tx, ax2_y + 11.8, str(tick), size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(
        text(
            bx1 + 6.0,
            ax2_y + 11.8,
            "task labels (0 baseline)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    p2_end = ax2_y + 18.0
    body.append(line(mx, p2_end, right, p2_end, stroke=GRAY_LIGHT, sw=0.75))

    # ── Panel 3: Pass share and 95% Wilson interval (full 0-100% axis) ───────
    p3_top = p2_end + 13.0
    body.append(
        text(
            mx,
            p3_top,
            "3. Cheapest-tier pass share and 95% Wilson interval (0–100% scale)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            bar_x0,
            p3_top + 12.2,
            "216 of 223 (96.9%)  ·  95% Wilson interval: 93.7–98.5% (sampling error only)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    rx0 = bar_x0 + 4.0
    rx1 = right - 10.0
    rw = rx1 - rx0

    def rpx(pct: float) -> float:
        return rx0 + (pct / 100.0) * rw

    tr_y = p3_top + 20.5
    tr_h = 8.0
    # Full 0-100% reference bar track starting at zero
    body.append(rect(rx0, tr_y, rw, tr_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.75))
    # Filled magnitude from 0% to 96.86%
    pt_x = rpx(216.0 / 223.0 * 100.0)
    lo_x = rpx(93.7)
    hi_x = rpx(98.5)
    body.append(rect(rx0, tr_y, pt_x - rx0, tr_h, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(rx0, tr_y - 1.0, rx0, tr_y + tr_h + 1.0, stroke=INK, sw=0.85))
    # 95% Wilson interval whisker with caps
    cy = tr_y + tr_h / 2.0
    body.append(line(lo_x, cy, hi_x, cy, stroke=INK, sw=1.5))
    body.append(line(lo_x, tr_y - 2.2, lo_x, tr_y + tr_h + 2.2, stroke=INK, sw=1.15))
    body.append(line(hi_x, tr_y - 2.2, hi_x, tr_y + tr_h + 2.2, stroke=INK, sw=1.15))
    # Point estimate dot (216/223 = 96.86%)
    body.append(
        f'<circle cx="{pt_x:.2f}" cy="{cy:.2f}" r="3.1" fill="{ACCENT}" stroke="{INK}" stroke-width="0.75"/>'
    )

    ax3_y = tr_y + tr_h
    for tick in (0, 25, 50, 75, 100):
        tx = rpx(tick)
        body.append(line(tx, ax3_y, tx, ax3_y + 3.2, stroke=INK, sw=0.75))
        anc = "start" if tick == 0 else ("end" if tick == 100 else "middle")
        body.append(text(tx, ax3_y + 11.8, f"{tick}%", size=8.0, fill=GRAY_DARK, anchor=anc))

    # ── Warning label box (sole 7-word verbatim R-AD-07 quote; docs/04-format.md:93)
    box_y = ax3_y + 20.0
    box_h = 31.0
    body.append(rect(mx, box_y, right - mx, box_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.75))
    body.append(rect(mx, box_y, 2.8, box_h, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            mx + 8.5,
            box_y + 11.8,
            "Warning label (the metric's own dictionary entry):",
            size=8.0,
            weight="bold",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 8.5,
            box_y + 23.8,
            "“Do not present as independently verified acceptance.”",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Compact footer note (dashboard snapshot note per Ch 10 line 52 / R-AD-17, then source line)
    body.append(
        text(
            mx,
            box_y + box_h + 12.0,
            "The dashboard's last snapshot, at 17:21:45 UTC, read 96.8:",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            box_y + box_h + 22.0,
            "the dashboard's own number, taken at a different instant from this count.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            box_y + box_h + 34.5,
            "Source: public fleet usage and dashboard exports, October 18, 2026 (n = 351 judged task labels).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch10" / "fig-10-2-count-behind-the-headline"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw())
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(SPEC.format(title=TITLE, alt=ALT))
    print(f"ch10_count: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
