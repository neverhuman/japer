#!/usr/bin/env python3
"""Draw Figure 13-7: E-8 open tabular split-before-fitting confirmation pilot.

Chapter 13 (Section 13.10, Data That Cannot Move) de-cluttered pure-vector
two-panel empirical figure built strictly with tools/figures/theme.py from
verified outputs in experiments/e08_compiled_data/summary.json:
- Replaces loud verdict badges ("WIN", "PARITY", "WITHIN TOLERANCE") with calm,
  statistically supported comparison labels following Lakens (2017): a 95% CI
  spanning zero does not establish equivalence ("parity").
- Explicitly displays the 4x vs. full train exact readout:
  "-0.0008 ROC-AUC (95% CI: [-0.0032, +0.0022] vs. full train)"
  paired with the calm note:
  "No detected gap; equivalence margin (TOST) pending".
- Strips redundant nested cards, bumps secondary labels to 8.2-8.6 pt
  (strictly >= 8.0 pt), keeps every non-zero stroke >= 0.85 pt, zero em dashes,
  zero rasters, zero opacity.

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

TITLE = "Open tabular split-before-fitting confirmation pilot: paired differences and equivalence status"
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

# (summary_key, band_title, calm_supported_note, is_positive_ci)
CONTRAST_SPECS = (
    ("compiled_4x_minus_real_matched_bytes", "1. Compiled 4x minus Real (matched bytes)", "95% CI > 0 (both metrics)", True),
    ("compiled_1x_minus_real_matched_bytes", "2. Compiled 1x minus Real (matched bytes)", "95% CI > 0 (both metrics)", True),
    ("compiled_4x_minus_real_full", "3. Compiled 4x minus Real (full 70% train)", "No detected gap; TOST pending", False),
    ("compiled_1x_minus_real_full", "4. Compiled 1x minus Real (full 70% train)", f"Above {MINUS}0.05 floor (F1 CI < 0)", False),
)

CAPTION = (
    "Figure 13-7. Paired-difference forest plot and statistical equivalence disclosure "
    "for the open tabular split-before-fitting pilot across six public regimes and two "
    "evaluators (E-8, 12 paired cells, 5,000-resample bootstrap 95% CIs, seed 20261211, "
    "run December 11, 2026); intervals spanning zero report no detected gap pending an "
    "explicit equivalence margin (TOST)."
)

ALT = (
    "Two-panel pure-vector empirical figure titled Open tabular confirmation pilot with an "
    "inverted top-right badge reading OPEN TABULAR PILOT (6 REGIMES) and a subtitle noting "
    "split-before-fitting, 6 public regimes times 2 evaluators equals 12 paired cells, and "
    "seed 20261211. Panel A at the top is a paired-difference forest plot spanning minus "
    "0.06 to plus 0.12 with a bold dashed vertical zero reference line, a dotted vertical "
    "line at minus 0.05 marking the tolerance floor, diagonal hatching left of zero labeled "
    "Real ahead, and a white zone right of zero labeled Compiled ahead. Filled teal diamonds "
    "on solid bars plot ROC-AUC and hollow white circles on dashed bars plot Macro-F1. Loud "
    "verdict stamps are omitted in favor of calm statistical notes. Row 1, Compiled 4x minus "
    "Real matched bytes (95 percent CI greater than 0 on both metrics), shows ROC-AUC plus "
    "0.0239 (interval plus 0.0096 to plus 0.0395) and Macro-F1 plus 0.0500 (interval plus "
    "0.0112 to plus 0.0994). Row 2, Compiled 1x minus Real matched bytes (95 percent CI "
    "greater than 0 on both metrics), shows ROC-AUC plus 0.0224 (interval plus 0.0091 to "
    "plus 0.0373) and Macro-F1 plus 0.0446 (interval plus 0.0101 to plus 0.0908). Row 3, "
    "Compiled 4x minus Real full 70 percent train (no detected gap, TOST pending), shows "
    "ROC-AUC minus 0.0008 (interval minus 0.0032 to plus 0.0022) and Macro-F1 minus 0.0074 "
    "(interval minus 0.0155 to plus 0.0016). Row 4, Compiled 1x minus Real full 70 percent "
    "train (above minus 0.05 floor, F1 CI below 0), shows ROC-AUC minus 0.0023 (interval "
    "minus 0.0099 to plus 0.0033) and Macro-F1 minus 0.0128 (interval minus 0.0211 to minus "
    "0.0042). Panel B at the bottom presents a clean statistical-reading callout quoting "
    "minus 0.0008 ROC-AUC (95 percent CI minus 0.0032 to plus 0.0022 vs. full train) with "
    "the calm note No detected gap; equivalence margin (TOST) pending, followed by compact "
    "disclosures of 1.5 to 16.9 KB artifact size (1.3x to 27.6x compression), worst 4x loss "
    "minus 0.0314 on breast_cancer with LogisticRegression, and non-DP open-pilot scope."
)

SPEC = """# Figure 13-7: {title}

- **Figure ID:** {fig_id} (Figure 13-7)
- **Title:** {title}
- **Kind:** De-cluttered two-panel empirical forest plot and statistical equivalence disclosure
- **Section:** 13.10 Data That Cannot Move (paired with Lakens 2017 statistical equivalence discipline)
- **Purpose:** Report the pre-registered E-8 open tabular split-before-fitting pilot across all four paired contrasts without over-claiming equivalence ("parity") from a confidence interval spanning zero; displays exact numeric intervals alongside a calm note that formal equivalence (TOST) remains pending.
- **Data:** Empirical pilot output from `experiments/e08_compiled_data/summary.json` (experiment `E-8`, run December 11, 2026; seed `20261211`; 70% train / 30% sealed test split before fitting; 6 public/synthetic regimes x 2 evaluators = 12 paired cells; 5,000-resample paired bootstrap 95% CIs). Paired differences: (1) Compiled 4x minus Real matched bytes: ROC-AUC `+0.0239 [+0.0096, +0.0395]`, Macro-F1 `+0.0500 [+0.0112, +0.0994]`; (2) Compiled 1x minus Real matched bytes: ROC-AUC `+0.0224 [+0.0091, +0.0373]`, Macro-F1 `+0.0446 [+0.0101, +0.0908]`; (3) Compiled 4x minus Real full 70% train: ROC-AUC `-0.0008 [-0.0032, +0.0022]`, Macro-F1 `-0.0074 [-0.0155, +0.0016]` (no detected gap; TOST equivalence margin pending); (4) Compiled 1x minus Real full 70% train: ROC-AUC `-0.0023 [-0.0099, +0.0033]`, Macro-F1 `-0.0128 [-0.0211, -0.0042]`. Compression `1.5-16.9 KB` (`1.3x-27.6x` vs. CSV); worst 4x F1 cell `-0.0314` (`breast_cancer/LogisticRegression`); DCR is a memorization diagnostic only, not formal differential privacy.
- **Elements:** Opaque white `367.2 x 476.0 pt` backdrop (`5.10 x 6.61 in`); header with `10.4 pt` bold title, dark top-right badge `OPEN TABULAR PILOT (6 REGIMES)`, `8.2 pt` subtitle, and `1.00 pt` ink rule. **Panel A:** inverted `A` badge, `8.8 pt` bold title `Paired-difference forest plot (5,000-resample bootstrap 95% CIs)`, crisp two-row legend (`ROC-AUC`, `Macro-F1`, `0.00 null`, `-0.05 floor & hatched < 0 zone`), and four stacked contrast bands spanning `-0.06` to `+0.12` with zero loud verdict boxes; each band header carries only a calm, statistically supported right-aligned phrase (`95% CI > 0 (both metrics)`, `No detected gap; TOST pending`, `Above -0.05 floor (F1 CI < 0)`) and exact right-aligned `Mean [95% CI]` readouts at `8.2 pt`. **Panel B:** light divider, inverted `B` badge, `8.8 pt` title `Full-train reading, compression, and scope`, accent-railed statistical readout box highlighting `-0.0008 ROC-AUC (95% CI: [-0.0032, +0.0022] vs. full train)` and `No detected gap; equivalence margin (TOST) pending`, plus a single clean scope strip disclosing compression (`1.5-16.9 KB`, `1.3x-27.6x`), worst per-cell loss (`-0.0314` on `breast_cancer/LogReg`), and non-DP open-pilot bounds. Italic footer names both evaluators. Every label horizontal `Linux Biolinum O` at `>= 8.0 pt` (secondary labels `8.1-8.6 pt`), every non-zero stroke `>= 0.85 pt`, zero rasters, zero opacity, zero "PARITY" stamp.
- **The one thing to see:** Compiled tabular artifacts (1.5-16.9 KB) clearly outperform byte-matched real rows on both metrics, while against full 70% training the 4x ROC-AUC difference is `-0.0008 [-0.0032, +0.0022]`: no detected gap, with formal TOST equivalence still pending rather than claimed as "parity".
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_open_tabular.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT
assert "{" not in ALT and "}" not in ALT
for _nm, _val in (("TITLE", TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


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


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def rich_text(x: float, y: float, spans: list[tuple[str, str]], size: float = 8.3, fill: str = INK, anchor: str = "start") -> str:
    assert size >= MIN_PT
    parts = [f'<tspan font-weight="bold">{escape(c)}</tspan>' if w == "bold" else escape(c) for c, w in spans]
    return f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'


def clip_diag_hatch(
    x: float, y: float, w: float, h: float,
    step: float = 6.5, slope: int = 1, stroke: str = GRAY_LIGHT, sw: float = 0.85,
) -> list[str]:
    assert step >= 5.0 and sw >= 0.85
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    c = step * 0.5
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= 1.2:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def diamond(cx: float, cy: float, r: float, fill: str = ACCENT, stroke: str = INK, sw: float = 1.10) -> str:
    d = f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    return path(d, stroke=stroke, sw=sw if stroke != "none" else 0.0, fill=fill)


def circle(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = INK, sw: float = 1.25) -> str:
    sw_val = sw if stroke != "none" else 0.0
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw_val}"/>'


def panel_tag(x: float, y: float, letter: str) -> list[str]:
    sz = 13.5
    return [
        rect(x, y, sz, sz, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + sz / 2.0, y + 10.1, letter, size=8.6, weight="bold", fill=PAPER, anchor="middle"),
    ]


def draw(summary: dict[str, Any]) -> str:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
    H = 476.0
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt
    body: list[str] = [fill_rect(0.0, 0.0, W, H, PAPER)]

    # Verify summary metrics
    regimes = summary["regimes"]
    zlib_bytes = [r["artifact"]["compiled_zlib_bytes"] for r in regimes.values()]
    comp_ratios = [r["compression_ratio_real_over_compiled"] for r in regimes.values()]
    min_kb, max_kb = min(zlib_bytes) / 1000.0, max(zlib_bytes) / 1000.0
    min_cr, max_cr = min(comp_ratios), max(comp_ratios)

    c4_full_auc = summary["paired_comparisons"]["compiled_4x_minus_real_full"]["metrics"]["roc_auc"]
    c4_full_f1 = summary["paired_comparisons"]["compiled_4x_minus_real_full"]["metrics"]["macro_f1"]
    worst_4x_full = min(c4_full_f1["per_cell_diffs"], key=lambda row: row["diff"])
    assert worst_4x_full["regime"] == "breast_cancer"
    assert abs(float(c4_full_auc["mean_diff"]) - (-0.0008)) < 0.0001

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 17.0, DISPLAY_TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 152.0, 15.2
    badge_x, badge_y = right - badge_w, 5.2
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.85, rx=1.8))
    body.append(text(badge_x + badge_w / 2.0, badge_y + 10.6, TOP_BADGE, size=8.1, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx, 30.2, DISPLAY_SUBTITLE, size=8.2, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 37.0, right, 37.0, stroke=INK, sw=1.00))

    # ================================================================ PANEL A
    body.extend(panel_tag(mx, 43.0, "A"))
    body.append(
        text(
            mx + 18.0,
            53.2,
            "Paired-difference forest plot (5,000-resample bootstrap 95% CIs)",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Clean two-row legend
    leg_y, leg_h = 62.0, 28.0
    body.append(rect(mx, leg_y, content_w, leg_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.85))
    r1_cy, r1_ty = 70.0, 72.8
    r2_cy, r2_ty = 83.2, 86.0

    body.append(line(14.0, r1_cy, 36.0, r1_cy, stroke=ACCENT, sw=2.20))
    body.append(line(14.0, r1_cy - 3.4, 14.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(line(36.0, r1_cy - 3.4, 36.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(diamond(25.0, r1_cy, r=3.2, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(text(42.0, r1_ty, "ROC-AUC: mean & 95% CI", size=8.3, fill=INK, anchor="start"))

    body.append(line(184.0, r1_cy, 206.0, r1_cy, stroke=INK, sw=1.65, dash="3.6,2.0"))
    body.append(line(184.0, r1_cy - 3.4, 184.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(line(206.0, r1_cy - 3.4, 206.0, r1_cy + 3.4, stroke=INK, sw=1.15))
    body.append(circle(195.0, r1_cy, r=3.0, fill=PAPER, stroke=INK, sw=1.20))
    body.append(text(212.0, r1_ty, "Macro-F1: mean & 95% CI", size=8.3, fill=INK, anchor="start"))

    body.append(line(25.0, r2_cy - 4.4, 25.0, r2_cy + 4.4, stroke=INK, sw=1.45, dash="3.0,1.8"))
    body.append(text(42.0, r2_ty, "Null reference (0.00 = no diff)", size=8.3, fill=INK, anchor="start"))

    body.append(line(187.5, r2_cy - 4.4, 187.5, r2_cy + 4.4, stroke=GRAY_DARK, sw=1.05, dash="1.6,2.0"))
    sw_x, sw_y, sw_w, sw_h = 194.0, r2_cy - 4.2, 12.0, 8.4
    body.append(fill_rect(sw_x, sw_y, sw_w, sw_h, TINT))
    body.extend(clip_diag_hatch(sw_x, sw_y, sw_w, sw_h, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(sw_x, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.85))
    body.append(text(212.0, r2_ty, f"{MINUS}0.05 floor {MIDDOT} hatched < 0 zone", size=8.3, fill=INK, anchor="start"))

    # Plot coordinates: [-0.06, +0.12] -> [52.0, 256.0] (204.0 pt; 34.0 pt per 0.03)
    px0, px1 = 52.0, 256.0
    plot_w = px1 - px0  # 204.0 pt

    def sx(val: float) -> float:
        return px0 + ((val - X_MIN) / (X_MAX - X_MIN)) * plot_w

    x_zero = sx(0.0)         # 120.0 pt
    x_floor = sx(TOL_FLOOR)  # 63.33 pt
    neg_w = x_zero - px0     # 68.0 pt
    pos_w = px1 - x_zero     # 136.0 pt

    # Column and zone header row
    hdr_y, hdr_h = 96.0, 17.5
    body.append(rect(mx, hdr_y, px0 - mx, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text((mx + px0) / 2.0, hdr_y + 11.8, "Metric", size=8.3, weight="bold", fill=INK, anchor="middle"))

    body.append(rect(px0, hdr_y, neg_w, hdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(text(px0 + neg_w / 2.0, hdr_y + 11.8, "Real ahead (< 0)", size=8.2, weight="bold", fill=INK, anchor="middle"))

    body.append(rect(x_zero, hdr_y, pos_w, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text(x_zero + pos_w / 2.0, hdr_y + 11.8, "Compiled ahead (> 0)", size=8.3, weight="bold", fill=ACCENT, anchor="middle"))

    body.append(rect(px1, hdr_y, right - px1, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text(right - 4.0, hdr_y + 11.8, "Mean [95% CI]", size=8.3, weight="bold", fill=INK, anchor="end"))

    bands_top = hdr_y + hdr_h  # 113.5 pt
    subhdr_h = 16.5
    lane_h = 34.0
    band_h = subhdr_h + lane_h  # 50.5 pt
    bands_bot = bands_top + len(CONTRAST_SPECS) * band_h  # 315.5 pt

    for idx, (comp_key, comp_label, calm_note, is_pos_ci) in enumerate(CONTRAST_SPECS):
        yb = bands_top + idx * band_h
        yd0 = yb + subhdr_h
        yd1 = yb + band_h

        # Tinted contrast subheader with calm, supported right-aligned text (ZERO loud verdict stamps!)
        body.append(rect(mx, yb, content_w, subhdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
        body.append(text(mx + 4.5, yb + 11.5, comp_label, size=8.4, weight="bold", fill=INK, anchor="start"))
        body.append(
            text(
                right - 4.5,
                yb + 11.5,
                calm_note,
                size=8.1,
                weight="bold" if is_pos_ci else "normal",
                style="normal" if is_pos_ci else "italic",
                fill=ACCENT if is_pos_ci else GRAY_DARK,
                anchor="end",
            )
        )

        # Lane fills
        body.append(fill_rect(mx, yd0, px0 - mx, lane_h, PAPER))
        body.append(fill_rect(px0, yd0, neg_w, lane_h, TINT))
        body.extend(clip_diag_hatch(px0, yd0, neg_w, lane_h, step=6.5, slope=1, stroke=GRAY_LIGHT, sw=0.85))
        body.append(fill_rect(x_zero, yd0, pos_w, lane_h, PAPER))
        body.append(fill_rect(px1, yd0, right - px1, lane_h, PAPER))

        for tv in X_TICKS:
            if abs(tv - X_MIN) < 1e-9 or abs(tv - X_MAX) < 1e-9 or abs(tv) < 1e-9:
                continue
            gx = sx(tv)
            body.append(line(gx, yd0, gx, yd1, stroke=GRAY_LIGHT, sw=0.85))

        # Tolerance floor (-0.05) and vertical null (0.00)
        body.append(line(x_floor, yd0 + 0.4, x_floor, yd1 - 0.4, stroke=PAPER, sw=2.40))
        body.append(line(x_floor, yd0, x_floor, yd1, stroke=GRAY_DARK, sw=1.00, dash="1.8,2.2"))
        body.append(line(x_zero, yd0 + 0.4, x_zero, yd1 - 0.4, stroke=PAPER, sw=2.80))
        body.append(line(x_zero, yd0, x_zero, yd1, stroke=INK, sw=1.45, dash="3.6,2.2"))

        if idx == 0:
            fl_x, fl_y, fl_w, fl_h = 69.5, yd0 + 10.0, 45.5, 13.8
            body.append(line(x_floor + 0.6, yd0 + 16.9, fl_x, yd0 + 16.9, stroke=GRAY_DARK, sw=0.90))
            body.append(rect(fl_x, fl_y, fl_w, fl_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
            body.append(text(fl_x + fl_w / 2.0, fl_y + 9.8, f"{MINUS}0.05 floor", size=8.1, weight="bold", fill=INK, anchor="middle"))

        body.append(line(px0, yd0, px0, yd1, stroke=GRAY_DARK, sw=0.85))
        body.append(line(px1, yd0, px1, yd1, stroke=GRAY_DARK, sw=0.85))

        metrics = summary["paired_comparisons"][comp_key]["metrics"]

        # Sub-row 1: ROC-AUC
        auc_m = metrics["roc_auc"]
        auc_mean = float(auc_m["mean_diff"])
        auc_lo, auc_hi = float(auc_m["mean_ci_95"][0]), float(auc_m["mean_ci_95"][1])
        cy_auc = yd0 + 9.5
        x_lo, x_pt, x_hi = sx(auc_lo), sx(auc_mean), sx(auc_hi)
        body.append(text(mx + 4.0, cy_auc + 2.9, "ROC-AUC", size=8.2, weight="bold", fill=INK, anchor="start"))

        if x_hi - x_lo >= 10.0:
            body.append(line(x_lo, cy_auc, x_hi, cy_auc, stroke=PAPER, sw=4.00))
            body.append(line(x_lo, cy_auc, x_hi, cy_auc, stroke=ACCENT, sw=2.20))
            body.append(line(x_lo, cy_auc - 4.1, x_lo, cy_auc + 4.1, stroke=INK, sw=1.15))
            body.append(line(x_hi, cy_auc - 4.1, x_hi, cy_auc + 4.1, stroke=INK, sw=1.15))
            body.append(diamond(x_pt, cy_auc, r=4.3, fill=PAPER, stroke="none", sw=0))
            body.append(diamond(x_pt, cy_auc, r=3.2, fill=ACCENT, stroke=INK, sw=1.05))
        else:
            body.append(line(x_lo, cy_auc, x_hi, cy_auc, stroke=ACCENT, sw=2.20))
            body.append(diamond(x_pt, cy_auc, r=2.9, fill=ACCENT, stroke=INK, sw=1.05))
            body.append(line(x_lo, cy_auc - 4.4, x_lo, cy_auc + 4.4, stroke=INK, sw=1.15))
            body.append(line(x_hi, cy_auc - 4.4, x_hi, cy_auc + 4.4, stroke=INK, sw=1.15))

        body.append(
            text(
                right - 4.0,
                cy_auc + 2.9,
                fmt_ci_row(auc_mean, auc_lo, auc_hi),
                size=8.2,
                weight="bold" if idx == 2 else "normal",
                fill=INK,
                anchor="end",
            )
        )

        # Sub-row 2: Macro-F1
        f1_m = metrics["macro_f1"]
        f1_mean = float(f1_m["mean_diff"])
        f1_lo, f1_hi = float(f1_m["mean_ci_95"][0]), float(f1_m["mean_ci_95"][1])
        cy_f1 = yd0 + 24.8
        fx_lo, fx_pt, fx_hi = sx(f1_lo), sx(f1_mean), sx(f1_hi)
        body.append(text(mx + 4.0, cy_f1 + 2.9, "Macro-F1", size=8.2, fill=INK, anchor="start"))

        body.append(line(fx_lo, cy_f1, fx_hi, cy_f1, stroke=PAPER, sw=3.40))
        body.append(line(fx_lo, cy_f1, fx_hi, cy_f1, stroke=INK, sw=1.65, dash="3.6,2.0"))
        body.append(line(fx_lo, cy_f1 - 4.1, fx_lo, cy_f1 + 4.1, stroke=INK, sw=1.15))
        body.append(line(fx_hi, cy_f1 - 4.1, fx_hi, cy_f1 + 4.1, stroke=INK, sw=1.15))
        body.append(circle(fx_pt, cy_f1, r=3.0, fill=PAPER, stroke=INK, sw=1.20))

        body.append(text(right - 4.0, cy_f1 + 2.9, fmt_ci_row(f1_mean, f1_lo, f1_hi), size=8.2, fill=INK, anchor="end"))

    # Outer table border & bottom axis
    body.append(rect(mx, bands_top, content_w, bands_bot - bands_top, fill="none", stroke=GRAY_DARK, sw=0.90))
    body.append(line(px0, bands_bot, px1, bands_bot, stroke=INK, sw=1.25))
    for tv in X_TICKS:
        tx = sx(tv)
        is_zero = abs(tv) < 1e-9
        body.append(line(tx, bands_bot, tx, bands_bot + (5.4 if is_zero else 4.0), stroke=INK, sw=1.45 if is_zero else 0.90))
        body.append(text(tx, bands_bot + 14.6, fmt_tick(tv), size=8.2, weight="bold" if is_zero else "normal", fill=INK, anchor="middle"))

    body.append(text(right - 4.0, bands_bot + 14.6, "n = 12 paired cells", size=8.2, style="italic", fill=GRAY_DARK, anchor="end"))
    body.append(
        text(
            (px0 + px1) / 2.0,
            bands_bot + 28.0,
            "Paired difference, Compiled minus Real (ROC-AUC or Macro-F1)",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # ================================================================ PANEL B
    # Honest Statistical Equivalence Callout + Compact Scope Disclosure
    # ================================================================
    body.append(line(mx, 353.5, right, 353.5, stroke=GRAY_LIGHT, sw=0.90))
    body.extend(panel_tag(mx, 360.5, "B"))
    body.append(text(mx + 18.0, 370.7, "Full-train statistical reading, compression, and scope", size=8.8, weight="bold", fill=INK, anchor="start"))

    # Highlight strip: exact 4x vs full train reading (NO "PARITY" verdict!)
    eq_y, eq_h = 379.5, 34.0
    body.append(rect(mx, eq_y, content_w, eq_h, fill=TINT, stroke=INK, sw=0.95))
    body.append(fill_rect(mx, eq_y, 3.6, eq_h, ACCENT))
    auc_mean_s = fmt_signed(float(c4_full_auc["mean_diff"]))
    auc_lo_s = fmt_signed(float(c4_full_auc["mean_ci_95"][0]))
    auc_hi_s = fmt_signed(float(c4_full_auc["mean_ci_95"][1]))
    body.append(
        rich_text(
            mx + 9.5,
            eq_y + 13.0,
            [
                ("4x vs. full train: ", "bold"),
                (f"{auc_mean_s} ROC-AUC (95% CI: [{auc_lo_s}, {auc_hi_s}] vs. full train)", "bold"),
            ],
            size=8.4,
            fill=INK,
        )
    )
    body.append(
        rich_text(
            mx + 9.5,
            eq_y + 26.2,
            [
                ("No detected gap; equivalence margin (TOST) pending", "bold"),
                (f"  {MIDDOT}  Macro-F1 {fmt_signed(float(c4_full_f1['mean_diff']))}", "normal"),
            ],
            size=8.2,
            fill=ACCENT,
        )
    )

    # Compact uncluttered scope & compression note (replaces 3 crowded boxes!)
    sc_y, sc_h = 419.5, 33.0
    body.append(rect(mx, sc_y, content_w, sc_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, sc_y, 3.4, sc_h, GRAY_DARK))
    body.append(
        rich_text(
            mx + 9.5,
            sc_y + 12.6,
            [
                ("Compression & worst cell: ", "bold"),
                (f"{min_kb:.1f}–{max_kb:.1f} KB ({min_cr:.1f}–{max_cr:.1f}x vs. CSV); worst 4x F1 {fmt_signed(worst_4x_full['diff'])} (breast_cancer).", "normal"),
            ],
            size=8.1,
        )
    )
    body.append(
        rich_text(
            mx + 9.5,
            sc_y + 25.4,
            [
                ("Scope: ", "bold"),
                ("split before fitting; DCR diagnostic is NOT formal differential privacy (open pilot).", "normal"),
            ],
            size=8.1,
            fill=GRAY_DARK,
        )
    )

    # Footer
    body.append(
        text(
            mx,
            467.5,
            "Evaluators: HistGradientBoosting, LogisticRegression (70/30 split). See caption for clustered CIs.",
            size=8.1,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def self_check_svg(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster <image> element forbidden"
    assert "opacity=" not in src_text.lower(), "Transparency forbidden for KDP print"
    assert "PARITY" not in src_text.upper(), "Forbidden PARITY stamp found in source SVG"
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
    spec_path.write_text(SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT), encoding="utf-8")
    print(f"ch13_open_tabular: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
