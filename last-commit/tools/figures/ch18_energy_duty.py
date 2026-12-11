#!/usr/bin/env python3
"""Draw Figure 18-5: Process CPU energy change by speech duty cycle under speech-gated sleep.

Chapter 18 project-reported diverging horizontal bar chart (Section 18.5.5,
supporting Sections 18.5.4 to 18.5.5 and Failure File; source record R-VX-04,
v5.0.0 release note dated November 30, 2026), built strictly with
tools/figures/theme.py in pure vector SVG coordinates (no matplotlib, no raster
images, no fabricated confidence intervals):

- Horizontal axis spans -75% to +25% relative to the always-on baseline (0%),
  with vertical gridlines and ticks every 20% from -60% to +20% and a heavy
  solid ink baseline rule at 0%.
- All three verified duty-cycle descriptive medians (n = 5 counterbalanced
  pairs per condition on Apple M4 Max, app process CPU energy only, explicitly
  not wall-plug or battery power) are anchored strictly at 0% with B&W-safe
  redundant encodings (direction from zero, fill lightness, pure-vector
  diagonal hatching with step = 5.0 pt and stroke-width = 0.85 pt, and heavy
  border weight):
    * Silence (gate mostly asleep): -60.0% (solid accent teal, ~68% K in print,
      1.10 pt ink outline, extending left of 0%).
    * Sparse speech (intermittent bursts): -31.9% (solid light gray, ~21% K in
      print, 1.00 pt ink outline, extending left of 0%).
    * Dense continuous speech (gate overhead): +5.85% (opaque white fill with
      45-degree black diagonal hatching, 1.45 pt ink outline, extending right
      of 0%, labeled +5.85% / (costs more)).
- Directional header band above the plot contrasts Lower CPU energy (< 0%) on a
  tinted frame against an inverted black Higher zone (> 0%) so the +5.85%
  dense-speech overhead carries visual prominence beside the -60.0% saving.
- Compact four-cell measurement-boundary strip below the axis states the scope
  (app process CPU only, not wall-plug or battery), platform and sample size
  (Apple M4 Max, n = 5 pairs per condition), added wake latency (p95: 23.4 ms),
  and statistic shown (5-pair medians, no CIs reported).
- Visible figure text omits internal ledger IDs and refers readers to the
  caption for source citations.

    python3 tools/figures/ch18_energy_duty.py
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
    path,
    rect,
    svg,
    text,
)

MINUS = "\u2212"
ARROW_LEFT = "\u2190"
ARROW_RIGHT = "\u2192"
MIDDOT = "\u00b7"

FIG_ID = "fig-18-5"
SLUG = "fig-18-5-energy-duty-cycle"
TITLE = "Process CPU energy change by speech duty cycle under speech-gated sleep"
DISPLAY_TITLE = "Process CPU energy change by speech duty cycle"
DISPLAY_SUBTITLE = (
    f"Speech-gated sleep vs. always-on  {MIDDOT}  "
    "Process CPU energy only (not wall-plug or battery)"
)

# Verified descriptive 5-pair medians (percent change vs. always-on baseline)
# from jsr docs/ultra/releases/v5.0.0.md (November 30, 2026; ledger R-VX-04).
# No confidence intervals are reported in the source record.
CONDITIONS: tuple[tuple[tuple[str, ...], str, float, str, str, str], ...] = (
    (("Silence",), "Gate mostly asleep", -60.0, f"{MINUS}60.0%", "", "accent"),
    (("Sparse speech",), "Intermittent bursts", -31.9, f"{MINUS}31.9%", "", "gray_light"),
    (
        ("Dense continuous", "speech"),
        "Gate overhead",
        5.85,
        "+5.85%",
        "(costs more)",
        "hatch",
    ),
)
PAIRS_PER_CONDITION = 5
WAKE_LATENCY_P95_MS = 23.4

X_MIN = -75.0
X_MAX = 25.0
X_TICKS = (-60, -40, -20, 0, 20)

CAPTION = (
    "Figure 18-5. Project-reported median process CPU energy change across three "
    "speech duty cycles for speech-gated sleep on one laptop chip, November 30, "
    "2026, five counterbalanced pairs per condition (R-VX-04)."
)

ALT = (
    "A diverging horizontal bar chart anchored at zero percent showing project-reported "
    "median app process CPU energy change, explicitly not wall-plug or battery power, "
    "relative to always-on mode across three speech duty cycles under speech-gated sleep. "
    "A top-right badge marks reported data, a single-row legend pairs fill styles with "
    "categories, and directional headers above the plot contrast a light tinted left zone "
    "labeled lower CPU energy, less than zero percent, against an inverted black right zone "
    "labeled higher. The horizontal axis spans minus 75 to plus 25 percent with ticks every "
    "20 percent from minus 60 to plus 20 percent and a thick vertical black line at zero "
    "percent labeled always-on baseline. Silence, gate mostly asleep, extends left to minus "
    "60.0 percent in solid teal with a black outline. Sparse speech, intermittent bursts, "
    "extends left to minus 31.9 percent in solid light gray with a black outline. Dense "
    "continuous speech, gate overhead, extends right to plus 5.85 percent in a diagonally "
    "hatched white bar with a heavy black outline, labeled plus 5.85 percent, costs more. "
    "Below the axis, a four-cell summary strip records the energy boundary as app process "
    "CPU only and not wall-plug or battery, the platform and sample as Apple M4 Max with "
    "n equals 5 pairs per condition, added wake latency p95 of 23.4 ms, and the statistic "
    "shown as 5-pair medians with no confidence intervals reported. A two-line footer notes "
    "descriptive 5-pair medians from v5.0.0 dated November 30, 2026 with no whole-machine "
    "or statistical-significance claim and directs readers to the caption for sources."
)

SPEC = """# Figure 18-5: {title}

- **Figure ID:** {fig_id} (Figure 18-5)
- **Title:** {title}
- **Kind:** Diverging horizontal bar chart (project-reported descriptive medians)
- **Section:** 18.5.5 A Result, with Its Boundaries (supports Sections 18.5.4 to 18.5.5 and Failure File)
- **Purpose:** Display all three `R-VX-04` speech duty-cycle conditions anchored at the `0%` always-on baseline so the `+5.85%` dense-speech gate overhead is as visually prominent as the `-60.0%` silence saving, while keeping the process CPU energy measurement boundary explicit (not wall-plug or battery power).
- **Data:** `R-VX-04` (`jsr` `docs/ultra/releases/v5.0.0.md`, November 30, 2026); Apple M4 Max, app process CPU energy (no whole-machine or statistical-significance claim), `n = 5` counterbalanced pairs per condition, descriptive medians without reported confidence intervals: Silence `-60.0%`, Sparse speech `-31.9%`, Dense continuous speech `+5.85%`; added wake latency `p95: 23.4 ms`.
- **Elements:** Opaque white `367.2 x 297.0 pt` backdrop; header block with bold title, framed light-tinted monochrome `REPORTED DATA` badge, subtitle explicitly labeling process CPU energy only (not wall-plug or battery), and a `0.95 pt` solid ink divider rule; single-row four-item swatch legend mapping fill lightness, pure-vector diagonal hatch, and the `0%` baseline rule (`Deep sleep (lower)`, `Sparse bursts (lower)`, `Gate overhead (higher)`, `Always-on (0%)`); `Always-on baseline (0%)` heading above a split directional zone strip contrasting a tinted left header (`Lower CPU energy (< 0%)`) with an inverted black right header (`Higher`); zero-based plot frame spanning `-75%` to `+25%` (`2.72 pt` per percentage point, white interior left of `0%` and tinted interior right of `0%`, solid `0.85 pt` light-gray vertical gridlines at `-60%`, `-40%`, `-20%`, and `+20%`, dashed `0.85 pt` light-gray horizontal row dividers, and a heavy `1.45 pt` solid ink baseline rule at `0%`); three `24.0 pt`-tall horizontal bars anchored strictly at `0%` with no fabricated error bars: `Silence` / `Gate mostly asleep` at `-60.0%` (solid `#16697A`, `1.10 pt` `#1A1A1A` outline, dark tone in grayscale print), `Sparse speech` / `Intermittent bursts` at `-31.9%` (solid `#C9C9C6`, `1.00 pt` `#1A1A1A` outline, clearly lighter tone in grayscale print, direct label over an opaque white knockout masking the `-40%` gridline), and `Dense continuous speech` / `Gate overhead` at `+5.85%` (white fill with analytically clipped 45-degree black diagonal hatching at `step = 5.0 pt`, `sw = 0.85 pt`, heavy `1.45 pt` `#1A1A1A` outline, two-line direct label `+5.85%` and `(costs more)` over a zone-matched `#F1F1EE` knockout masking the `+20%` gridline); tick labels every `20%` (`0%` bold) and horizontal x-axis title `Median process CPU energy change vs. always-on (%)`; compact four-cell measurement-boundary strip recording `Energy boundary` (`App process CPU only` / `Not wall-plug or battery`), `Platform & sample` (`Apple M4 Max` / `n = 5 pairs / condition`), `Wake latency` (`p95: 23.4 ms` / `Added by gate`), and `Statistic shown` (`5-pair medians` / `No CIs reported`); two-line footer restating descriptive 5-pair medians (`v5.0.0`, Nov. 30, 2026), process CPU energy scope without whole-machine or significance claims, absence of reported confidence intervals, and pointing to the caption for sources.
- **The one thing to see:** A speech gate cuts median process CPU energy during silence (`-60.0%`) and sparse speech (`-31.9%`), but adds overhead (`+5.85%`) during dense continuous speech, and all three numbers reflect process CPU energy rather than wall-plug or battery power.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch18_energy_duty.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
for _name, _val in (
    ("TITLE", TITLE),
    ("DISPLAY_TITLE", DISPLAY_TITLE),
    ("DISPLAY_SUBTITLE", DISPLAY_SUBTITLE),
    ("CAPTION", CAPTION),
    ("ALT", ALT),
    ("SPEC", SPEC),
):
    assert "\u2014" not in _val, f"Em dash found in {_name}"


def diag_hatch(
    x0: float,
    y0: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.85,
    phase: float = 0.45,
) -> str:
    """Clip 45-degree upward-right hatch segments (x + y = c) directly to a rectangle."""
    assert step >= 5.0 and sw >= 0.80, "KDP hatch density/stroke floor"
    x1, y1 = x0 + w, y0 + h
    dc = step * math.sqrt(2.0)
    c = x0 + y0 + dc * phase
    segs: list[str] = []
    while c < x1 + y1:
        pts: list[tuple[float, float]] = []
        for x_side in (x0, x1):
            y_val = c - x_side
            if y0 <= y_val <= y1:
                pts.append((x_side, y_val))
        for y_side in (y0, y1):
            x_val = c - y_side
            if x0 <= x_val <= x1:
                pts.append((x_val, y_side))
        uniq: list[tuple[float, float]] = []
        for px, py in pts:
            if not any(abs(px - qx) < 1e-4 and abs(py - qy) < 1e-4 for qx, qy in uniq):
                uniq.append((px, py))
        if len(uniq) == 2:
            (ax, ay), (bx, by) = sorted(uniq)
            if math.hypot(bx - ax, by - ay) >= 1.4:
                segs.append(f"M{ax:.2f},{ay:.2f} L{bx:.2f},{by:.2f}")
        c += dc
    return path(" ".join(segs), stroke=stroke, sw=sw) if segs else ""


def draw_bar_swatch(x: float, y: float, w: float, h: float, style_key: str) -> list[str]:
    """Render a B&W-distinct rectangle for either a legend swatch or a data bar."""
    out: list[str] = []
    if style_key == "accent":
        out.append(rect(x, y, w, h, fill=ACCENT, stroke=INK, sw=1.10))
    elif style_key == "gray_light":
        out.append(rect(x, y, w, h, fill=GRAY_LIGHT, stroke=INK, sw=1.00))
    elif style_key == "hatch":
        out.append(rect(x, y, w, h, fill=PAPER, stroke="none", sw=0))
        inset = 0.55
        if w > inset * 2.0 and h > inset * 2.0:
            hatch_el = diag_hatch(
                x + inset,
                y + inset,
                w - inset * 2.0,
                h - inset * 2.0,
                step=5.0,
                stroke=INK,
                sw=0.85,
                phase=0.42,
            )
            if hatch_el:
                out.append(hatch_el)
        out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=1.45))
    else:
        raise ValueError(f"Unknown bar style: {style_key!r}")
    return out


def fmt_tick(val: int) -> str:
    if val < 0:
        return f"{MINUS}{abs(val)}%"
    if val > 0:
        return f"+{val}%"
    return "0%"


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in printed text width)
    H = 297.0                      # 4.125 in (<= 545.0 pt; fits 7 x 10 in page with caption)
    mx = 6.0
    right = W - mx                 # 361.2 pt
    body: list[str] = []

    # 1. Opaque paper backdrop (KDP no-transparency background)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # 2. Header block with explicit framed REPORTED DATA monochrome badge
    body.append(text(mx, 15.8, DISPLAY_TITLE, size=9.8, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 78.0, 14.2
    badge_x, badge_y = right - badge_w, 5.8
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=TINT, stroke=INK, sw=0.95, rx=1.8))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 9.9,
            "REPORTED DATA",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(text(mx, 28.4, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.0, right, 35.0, stroke=INK, sw=0.95))

    # 3. Single-row legend pairing fill darkness, diagonal hatching, and zero baseline
    leg_cy = 45.8
    leg_ty = 48.5
    sw_w, sw_h = 13.6, 8.8
    sw_gap = 4.2
    legend_items = (
        ("accent", "Deep sleep (lower)", 6.0),
        ("gray_light", "Sparse bursts (lower)", 97.5),
        ("hatch", "Gate overhead (higher)", 197.2),
    )
    for style_key, label, lx in legend_items:
        body.extend(draw_bar_swatch(lx, leg_cy - sw_h / 2.0, sw_w, sw_h, style_key))
        body.append(text(lx + sw_w + sw_gap, leg_ty, label, size=8.0, fill=INK, anchor="start"))
    lx_zero = 304.6
    body.append(line(lx_zero, leg_cy - 5.0, lx_zero, leg_cy + 5.0, stroke=INK, sw=1.45))
    body.append(text(lx_zero + 5.2, leg_ty, "Always-on (0%)", size=8.0, fill=INK, anchor="start"))

    # 4. Plot geometry: domain [-75%, +25%] -> [89.2, 361.2] (272.0 pt; 2.72 pt per 1%)
    px0, px1 = 89.2, 361.2
    plot_w = px1 - px0  # 272.0 pt
    py_hdr = 71.0
    hdr_h = 16.5
    py0 = py_hdr + hdr_h  # 87.5 pt
    row_h = 36.0
    plot_h = row_h * len(CONDITIONS)  # 108.0 pt
    py1 = py0 + plot_h                # 195.5 pt
    bar_h = 23.0

    def sx(pct: float) -> float:
        return px0 + ((pct - X_MIN) / (X_MAX - X_MIN)) * plot_w

    x_zero = sx(0.0)     # 292.00 pt
    neg_w = x_zero - px0  # 204.00 pt
    pos_w = px1 - x_zero  # 68.00 pt

    # Baseline label directly above the 0% seam
    body.append(
        text(
            x_zero,
            66.2,
            "Always-on baseline (0%)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Split directional header strip (inverted ink panel elevates the positive overhead side)
    body.append(rect(px0, py_hdr, neg_w, hdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(
        text(
            px0 + neg_w / 2.0,
            py_hdr + 11.1,
            f"{ARROW_LEFT} Lower CPU energy (< 0%)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(rect(x_zero, py_hdr, pos_w, hdr_h, fill=INK, stroke=INK, sw=0.85))
    body.append(
        text(
            x_zero + pos_w / 2.0,
            py_hdr + 11.1,
            f"Higher {ARROW_RIGHT}",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # Half-plane fills: clean paper left of 0%, subtle tint right of 0% (higher energy zone)
    body.append(rect(px0, py0, neg_w, plot_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(x_zero, py0, pos_w, plot_h, fill=TINT, stroke="none", sw=0))

    # Vertical gridlines every 20% (skipping 0%, drawn separately as bold baseline rule)
    for tv in X_TICKS:
        if tv == 0:
            continue
        gx = sx(float(tv))
        body.append(line(gx, py0, gx, py1, stroke=GRAY_LIGHT, sw=0.85))

    # Dashed horizontal guides separating the three duty-cycle rows
    for r_idx in range(1, len(CONDITIONS)):
        ry = py0 + r_idx * row_h
        body.append(line(px0, ry, px1, ry, stroke=GRAY_LIGHT, sw=0.85, dash="2.2,2.8"))

    # Outer plot border (heavy ink bottom axis drawn after bars)
    body.append(rect(px0, py0, plot_w, plot_h, fill="none", stroke=GRAY_DARK, sw=0.85))

    # 5. Category labels, zero-anchored bars, and direct value labels with knockout halos
    lbl_x = px0 - 6.0  # 82.0 pt (leaves 76.0 pt clear right-aligned width inside mx = 6.0)
    for r_idx, (title_lines, sub_line, val, val_lbl, note_lbl, style_key) in enumerate(CONDITIONS):
        row_cy = py0 + (r_idx + 0.5) * row_h
        if len(title_lines) == 1:
            body.append(text(lbl_x, row_cy - 1.6, title_lines[0], size=8.4, weight="bold", fill=INK, anchor="end"))
            body.append(text(lbl_x, row_cy + 8.6, sub_line, size=8.0, fill=GRAY_DARK, anchor="end"))
        else:
            body.append(text(lbl_x, row_cy - 7.0, title_lines[0], size=8.4, weight="bold", fill=INK, anchor="end"))
            body.append(text(lbl_x, row_cy + 2.0, title_lines[1], size=8.4, weight="bold", fill=INK, anchor="end"))
            body.append(text(lbl_x, row_cy + 11.0, sub_line, size=8.0, fill=GRAY_DARK, anchor="end"))

        x_end = sx(val)
        bx = min(x_zero, x_end)
        bw = abs(x_end - x_zero)
        by = row_cy - bar_h / 2.0
        body.extend(draw_bar_swatch(bx, by, bw, bar_h, style_key))

        if val < 0.0:
            vx = bx - 4.4
            # Knockout rectangle matches left half-plane fill so the -40% gridline breaks cleanly
            ko_w, ko_h = 30.2, 12.4
            body.append(rect(vx - ko_w + 2.2, row_cy - ko_h / 2.0, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
            body.append(text(vx, row_cy + 2.9, val_lbl, size=8.4, weight="bold", fill=INK, anchor="end"))
        else:
            vx = x_end + 4.4
            # Zone-matched knockout rectangle masks the +20% gridline cleanly behind the two-line tag
            ko_x = vx - 2.0
            ko_w = 44.4
            ko_h = 21.8
            body.append(rect(ko_x, row_cy - ko_h / 2.0, ko_w, ko_h, fill=TINT, stroke="none", sw=0))
            body.append(text(vx, row_cy - 1.5, val_lbl, size=8.4, weight="bold", fill=INK, anchor="start"))
            if note_lbl:
                body.append(text(vx, row_cy + 8.3, note_lbl, size=8.0, fill=INK, anchor="start"))

    # Bold 0% baseline anchor and bottom axis rule
    body.append(line(x_zero, py0, x_zero, py1 + 4.2, stroke=INK, sw=1.45))
    body.append(line(px0, py1, px1, py1, stroke=INK, sw=1.05))

    # X-axis ticks and labels (every 20% from -60% to +20%)
    for tv in X_TICKS:
        tx = sx(float(tv))
        if tv != 0:
            body.append(line(tx, py1, tx, py1 + 3.8, stroke=INK, sw=0.90))
        body.append(
            text(
                tx,
                py1 + 13.2,
                fmt_tick(tv),
                size=8.0,
                weight="bold" if tv == 0 else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    body.append(
        text(
            px0 + plot_w / 2.0,
            py1 + 26.2,
            "Median process CPU energy change vs. always-on (%)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # 6. Compact four-cell measurement-boundary card strip (keeps process CPU scope unmistakable)
    card_y = 231.5
    card_hdr_h = 13.0
    card_body_h = 24.5
    card_h = card_hdr_h + card_body_h  # 37.5 pt (ends at 269.0 pt)
    card_w = right - mx                # 355.2 pt
    cols = (
        (6.0, 112.0, "Energy boundary", "App process CPU only", "Not wall-plug or battery"),
        (112.0, 208.0, "Platform & sample", "Apple M4 Max", f"n = {PAIRS_PER_CONDITION} pairs / condition"),
        (208.0, 284.0, "Wake latency", f"p95: {WAKE_LATENCY_P95_MS:.1f} ms", "Added by gate"),
        (284.0, right, "Statistic shown", f"{PAIRS_PER_CONDITION}-pair medians", "No CIs reported"),
    )
    body.append(rect(mx, card_y, card_w, card_hdr_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(mx, card_y + card_hdr_h, card_w, card_body_h, fill=PAPER, stroke="none", sw=0))
    body.append(line(mx, card_y + card_hdr_h, right, card_y + card_hdr_h, stroke=GRAY_LIGHT, sw=0.85))
    for cx0, cx1, heading, line1, line2 in cols:
        if cx0 > mx:
            body.append(line(cx0, card_y, cx0, card_y + card_h, stroke=GRAY_LIGHT, sw=0.85))
        cmid = (cx0 + cx1) / 2.0
        body.append(text(cmid, card_y + 9.1, heading, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(cmid, card_y + card_hdr_h + 10.0, line1, size=8.0, weight="bold" if cx0 == 6.0 else "normal", fill=INK, anchor="middle"))
        body.append(text(cmid, card_y + card_hdr_h + 19.8, line2, size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(rect(mx, card_y, card_w, card_h, fill="none", stroke=GRAY_DARK, sw=0.85))
    body.append(line(mx, card_y, right, card_y, stroke=INK, sw=0.95))

    # 7. Two-line explanatory footer (no internal ledger IDs inside SVG)
    foot_y = 280.2
    body.append(
        text(
            mx,
            foot_y,
            "Descriptive 5-pair medians (v5.0.0, Nov. 30, 2026); no whole-machine or statistical-significance claim.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 10.4,
            "App process CPU energy only; no confidence intervals reported. See the sources in the caption.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    # Sanity-check exact verified medians before writing outputs
    assert [c[2] for c in CONDITIONS] == [-60.0, -31.9, 5.85]
    assert PAIRS_PER_CONDITION == 5 and WAKE_LATENCY_P95_MS == 23.4

    dest = FIGURES / "ch18" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch18_energy_duty: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
