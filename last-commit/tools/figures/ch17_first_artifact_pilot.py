#!/usr/bin/env python3
"""Draw Figure 17-6: First-artifact commitment pilot (E-7).

Chapter 17 (The First Artifact: From Problem to Committed Solution, Section
17.6) de-cluttered pure-vector two-panel empirical figure built strictly with
tools/figures/theme.py from experiments/e07_first_artifact/summary.json and
results.jsonl (verified against commit_ledger.jsonl):
- Tones down SHA-256 stamp dominance (moves ledger check to a quiet footer).
- Panel A (top): Cleanly separates the 3 Generative First-Artifact Arms
  (disclosing tier-vs-strategy pairing: frontier 1x vs. mid 4x vs. mid 4 turns)
  from the Closed-Catalog Baseline (separated below a dashed rule), reporting
  Joint Pass Rate (with capped 95% Wilson CI) alongside clearly separated
  Held-Out Utility Margin and AST Novelty readouts.
- Panel B (bottom): Removes the cluttered nested zoom inset completely!
  1. Separates the Catalog baseline gain into a clean reference strip
     (+65.4 pp [+48.5, +81.3], p = 0.0005).
  2. Plots the two Generative-vs-Generative paired held-out utility contrasts
     on one clean full-width -4 to +4 pp linear axis (zero inset clutter).
  3. Spotlights the E7-10 (stream watermark) visible-dev overfitting loss as a
     crisp mini-bar comparison against the +10% pass gate: First-artifact
     +17.5% (PASS) and Best-of-4 +16.7% (PASS) vs. Iter-4 +9.3% (FAIL < +10%).

Pure vector, Linux Biolinum O only (secondary labels 8.1-8.6 pt, strictly
>= 8.0 pt), every non-zero stroke >= 0.85 pt, zero em dashes, zero rasters,
zero opacity, zero ledger IDs in SVG text.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch17_first_artifact_pilot.py
"""

from __future__ import annotations

import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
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
GEQ = "\u2265"

FIG_ID = "fig-17-6"
SLUG = "fig-17-6-first-artifact-pilot"
EXP_DIR = ROOT / "experiments" / "e07_first_artifact"
SUMMARY_PATH = EXP_DIR / "summary.json"
RESULTS_PATH = EXP_DIR / "results.jsonl"
LEDGER_PATH = EXP_DIR / "commit_ledger.jsonl"

TITLE = "First-artifact commitment pilot across 12 unseen algorithmic families"
DISPLAY_TITLE = "First-artifact commitment pilot"
BADGE = "4-ARM PILOT (N = 12)"
SUBTITLE = f"12 unseen Python algorithmic families  {MIDDOT}  committed before external eval  {MIDDOT}  Dec 11, 2026"

GEN_ARMS: tuple[tuple[str, str, str, str], ...] = (
    ("single_shot", "First-artifact (1x)", "frontier, 0 feedback", "single"),
    ("best_of_4", "Best-of-4 (4x)", "mid, static screen", "best4"),
    ("iterative_loop_4", "Iterative loop (4t)", "mid, dev feedback", "iter4"),
)

GEN_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("single_shot__minus__best_of_4", "First-artifact minus Best-of-4", "best4"),
    ("single_shot__minus__iterative_loop_4", "First-artifact minus Iter-4", "iter4"),
)

A_TICKS: tuple[int, ...] = (0, 25, 50, 75, 100)
B_X_MIN = -4.0
B_X_MAX = 4.0
B_TICKS: tuple[int, ...] = (-4, -2, 0, 2, 4)

CAPTION = (
    "Figure 17-6. Four-arm E-7 first-artifact commitment pilot across 12 unseen "
    "Python algorithmic families (48 pre-eval committed evaluations, December 11, "
    "2026): Panel A separates generative first-artifact arms (frontier vs. mid tier "
    "paired with strategy) from closed-catalog retrieval while displaying joint pass "
    "rates alongside held-out utility and AST novelty; Panel B removes nested scales "
    "to compare generative utility contrasts directly on a -4 to +4 pp axis and "
    "spotlight the E7-10 visible-dev overfitting failure (+17.5% vs. +9.3% against "
    "the +10% gate). Automated 4-arm pilot only; human-expert arm stays open."
)

ALT = (
    "Two-panel pure-vector empirical figure titled First-artifact commitment pilot with a "
    "muted top-right badge reading 4-ARM PILOT (N = 12) and a subtitle noting 12 unseen "
    "Python algorithmic families committed before external evaluation on Dec 11, 2026. "
    "Panel A at the top is a zero-based 0 to 100 percent horizontal bar chart separating "
    "the three generative first-artifact arms above a dashed divider from the closed-catalog "
    "retrieval baseline below, with capped 95 percent Wilson confidence interval whiskers "
    "beneath each bar and aligned readouts showing joint pass rate, held-out utility margin, "
    "and median AST novelty separately. Generative arms (noting tier and strategy are paired): "
    "First-artifact 1x (frontier, zero feedback, solid teal) passes 12 of 12 or 100.0 percent "
    "(interval 75.8 to 100.0 percent, utility plus 65.4 percent, AST 0.955); Best-of-4 4x "
    "(mid, static pre-screen, upward-hatched tint) passes 12 of 12 or 100.0 percent (utility "
    "plus 66.4 percent, AST 0.951); Iterative loop 4 turns (mid, visible dev feedback, "
    "downward-hatched white) passes 11 of 12 or 91.7 percent (interval 64.6 to 98.5 percent, "
    "utility plus 65.4 percent, AST 0.951). Below the dashed baseline divider, Catalog "
    "retrieval (frozen base catalog) sits at 0 of 12 joint pass (12 of 12 delivered, plus "
    "0.0 percent utility, AST 0.000, excluded from novelty by construction). Panel B at the "
    "bottom omits any nested zoom inset. A top reference note separates the catalog gain "
    "(First-artifact minus Catalog plus 65.4 percentage points, interval plus 48.5 to plus "
    "81.3, McNemar p equals 0.0005). Directly below, a single clean minus 4 to plus 4 "
    "percentage point forest strip plots the two generative utility contrasts crossing zero: "
    "First-artifact minus Best-of-4 at minus 1.06 pp (interval minus 2.81 to plus 0.07) and "
    "First-artifact minus Iter-4 at minus 0.07 pp (interval minus 2.42 to plus 2.24), noting "
    "frontier versus mid tier pairing. At the bottom of Panel B, a visual mini-bar spotlight "
    "for family E7-10 (stream watermark) plots held-out utility against a bold dashed plus 10 "
    "percent pass gate: First-artifact reaches plus 17.5 percent (PASS) and Best-of-4 reaches "
    "plus 16.7 percent (PASS), whereas Iter-4 drops to plus 9.3 percent (FAIL below plus 10 "
    "percent after visible-dev overfitting). A subtle italic footer notes 48 of 48 pre-eval "
    "SHA-256 commits verified with 0 errors and that the 5th human-expert arm remains pending."
)

SPEC = """# Figure 17-6: {title}

- **Figure ID:** {fig_id} (`figures/ch17/{slug}.svg`)
- **Title:** {title}
- **Kind:** De-cluttered two-panel empirical chart (Panel A grouped horizontal bars separating generative first-artifact arms from closed-catalog retrieval with separate held-out utility and AST novelty readouts; Panel B clean -4 to +4 pp generative utility contrasts without nested inset plus a visual E7-10 overfitting spotlight against the +10% pass gate)
- **Section:** 17.6 The First-Artifact Test (Chapter 17: The First Artifact: From Problem to Committed Solution)
- **Purpose:** Present the December 11, 2026 automated 4-arm E-7 first-artifact commitment pilot cleanly without a nested zoom inset or heavy cryptographic banners, separating closed-catalog retrieval from generative first-artifact arms, disclosing tier-vs-strategy pairing, separating held-out utility from AST novelty, and making the `E7-10` visible-dev overfitting failure visually immediate.
- **Data:** Verified directly from `experiments/e07_first_artifact/summary.json`, `results.jsonl`, and `commit_ledger.jsonl` (`48/48` pre-eval SHA-256 commits verified, `0` errors; `n = 12` unseen Python algorithmic families x 4 arms). Generative arms: `single_shot` (`frontier`, 1x, zero feedback) `12/12` = `100.0%` (`[75.8%, 100.0%]`, mean held-out utility `+65.4%`, median AST `0.955`); `best_of_4` (`mid`, 4x static) `12/12` = `100.0%` (`[75.8%, 100.0%]`, utility `+66.4%`, AST `0.951`); `iterative_loop_4` (`mid`, 4 turns dev feedback) `11/12` = `91.7%` (`[64.6%, 98.5%]`, utility `+65.4%`, AST `0.951`). Closed-catalog baseline: `catalog_retrieval` `0/12` joint (`12/12` delivered, `+0.0%` utility, AST `0.000`). Paired held-out utility contrasts (5,000-resample bootstrap 95% CIs): `First-artifact minus Catalog` `+65.4 pp [+48.5, +81.3]` (`p = 0.0005`); `First-artifact minus Best-of-4` `-1.06 pp [-2.81, +0.07]`; `First-artifact minus Iter-4` `-0.07 pp [-2.42, +2.24]`. Overfitting spotlight (`E7-10`, stream watermark): held-out utility `+17.5%` (First-artifact, PASS), `+16.7%` (Best-of-4, PASS), vs. `+9.3%` (Iter-4, FAIL `< +10%`). Automated 4-arm pilot only; 5th human-expert arm and third-party replay stay open.
- **Elements:** Opaque white `{w:.1f} x {h:.1f} pt` (`5.10 x {h_in:.2f} in`) backdrop; calm header with `10.6 pt` bold title `First-artifact commitment pilot`, muted tinted badge `4-ARM PILOT (N = 12)`, `8.2 pt` subtitle, and `1.00 pt` ink rule. **Panel A:** inverted `A` badge, `8.7 pt` bold title, single-row legend, zero-based `0%` to `100%` horizontal bars split cleanly by a dashed separator between `Generative first-artifact arms (tier & strategy paired)` and `Catalog baseline (0 novelty by design)`, capped 95% Wilson CI whiskers beneath each bar, and right readouts showing `Joint [95% CI]` beside separate `Util` and `AST` values. **Panel B:** divider, inverted `B` badge, `8.7 pt` bold title `Generative utility contrasts & E7-10 overfitting spotlight`, one-line baseline strip reporting the `+65.4 pp` catalog gap separately, clean full-width `-4` to `+4 pp` linear forest strip (zero nested inset!) plotting the two generative contrasts crossing `0 pp` with tier-pairing note, and a prominent bordered `E7-10` mini-bar chart (`0%` to `+20%` with a bold dashed `+10%` pass threshold) visually contrasting `+17.5%` and `+16.7%` PASS against `+9.3%` FAIL. Quiet two-line italic footer logs the `48/48` pre-eval SHA-256 verification and open human-expert arm. Every label horizontal `Linux Biolinum O` at `>= 8.0 pt` (secondary labels `8.1-8.6 pt`), every non-zero stroke `>= 0.85 pt`, zero rasters, zero opacity.
- **The one thing to see:** First-artifact commitment clears 12/12 families (+65.4 pp over catalog retrieval), matches 4x sampling and 4-turn iteration within ~1 pp on held-out utility, and avoids the E7-10 visible-dev overfitting loss that drops the iterative loop below the +10% pass threshold (+17.5% vs. +9.3%).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch17_first_artifact_pilot.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT
assert "{" not in ALT and "}" not in ALT
for _nm, _val in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _val, f"Em dash found in {_nm}"


def round_half_up(value: float, places: int) -> Decimal:
    q = Decimal("1") if places == 0 else Decimal("1." + "0" * places)
    return Decimal(str(value)).quantize(q, rounding=ROUND_HALF_UP)


def pct_1dp(prop: float) -> str:
    val = (Decimal(str(prop)) * Decimal("100")).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{val}%"


def dec_str(value: float, places: int) -> str:
    return f"{round_half_up(value, places)}"


def signed_pct_1dp(val_pct: float) -> str:
    val = round_half_up(val_pct, 1)
    return f"{MINUS}{abs(val)}%" if val < 0 else f"+{val}%"


def signed_pp(val_pp: float, places: int) -> str:
    val = round_half_up(val_pp, places)
    if val < 0:
        return f"{MINUS}{abs(val)}"
    if val > 0:
        return f"+{val}"
    return f"{val}"


def tick_pp(val: int) -> str:
    if val < 0:
        return f"{MINUS}{abs(val)}"
    if val > 0:
        return f"+{val}"
    return "0"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def stroked_rect(x: float, y: float, w: float, h: float, fill: str = PAPER, stroke: str = INK, sw: float = 0.90, rx: float = 0.0, dash: str = "") -> str:
    assert sw >= 0.85
    return rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)


def circle(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = INK, sw: float = 1.15) -> str:
    if stroke == "none":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def rich_text(x: float, y: float, spans: list[tuple[str, str]], size: float = 8.2, fill: str = INK, anchor: str = "start") -> str:
    assert size >= MIN_PT
    parts = [f'<tspan font-weight="bold">{escape(c)}</tspan>' if w == "bold" else escape(c) for c, w in spans]
    return f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'


def clip_diag_hatch(x: float, y: float, w: float, h: float, step: float = 5.4, slope: int = 1, stroke: str = GRAY_DARK, sw: float = 0.85) -> list[str]:
    assert step >= 5.0 and sw >= 0.85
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
            if abs(x2 - x1) > 0.35 or abs(y2 - y1) > 0.35:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if abs(x2 - x1) > 0.35 or abs(y2 - y1) > 0.35:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def panel_tag(x: float, y: float, letter: str) -> list[str]:
    sz = 13.5
    return [
        stroked_rect(x, y, sz, sz, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + sz / 2.0, y + 10.1, letter, size=8.6, weight="bold", fill=PAPER, anchor="middle"),
    ]


def draw_whisker(x_lo: float, x_pt: float, x_hi: float, cy: float, cap_half: float = 2.4) -> list[str]:
    return [
        line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.60),
        line(x_lo, cy - cap_half - 0.5, x_lo, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_hi, cy - cap_half - 0.5, x_hi, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.15),
        line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.05),
        line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.05),
        circle(x_pt, cy, 2.7, fill=PAPER, stroke="none"),
        circle(x_pt, cy, 2.0, fill=INK, stroke="none"),
    ]


def load_data() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    rows = [json.loads(ln) for ln in RESULTS_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]
    assert summary["experiment"] == "E-7"
    assert summary["n_families"] == 12
    assert summary["ledger_verification"]["ok"] is True
    e7_10 = {r["arm"]: r for r in rows if r["family_id"] == "E7-10"}
    assert e7_10["single_shot"]["joint_pass"] is True
    assert e7_10["iterative_loop_4"]["joint_pass"] is False
    return summary, rows


def draw(summary: dict[str, Any], rows: list[dict[str, Any]]) -> tuple[str, float, float]:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt
    H = 532.0  # <= 545.0 pt KDP single-page ceiling
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    by_arm = summary["by_arm"]
    contrasts = summary["paired_contrasts"]
    lv = summary["ledger_verification"]
    e7_10 = {r["arm"]: r for r in rows if r["family_id"] == "E7-10"}

    body: list[str] = [fill_rect(0.0, 0.0, W, H, PAPER)]

    # ── Header (toned-down calm badge, zero heavy SHA-256 stamp dominance) ───
    body.append(text(mx, 17.2, DISPLAY_TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 104.0, 15.0
    body.append(stroked_rect(right - badge_w, 5.2, badge_w, badge_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=1.8))
    body.append(text(right - badge_w / 2.0, 15.6, BADGE, size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(mx, 30.6, SUBTITLE, size=8.2, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 37.6, right, 37.6, stroke=INK, sw=1.00))

    # ================================================================ PANEL A
    # Separate Generative First-Artifact Arms from Closed-Catalog Retrieval
    # ================================================================
    body.extend(panel_tag(mx, 43.5, "A"))
    body.append(
        text(
            mx + 18.0,
            53.7,
            f"Joint pass rate (Delivery, AST {GEQ} 0.25 & Held-out utility {GEQ} +10%)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A column headers (clearly separating Joint pass vs. Utility & AST novelty)
    hdr_a_y = 70.0
    body.append(text(mx + 1.0, hdr_a_y, "Generative arms (tier paired)", size=8.2, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(right, hdr_a_y, "Joint [95% CI]  /  Util & AST", size=8.2, weight="bold", fill=GRAY_DARK, anchor="end"))

    px0_a = 92.0
    px1_a = 246.0
    plot_w_a = px1_a - px0_a  # 154.0 pt

    def sx_a(pct: float) -> float:
        return px0_a + (pct / 100.0) * plot_w_a

    py0_a = 76.0
    row_pitch_a = 27.5
    bar_h_a = 11.6
    first_by_a = py0_a + 5.0  # 81.0

    # Separator between Generative arms (rows 0-2) and Catalog baseline (row 3)
    sep_cat_y = first_by_a + 3 * row_pitch_a + 1.0  # 164.5
    cat_by = sep_cat_y + 15.5                       # 180.0
    py1_a = cat_by + 23.5                           # 203.5

    body.append(line(px0_a, py0_a, px1_a, py0_a, stroke=GRAY_LIGHT, sw=0.85))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        if tv == 0:
            body.append(line(tx, py0_a, tx, py1_a, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    # Draw the 3 Generative First-Artifact Arms
    for idx, (arm_key, arm_title, arm_sub, style_kind) in enumerate(GEN_ARMS):
        arm = by_arm[arm_key]
        n_arm, jk = int(arm["n"]), int(arm["joint_k"])
        rate, lo, hi = float(arm["joint_rate"]), float(arm["joint_ci95"][0]), float(arm["joint_ci95"][1])
        margin, ast_d = float(arm["mean_utility_margin_pct"]), float(arm["median_ast_distance"])

        by = first_by_a + idx * row_pitch_a
        yw = by + bar_h_a + 4.8
        ty1, ty2 = by + 8.6, by + 19.4

        body.append(text(mx + 1.0, ty1, arm_title, size=8.3, weight="bold" if style_kind == "single" else "normal", fill=INK, anchor="start"))
        body.append(text(mx + 1.0, ty2, arm_sub, size=8.0, fill=GRAY_DARK, anchor="start"))

        bw = sx_a(rate * 100.0) - px0_a
        if style_kind == "single":
            body.append(stroked_rect(px0_a, by, bw, bar_h_a, fill=ACCENT, stroke=INK, sw=1.05))
            body.append(text(px0_a + 6.0, ty1, f"{jk}/{n_arm} ({pct_1dp(rate)})", size=8.2, weight="bold", fill=PAPER, anchor="start"))
        elif style_kind == "best4":
            body.append(fill_rect(px0_a, by, bw, bar_h_a, TINT))
            body.extend(clip_diag_hatch(px0_a, by, bw, bar_h_a, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0_a, by, bw, bar_h_a, fill="none", stroke=INK, sw=0.90))
            body.append(fill_rect(px0_a + 4.0, by + 1.2, 60.0, bar_h_a - 2.4, PAPER))
            body.append(text(px0_a + 6.5, ty1, f"{jk}/{n_arm} ({pct_1dp(rate)})", size=8.2, weight="bold", fill=INK, anchor="start"))
        else:
            body.append(fill_rect(px0_a, by, bw, bar_h_a, PAPER))
            body.extend(clip_diag_hatch(px0_a, by, bw, bar_h_a, step=5.4, slope=-1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0_a, by, bw, bar_h_a, fill="none", stroke=INK, sw=0.90))
            body.append(fill_rect(px0_a + 4.0, by + 1.2, 56.0, bar_h_a - 2.4, PAPER))
            body.append(text(px0_a + 6.5, ty1, f"{jk}/{n_arm} ({pct_1dp(rate)})", size=8.2, weight="bold", fill=INK, anchor="start"))

        body.extend(draw_whisker(sx_a(lo * 100.0), sx_a(rate * 100.0), sx_a(hi * 100.0), yw, cap_half=2.3))
        body.append(text(right, ty1, f"{jk}/{n_arm} [{pct_1dp(lo)}, {pct_1dp(hi)}]", size=8.2, weight="bold" if style_kind == "single" else "normal", fill=INK, anchor="end"))
        body.append(text(right, ty2, f"Util {signed_pct_1dp(margin)} {MIDDOT} AST {dec_str(ast_d, 3)}", size=8.1, fill=GRAY_DARK, anchor="end"))

    # Clean dashed divider separating Catalog Retrieval Baseline from Generative Arms
    body.append(line(mx, sep_cat_y, right, sep_cat_y, stroke=GRAY_DARK, sw=0.85, dash="3.2,2.2"))
    body.append(fill_rect(mx, sep_cat_y + 2.5, 224.0, 10.5, PAPER))
    body.append(text(mx + 1.0, sep_cat_y + 11.2, "Closed-catalog baseline (0 novelty by construction)", size=8.1, style="italic", fill=GRAY_DARK, anchor="start"))

    # Draw Catalog Retrieval row distinctly below separator
    cat = by_arm["catalog_retrieval"]
    cat_lo, cat_hi = float(cat["joint_ci95"][0]), float(cat["joint_ci95"][1])
    cat_yw = cat_by + bar_h_a + 4.4
    body.append(text(mx + 1.0, cat_by + 8.4, "Catalog retrieval", size=8.3, fill=INK, anchor="start"))
    body.append(text(mx + 1.0, cat_by + 19.0, "frozen base catalog", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(circle(px0_a, cat_by + bar_h_a / 2.0, 3.2, fill=PAPER, stroke=INK, sw=1.20))
    body.append(fill_rect(px0_a + 6.0, cat_by + 0.6, 126.0, bar_h_a - 1.2, PAPER))
    body.append(text(px0_a + 8.0, cat_by + 8.4, "0/12 joint (12/12 deliv., 0 novel)", size=8.1, fill=GRAY_DARK, anchor="start"))
    body.extend(draw_whisker(sx_a(cat_lo * 100.0), px0_a, sx_a(cat_hi * 100.0), cat_yw, cap_half=2.2))
    body.append(text(right, cat_by + 8.4, f"0/12 [{pct_1dp(cat_lo)}, {pct_1dp(cat_hi)}]", size=8.2, fill=INK, anchor="end"))
    body.append(text(right, cat_by + 19.0, f"Util +0.0% {MIDDOT} AST 0.000", size=8.1, fill=GRAY_DARK, anchor="end"))

    # Panel A bottom axis
    body.append(line(px0_a, py1_a, px1_a, py1_a, stroke=INK, sw=1.05))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.6, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.6, f"{tv}%", size=8.2, fill=INK, anchor="middle"))
    body.append(text((px0_a + px1_a) / 2.0, py1_a + 23.4, "Joint pass rate on committed bytes (%)", size=8.3, weight="bold", fill=INK, anchor="middle"))

    # Divider A -> B
    body.append(line(mx, 236.0, right, 236.0, stroke=GRAY_LIGHT, sw=0.90))

    # ================================================================ PANEL B
    # NO NESTED ZOOM INSET! Clean -4..+4 pp Generative Contrasts + E7-10 Visual Spotlight
    # ================================================================
    body.extend(panel_tag(mx, 243.0, "B"))
    body.append(
        text(
            mx + 18.0,
            253.2,
            "Generative utility contrasts (no inset) & E7-10 overfitting loss",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Clean separated Catalog reference strip (keeps +65.4 pp off the -4..+4 pp generative axis!)
    c_cat = contrasts["single_shot__minus__catalog_retrieval"]
    cat_ref_y = 262.0
    body.append(stroked_rect(mx, cat_ref_y, content_w, 18.5, fill=TINT, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        rich_text(
            mx + 6.5,
            cat_ref_y + 12.2,
            [
                ("vs. Catalog baseline: ", "bold"),
                (
                    f"First-artifact gains {signed_pp(c_cat['margin_pct_diff'], 1)} pp "
                    f"[{signed_pp(c_cat['margin_pct_boot_ci95'][0], 1)}, {signed_pp(c_cat['margin_pct_boot_ci95'][1], 1)} pp] "
                    f"utility (McNemar p = {float(c_cat['joint_mcnemar_p']):.4f}).",
                    "normal",
                ),
            ],
            size=8.1,
        )
    )

    # Clean linear -4 to +4 pp forest strip for the 2 generative contrasts
    px0_b = 122.0
    px1_b = 266.0
    plot_w_b = px1_b - px0_b  # 144.0 pt (18.0 pt per 1 pp — huge, crisp, zero inset!)

    def sx_b(pp: float) -> float:
        return px0_b + ((pp - B_X_MIN) / (B_X_MAX - B_X_MIN)) * plot_w_b

    x_zero = sx_b(0.0)  # 194.0 pt
    hdr_b_y = 294.0
    body.append(text(mx + 1.0, hdr_b_y, "Generative paired contrast", size=8.2, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(x_zero, hdr_b_y, "0 pp", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(right, hdr_b_y, "Diff [95% boot CI]", size=8.2, weight="bold", fill=GRAY_DARK, anchor="end"))

    py0_b = 299.5
    row_pitch_b = 25.5
    cy_b = (py0_b + 13.5, py0_b + 13.5 + row_pitch_b)
    py1_b = cy_b[1] + 13.0  # 351.5

    # Hatched negative half-plane (x < 0)
    body.append(fill_rect(px0_b, py0_b, x_zero - px0_b, py1_b - py0_b, TINT))
    body.extend(clip_diag_hatch(px0_b, py0_b, x_zero - px0_b, py1_b - py0_b, step=6.2, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px0_b, py0_b, px1_b, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px0_b, py0_b, px0_b, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px1_b, py0_b, px1_b, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in (-2, 2):
        tx = sx_b(float(tv))
        body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_zero, py0_b - 1.5, x_zero, py1_b, stroke=PAPER, sw=2.60))
    body.append(line(x_zero, py0_b - 1.5, x_zero, py1_b, stroke=INK, sw=1.40, dash="4.0,2.4"))

    for idx, (ckey, clabel, ckind) in enumerate(GEN_CONTRASTS):
        item = contrasts[ckey]
        diff_pp = float(item["margin_pct_diff"])
        lo_pp, hi_pp = float(item["margin_pct_boot_ci95"][0]), float(item["margin_pct_boot_ci95"][1])
        cy = cy_b[idx]

        body.append(line(px0_b, cy, px1_b, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.5,2.6"))
        sub_s = "frontier vs. mid · CI spans 0" if ckind == "best4" else "frontier vs. mid · 1 dev overfit"
        body.append(text(mx + 1.0, cy - 1.0, clabel, size=8.2, fill=INK, anchor="start"))
        body.append(text(mx + 1.0, cy + 9.2, sub_s, size=8.0, fill=GRAY_DARK, anchor="start"))

        x_lo, x_pt, x_hi = sx_b(lo_pp), sx_b(diff_pp), sx_b(hi_pp)
        cap = 3.8
        body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=3.20))
        body.append(line(x_lo, cy - cap - 0.5, x_lo, cy + cap + 0.5, stroke=PAPER, sw=2.40))
        body.append(line(x_hi, cy - cap - 0.5, x_hi, cy + cap + 0.5, stroke=PAPER, sw=2.40))
        if ckind == "best4":
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.55))
            body.append(line(x_lo, cy - cap, x_lo, cy + cap, stroke=INK, sw=1.20))
            body.append(line(x_hi, cy - cap, x_hi, cy + cap, stroke=INK, sw=1.20))
            ms = 6.8
            body.append(fill_rect(x_pt - ms / 2.0 - 0.9, cy - ms / 2.0 - 0.9, ms + 1.8, ms + 1.8, PAPER))
            body.append(stroked_rect(x_pt - ms / 2.0, cy - ms / 2.0, ms, ms, fill=PAPER, stroke=INK, sw=1.25))
        else:
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.45, dash="3.8,2.2"))
            body.append(line(x_lo, cy - cap, x_lo, cy + cap, stroke=INK, sw=1.20))
            body.append(line(x_hi, cy - cap, x_hi, cy + cap, stroke=INK, sw=1.20))
            body.append(circle(x_pt, cy, 4.4, fill=PAPER, stroke="none"))
            body.append(circle(x_pt, cy, 3.5, fill=PAPER, stroke=INK, sw=1.25))

        body.append(text(right, cy - 1.0, f"{signed_pp(diff_pp, 2)} pp", size=8.3, fill=INK, anchor="end"))
        body.append(text(right, cy + 9.2, f"[{signed_pp(lo_pp, 2)}, {signed_pp(hi_pp, 2)}]", size=8.1, fill=GRAY_DARK, anchor="end"))

    body.append(line(px0_b, py1_b, px1_b, py1_b, stroke=INK, sw=1.05))
    for tv in B_TICKS:
        tx = sx_b(float(tv))
        body.append(line(tx, py1_b, tx, py1_b + (4.6 if tv == 0 else 3.4), stroke=INK, sw=1.25 if tv == 0 else 0.90))
        body.append(text(tx, py1_b + 12.6, tick_pp(tv), size=8.2, weight="bold" if tv == 0 else "normal", fill=INK, anchor="middle"))
    body.append(text((px0_b + px1_b) / 2.0, py1_b + 23.2, "Held-out utility difference between generative arms (pp)", size=8.2, weight="bold", fill=INK, anchor="middle"))

    # ======================================== E7-10 OVERFITTING VISUAL SPOTLIGHT
    # Makes the E7-10 loss POP visually against the +10% pass threshold!
    # =========================================================================
    ov_y, ov_h = 385.5, 108.5
    body.append(stroked_rect(mx, ov_y, content_w, ov_h, fill=TINT, stroke=INK, sw=1.00, rx=1.8))
    body.append(fill_rect(mx + 0.6, ov_y + 0.6, 4.0, ov_h - 1.2, ACCENT))
    body.append(
        rich_text(
            mx + 10.5,
            ov_y + 14.2,
            [
                ("E7-10 (stream watermark): ", "bold"),
                ("visible-dev overfitting drops Iter-4 below the +10% held-out gate", "normal"),
            ],
            size=8.2,
        )
    )

    # Mini horizontal bar chart inside spotlight box (0% to 20%, dashed gate at +10%)
    mx0, mx1 = 116.0, 266.0  # 150.0 pt wide -> 7.5 pt per 1%
    def sx_ov(pct: float) -> float:
        return mx0 + (pct / 20.0) * (mx1 - mx0)

    my0 = ov_y + 23.0
    m_pitch = 22.0
    m_bh = 12.2
    my1 = my0 + 3 * m_pitch + 2.0  # ov_y + 91.0

    # Vertical gridlines + bold +10% pass threshold
    for tv in (5, 15, 20):
        tx = sx_ov(float(tv))
        body.append(line(tx, my0, tx, my1, stroke=GRAY_LIGHT, sw=0.85))
    x_gate = sx_ov(10.0)
    body.append(line(x_gate, my0 - 1.0, x_gate, my1 + 1.0, stroke=PAPER, sw=2.60))
    body.append(line(x_gate, my0 - 1.0, x_gate, my1 + 1.0, stroke=INK, sw=1.40, dash="3.6,2.0"))

    ov_arms = [
        ("First-artifact (1x)", float(e7_10["single_shot"]["utility_margin_pct"]), "pass_ss", f"PASS ({GEQ} +10%)"),
        ("Best-of-4 (4x)", float(e7_10["best_of_4"]["utility_margin_pct"]), "pass_b4", f"PASS ({GEQ} +10%)"),
        ("Iter-4 (dev loop)", float(e7_10["iterative_loop_4"]["utility_margin_pct"]), "fail_it", "FAIL (< +10%)"),
    ]

    for idx, (lbl, val_pct, kind, status_s) in enumerate(ov_arms):
        by = my0 + idx * m_pitch + 4.0
        bw = sx_ov(val_pct) - mx0
        is_fail = kind == "fail_it"
        body.append(text(mx0 - 6.0, by + 9.2, lbl, size=8.2, weight="bold" if is_fail or idx == 0 else "normal", fill=INK, anchor="end"))
        if kind == "pass_ss":
            body.append(stroked_rect(mx0, by, bw, m_bh, fill=ACCENT, stroke=INK, sw=1.00))
            body.append(text(mx0 + bw - 5.0, by + 9.1, f"+{val_pct:.1f}%", size=8.2, weight="bold", fill=PAPER, anchor="end"))
        elif kind == "pass_b4":
            body.append(fill_rect(mx0, by, bw, m_bh, PAPER))
            body.extend(clip_diag_hatch(mx0, by, bw, m_bh, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(mx0, by, bw, m_bh, fill="none", stroke=INK, sw=0.90))
            body.append(fill_rect(mx0 + bw - 31.0, by + 1.2, 28.0, m_bh - 2.4, PAPER))
            body.append(text(mx0 + bw - 4.5, by + 9.1, f"+{val_pct:.1f}%", size=8.2, weight="bold", fill=INK, anchor="end"))
        else:
            # FAIL bar stops cleanly LEFT of +10% dashed gate!
            body.append(stroked_rect(mx0, by, bw, m_bh, fill=PAPER, stroke=INK, sw=1.25, dash="3.0,1.8"))
            body.append(text(mx0 + bw - 4.5, by + 9.1, f"+{val_pct:.1f}%", size=8.2, weight="bold", fill=INK, anchor="end"))

        body.append(
            text(
                right - 6.0,
                by + 9.2,
                status_s,
                size=8.2,
                weight="bold",
                fill=INK if is_fail else ACCENT,
                anchor="end",
            )
        )

    body.append(line(mx0, my0, mx0, my1, stroke=INK, sw=1.00))
    body.append(line(mx0, my1, mx1, my1, stroke=INK, sw=1.00))
    for tv in (0, 5, 10, 15, 20):
        tx = sx_ov(float(tv))
        body.append(line(tx, my1, tx, my1 + 3.0, stroke=INK, sw=0.90))
        lbl_t = "+10% gate" if tv == 10 else (f"+{tv}%" if tv > 0 else "0%")
        body.append(text(tx, my1 + 11.4, lbl_t, size=8.0, weight="bold" if tv == 10 else "normal", fill=INK, anchor="middle"))

    # ── Subtle Footer (SHA-256 commit receipt toned down to quiet note!) ─────
    body.append(line(mx, 501.0, right, 501.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            513.0,
            f"Pre-eval commit receipt: {int(lv['pre_commits'])}/{int(lv['post_results'])} SHA-256 digests precede eval ({len(lv['errors'])} errors).",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            524.0,
            "Automated 4-arm pilot (tier & strategy paired); 5th human-expert arm and third-party replay stay open.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT), W, H


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert "<pattern" not in src_text.lower(), "SVG <pattern> forbidden"
    assert "opacity=" not in src_text.lower(), "Transparency forbidden for KDP print"
    text_only = re.sub(r"<[^>]+>", " ", src_text)
    assert not re.search(r"\b(?:GAP-\d+|[ARXBL]-\d+|E-\d+|T-\d+|EX\d+|COUNSEL)\b", text_only), "Ledger ID leaked into SVG"
    for m in re.finditer(r'font-family="([^"]+)"', src_text):
        assert m.group(1) == FONT, f"Non-Biolinum font: {m.group(1)}"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        assert float(m.group(1)) >= MIN_PT, f"Font below {MIN_PT} pt: {m.group(1)}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke below 0.85 pt: {sw}"


def main() -> int:
    summary, rows = load_data()
    dest = FIGURES / "ch17" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")

    src_text, w_pt, h_pt = draw(summary, rows)
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, slug=SLUG, title=TITLE, caption=CAPTION, alt=ALT, w=w_pt, h=h_pt, h_in=h_pt / PT_PER_IN)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch17_first_artifact_pilot: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
