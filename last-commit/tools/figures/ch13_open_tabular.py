#!/usr/bin/env python3
"""Draw Figure 13-7: E-8 open tabular split-before-fitting confirmation pilot.

Chapter 13 (Section 13.10, Data That Cannot Move) pure-vector two-panel
empirical figure built strictly with tools/figures/theme.py (zero matplotlib,
zero raster images, zero em dashes, every non-zero stroke >= 0.85 pt, every
label >= 8.0 pt horizontal in Linux Biolinum O).

Reads verified experiment outputs directly from
experiments/e08_compiled_data/summary.json (seed 20261211; 6 public tabular
regimes x 2 downstream evaluators = 12 paired cells; 5,000-resample paired
bootstrap 95% confidence intervals):
- Panel A (top): Paired-difference forest plot anchored on a dashed vertical
  zero reference line and a dotted pre-registered -0.05 tolerance floor across
  four paired contrasts for ROC-AUC (solid accent bar, filled diamond) and
  Macro-F1 (dashed ink bar, hollow circle):
  1. Compiled 4x minus Real (matched bytes)  [WIN]
  2. Compiled 1x minus Real (matched bytes)  [WIN]
  3. Compiled 4x minus Real (full 70% train) [PARITY]
  4. Compiled 1x minus Real (full 70% train) [WITHIN TOLERANCE]
- Panel B (bottom): Compact scope and honesty readout strip reporting zlib
  artifact compression (1.5-16.9 KB, 1.3x-27.6x), per-cell loss disclosures
  (9W/1T/2L F1 vs. matched bytes; worst 4x F1 loss -0.0314 vs. full on
  breast_cancer/LogReg), and explicit split-before-fitting, non-DP diagnostic,
  and open-pilot scope caveats.

Run with:
    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch13_open_tabular.py
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from typing import Any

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
    ROOT,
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
TIMES = "\u00d7"
MIDDOT = "\u00b7"

FIG_ID = "fig-13-7"
SLUG = "fig-13-7-open-tabular-confirmation"
SUMMARY_PATH = ROOT / "experiments" / "e08_compiled_data" / "summary.json"

TITLE = "Open tabular split-before-fitting confirmation pilot: paired differences and scope disclosure"
DISPLAY_TITLE = "Open tabular confirmation pilot"
TOP_BADGE = "OPEN TABULAR PILOT (6 REGIMES)"
DISPLAY_SUBTITLE = (
    f"Split-before-fitting {MIDDOT} 6 public regimes {TIMES} 2 evaluators = 12 paired cells "
    f"{MIDDOT} seed 20261211"
)

X_MIN = -0.06
X_MAX = 0.12
TOL_FLOOR = -0.05
X_TICKS = (-0.06, -0.03, 0.00, 0.03, 0.06, 0.09, 0.12)

CONTRAST_SPECS = (
    ("compiled_4x_minus_real_matched_bytes", "1. Compiled 4x minus Real (matched bytes)", "WIN", "win"),
    ("compiled_1x_minus_real_matched_bytes", "2. Compiled 1x minus Real (matched bytes)", "WIN", "win"),
    ("compiled_4x_minus_real_full", "3. Compiled 4x minus Real (full 70% train)", "PARITY", "parity"),
    ("compiled_1x_minus_real_full", "4. Compiled 1x minus Real (full 70% train)", "WITHIN TOLERANCE", "tol"),
)

CAPTION = (
    "Figure 13-7. Paired-difference forest plot and scope disclosure for the open "
    "tabular split-before-fitting confirmation pilot across six public regimes and "
    "two evaluators, with real matched-byte baselines trained on decoded serialized "
    "bytes (E-8, 12 paired cells, 5,000-resample bootstrap 95% CIs; 6-regime "
    "clustered CIs also exclude zero for both matched-byte contrasts, seed "
    "20261211, run December 11, 2026)."
)

# Zero double quotes, zero curly braces, zero em dashes in ALT (also used as SVG <desc>).
ALT = (
    "A two-panel empirical figure titled Open tabular confirmation pilot with an inverted "
    "dark badge reading OPEN TABULAR PILOT (6 REGIMES) at the top right and a subtitle "
    "stating split-before-fitting, 6 public regimes times 2 evaluators equals 12 paired "
    "cells, seed 20261211. Panel A at the top is a paired-difference forest plot spanning "
    "minus 0.06 to plus 0.12 with a bold dashed vertical zero reference line, a dotted "
    "vertical line at minus 0.05 marking the pre-registered tolerance floor, diagonal "
    "hatching across the negative half-plane labeled Real ahead, and a white positive "
    "half-plane labeled Compiled ahead. A boxed two-row legend pairs filled teal diamonds "
    "on solid capped bars for ROC-AUC with hollow white circles on dashed capped bars for "
    "Macro-F1, showing 5,000-resample bootstrap 95 percent confidence intervals across "
    "four contrasts where real matched-byte rows are trained on the decoded serialized "
    "bytes. Row 1, Compiled 4x minus Real matched bytes, carries an inverted WIN "
    "badge with ROC-AUC plus 0.0239, interval plus 0.0096 to plus 0.0395, and Macro-F1 "
    "plus 0.0500, interval plus 0.0112 to plus 0.0994. Row 2, Compiled 1x minus Real "
    "matched bytes, carries an inverted WIN badge with ROC-AUC plus 0.0224, interval plus "
    "0.0091 to plus 0.0373, and Macro-F1 plus 0.0446, interval plus 0.0101 to plus 0.0908. "
    "Row 3, Compiled 4x minus Real full 70 percent train, carries a solid-bordered PARITY "
    "badge with ROC-AUC minus 0.0008, interval minus 0.0032 to plus 0.0022, and Macro-F1 "
    "minus 0.0074, interval minus 0.0155 to plus 0.0016, both spanning zero. Row 4, "
    "Compiled 1x minus Real full 70 percent train, carries a dashed-bordered WITHIN "
    "TOLERANCE badge with ROC-AUC minus 0.0023, interval minus 0.0099 to plus 0.0033, and "
    "Macro-F1 minus 0.0128, interval minus 0.0211 to minus 0.0042, staying well above the "
    "minus 0.05 tolerance floor. Panel B at the bottom presents two bordered metric cards "
    "and a shaded caveat strip: artifact compression of 1.5 to 16.9 KB zlib size under "
    "the 25 KB budget and 1.3x to 27.6x ratio versus full real CSV; per-cell loss "
    "disclosures showing 9W 1T 2L Macro-F1 versus matched bytes at 4x and worst 4x loss "
    "of minus 0.0314 versus full on breast_cancer with LogisticRegression; and a bordered "
    "caveat stating split before fitting, DCR diagnostic is NOT formal differential "
    "privacy, and distinct from private production panels."
)

SPEC = """# Figure 13-7: {title}

- **Figure ID:** {fig_id} (Figure 13-7)
- **Title:** {title}
- **Kind:** Two-panel empirical figure: Panel A horizontal paired-difference forest plot with 95% bootstrap confidence intervals anchored on a vertical zero line and pre-registered -0.05 tolerance floor; Panel B structured compression, per-cell loss disclosure, and scope caveat readout strip
- **Section:** 13.10 Data That Cannot Move (13.10.3 Measuring Transfer and 13.10.5 Limits; empirical pilot companion to Figure 13-3 and Figure 13-6)
- **Purpose:** Report the complete pre-registered E-8 open tabular split-before-fitting confirmation pilot across all four paired contrasts, showing matched-byte gains (with real matched-byte controls trained on the exact decoded serialized bytes), 4x full-train parity, 1x within-tolerance Macro-F1 loss, compression range, worst-cell losses, and explicit privacy and scope boundaries in one B&W-safe exhibit.
- **Data:** Empirical pilot output from `experiments/e08_compiled_data/summary.json` (experiment `E-8`, run December 11, 2026; fixed seed `20261211`; 70% train / 30% sealed test split enforced before fitting; 6 public/synthetic regimes: `breast_cancer`, `wine_multiclass`, `digits_pca20`, `friedman_nonlinear`, `imbalanced_fraud_sim`, `mixed_skewed_ops`; 2 downstream evaluators: `HistGradientBoostingClassifier` and `LogisticRegression`; 12 paired cells, 48 total evaluations; 5,000-resample paired percentile bootstrap 95% CIs plus 6-regime clustered bootstrap 95% CIs; real matched-byte baselines trained on exact decoded serialized bytes). Paired differences (mean [cell 95% CI]; [6-regime clustered 95% CI]): (1) Compiled 4x minus Real matched bytes: ROC-AUC `+0.0239 [+0.0096, +0.0395]` (clustered `[+0.0094, +0.0407]`, 12W/0T/0L, WIN), Macro-F1 `+0.0500 [+0.0112, +0.0994]` (clustered `[+0.0086, +0.1215]`, 9W/1T/2L, WIN); (2) Compiled 1x minus Real matched bytes: ROC-AUC `+0.0224 [+0.0091, +0.0373]` (clustered `[+0.0061, +0.0412]`, 11W/1T/0L, WIN), Macro-F1 `+0.0446 [+0.0101, +0.0908]` (clustered `[+0.0071, +0.1091]`, 10W/1T/1L, WIN); (3) Compiled 4x minus Real full 70% train: ROC-AUC `-0.0008 [-0.0032, +0.0022]` (4W/0T/8L, PARITY), Macro-F1 `-0.0074 [-0.0155, +0.0016]` (2W/1T/9L, PARITY; worst cell `-0.0314` on `breast_cancer/LogisticRegression`); (4) Compiled 1x minus Real full 70% train: ROC-AUC `-0.0023 [-0.0099, +0.0033]` (6W/0T/6L, PARITY), Macro-F1 `-0.0128 [-0.0211, -0.0042]` (2W/0T/10L, WITHIN TOLERANCE, <= 0.05 below full; worst 1x F1 cell `-0.0316` on `digits_pca20/HistGradientBoostingClassifier`). Compiled artifact zlib sizes span `1.5-16.9 KB` (`1,541` to `16,889` bytes, all <= 25 KB budget), compressing full real CSV zlib bytes by `1.3x-27.6x`. Nearest-neighbor DCR is a memorization diagnostic only (size-matched ratio `0.948-1.003`, `0.0%` exact duplicates) and NOT formal differential privacy; distinct from private production panels.
- **Elements:** Opaque white `367.2 x 466.0 pt` backdrop; header with bold display title `Open tabular confirmation pilot`, top-right inverted ink badge `OPEN TABULAR PILOT (6 REGIMES)`, subtitle giving split-before-fitting design, 6 regimes x 2 evaluators = 12 paired cells, and seed `20261211`, above a `1.00 pt` ink rule; Panel A inverted tag and title above a bordered tinted two-row legend pairing filled accent ink-rimmed diamonds on solid `2.20 pt` accent capped bars (ROC-AUC) against hollow white ink-rimmed circles on dashed `1.65 pt` ink capped bars (Macro-F1), plus dashed vertical null line (`0.00`) and dotted vertical `-0.05` tolerance floor with hatched negative-zone swatch; unified four-band forest plot spanning `-0.06` to `+0.12` (`35.0 pt` per `0.03` tick), with split zone headers (`Real ahead (< 0)` tinted vs. `Compiled ahead (> 0)` white), upward diagonal pure-vector hatching (`step = 6.5 pt`, `sw = 0.85 pt`, light gray over tint) left of zero, white-backed dashed `1.45 pt` null line at `0.00`, white-backed dotted `1.00 pt` tolerance floor at `-0.05` with a white-haloed `-0.05 floor` callout in the empty negative region of Band 1, four full-width tinted contrast headers carrying B&W-distinct right-aligned status pills (`WIN` solid accent inverted, `PARITY` solid-bordered white, `WITHIN TOLERANCE` dashed-bordered white), exact right-aligned `Mean [95% CI]` readouts for all 8 intervals, bottom x-axis with bold zero tick, horizontal axis title, and sample-size note (`n = 12 paired cells`); subtle light-gray panel divider; Panel B inverted tag and title above two bordered metric cards (left accent-barred `Artifact compression`: `1.5-16.9 KB`, `<= 25 KB`, `1.3x-27.6x`; right gray-barred `Per-cell losses disclosed`: `4x F1 vs. matched: 9W/1T/2L` and worst 4x loss `-0.0314` vs. full on `breast_cancer/LogReg`), a full-width tinted ink-bordered caveat strip with `3.4 pt` solid ink left bar stating `Split before fitting; DCR diagnostic is NOT formal differential privacy; distinct from private production panels`, and an italic footer noting both evaluators and directing ledger sources to the caption.
- **The one thing to see:** Under strict split-before-fitting across 6 public regimes, compact compiled artifacts (1.5-16.9 KB) clearly beat byte-matched real rows on both ROC-AUC and Macro-F1 while matching full 70% real training at 4x sampling and staying well inside the -0.05 tolerance floor at 1x, with every per-cell loss and non-DP scope limit disclosed alongside.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_open_tabular.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
for _name, _val in (("TITLE", TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_name}"


def load_summary() -> dict[str, Any]:
    with SUMMARY_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def fmt_signed(val: float, decimals: int = 4) -> str:
    rounded = round(val, decimals)
    if rounded == 0.0:
        rounded = 0.0
    if rounded < 0.0:
        return f"{MINUS}{abs(rounded):.{decimals}f}"
    return f"+{rounded:.{decimals}f}"


def fmt_tick(val: float) -> str:
    if abs(val) < 1e-9:
        return "0"
    if val < 0.0:
        return f"{MINUS}{abs(val):.2f}"
    return f"+{val:.2f}"


def fmt_ci_row(mean_v: float, ci_lo: float, ci_hi: float) -> str:
    return f"{fmt_signed(mean_v)} [{fmt_signed(ci_lo)}, {fmt_signed(ci_hi)}]"


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.5,
    slope: int = 1,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch lines inside (x, y, w, h)."""
    assert step >= 5.0, "Hatch step must be >= 5.0 pt for KDP print"
    assert sw >= 0.85, "Hatch stroke width must be >= 0.85 pt"
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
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


def diamond(cx: float, cy: float, r: float, fill: str = ACCENT, stroke: str = INK, sw: float = 1.10) -> str:
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw if stroke != "none" else 0.0, fill=fill)


def circle(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = INK, sw: float = 1.25) -> str:
    sw_val = sw if stroke != "none" else 0.0
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw_val}"/>'


def draw_status_pill(right_x: float, y: float, h: float, label: str, kind: str) -> list[str]:
    """Draw a B&W-distinct status badge aligned to right_x."""
    if kind == "win":
        w = 34.0
        x = right_x - w
        return [
            rect(x, y, w, h, fill=ACCENT, stroke=INK, sw=0.85, rx=1.5),
            text(x + w / 2.0, y + 9.0, label, size=8.0, weight="bold", fill=PAPER, anchor="middle"),
        ]
    if kind == "parity":
        w = 46.0
        x = right_x - w
        return [
            rect(x, y, w, h, fill=PAPER, stroke=INK, sw=0.95, rx=1.5),
            text(x + w / 2.0, y + 9.0, label, size=8.0, weight="bold", fill=INK, anchor="middle"),
        ]
    # Within tolerance: dashed border + white fill (distinct from both solid-fill WIN and solid-outline PARITY)
    w = 94.0
    x = right_x - w
    return [
        rect(x, y, w, h, fill=PAPER, stroke=INK, sw=1.00, rx=1.5, dash="3.2,1.8"),
        text(x + w / 2.0, y + 9.0, label, size=8.0, weight="bold", fill=INK, anchor="middle"),
    ]


def draw(summary: dict[str, Any]) -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
    H = 466.0  # <= 545.0 pt; fits comfortably on one 7 x 10 in KDP page with caption
    mx = 7.6
    right = W - mx  # 359.6 pt
    content_w = right - mx  # 352.0 pt
    body: list[str] = []

    # Verify dataset summaries directly from summary.json before drawing
    regimes = summary["regimes"]
    zlib_bytes = [r["artifact"]["compiled_zlib_bytes"] for r in regimes.values()]
    comp_ratios = [r["compression_ratio_real_over_compiled"] for r in regimes.values()]
    min_kb, max_kb = min(zlib_bytes) / 1000.0, max(zlib_bytes) / 1000.0
    min_cr, max_cr = min(comp_ratios), max(comp_ratios)

    c4_mb_f1 = summary["paired_comparisons"]["compiled_4x_minus_real_matched_bytes"]["metrics"]["macro_f1"]
    c4_mb_auc = summary["paired_comparisons"]["compiled_4x_minus_real_matched_bytes"]["metrics"]["roc_auc"]
    c4_full_f1 = summary["paired_comparisons"]["compiled_4x_minus_real_full"]["metrics"]["macro_f1"]
    worst_4x_full = min(c4_full_f1["per_cell_diffs"], key=lambda row: row["diff"])
    assert worst_4x_full["regime"] == "breast_cancer"
    assert worst_4x_full["evaluator"] == "LogisticRegression"
    assert abs(worst_4x_full["diff"] - (-0.031434)) < 1e-6

    # Opaque paper backdrop (required for KDP print compliance; zero stroke)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header: bold title, top-right inverted scope badge, subtitle, horizontal rule
    body.append(text(mx, 16.5, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 152.0, 14.6
    badge_x, badge_y = right - badge_w, 6.0
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.90))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.2,
            TOP_BADGE,
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(text(mx, 29.2, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.6, right, 35.6, stroke=INK, sw=1.00))

    # =========================================================================
    # PANEL A: Paired-difference forest plot
    # =========================================================================
    body.append(rect(mx, 41.2, 41.0, 13.8, fill=INK, stroke=INK, sw=0.90))
    body.append(text(mx + 20.5, 50.9, "Panel A", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            54.0,
            51.0,
            "Paired-difference forest plot (5,000-resample bootstrap 95% CIs)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Compact two-row B&W-safe legend box
    leg_y, leg_h = 59.5, 27.0
    body.append(rect(mx, leg_y, content_w, leg_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    r1_cy, r1_ty = 67.2, 70.0
    r2_cy, r2_ty = 79.8, 82.6

    # Legend item 1: ROC-AUC (solid accent bar + caps + filled accent diamond)
    body.append(line(15.0, r1_cy, 37.0, r1_cy, stroke=ACCENT, sw=2.20))
    body.append(line(15.0, r1_cy - 3.4, 15.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(line(37.0, r1_cy - 3.4, 37.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(diamond(26.0, r1_cy, r=3.1, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(text(43.0, r1_ty, "ROC-AUC: mean & 95% CI", size=8.0, fill=INK, anchor="start"))

    # Legend item 2: Macro-F1 (dashed ink bar + caps + hollow white circle)
    body.append(line(186.0, r1_cy, 208.0, r1_cy, stroke=INK, sw=1.65, dash="3.6,2.0"))
    body.append(line(186.0, r1_cy - 3.4, 186.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(line(208.0, r1_cy - 3.4, 208.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(circle(197.0, r1_cy, r=2.9, fill=PAPER, stroke=INK, sw=1.20))
    body.append(text(214.0, r1_ty, "Macro-F1: mean & 95% CI", size=8.0, fill=INK, anchor="start"))

    # Legend item 3: Dashed vertical zero reference line
    body.append(line(26.0, r2_cy - 4.4, 26.0, r2_cy + 4.4, stroke=INK, sw=1.45, dash="3.0,1.8"))
    body.append(text(43.0, r2_ty, "Null reference (0.00 = no diff)", size=8.0, fill=INK, anchor="start"))

    # Legend item 4: Dotted -0.05 tolerance floor + hatched < 0 zone swatch
    body.append(line(189.5, r2_cy - 4.4, 189.5, r2_cy + 4.4, stroke=GRAY_DARK, sw=1.05, dash="1.6,2.0"))
    sw_x, sw_y, sw_w, sw_h = 196.0, r2_cy - 4.2, 12.0, 8.4
    body.append(rect(sw_x, sw_y, sw_w, sw_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(sw_x, sw_y, sw_w, sw_h, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(sw_x, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.85))
    body.append(
        text(
            214.0,
            r2_ty,
            f"{MINUS}0.05 floor {MIDDOT} hatched < 0 zone",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Plot coordinate system: [-0.06, +0.12] -> [53.0, 263.0] (210.0 pt; 35.0 pt per 0.03)
    px0, px1 = 53.0, 263.0
    plot_w = px1 - px0  # 210.0 pt

    def sx(val: float) -> float:
        return px0 + ((val - X_MIN) / (X_MAX - X_MIN)) * plot_w

    x_zero = sx(0.0)         # 123.0 pt
    x_floor = sx(TOL_FLOOR)  # 64.67 pt
    neg_w = x_zero - px0     # 70.0 pt
    pos_w = px1 - x_zero     # 140.0 pt

    # Column and half-plane zone header row
    hdr_y, hdr_h = 92.0, 17.0
    body.append(rect(mx, hdr_y, px0 - mx, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text((mx + px0) / 2.0, hdr_y + 11.3, "Metric", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(rect(px0, hdr_y, neg_w, hdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(text(px0 + neg_w / 2.0, hdr_y + 11.3, "Real ahead (< 0)", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(rect(x_zero, hdr_y, pos_w, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(
        text(
            x_zero + pos_w / 2.0,
            hdr_y + 11.3,
            "Compiled ahead (> 0)",
            size=8.0,
            weight="bold",
            fill=ACCENT,
            anchor="middle",
        )
    )

    body.append(rect(px1, hdr_y, right - px1, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text(right - 4.0, hdr_y + 11.3, "Mean [95% CI]", size=8.0, weight="bold", fill=INK, anchor="end"))

    # Four stacked contrast bands sharing the unified x-axis
    bands_top = hdr_y + hdr_h  # 109.0 pt
    subhdr_h = 16.0
    lane_h = 33.0
    band_h = subhdr_h + lane_h  # 49.0 pt
    bands_bot = bands_top + len(CONTRAST_SPECS) * band_h  # 305.0 pt

    for idx, (comp_key, comp_label, badge_text, badge_kind) in enumerate(CONTRAST_SPECS):
        yb = bands_top + idx * band_h
        yd0 = yb + subhdr_h
        yd1 = yb + band_h

        # Full-width tinted band subheader with contrast title and B&W-distinct status pill
        body.append(rect(mx, yb, content_w, subhdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
        body.append(text(mx + 4.4, yb + 11.1, comp_label, size=8.2, weight="bold", fill=INK, anchor="start"))
        body.extend(draw_status_pill(right - 3.6, yb + 1.8, 12.4, badge_text, badge_kind))

        # Lane fills: left metric column, negative hatched zone, positive white zone, right readout
        body.append(rect(mx, yd0, px0 - mx, lane_h, fill=PAPER, stroke="none", sw=0))
        body.append(rect(px0, yd0, neg_w, lane_h, fill=TINT, stroke="none", sw=0))
        body.extend(clip_diag_hatch(px0, yd0, neg_w, lane_h, step=6.5, slope=1, stroke=GRAY_LIGHT, sw=0.85))
        body.append(rect(x_zero, yd0, pos_w, lane_h, fill=PAPER, stroke="none", sw=0))
        body.append(rect(px1, yd0, right - px1, lane_h, fill=PAPER, stroke="none", sw=0))

        # Interior vertical gridlines at non-zero major ticks
        for tv in X_TICKS:
            if abs(tv - X_MIN) < 1e-9 or abs(tv - X_MAX) < 1e-9 or abs(tv) < 1e-9:
                continue
            gx = sx(tv)
            body.append(line(gx, yd0, gx, yd1, stroke=GRAY_LIGHT, sw=0.85))

        # Pre-registered -0.05 tolerance floor (white backing + dotted dark-gray vertical line)
        body.append(line(x_floor, yd0 + 0.4, x_floor, yd1 - 0.4, stroke=PAPER, sw=2.40))
        body.append(line(x_floor, yd0, x_floor, yd1, stroke=GRAY_DARK, sw=1.00, dash="1.8,2.2"))

        # Dashed vertical null line at 0.00 (white backing + bold dashed ink rule)
        body.append(line(x_zero, yd0 + 0.4, x_zero, yd1 - 0.4, stroke=PAPER, sw=2.80))
        body.append(line(x_zero, yd0, x_zero, yd1, stroke=INK, sw=1.45, dash="3.6,2.2"))

        # In Band 1's empty negative region, place a clean white-haloed -0.05 floor callout
        if idx == 0:
            fl_x, fl_y, fl_w, fl_h = 71.0, yd0 + 9.8, 45.0, 13.4
            body.append(line(x_floor + 0.6, yd0 + 16.5, fl_x, yd0 + 16.5, stroke=GRAY_DARK, sw=0.90))
            body.append(rect(fl_x, fl_y, fl_w, fl_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
            body.append(
                text(
                    fl_x + fl_w / 2.0,
                    fl_y + 9.4,
                    f"{MINUS}0.05 floor",
                    size=8.0,
                    weight="bold",
                    fill=INK,
                    anchor="middle",
                )
            )

        # Plot frame vertical rails separating metric label, plot, and readout
        body.append(line(px0, yd0, px0, yd1, stroke=GRAY_DARK, sw=0.85))
        body.append(line(px1, yd0, px1, yd1, stroke=GRAY_DARK, sw=0.85))

        metrics = summary["paired_comparisons"][comp_key]["metrics"]

        # Sub-row 1: ROC-AUC (solid accent bar, ink caps, filled accent diamond)
        auc_m = metrics["roc_auc"]
        auc_mean = float(auc_m["mean_diff"])
        auc_lo, auc_hi = float(auc_m["mean_ci_95"][0]), float(auc_m["mean_ci_95"][1])
        assert X_MIN < auc_lo <= auc_mean <= auc_hi < X_MAX, f"AUC out of axis range for {comp_key}"

        cy_auc = yd0 + 9.0
        x_lo, x_pt, x_hi = sx(auc_lo), sx(auc_mean), sx(auc_hi)
        body.append(text(mx + 4.0, cy_auc + 2.8, "ROC-AUC", size=8.0, weight="bold", fill=INK, anchor="start"))

        # Whisker with white knockout behind bar for crisp legibility over grid/null lines
        if x_hi - x_lo >= 10.0:
            body.append(line(x_lo, cy_auc, x_hi, cy_auc, stroke=PAPER, sw=4.00))
            body.append(line(x_lo, cy_auc, x_hi, cy_auc, stroke=ACCENT, sw=2.20))
            body.append(line(x_lo, cy_auc - 4.1, x_lo, cy_auc + 4.1, stroke=INK, sw=1.15))
            body.append(line(x_hi, cy_auc - 4.1, x_hi, cy_auc + 4.1, stroke=INK, sw=1.15))
            body.append(diamond(x_pt, cy_auc, r=4.3, fill=PAPER, stroke="none", sw=0))
            body.append(diamond(x_pt, cy_auc, r=3.1, fill=ACCENT, stroke=INK, sw=1.05))
        else:
            # Narrow interval near zero: keep tall end caps crisp beside the diamond
            body.append(line(x_lo, cy_auc, x_hi, cy_auc, stroke=ACCENT, sw=2.20))
            body.append(diamond(x_pt, cy_auc, r=2.8, fill=ACCENT, stroke=INK, sw=1.05))
            body.append(line(x_lo, cy_auc - 4.4, x_lo, cy_auc + 4.4, stroke=INK, sw=1.15))
            body.append(line(x_hi, cy_auc - 4.4, x_hi, cy_auc + 4.4, stroke=INK, sw=1.15))

        body.append(
            text(
                right - 4.0,
                cy_auc + 2.8,
                fmt_ci_row(auc_mean, auc_lo, auc_hi),
                size=8.0,
                fill=INK,
                anchor="end",
            )
        )

        # Sub-row 2: Macro-F1 (dashed ink bar, ink caps, hollow white circle)
        f1_m = metrics["macro_f1"]
        f1_mean = float(f1_m["mean_diff"])
        f1_lo, f1_hi = float(f1_m["mean_ci_95"][0]), float(f1_m["mean_ci_95"][1])
        assert X_MIN < f1_lo <= f1_mean <= f1_hi < X_MAX, f"F1 out of axis range for {comp_key}"

        cy_f1 = yd0 + 24.0
        fx_lo, fx_pt, fx_hi = sx(f1_lo), sx(f1_mean), sx(f1_hi)
        body.append(text(mx + 4.0, cy_f1 + 2.8, "Macro-F1", size=8.0, fill=INK, anchor="start"))

        body.append(line(fx_lo, cy_f1, fx_hi, cy_f1, stroke=PAPER, sw=3.40))
        body.append(line(fx_lo, cy_f1, fx_hi, cy_f1, stroke=INK, sw=1.65, dash="3.6,2.0"))
        body.append(line(fx_lo, cy_f1 - 4.1, fx_lo, cy_f1 + 4.1, stroke=INK, sw=1.15))
        body.append(line(fx_hi, cy_f1 - 4.1, fx_hi, cy_f1 + 4.1, stroke=INK, sw=1.15))
        body.append(circle(fx_pt, cy_f1, r=2.9, fill=PAPER, stroke=INK, sw=1.20))

        body.append(
            text(
                right - 4.0,
                cy_f1 + 2.8,
                fmt_ci_row(f1_mean, f1_lo, f1_hi),
                size=8.0,
                fill=INK,
                anchor="end",
            )
        )

    # Outer table border around all four bands
    body.append(rect(mx, bands_top, content_w, bands_bot - bands_top, fill="none", stroke=GRAY_DARK, sw=0.90))

    # Heavy bottom x-axis rule, uniform ticks every 0.03, axis title, and sample-size note
    body.append(line(px0, bands_bot, px1, bands_bot, stroke=INK, sw=1.25))
    for tv in X_TICKS:
        tx = sx(tv)
        is_zero = abs(tv) < 1e-9
        t_len = 5.4 if is_zero else 4.0
        t_sw = 1.45 if is_zero else 0.90
        body.append(line(tx, bands_bot, tx, bands_bot + t_len, stroke=INK, sw=t_sw))
        body.append(
            text(
                tx,
                bands_bot + 14.4,
                fmt_tick(tv),
                size=8.0,
                weight="bold" if is_zero else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    body.append(
        text(
            right - 4.0,
            bands_bot + 14.4,
            "n = 12 paired cells",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )
    body.append(
        text(
            (px0 + px1) / 2.0,
            bands_bot + 28.2,
            "Paired difference, Compiled minus Real (ROC-AUC or Macro-F1)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # PANEL B: Compact scope & honesty readout strip
    # =========================================================================
    body.append(line(mx, 342.5, right, 342.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(mx, 347.5, 41.0, 13.8, fill=INK, stroke=INK, sw=0.90))
    body.append(text(mx + 20.5, 357.2, "Panel B", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            54.0,
            357.3,
            "Compression, per-cell loss disclosure, and scope caveats",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Two side-by-side structured metric cards
    card_y, card_h = 365.5, 42.5
    c1_w = 144.0
    c2_x = mx + c1_w + 6.0  # 157.6 pt
    c2_w = right - c2_x     # 202.0 pt

    # Card 1: Artifact compression
    body.append(rect(mx, card_y, c1_w, card_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90))
    body.append(rect(mx, card_y, 3.2, card_h, fill=ACCENT, stroke="none", sw=0))
    body.append(text(mx + 9.0, card_y + 12.2, "Artifact compression", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx + 9.0,
            card_y + 24.4,
            f"Size: {min_kb:.1f}-{max_kb:.1f} KB (<= 25 KB)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 9.0,
            card_y + 36.4,
            f"Ratio: {min_cr:.1f}x-{max_cr:.1f}x vs. full CSV",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Card 2: Per-cell losses disclosed
    body.append(rect(c2_x, card_y, c2_w, card_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90))
    body.append(rect(c2_x, card_y, 3.2, card_h, fill=GRAY_DARK, stroke="none", sw=0))
    body.append(
        text(
            c2_x + 9.0,
            card_y + 12.2,
            "Per-cell losses disclosed (12 cells)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            c2_x + 9.0,
            card_y + 24.4,
            (
                f"4x F1 vs. matched: {c4_mb_f1['wins']}W/{c4_mb_f1['ties']}T/{c4_mb_f1['losses']}L "
                f"(AUC {c4_mb_auc['wins']}W/{c4_mb_auc['ties']}T/{c4_mb_auc['losses']}L)"
            ),
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            c2_x + 9.0,
            card_y + 36.4,
            f"Worst 4x vs. full: {fmt_signed(worst_4x_full['diff'])} (breast_cancer/LogReg)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Full-width shaded honesty and scope caveat strip
    cav_y, cav_h = 413.5, 33.0
    body.append(rect(mx, cav_y, content_w, cav_h, fill=TINT, stroke=INK, sw=0.95))
    body.append(rect(mx, cav_y, 3.4, cav_h, fill=INK, stroke="none", sw=0))
    body.append(text(mx + 9.6, cav_y + 12.8, "Caveat:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx + 40.0,
            cav_y + 12.8,
            "Split before fitting; DCR diagnostic is NOT formal differential privacy;",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 40.0,
            cav_y + 25.4,
            "distinct from private production panels (open/synthetic pilot only).",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Footer
    body.append(
        text(
            mx,
            458.5,
            "Evaluators: HistGradientBoosting, LogisticRegression (70/30 split). See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def self_check_svg(src_text: str) -> None:
    """Assert KDP typography, stroke floor, zero-raster, and zero-em-dash invariants."""
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster <image> element forbidden"
    assert not re.search(r"\b[ERXL]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"

    fonts = [float(m) for m in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert fonts and min(fonts) >= MIN_PT, f"Font below {MIN_PT} pt: {min(fonts) if fonts else None}"

    strokes = [float(m) for m in re.findall(r'stroke-width="([0-9.]+)"', src_text) if float(m) > 0.0]
    assert strokes and min(strokes) >= 0.85, f"Non-zero stroke below 0.85 pt: {min(strokes) if strokes else None}"


def main() -> int:
    summary = load_summary()
    dest = FIGURES / "ch13" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")

    src_text = draw(summary)
    self_check_svg(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_path = dest.with_name(dest.name + ".spec.md")
    spec_path.write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch13_open_tabular: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
