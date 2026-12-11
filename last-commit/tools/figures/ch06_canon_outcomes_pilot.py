#!/usr/bin/env python3
"""Draw Figure 6-7: E-3 canon conformance vs. competent non-canon vs. 3-language polyglot pilot.

Chapter 6 (Section 6.11, What Would Prove This Chapter Wrong) pure-vector
two-panel empirical figure built strictly with tools/figures/theme.py from
experiments/e03_canon_outcomes/summary.json (committed at b891d33):
- Top badge: CONTROLLED PILOT (12 TASKS x 3 REPOS)
- Panel A (top): Zero-based horizontal bar chart (0% to 100%) comparing the
  three competent repository arms at the mid tier on sealed pass rate and exact
  localization rate (which matched 1:1 across all 36 cells):
  1. Canon single-lang: 12/12 (100.0%, 95% Wilson CI [75.8%, 100.0%])
  2. Non-canon competent: 9/12 (75.0%, 95% Wilson CI [46.8%, 91.1%])
  3. Polyglot 3-lang (Py+C+JS): 9/12 (75.0%, 95% Wilson CI [46.8%, 91.1%])
  Below Panel A sits a bordered accent-railed callout highlighting that 6/6
  failures (100%) were localization misses, with baseline_intact = 12/12 in all
  three arms (36/36).
- Panel B (bottom): Paired-contrast forest strip anchored on a bold vertical
  dashed 0 pp reference line plotting exact Newcombe 95% CIs and exact McNemar
  p-values honestly, showing that every 95% CI spans zero at n = 12:
  1. Canon minus Non-canon: +25.0 pp [-4.1, +53.2 pp] (3W/0L, McNemar p = 0.25)
  2. Canon minus Polyglot: +25.0 pp [-4.1, +53.2 pp] (3W/0L, McNemar p = 0.25)
  3. Non-canon minus Polyglot: 0.0 pp [-32.5, +32.5 pp] (2W/2L, McNemar p = 1.00)
- Footer note: Directional signal only (CIs span zero at n = 12); distinct from
  live production migration cohorts. See caption.

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero rasters, zero raw internal
model names, zero ledger IDs inside the artwork.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch06_canon_outcomes_pilot.py
"""

from __future__ import annotations

import json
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
MIDDOT = "\u00b7"

FIG_ID = "fig-06-7"
SLUG = "fig-06-7-canon-outcomes-pilot"
TITLE = "Canon conformance vs. competent non-canon vs. 3-language polyglot pilot"
DISPLAY_TITLE = "Canon conformance pilot"
SUBTITLE = f"Canon vs. competent non-canon vs. 3-language polyglot  {MIDDOT}  mid tier  {MIDDOT}  Dec 11, 2026"
BADGE = "CONTROLLED PILOT (12 TASKS x 3 REPOS)"

SUMMARY_PATH = ROOT / "experiments" / "e03_canon_outcomes" / "summary.json"

ARM_SPECS: tuple[tuple[str, str, str, str], ...] = (
    ("canon_single_lang", "Canon single-lang", "Typed, mapped Python", "canon"),
    ("noncanon_competent", "Non-canon competent", "Idiomatic untyped Py", "noncanon"),
    ("polyglot_3lang", "Polyglot 3-lang", "(Py+C+JS)", "polyglot"),
)

CONTRAST_SPECS: tuple[tuple[str, str, str], ...] = (
    ("canon_single_lang__minus__noncanon_competent", "Canon minus Non-canon", "canon_vs"),
    ("canon_single_lang__minus__polyglot_3lang", "Canon minus Polyglot", "canon_vs"),
    ("noncanon_competent__minus__polyglot_3lang", "Non-canon minus Polyglot", "tie"),
)

A_TICKS: tuple[int, ...] = (0, 25, 50, 75, 100)
B_X_MIN = -40.0
B_X_MAX = 60.0
B_TICKS: tuple[int, ...] = (-40, -20, 0, 20, 40, 60)

CAPTION = (
    "Figure 6-7. Controlled E-3 matched-task pilot comparing canonical single-language "
    "Python, competent non-canonical Python, and a competent 3-language polyglot "
    "repository (Python, C11, Node.js) across 12 matched unseen tasks at the mid tier "
    "on December 11, 2026: sealed pass and 1:1 localization rates with 95% Wilson "
    "intervals (Panel A) and paired pass-rate contrasts with exact Newcombe 95% "
    "intervals and exact McNemar p-values (Panel B). Directional signal only (all "
    "95% CIs span zero at n = 12); distinct from live production migration cohorts "
    "(E-3, T-01, T-02, A-11, B-05)."
)

ALT = (
    "Two-panel pure-vector empirical figure titled Canon conformance pilot with an "
    "inverted black top-right badge reading CONTROLLED PILOT (12 TASKS x 3 REPOS) "
    "and a subtitle reading Canon vs. competent non-canon vs. 3-language polyglot, "
    "mid tier, Dec 11, 2026. Panel A at the top is a zero-based horizontal bar chart "
    "running from 0 to 100 percent comparing three competent repository arms on sealed "
    "pass rate and exact localization rate, which matched 1 to 1 across all 36 cells "
    "(n equals 12 tasks per arm), with capped 95 percent Wilson confidence intervals "
    "and exact readouts on the right. Canon single-lang uses a solid teal bar at "
    "100.0 percent (12 of 12, 95 percent Wilson interval 75.8 to 100.0 percent). "
    "Non-canon competent uses a tinted bar with upward diagonal hatching at 75.0 "
    "percent (9 of 12, interval 46.8 to 91.1 percent). Polyglot 3-lang (Py+C+JS) "
    "uses a white bar with downward diagonal hatching at 75.0 percent (9 of 12, "
    "interval 46.8 to 91.1 percent). A bordered accent-railed callout box beneath "
    "Panel A highlights that 6 of 6 failures (100 percent) were localization misses "
    "with pass and localization matching 1 to 1, and that baseline tests stayed "
    "intact in 12 of 12 tasks across all 3 arms (36 of 36), with median wall time "
    "28.2 to 29.4 seconds across arms. Panel B at the bottom is a paired-contrast "
    "forest strip spanning minus 40 to plus 60 percentage points with a bold dashed "
    "vertical null line at 0 percentage points separating a diagonally hatched "
    "tinted negative region on the left from a white positive region on the right, "
    "plotting exact Newcombe 95 percent confidence intervals and exact McNemar "
    "p-values across all three pairwise contrasts. Canon minus Non-canon uses a "
    "filled teal diamond on a solid capped interval bar at plus 25.0 percentage "
    "points with interval minus 4.1 to plus 53.2 percentage points (3 wins, 0 losses, "
    "McNemar p equals 0.25). Canon minus Polyglot also uses a filled teal diamond on "
    "a solid capped interval bar at plus 25.0 percentage points with interval minus "
    "4.1 to plus 53.2 percentage points (3 wins, 0 losses, McNemar p equals 0.25). "
    "Non-canon minus Polyglot uses a hollow white black-rimmed square on a dashed "
    "capped interval bar centered directly on zero at 0.0 percentage points with "
    "interval minus 32.5 to plus 32.5 percentage points (2 wins, 2 losses, McNemar "
    "p equals 1.00). A bordered ink-railed note box below Panel B states that all "
    "three 95 percent intervals cross 0 percentage points at n equals 12, so the "
    "plus 25.0 percentage point lead for Canon is directional rather than "
    "statistically established, while Non-canon and Polyglot tie at 0.0 percentage "
    "points. An italic footer states that this is a directional signal only with "
    "confidence intervals spanning zero at n equals 12, distinct from live production "
    "migration cohorts, and refers to the caption."
)

SPEC = """# Figure 6-7: {title}

- **Figure ID:** {fig_id} (Figure 6-7)
- **Title:** {title}
- **Kind:** Two-panel empirical chart (Panel A zero-based horizontal bar chart with 95% Wilson intervals and 1:1 localization callout; Panel B aligned paired-contrast forest strip with vertical 0 pp dashed null line and exact Newcombe 95% intervals)
- **Section:** 6.11 What Would Prove This Chapter Wrong (6.11.2 The Experiment; E-3 controlled matched-task pilot)
- **Purpose:** Report the complete December 11, 2026 E-3 controlled pilot comparing a canonical single-language repository against a competent non-canonical repository and a competent 3-language polyglot repository on 12 matched unseen tasks at the mid tier, highlighting that every failure was a localization miss while displaying honest exact Newcombe 95% intervals that cross zero at n = 12.
- **Data:** Pre-registered controlled pilot `E-3` (`experiments/PREREGISTRATION.md` commit `e3902a8`, frozen 12-task x 3-arm suite commit `f744cda`, scored summary `experiments/e03_canon_outcomes/summary.json` committed at `b891d33`, per-cell records `experiments/e03_canon_outcomes/results.jsonl`, December 11, 2026; testing Theses `T-01` and `T-02` under Fieldbook Rule `EX01`; evidence items `A-11`, `B-05`). Fixed controls: identical `mid` worker tier, prompt contract, turn/time cap, and sealed hidden `pytest` oracle across 12 matched unseen tasks on three competent baseline-passing implementations of the same billing domain (`36` total runs). Per-arm outcomes (`n = 12` per arm, exact 1:1 match between sealed pass and target-file localization; `baseline_intact = 12/12` in all three arms, 36/36 overall): `canon_single_lang` 12/12 = 100.0% (95% Wilson CI `[75.8%, 100.0%]`, exact `[0.7575, 1.0]`, median wall time `28.2 s`); `noncanon_competent` 9/12 = 75.0% (95% Wilson CI `[46.8%, 91.1%]`, exact `[0.4677, 0.9111]`, median wall time `29.44 s`); `polyglot_3lang` (Python + C11 + Node.js) 9/12 = 75.0% (95% Wilson CI `[46.8%, 91.1%]`, exact `[0.4677, 0.9111]`, median wall time `29.39 s`). Failure mechanism: `6/6` failures (`100%`) across the non-canon (3) and polyglot (3) arms were target-file localization misses; `0` failures occurred once target files were localized. Paired pass-rate contrasts (`n = 12` matched pairs, exact Newcombe method-10 95% CIs and exact two-sided McNemar p-values): `Canon minus Non-canon` `+25.0 pp [-4.1, +53.2 pp]` (exact `[-0.0411, +0.5323]`, contingency `[9, 3, 0, 0]`, `3W/0L`, `p = 0.25`); `Canon minus Polyglot` `+25.0 pp [-4.1, +53.2 pp]` (exact `[-0.0411, +0.5323]`, contingency `[9, 3, 0, 0]`, `3W/0L`, `p = 0.25`); `Non-canon minus Polyglot` `0.0 pp [-32.5, +32.5 pp]` (exact `[-0.325, +0.325]`, contingency `[7, 2, 2, 1]`, `2W/2L`, `p = 1.00`). Scope: controlled matched-task public pilot at `n = 12` per arm (directional signal only; all 95% CIs cross zero); distinct from live production repository migration cohorts (`A-11`, `B-05`).
- **Elements:** Opaque white `367.2 x 476.0 pt` backdrop (`stroke="none"`); header with bold `10.8 pt` display title `Canon conformance pilot`, inverted monochrome `INK` top-right pill badge `CONTROLLED PILOT (12 TASKS x 3 REPOS)`, `8.1 pt` subtitle naming all three arms, `mid tier`, and `Dec 11, 2026`, above a `1.00 pt` ink rule. **Panel A (top):** inverted `A` badge and bold title `Sealed pass & exact localization rate (matched 1:1, n = 12/arm)`; single-row legend pairing solid teal (`Canon`), upward-hatched tint (`Non-canon`, pure-vector hatch `step = 5.4 pt, sw = 0.85 pt`), downward-hatched white (`Polyglot`, pure-vector hatch `step = 5.4 pt, sw = 0.85 pt`), and a capped `95% Wilson CI` whisker alongside right column header `Pass (95% CI)`; zero-based `0%` to `100%` horizontal bar plot (`px0 = 116.0` to `px1 = 276.0`, `160.0 pt` plot width, `0.85 pt` vertical gridlines at `25%`, `50%`, `75%`, `100%`) with two-line left arm labels, B&W-distinct bars (`14.5 pt` tall), white-haloed capped `INK` 95% Wilson CI whiskers (`1.30 pt` shaft, `1.15 pt` caps), and aligned two-line right readouts (`k/12 (rate%)` and `CI [lo%, hi%]`); bottom axis, ticks, bold axis title `Sealed pass rate = exact localization rate (%)`, and a bordered `TINT` callout box with `3.4 pt` solid `ACCENT` left bar reading `6/6 failures (100%) were localization misses: pass and localization matched 1:1.` and `Baseline intact: 12/12 in all 3 arms (36/36); median wall time 28.2 to 29.4 s.` **Panel B (bottom):** inverted `B` badge and bold title `Paired pass-rate contrasts (exact Newcombe 95% CIs, n = 12 pairs)`; single-row legend pairing filled accent diamond on solid whisker (`Canon vs. other`), hollow black-rimmed white square on dashed whisker (`Non-canon vs. Polyglot`), and dashed vertical `0 pp` null over hatched tint (`0 pp null & negative zone`); aligned zone and column headers (`Paired contrast`, `2nd ahead`, bold `0 pp`, `1st arm ahead (> 0)`, `Diff [95% CI]`); paired-contrast forest strip on exact same `160.0 pt` plot width spanning `-40` to `+60 pp` (`1.60 pt/pp`), with upward-hatched tinted negative region (`x < 0`, `step = 6.8 pt, sw = 0.85 pt`), white positive region (`x > 0`), `0.85 pt` vertical gridlines at non-zero 20 pp ticks, bold vertical dashed `0 pp` null line (`1.40 pt`, dash `4.4,2.6`), subtle dotted horizontal row guides, two-line left labels carrying contrast names and `W/L · McNemar p`, white-haloed capped Newcombe 95% CI bars crossing the `0 pp` line, B&W-distinct point markers (filled accent ink-rimmed diamonds at `+25.0 pp`; hollow white ink-rimmed square at `0.0 pp`), and two-line right readouts (`diff pp` and `[lo, hi pp]`); bottom axis with true minus signs and taller bold zero tick, bold axis title `Paired pass-rate difference (percentage points, pp)`, and a bordered `TINT` honesty note box with `3.4 pt` solid `INK` left bar explaining that all three 95% CIs cross `0 pp` at `n = 12`. Light horizontal rule and two-line italic footer complete the figure. Every label is horizontal in `Linux Biolinum O` at `>= 8.0 pt`, every non-zero stroke is `>= 0.85 pt`, and redundant fill, opposing hatch, marker shape, and dash encodings remain completely legible in monochrome KDP print.
- **The one thing to see:** In this 12-task controlled pilot, the canonical repository passed and localized 12/12 tasks versus 9/12 in both the competent non-canon and 3-language polyglot arms (with all 6 failures being localization misses and baseline tests 12/12 intact), yet exact Newcombe 95% intervals for the +25.0 pp leads cross zero ([-4.1, +53.2 pp], McNemar p = 0.25), making this a directional pilot signal rather than a statistically settled proof.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch06_canon_outcomes_pilot.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
for _nm, _txt in (("TITLE", TITLE), ("DISPLAY_TITLE", DISPLAY_TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _txt, f"Em dash found in {_nm}"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def stroked_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.90,
    rx: float = 0.0,
    dash: str = "",
) -> str:
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)


def diamond(cx: float, cy: float, r: float, fill: str, stroke: str = INK, sw: float = 1.15) -> str:
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    if stroke == "none":
        return f'<path d="{d}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return path(d, stroke=stroke, sw=sw, fill=fill)


def rich_text(
    x: float,
    y: float,
    spans: list[tuple[str, str]],
    size: float = 8.0,
    fill: str = INK,
    anchor: str = "start",
    style: str = "normal",
) -> str:
    """Emit a <text> element containing mixed regular/bold <tspan> runs in Linux Biolinum O."""
    assert size >= 8.0, f"text below 8.0 pt: {spans!r}"
    parts: list[str] = []
    for content, weight in spans:
        if weight == "bold":
            assert style == "normal", "Do not combine bold + italic in Linux Biolinum O"
            parts.append(f'<tspan font-weight="bold">{escape(content)}</tspan>')
        else:
            parts.append(escape(content))
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" font-size="{size}" '
        f'font-style="{style}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'
    )


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h).

    slope=1 runs bottom-left to top-right (/); slope=-1 runs top-left to bottom-right (\\).
    """
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.85, f"hatch stroke-width below 0.85 pt: {sw}"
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
    """Draw a compact inverted monochrome panel badge (A / B)."""
    size = 13.0
    return [
        stroked_rect(x, y, size, size, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + size / 2.0, y + 9.8, letter, size=8.5, weight="bold", fill=PAPER, anchor="middle"),
    ]


def fmt_signed_pp(val_pp: float, show_plus_zero: bool = False) -> str:
    rounded = round(val_pp, 1)
    if rounded == 0.0:
        return "+0.0" if show_plus_zero else "0.0"
    if rounded < 0.0:
        return f"{MINUS}{abs(rounded):.1f}"
    return f"+{rounded:.1f}"


def fmt_tick_pp(val: int) -> str:
    if val < 0:
        return f"{MINUS}{abs(val)}"
    if val > 0:
        return f"+{val}"
    return "0"


def load_summary() -> dict[str, Any]:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["experiment"] == "E-3", f"Unexpected experiment: {data['experiment']}"
    assert str(data["worker_tier"]).startswith("mid"), f"Unexpected worker tier: {data['worker_tier']}"
    by_arm = data["by_arm"]
    total_fail = 0
    total_loc_miss = 0
    for arm_key, _, _, _ in ARM_SPECS:
        arm = by_arm[arm_key]
        assert int(arm["n"]) == 12, f"Expected n=12 for {arm_key}"
        assert int(arm["baseline_intact_k"]) == 12, f"Expected baseline_intact_k=12 for {arm_key}"
        assert int(arm["passed_k"]) == int(arm["localized_k"]), f"Pass/localization mismatch for {arm_key}"
        total_fail += int(arm["n"]) - int(arm["passed_k"])
        total_loc_miss += int(arm["n"]) - int(arm["localized_k"])
    assert total_fail == 6 and total_loc_miss == 6, f"Expected 6/6 localization misses, got {total_loc_miss}/{total_fail}"
    contrasts = data["paired_contrasts_pass_rate"]
    for ckey, _, _ in CONTRAST_SPECS:
        assert ckey in contrasts, f"Missing contrast {ckey}"
    return data


def draw(data: dict[str, Any]) -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 476.0  # <= 545.0 pt KDP single-page height ceiling
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    # Shared horizontal plot coordinates for Panel A and Panel B (exact alignment)
    px0 = 116.0
    px1 = 276.0
    plot_w = px1 - px0  # 160.0 pt

    def sx_a(pct: float) -> float:
        return px0 + (pct / 100.0) * plot_w

    def sx_b(pp: float) -> float:
        return px0 + ((pp - B_X_MIN) / (B_X_MAX - B_X_MIN)) * plot_w

    body: list[str] = []

    # Opaque white KDP backdrop (no stroke)
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # ------------------------------------------------------------------ Header
    body.append(text(mx, 17.5, DISPLAY_TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))

    badge_w = 188.0
    badge_h = 15.6
    badge_x = right - badge_w
    badge_y = 5.4
    body.append(stroked_rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.6,
            BADGE,
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    body.append(text(mx, 31.2, SUBTITLE, size=8.1, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.8, right, 38.8, stroke=INK, sw=1.00))

    # ------------------------------------------------------------------ Panel A
    body.extend(panel_tag(mx, 45.5, "A"))
    body.append(
        text(
            mx + 17.5,
            55.3,
            "Sealed pass & exact localization rate (matched 1:1, n = 12/arm)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A legend row + right column header
    leg_a_y = 70.6
    # Swatch 1: Canon (solid accent)
    body.append(stroked_rect(mx, leg_a_y - 6.4, 10.0, 6.8, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 13.5, leg_a_y, "Canon", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Non-canon (tint + upward diagonal hatch /)
    sw2_x = mx + 48.0
    body.append(fill_rect(sw2_x, leg_a_y - 6.4, 10.0, 6.8, TINT))
    body.extend(clip_diag_hatch(sw2_x, leg_a_y - 6.4, 10.0, 6.8, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(sw2_x, leg_a_y - 6.4, 10.0, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(text(sw2_x + 13.5, leg_a_y, "Non-canon", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Polyglot (paper + downward diagonal hatch \)
    sw3_x = mx + 109.0
    body.append(fill_rect(sw3_x, leg_a_y - 6.4, 10.0, 6.8, PAPER))
    body.extend(clip_diag_hatch(sw3_x, leg_a_y - 6.4, 10.0, 6.8, step=5.0, slope=-1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(sw3_x, leg_a_y - 6.4, 10.0, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(text(sw3_x + 13.5, leg_a_y, "Polyglot", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: 95% Wilson CI whisker
    sw4_x = mx + 163.0
    wy_a = leg_a_y - 3.0
    body.append(line(sw4_x, wy_a, sw4_x + 14.0, wy_a, stroke=INK, sw=1.25))
    body.append(line(sw4_x, wy_a - 2.8, sw4_x, wy_a + 2.8, stroke=INK, sw=1.10))
    body.append(line(sw4_x + 14.0, wy_a - 2.8, sw4_x + 14.0, wy_a + 2.8, stroke=INK, sw=1.10))
    body.append(text(sw4_x + 17.5, leg_a_y, "95% Wilson CI", size=8.0, fill=INK, anchor="start"))

    body.append(text(right, leg_a_y, "Pass (95% CI)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel A plot frame & vertical gridlines
    py0_a = 78.5
    row_pitch_a = 27.5
    bar_h = 14.5
    first_cy_a = py0_a + 16.5  # 95.0
    py1_a = first_cy_a + 2 * row_pitch_a + 16.5  # 166.5

    body.append(line(px0, py0_a, px1, py0_a, stroke=GRAY_LIGHT, sw=0.85))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        if tv == 0:
            body.append(line(tx, py0_a, tx, py1_a, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    by_arm = data["by_arm"]
    wall_times: list[float] = []
    for idx, (arm_key, arm_title, arm_sub, style_kind) in enumerate(ARM_SPECS):
        arm = by_arm[arm_key]
        n_tot = int(arm["n"])
        passed = int(arm["passed_k"])
        pct = float(arm["pass_rate"]) * 100.0
        lo = float(arm["pass_ci95"][0]) * 100.0
        hi = float(arm["pass_ci95"][1]) * 100.0
        wall_times.append(float(arm["median_wall_s"]))

        cy = first_cy_a + idx * row_pitch_a
        by = cy - bar_h / 2.0
        bw = sx_a(pct) - px0

        # Two-line left arm label (aligned flush with left margin)
        body.append(
            text(
                mx + 1.0,
                cy - 1.4,
                arm_title,
                size=8.2,
                weight="bold" if style_kind == "canon" else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(
            text(
                mx + 1.0,
                cy + 9.2,
                arm_sub,
                size=8.0,
                fill=GRAY_DARK,
                anchor="start",
            )
        )

        # B&W-distinct horizontal bar starting strictly at 0%
        if style_kind == "canon":
            body.append(stroked_rect(px0, by, bw, bar_h, fill=ACCENT, stroke=INK, sw=0.95))
        elif style_kind == "noncanon":
            body.append(fill_rect(px0, by, bw, bar_h, TINT))
            body.extend(clip_diag_hatch(px0, by, bw, bar_h, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0, by, bw, bar_h, fill="none", stroke=INK, sw=0.90))
        else:
            body.append(fill_rect(px0, by, bw, bar_h, PAPER))
            body.extend(clip_diag_hatch(px0, by, bw, bar_h, step=5.4, slope=-1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0, by, bw, bar_h, fill="none", stroke=INK, sw=0.90))

        # Capped 95% Wilson CI whisker with crisp white halo
        x_lo = sx_a(lo)
        x_hi = sx_a(hi)
        cap_half = 3.6
        halo_hi = min(x_hi, px1 - 0.7)
        body.append(line(x_lo, cy, halo_hi, cy, stroke=PAPER, sw=2.90))
        body.append(line(x_lo, cy - cap_half - 0.6, x_lo, cy + cap_half + 0.6, stroke=PAPER, sw=2.50))
        if x_hi < px1 - 0.5:
            body.append(line(x_hi, cy - cap_half - 0.6, x_hi, cy + cap_half + 0.6, stroke=PAPER, sw=2.50))
        body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.35))
        body.append(line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.15))
        body.append(line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.15))

        # Two-line right readout: exact k/12 (%) and [lo%, hi%]
        body.append(
            text(
                right,
                cy - 1.4,
                f"{passed}/{n_tot} ({pct:.1f}%)",
                size=8.2,
                weight="bold" if style_kind == "canon" else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                cy + 9.2,
                f"CI [{lo:.1f}%, {hi:.1f}%]",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel A bottom x-axis, ticks, and axis title
    body.append(line(px0, py1_a, px1, py1_a, stroke=INK, sw=1.05))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.8, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.6, f"{tv}%", size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_a + 23.8,
            "Sealed pass rate = exact localization rate (%)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel A callout box: 6/6 failures were localization misses + baseline_intact = 12/12
    cb_a_y = 198.0
    cb_a_h = 29.5
    body.append(stroked_rect(mx, cb_a_y, content_w, cb_a_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_a_y, 3.4, cb_a_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            cb_a_y + 11.8,
            [
                ("6/6 failures (100%) were localization misses:", "bold"),
                (" pass and localization matched 1:1.", "normal"),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_a_y + 23.6,
            [
                ("Baseline intact: 12/12 in all 3 arms (36/36)", "bold"),
                (f"; median wall time {min(wall_times):.1f} to {max(wall_times):.1f} s.", "normal"),
            ],
            size=8.0,
        )
    )

    # ------------------------------------------------------------------ Panel B
    body.extend(panel_tag(mx, 238.5, "B"))
    body.append(
        text(
            mx + 17.5,
            248.3,
            "Paired pass-rate contrasts (exact Newcombe 95% CIs, n = 12 pairs)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel B legend row
    leg_b_y = 263.8
    # Swatch 1: filled accent diamond on solid bar
    body.append(line(mx, leg_b_y - 3.0, mx + 14.0, leg_b_y - 3.0, stroke=INK, sw=1.40))
    body.append(diamond(mx + 7.0, leg_b_y - 3.0, 3.6, fill=ACCENT, stroke=INK, sw=1.00))
    body.append(text(mx + 17.5, leg_b_y, "Canon vs. other", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: hollow white square on dashed bar
    sb2_x = mx + 92.0
    body.append(line(sb2_x, leg_b_y - 3.0, sb2_x + 15.0, leg_b_y - 3.0, stroke=INK, sw=1.35, dash="3.2,2.0"))
    body.append(stroked_rect(sb2_x + 4.3, leg_b_y - 6.2, 6.4, 6.4, fill=PAPER, stroke=INK, sw=1.20))
    body.append(text(sb2_x + 18.5, leg_b_y, "Non-canon vs. Polyglot", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: dashed 0 pp null line + hatched negative zone
    sb3_x = mx + 206.0
    body.append(fill_rect(sb3_x, leg_b_y - 7.0, 14.0, 8.2, TINT))
    body.extend(clip_diag_hatch(sb3_x, leg_b_y - 7.0, 14.0, 8.2, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(sb3_x + 7.0, leg_b_y - 7.2, sb3_x + 7.0, leg_b_y + 1.4, stroke=INK, sw=1.25, dash="3.0,2.0"))
    body.append(text(sb3_x + 18.0, leg_b_y, "0 pp null & negative zone", size=8.0, fill=INK, anchor="start"))

    # Panel B column & zone headers
    x_zero = sx_b(0.0)  # 180.0
    hdr_b_y = 280.2
    body.append(text(mx + 1.0, hdr_b_y, "Paired contrast", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(px0 + 1.5, hdr_b_y, "2nd ahead", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(x_zero, hdr_b_y, "0 pp", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(px1 - 1.5, hdr_b_y, "1st arm ahead (> 0)", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(right, hdr_b_y, "Diff [95% CI]", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel B plot frame
    py0_b = 286.0
    row_pitch_b = 28.5
    first_cy_b = py0_b + 16.5  # 302.5
    py1_b = first_cy_b + 2 * row_pitch_b + 16.5  # 376.0

    # Negative half-plane (x < 0): subtle tint + upward diagonal vector hatch
    body.append(fill_rect(px0, py0_b, x_zero - px0, py1_b - py0_b, TINT))
    body.extend(clip_diag_hatch(px0, py0_b, x_zero - px0, py1_b - py0_b, step=6.8, slope=1, stroke=GRAY_LIGHT, sw=0.85))

    # Top frame hairline + vertical gridlines
    body.append(line(px0, py0_b, px1, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px0, py0_b, px0, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px1, py0_b, px1, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in B_TICKS:
        if tv in (int(B_X_MIN), 0, int(B_X_MAX)):
            continue
        tx = sx_b(float(tv))
        body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))

    # Bold vertical dashed 0 pp reference line
    body.append(line(x_zero, py0_b - 2.0, x_zero, py1_b, stroke=PAPER, sw=2.60))
    body.append(line(x_zero, py0_b - 2.0, x_zero, py1_b, stroke=INK, sw=1.40, dash="4.4,2.6"))

    contrasts = data["paired_contrasts_pass_rate"]
    for idx, (ckey, clabel, ckind) in enumerate(CONTRAST_SPECS):
        item = contrasts[ckey]
        _, wins, losses, _ = (int(v) for v in item["table_abcd"])
        diff_pp = float(item["diff"]) * 100.0
        lo_pp = float(item["newcombe_ci95"][0]) * 100.0
        hi_pp = float(item["newcombe_ci95"][1]) * 100.0
        p_val = float(item["mcnemar_p"])

        cy = first_cy_b + idx * row_pitch_b

        # Subtle horizontal row guide
        body.append(line(px0, cy, px1, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.6,2.8"))

        # Two-line left contrast label + discordant W/L & McNemar p
        body.append(
            text(
                mx + 1.0,
                cy - 1.4,
                clabel,
                size=8.1,
                weight="bold" if ckind == "canon_vs" else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(
            text(
                mx + 1.0,
                cy + 9.2,
                f"{wins}W/{losses}L {MIDDOT} McNemar p = {p_val:.2f}",
                size=8.0,
                fill=GRAY_DARK,
                anchor="start",
            )
        )

        # Horizontal exact Newcombe 95% CI whisker with crisp white halo
        x_lo = sx_b(lo_pp)
        x_hi = sx_b(hi_pp)
        x_pt = sx_b(diff_pp)
        cap_half = 3.8

        body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=3.10))
        body.append(line(x_lo, cy - cap_half - 0.6, x_lo, cy + cap_half + 0.6, stroke=PAPER, sw=2.60))
        body.append(line(x_hi, cy - cap_half - 0.6, x_hi, cy + cap_half + 0.6, stroke=PAPER, sw=2.60))

        if ckind == "canon_vs":
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.60))
        else:
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.45, dash="4.0,2.2"))
        body.append(line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.25))
        body.append(line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.25))

        # B&W-distinct point estimate marker with white halo
        if ckind == "canon_vs":
            body.append(diamond(x_pt, cy, 5.8, fill=PAPER, stroke="none"))
            body.append(diamond(x_pt, cy, 4.6, fill=ACCENT, stroke=INK, sw=1.15))
        else:
            ms = 7.4
            body.append(fill_rect(x_pt - ms / 2.0 - 1.0, cy - ms / 2.0 - 1.0, ms + 2.0, ms + 2.0, PAPER))
            body.append(stroked_rect(x_pt - ms / 2.0, cy - ms / 2.0, ms, ms, fill=PAPER, stroke=INK, sw=1.35))

        # Two-line right readout: exact point diff and Newcombe 95% CI
        body.append(
            text(
                right,
                cy - 1.4,
                f"{fmt_signed_pp(diff_pp)} pp",
                size=8.2,
                weight="bold" if ckind == "canon_vs" else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                cy + 9.2,
                f"[{fmt_signed_pp(lo_pp)}, {fmt_signed_pp(hi_pp)} pp]",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel B bottom x-axis, ticks, and axis title
    body.append(line(px0, py1_b, px1, py1_b, stroke=INK, sw=1.05))
    for tv in B_TICKS:
        tx = sx_b(float(tv))
        tick_h = 5.0 if tv == 0 else 3.8
        tick_sw = 1.25 if tv == 0 else 0.90
        body.append(line(tx, py1_b, tx, py1_b + tick_h, stroke=INK, sw=tick_sw))
        body.append(
            text(
                tx,
                py1_b + 13.0,
                fmt_tick_pp(tv),
                size=8.0,
                weight="bold" if tv == 0 else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_b + 24.4,
            "Paired pass-rate difference (percentage points, pp)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel B honesty callout box: all three CIs cross 0 pp at n = 12
    cb_b_y = 408.0
    cb_b_h = 29.5
    body.append(stroked_rect(mx, cb_b_y, content_w, cb_b_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_b_y, 3.4, cb_b_h, INK))
    body.append(
        rich_text(
            mx + 8.5,
            cb_b_y + 11.8,
            [
                ("All three 95% CIs cross 0 pp at n = 12:", "bold"),
                (" Canon leads +25.0 pp (3W/0L, p = 0.25),", "normal"),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_b_y + 23.6,
            [
                (
                    "not yet statistically established; Non-canon and Polyglot tie at 0.0 pp (2W/2L).",
                    "normal",
                ),
            ],
            size=8.0,
        )
    )

    # ------------------------------------------------------------------ Footer
    body.append(line(mx, 445.5, right, 445.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            457.5,
            "Directional signal only (CIs span zero at n = 12); distinct from live production",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            468.5,
            "migration cohorts. See caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert not re.search(
        r"\b(?:GAP-\d+|[ARXBL]-\d+|E-\d+|T-\d+|EX\d+|COUNSEL)\b",
        src_text,
    ), "Ledger or experiment ID leaked into source SVG"
    for m in re.finditer(r'font-family="([^"]+)"', src_text):
        assert m.group(1) == FONT, f"Non-Biolinum font found: {m.group(1)}"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= 8.0, f"Font size below 8.0 pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    data = load_summary()
    dest = FIGURES / "ch06" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw(data)
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch06_canon_outcomes_pilot: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
