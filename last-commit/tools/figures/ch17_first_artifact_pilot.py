#!/usr/bin/env python3
"""Draw Figure 17-6: Four-arm cryptographic first-artifact test pilot (E-7).

Chapter 17 (Section 17.6, The First-Artifact Test) pure-vector two-panel
empirical figure built strictly with tools/figures/theme.py from verified
experiment outputs in experiments/e07_first_artifact/summary.json and
experiments/e07_first_artifact/results.jsonl (verified against
commit_ledger.jsonl):

- Top badge: SHA-256 LOCKED PILOT (48 EVALS)
- Panel A (top): Zero-based horizontal bar chart (0% to 100%) showing Joint
  Pass Rate (Delivery AND AST Novelty >= 0.25 AND Held-Out Utility >= +10% on
  the exact same pre-committed bytes) with capped 95% Wilson CI whiskers and
  aligned right-hand readouts (joint k/12, 95% CI, mean margin %, median AST
  distance):
  1. Single-shot (frontier, 1x): 12/12 (100.0%, CI [75.8%, 100.0%]), +65.4%, AST 0.955
  2. Best-of-4 (mid, 4x): 12/12 (100.0%, CI [75.8%, 100.0%]), +66.4%, AST 0.951
  3. Iterative loop (mid, 4 turns): 11/12 (91.7%, CI [64.6%, 98.5%]), +65.4%, AST 0.951
  4. Catalog retrieval (base): 0/12 (0.0%, CI [0.0%, 24.3%]), +0.0%, AST 0.000
     (12/12 delivered, 0/12 novel)
  Includes a compact callout highlighting E7-10 (stream watermark) where the
  iterative loop overfit visible dev and dropped held-out margin from +17.5%
  to +9.3% (FAIL < +10%).
- Panel B (bottom): Paired Held-Out Utility Margin Difference forest strip
  (5,000-resample paired bootstrap 95% CIs, vertical dashed 0 pp null line,
  with an embedded linear zoom inset from -4 to +4 pp so near-zero contrasts
  crossing 0 pp remain crisply legible alongside the +65.4 pp catalog contrast):
  - Single-shot minus Catalog: +65.4 pp [+48.5, +81.3 pp] (12/12 vs 0/12, McNemar p = 0.0005)
  - Single-shot minus Best-of-4: -1.06 pp [-2.81, +0.07 pp] (CI crosses 0; 4x budget yields +1.1 pp)
  - Single-shot minus Iter-4: -0.07 pp [-2.42, +2.24 pp] (CI crosses 0; 1/12 dev overfitting loss)
  Includes a bordered cryptographic receipt strip verifying 48/48 pre-eval
  SHA-256 commits precede eval (0 errors) while noting that the 5th
  human-expert arm and independent third-party replay stay open.
- Footer note: 12 unseen Python algorithmic families; automated 4-arm pilot
  only (human-expert arm stays pending). See caption.

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero rasters, zero raw internal
model codes, zero ledger IDs inside the SVG artwork.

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

TITLE = "Four-arm cryptographic first-artifact test pilot across 12 unseen algorithmic families"
DISPLAY_TITLE = "First-artifact test pilot"
BADGE = "SHA-256 LOCKED PILOT (48 EVALS)"
SUBTITLE = f"12 unseen algorithmic families {TIMES} 4 arms (48 SHA-256 evals)  {MIDDOT}  Dec 11, 2026"

ARM_SPECS: tuple[tuple[str, str, str, str], ...] = (
    ("single_shot", "Single-shot", "frontier, 1x", "single"),
    ("best_of_4", "Best-of-4", "mid, 4x", "best4"),
    ("iterative_loop_4", "Iterative loop", "mid, 4 turns", "iter4"),
    ("catalog_retrieval", "Catalog retrieval", "base catalog", "catalog"),
)

CONTRAST_SPECS: tuple[tuple[str, str, str, int], ...] = (
    ("single_shot__minus__catalog_retrieval", "Single-shot minus Catalog", "catalog", 1),
    ("single_shot__minus__best_of_4", "Single-shot minus Best-of-4", "best4", 2),
    ("single_shot__minus__iterative_loop_4", "Single-shot minus Iter-4", "iter4", 2),
)

A_TICKS: tuple[int, ...] = (0, 25, 50, 75, 100)
B_X_MIN = -10.0
B_X_MAX = 90.0
B_TICKS: tuple[int, ...] = (-10, 0, 20, 40, 60, 80)
Z_X_MIN = -4.0
Z_X_MAX = 4.0
Z_TICKS: tuple[int, ...] = (-4, -2, 0, 2, 4)

CAPTION = (
    "Figure 17-6. Four-arm cryptographic E-7 first-artifact pilot across 12 unseen "
    "Python algorithmic families (48 SHA-256 pre-committed evaluations, December 11, "
    "2026), showing joint pass rates (delivery, AST novelty >= 0.25, and held-out "
    "utility >= +10% on the exact same committed bytes) with 95% Wilson intervals "
    "(Panel A) and paired held-out utility margin differences with 5,000-resample "
    "bootstrap 95% intervals and a -4 to +4 pp zoom inset (Panel B); automated "
    "4-arm pilot only, with the 5th human-expert arm and independent third-party "
    "replay remaining open (E-7, [A-07], [A-08], [B-10], [B-13])."
)

# Strictly zero double quotes, zero curly braces, zero em dashes, zero raw internal model codes.
ALT = (
    "Two-panel pure-vector empirical figure titled First-artifact test pilot with an "
    "inverted black top-right badge reading SHA-256 LOCKED PILOT (48 EVALS) and a "
    "subtitle stating 12 unseen algorithmic families times 4 arms (48 SHA-256 evals), "
    "Dec 11, 2026. Panel A at the top is a zero-based horizontal bar chart from 0 to "
    "100 percent plotting joint pass rate (delivery, AST novelty at least 0.25, and "
    "held-out utility at least plus 10 percent on the exact same pre-committed bytes) "
    "with capped 95 percent Wilson confidence interval whiskers directly beneath each "
    "bar and aligned two-line right readouts giving joint pass count, 95 percent "
    "interval, mean held-out utility margin, and median AST distance. Single-shot "
    "(frontier, 1x) has a solid teal bar at 100.0 percent (12 of 12, interval 75.8 "
    "to 100.0 percent, mean margin plus 65.4 percent, AST 0.955). Best-of-4 (mid, 4x) "
    "has a tinted upward-hatched bar at 100.0 percent (12 of 12, interval 75.8 to "
    "100.0 percent, mean margin plus 66.4 percent, AST 0.951). Iterative loop (mid, "
    "4 turns) has a white downward-hatched bar at 91.7 percent (11 of 12, interval "
    "64.6 to 98.5 percent, mean margin plus 65.4 percent, AST 0.951). Catalog "
    "retrieval (base catalog) sits at 0.0 percent with a hollow zero-anchor circle "
    "(0 of 12 joint, interval 0.0 to 24.3 percent, mean margin plus 0.0 percent, "
    "AST 0.000, annotated inline as 12 of 12 delivered and 0 of 12 novel). A "
    "bordered accent-railed callout box beneath Panel A highlights E7-10 (stream "
    "watermark), where the iterative loop overfit visible dev and dropped held-out "
    "margin from plus 17.5 percent to plus 9.3 percent (FAIL below plus 10 percent). "
    "Panel B at the bottom is a paired held-out utility margin difference forest "
    "strip on a linear axis from minus 10 to plus 90 percentage points with a bold "
    "dashed vertical 0 pp null line separating a tinted hatched negative zone on the "
    "left from the positive region on the right, paired with a framed zoom inset "
    "spanning minus 4 to plus 4 percentage points in the open lower-right plot area "
    "linked by dotted leaders to the near-zero bracket. Single-shot minus Catalog "
    "plots a filled teal diamond on a solid capped whisker at plus 65.4 pp with "
    "bootstrap interval plus 48.5 to plus 81.3 pp (12 of 12 versus 0 of 12, McNemar "
    "p equals 0.0005). Single-shot minus Best-of-4 plots a hollow white square on a "
    "solid whisker at minus 1.06 pp with interval minus 2.81 to plus 0.07 pp, "
    "visibly crossing zero inside the zoom inset (4x budget yields plus 1.1 pp). "
    "Single-shot minus Iter-4 plots a hollow white circle on a dashed whisker at "
    "minus 0.07 pp with interval minus 2.42 to plus 2.24 pp, straddling zero inside "
    "the zoom inset (1 of 12 dev overfitting loss). Below Panel B sits a bordered "
    "cryptographic receipt strip carrying a padlock icon and stating that the ledger "
    "is verified with 48 of 48 pre-eval SHA-256 commits preceding evaluation (0 "
    "errors) while the 5th human-expert arm and third-party replay stay open. An "
    "italic footer notes 12 unseen Python algorithmic families, automated 4-arm "
    "pilot only (human-expert arm stays pending), and refers to the caption."
)

SPEC = """# Figure 17-6: {title}

- **Figure ID:** {fig_id} (`figures/ch17/{slug}.svg`)
- **Title:** {title}
- **Kind:** Two-panel empirical chart (Panel A zero-based horizontal bar chart with capped 95% Wilson confidence interval whiskers, tabular summary readouts, and dev-overfitting callout; Panel B paired-contrast forest strip on a linear percentage-point axis with a vertical dashed `0 pp` null line, an embedded `-4` to `+4 pp` zoom inset, and a bordered cryptographic ledger receipt strip)
- **Section:** 17.6 The First-Artifact Test (`17.6.2`–`17.6.4`, `s06-the-first-artifact-test.md`; empirical pilot companion to protocol diagram Figure 17-4 and arm matrix Table 17-1; cross-referenced in Chapter 16 and Appendix C)
- **Purpose:** Report the complete December 11, 2026 automated 4-arm E-7 cryptographic first-artifact pilot across 12 unseen Python algorithmic families (48 SHA-256-locked evaluations), comparing single-shot zero-feedback generation against closed-catalog retrieval, best-of-4 sampling, and 4-turn iterative refinement on joint pass rate and paired held-out utility margin while surfacing visible-dev overfitting on `E7-10` and preserving the open 5th human-expert arm and independent replay gates.
- **Data:** Pre-registered study `E-7` (`experiments/PREREGISTRATION.md`, preregistration lock commit `e3902a8`, frozen 12-family algorithmic suite commit `94cb502`, live 4-arm results committed at `ea5f086` on December 11, 2026: `experiments/e07_first_artifact/summary.json`, `results.jsonl`, and `commit_ledger.jsonl`; paired with evidence/gate items `[A-07]`, `[A-08]`, `[B-10]`, `[B-13]`). Cryptographic forbidden-feedback barrier verified (`ledger_verification.ok = true`, `48/48` `pre_eval_commit` SHA-256 digests strictly precede `48/48` `post_eval_result` rows, `0` errors). All three gates are evaluated on the exact same committed Python source bytes: Delivery (valid execution on 8 held-out instances per family), Constructive Novelty (normalized AST distance `>= 0.25` from every recipe in the frozen 12-recipe baseline catalog), and Held-Out Utility (utility margin `>= +10.0%` over baseline on unseen held-out instances). Per-arm outcomes (`n = 12` unseen Python algorithmic families per arm, exact 95% Wilson CIs, half-up display rounding; execution tiers verified directly from `commit_ledger.jsonl`): `single_shot` (`frontier`, 1x, zero feedback) `12/12` delivered, `12/12` novel, `12/12` utility, `12/12` joint = `100.0%` (95% CI `[75.8%, 100.0%]`, exact `[0.7575, 1.0]`), mean held-out margin `+65.37%` (`+65.4%`), median AST distance `0.9545` (`0.955`); `best_of_4` (`mid`, `k = 4` independent samples, static pre-screen, zero evaluator feedback) `12/12` delivered, `12/12` novel, `12/12` utility, `12/12` joint = `100.0%` (95% CI `[75.8%, 100.0%]`), mean margin `+66.43%` (`+66.4%`), median AST distance `0.9505` (`0.951`); `iterative_loop_4` (`mid`, 4 turns with visible dev-split score feedback) `12/12` delivered, `12/12` novel, `11/12` utility, `11/12` joint = `91.7%` (95% CI `[64.6%, 98.5%]`, exact `[0.6461, 0.9851]`), mean margin `+65.44%` (`+65.4%`), median AST distance `0.9509` (`0.951`); `catalog_retrieval` (`base` frozen 12-recipe catalog) `12/12` delivered, `0/12` novel, `0/12` utility, `0/12` joint = `0.0%` (95% CI `[0.0%, 24.3%]`, exact `[0.0, 0.2425]`), mean margin `+0.0%`, median AST distance `0.000`. Disconfirming overfitting case (`E7-10`, out-of-order stream watermark windowing): `single_shot` achieved `+17.46%` (`+17.5%`, PASS) and `best_of_4` achieved `+16.69%` (`+16.7%`, PASS), whereas `iterative_loop_4` climbed to `+30.6%` on visible dev (`best_train_margin_pct`) but dropped to `+9.25%` (`+9.3%`, FAIL `< +10%`) on held-out instances. Paired held-out utility margin contrasts (`n = 12` pairs, 5,000-resample paired bootstrap 95% CIs, seed `20261211`, plus exact two-sided McNemar p-values on joint pass): `Single-shot minus Catalog` `+65.37 pp [+48.45, +81.32 pp]` (`+65.4 pp [+48.5, +81.3 pp]`, joint `12/12` vs `0/12`, Newcombe `[+65.7, +100.0 pp]`, McNemar `p = 0.0005`); `Single-shot minus Best-of-4` `-1.06 pp [-2.81, +0.07 pp]` (joint `12/12` vs `12/12`, `p = 1.00`, CI crosses `0`); `Single-shot minus Iter-4` `-0.07 pp [-2.42, +2.24 pp]` (joint `12/12` vs `11/12`, `p = 1.00`, CI crosses `0`). Scope boundary: automated 4-arm Python pilot only; the 5th human-expert arm and independent third-party replay remain open (`[A-07]`, `[A-08]`, `[B-10]`, `[B-13]`).
- **Elements:** Opaque white `{w:.1f} x {h:.1f} pt` (`5.10 x {h_in:.2f} in`) backdrop (`stroke="none"`). **Header:** bold `10.8 pt` display title `First-artifact test pilot`, top-right inverted monochrome `INK` badge `SHA-256 LOCKED PILOT (48 EVALS)`, `8.0 pt` gray subtitle `12 unseen algorithmic families x 4 arms (48 SHA-256 evals) · Dec 11, 2026`, and a `1.00 pt` full-width `INK` rule. **Panel A (top):** inverted `A` badge and bold `8.5 pt` title `Joint pass rate (Delivery & AST >= 0.25 & Held-out utility >= +10%)`; single-row legend pairing solid `ACCENT` (`Single-shot`), upward-hatched `TINT` (`Best-of-4`, pure-vector `step = 5.0 pt, sw = 0.85 pt`), downward-hatched `PAPER` (`Iter-4`, `step = 5.0 pt, sw = 0.85 pt`), and a capped `95% Wilson CI` whisker beside right header `Joint [95% CI] / Margin & AST`; zero-based `0%` to `100%` horizontal bar plot (`px0 = 76.0` to `px1 = 256.0`, `180.0 pt` plot width, `0.85 pt` vertical gridlines at `25%`, `50%`, `75%`, `100%`) with two-line left arm labels naming arm and ledger-verified tier/budget, B&W-distinct `12.0 pt` bars (`Single-shot` solid `ACCENT` with bold white `12/12 (100.0%)`, `Best-of-4` upward-hatched `TINT` with white knockout `12/12 (100.0%)`, `Iterative loop` downward-hatched `PAPER` with white knockout `11/12 (91.7%)`, and `Catalog retrieval` `0.0%` hollow anchor marker with white-backed inline note `0/12 (0.0%) · 12/12 deliv., 0/12 novel`), capped white-haloed `INK` 95% Wilson CI whiskers with aligned point dots placed cleanly beneath each bar for unobstructed monochrome contrast, and two-line right-aligned summary readouts (`k/12 · CI [lo%, hi%]` and `Margin +x.x% · AST 0.xxx`); bottom axis with percentage ticks, bold axis title `Joint pass rate on same pre-committed bytes (%)`, and an accent-railed bordered `TINT` callout box highlighting the `E7-10` stream-watermark visible-dev overfitting loss (`+17.5%` to `+9.3%`, `FAIL < +10%`). **Panel B (bottom):** light horizontal divider, inverted `B` badge, and bold `8.5 pt` title `Paired held-out utility margin difference (bootstrap 95% CIs, n = 12)`; single-row four-item monochrome legend decoding filled accent diamond on solid bar (`vs. Catalog (McNemar p = 0.0005)`), hollow square on solid bar (`vs. Best-of-4`), hollow circle on dashed bar (`vs. Iter-4`), and dashed `0 pp` line over hatched tint (`0 pp null & neg.`); aligned column and zone headers (`Paired contrast`, `0 pp`, `Single-shot ahead (> 0)`, `Diff [95% CI]`); linear `-10` to `+90 pp` forest strip (`px0 = 114.0` to `px1 = 294.0`, `180.0 pt` plot width, `1.80 pt/pp`) with upward-hatched tinted negative half-plane (`x < 0`, `step = 6.4 pt, sw = 0.85 pt`), vertical gridlines at non-zero ticks, bold white-haloed dashed `0 pp` null line (`1.40 pt`, dash `4.4,2.6`), dotted horizontal row guides, two-line left labels with contrast names and McNemar/overfitting diagnostics, two-line right exact point and bootstrap 95% CI readouts, true-scale markers/whiskers on all three rows, and a dotted `[-4, +4 pp]` source bracket linked by dotted leaders to an opaque white bordered zoom inset (`-4` to `+4 pp`, `12.13 pt/pp`, ticks at `-4, -2, 0, +2, +4`) nestled cleanly in the empty lower-right plot region showing both near-zero intervals crossing the dashed `0 pp` null line; bottom axis with true minus sign on `-10`, bold taller `0` tick, bold axis title `Paired held-out utility margin difference (percentage points, pp)`, and a heavy-bordered `TINT` cryptographic receipt strip with ink left bar and pure-vector padlock glyph stating `Ledger verified: 48/48 pre-eval SHA-256 commits precede eval (0 errors).` and `5th human-expert arm and third-party replay stay open.` Light divider and two-line italic footer complete the figure. Every text element uses horizontal `Linux Biolinum O` at `>= 8.0 pt`, every non-zero stroke is `>= 0.85 pt`, and fill, opposing hatch, dash, and marker encodings remain unambiguous in monochrome KDP print.
- **The one thing to see:** Zero-feedback single-shot generation cleared 12/12 unseen algorithmic families behind the SHA-256 barrier (+65.4 pp over closed-catalog retrieval, p = 0.0005), matched 4x sampling and 4-turn iteration within ~1 pp (both 95% CIs cross 0 pp), and avoided the visible-dev overfitting that caused the iterative loop to fail held-out utility on E7-10 (+17.5% vs +9.3%).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch17_first_artifact_pilot.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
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
    if val < 0:
        return f"{MINUS}{abs(val)}%"
    return f"+{val}%"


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


def circle(cx: float, cy: float, r: float, fill: str = PAPER, stroke: str = INK, sw: float = 1.15) -> str:
    if stroke == "none":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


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
    """Emit a <text> element with mixed regular/bold <tspan> runs in Linux Biolinum O."""
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {spans!r}"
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


def draw_whisker(
    x_lo: float,
    x_pt: float,
    x_hi: float,
    cy: float,
    cap_half: float = 2.6,
    show_dot: bool = True,
) -> list[str]:
    """Draw a crisp white-haloed capped 95% Wilson CI whisker with optional aligned point dot."""
    out: list[str] = [
        line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.60),
        line(x_lo, cy - cap_half - 0.5, x_lo, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_hi, cy - cap_half - 0.5, x_hi, cy + cap_half + 0.5, stroke=PAPER, sw=2.30),
        line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.20),
        line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.10),
        line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.10),
    ]
    if show_dot:
        out.append(circle(x_pt, cy, 2.9, fill=PAPER, stroke="none"))
        out.append(circle(x_pt, cy, 2.1, fill=INK, stroke="none"))
    return out


def draw_padlock(cx: float, cy: float) -> list[str]:
    """Draw a clean pure-vector cryptographic padlock icon centered around (cx, cy)."""
    body_w = 8.4
    body_h = 6.6
    bx = cx - body_w / 2.0
    by = cy - 0.6
    shackle_d = (
        f"M{cx - 2.4:.2f},{by:.2f} "
        f"L{cx - 2.4:.2f},{by - 2.2:.2f} "
        f"A2.40,2.40 0 0 1 {cx + 2.4:.2f},{by - 2.2:.2f} "
        f"L{cx + 2.4:.2f},{by:.2f}"
    )
    return [
        path(shackle_d, stroke=INK, sw=1.15, fill="none"),
        stroked_rect(bx, by, body_w, body_h, fill=INK, stroke=INK, sw=0.85, rx=1.0),
        circle(cx, by + 2.6, 1.05, fill=PAPER, stroke="none"),
        line(cx, by + 3.1, cx, by + 5.1, stroke=PAPER, sw=0.95),
    ]


def load_data() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    rows = [json.loads(ln) for ln in RESULTS_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()]

    assert summary["experiment"] == "E-7", f"Unexpected experiment: {summary['experiment']}"
    assert summary["n_families"] == 12, f"Expected 12 families, got {summary['n_families']}"
    assert summary["total_committed_evaluations"] == 48, "Expected 48 committed evaluations"
    assert len(rows) == 48, f"Expected 48 rows in results.jsonl, got {len(rows)}"

    lv = summary["ledger_verification"]
    assert lv["ok"] is True and lv["pre_commits"] == 48 and lv["post_results"] == 48 and lv["errors"] == []

    by_arm = summary["by_arm"]
    assert by_arm["single_shot"]["joint_k"] == 12
    assert by_arm["best_of_4"]["joint_k"] == 12
    assert by_arm["iterative_loop_4"]["joint_k"] == 11
    assert by_arm["catalog_retrieval"]["joint_k"] == 0
    assert by_arm["catalog_retrieval"]["delivered_k"] == 12
    assert by_arm["catalog_retrieval"]["novel_k"] == 0

    # Verify E7-10 stream-watermark dev-overfitting case directly from results.jsonl
    e7_10 = {r["arm"]: r for r in rows if r["family_id"] == "E7-10"}
    assert e7_10["single_shot"]["joint_pass"] is True
    assert e7_10["iterative_loop_4"]["joint_pass"] is False
    assert round_half_up(float(e7_10["single_shot"]["utility_margin_pct"]), 1) == Decimal("17.5")
    assert round_half_up(float(e7_10["iterative_loop_4"]["utility_margin_pct"]), 1) == Decimal("9.3")

    # Cross-verify execution tiers directly from commit_ledger.jsonl if present
    if LEDGER_PATH.is_file():
        arm_tiers: dict[str, set[str]] = {}
        for ln in LEDGER_PATH.read_text(encoding="utf-8").splitlines():
            rec = json.loads(ln)
            if rec.get("event") == "pre_eval_commit":
                arm_tiers.setdefault(rec["arm"], set()).add(str(rec["metadata"].get("tier")))
        assert arm_tiers["single_shot"] == {"frontier"}
        assert arm_tiers["best_of_4"] == {"mid"}
        assert arm_tiers["iterative_loop_4"] == {"mid"}
        assert arm_tiers["catalog_retrieval"] == {"catalog"}

    return summary, rows


def draw(summary: dict[str, Any], rows: list[dict[str, Any]]) -> tuple[str, float, float]:
    W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
    H = 510.0  # 7.08 in (<= 545.0 pt KDP single-page budget)
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    # Panel A horizontal plot coordinates (0% to 100%)
    px0_a = 76.0
    px1_a = 256.0
    plot_w_a = px1_a - px0_a  # 180.0 pt (1.80 pt per 1%)

    def sx_a(pct: float) -> float:
        return px0_a + (pct / 100.0) * plot_w_a

    # Panel B horizontal plot coordinates (-10 to +90 pp, matching 180.0 pt plot width)
    px0_b = 114.0
    px1_b = 294.0
    plot_w_b = px1_b - px0_b  # 180.0 pt (1.80 pt per 1 pp)

    def sx_b(pp: float) -> float:
        return px0_b + ((pp - B_X_MIN) / (B_X_MAX - B_X_MIN)) * plot_w_b

    # Panel B zoom inset horizontal coordinates (-4 to +4 pp), cleanly right of +20 gridline (168.0)
    ins_x = 172.0
    ins_w = 119.0  # 172.0 -> 291.0 (cleanly inside right frame px1_b = 294.0)
    ins_px0 = ins_x + 11.0  # 183.0 (-4 pp)
    ins_px1 = ins_x + ins_w - 11.0  # 280.0 (+4 pp)
    ins_plot_w = ins_px1 - ins_px0  # 97.0 pt (12.125 pt per 1 pp)

    def sx_z(pp: float) -> float:
        return ins_px0 + ((pp - Z_X_MIN) / (Z_X_MAX - Z_X_MIN)) * ins_plot_w

    by_arm = summary["by_arm"]
    contrasts = summary["paired_contrasts"]
    lv = summary["ledger_verification"]
    e7_10 = {r["arm"]: r for r in rows if r["family_id"] == "E7-10"}
    e7_10_ss_s = signed_pct_1dp(float(e7_10["single_shot"]["utility_margin_pct"]))
    e7_10_it_s = signed_pct_1dp(float(e7_10["iterative_loop_4"]["utility_margin_pct"]))

    body: list[str] = []

    # Opaque white KDP backdrop (no stroke)
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # =========================================================================
    # HEADER
    # =========================================================================
    body.append(text(mx, 17.5, DISPLAY_TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))

    badge_w = 152.0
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

    body.append(text(mx, 31.0, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.5, right, 38.5, stroke=INK, sw=1.00))

    # =========================================================================
    # PANEL A: Joint pass rate (0% to 100%)
    # =========================================================================
    body.extend(panel_tag(mx, 44.5, "A"))
    body.append(
        text(
            mx + 17.5,
            54.3,
            f"Joint pass rate (Delivery & AST {GEQ} 0.25 & Held-out utility {GEQ} +10%)",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A legend row + right column header
    leg_a_y = 69.0
    # Swatch 1: Single-shot (solid accent)
    body.append(stroked_rect(mx, leg_a_y - 6.4, 9.8, 6.8, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 13.0, leg_a_y, "Single-shot", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Best-of-4 (tint + upward hatch /)
    sw2_x = mx + 60.0
    body.append(fill_rect(sw2_x, leg_a_y - 6.4, 9.8, 6.8, TINT))
    body.extend(clip_diag_hatch(sw2_x, leg_a_y - 6.4, 9.8, 6.8, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(sw2_x, leg_a_y - 6.4, 9.8, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(text(sw2_x + 13.0, leg_a_y, "Best-of-4", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Iter-4 (white + downward hatch \)
    sw3_x = mx + 112.0
    body.append(fill_rect(sw3_x, leg_a_y - 6.4, 9.8, 6.8, PAPER))
    body.extend(clip_diag_hatch(sw3_x, leg_a_y - 6.4, 9.8, 6.8, step=5.0, slope=-1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(sw3_x, leg_a_y - 6.4, 9.8, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(text(sw3_x + 13.0, leg_a_y, "Iter-4", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: 95% Wilson CI whisker
    sw4_x = mx + 150.0
    wy_a = leg_a_y - 3.0
    body.append(line(sw4_x, wy_a, sw4_x + 13.0, wy_a, stroke=INK, sw=1.20))
    body.append(line(sw4_x, wy_a - 2.6, sw4_x, wy_a + 2.6, stroke=INK, sw=1.10))
    body.append(line(sw4_x + 13.0, wy_a - 2.6, sw4_x + 13.0, wy_a + 2.6, stroke=INK, sw=1.10))
    body.append(circle(sw4_x + 6.5, wy_a, 1.9, fill=INK, stroke="none"))
    body.append(text(sw4_x + 16.5, leg_a_y, "95% Wilson CI", size=8.0, fill=INK, anchor="start"))

    body.append(text(right, leg_a_y, "Joint [95% CI] / Margin & AST", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel A plot frame & vertical gridlines
    py0_a = 76.5
    row_pitch_a = 27.0
    bar_h_a = 12.0
    first_by_a = py0_a + 5.0  # 81.5
    py1_a = first_by_a + 3 * row_pitch_a + 24.5  # 187.0

    body.append(line(px0_a, py0_a, px1_a, py0_a, stroke=GRAY_LIGHT, sw=0.85))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        if tv == 0:
            body.append(line(tx, py0_a, tx, py1_a, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    for idx, (arm_key, arm_title, arm_sub, style_kind) in enumerate(ARM_SPECS):
        arm = by_arm[arm_key]
        n_arm = int(arm["n"])
        jk = int(arm["joint_k"])
        rate = float(arm["joint_rate"])
        lo = float(arm["joint_ci95"][0])
        hi = float(arm["joint_ci95"][1])
        margin = float(arm["mean_utility_margin_pct"])
        ast_d = float(arm["median_ast_distance"])

        rate_s = pct_1dp(rate)
        lo_s = pct_1dp(lo)
        hi_s = pct_1dp(hi)
        margin_s = signed_pct_1dp(margin)
        ast_s = dec_str(ast_d, 3)

        by = first_by_a + idx * row_pitch_a
        yw = by + bar_h_a + 4.8
        text_y1 = by + 8.6
        text_y2 = by + 19.2

        # Two-line left arm label
        body.append(
            text(
                mx + 1.0,
                text_y1,
                arm_title,
                size=8.1,
                weight="bold" if style_kind == "single" else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(text(mx + 1.0, text_y2, arm_sub, size=8.0, fill=GRAY_DARK, anchor="start"))

        # B&W-distinct horizontal bar starting strictly at 0%
        bw = sx_a(rate * 100.0) - px0_a
        if style_kind == "single":
            body.append(stroked_rect(px0_a, by, bw, bar_h_a, fill=ACCENT, stroke=INK, sw=1.05))
            body.append(
                text(
                    px0_a + 6.0,
                    text_y1,
                    f"{jk}/{n_arm} ({rate_s})",
                    size=8.0,
                    weight="bold",
                    fill=PAPER,
                    anchor="start",
                )
            )
        elif style_kind == "best4":
            body.append(fill_rect(px0_a, by, bw, bar_h_a, TINT))
            body.extend(clip_diag_hatch(px0_a, by, bw, bar_h_a, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0_a, by, bw, bar_h_a, fill="none", stroke=INK, sw=0.90))
            body.append(fill_rect(px0_a + 4.0, by + 1.2, 60.0, bar_h_a - 2.4, PAPER))
            body.append(
                text(
                    px0_a + 6.5,
                    text_y1,
                    f"{jk}/{n_arm} ({rate_s})",
                    size=8.0,
                    weight="bold",
                    fill=INK,
                    anchor="start",
                )
            )
        elif style_kind == "iter4":
            body.append(fill_rect(px0_a, by, bw, bar_h_a, PAPER))
            body.extend(clip_diag_hatch(px0_a, by, bw, bar_h_a, step=5.4, slope=-1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0_a, by, bw, bar_h_a, fill="none", stroke=INK, sw=0.90))
            body.append(fill_rect(px0_a + 4.0, by + 1.2, 56.0, bar_h_a - 2.4, PAPER))
            body.append(
                text(
                    px0_a + 6.5,
                    text_y1,
                    f"{jk}/{n_arm} ({rate_s})",
                    size=8.0,
                    weight="bold",
                    fill=INK,
                    anchor="start",
                )
            )
        else:
            # Catalog retrieval: 0.0% joint pass -> explicit hollow anchor at 0% + clean white-backed inline breakdown
            deliv_k = int(arm["delivered_k"])
            nov_k = int(arm["novel_k"])
            body.append(circle(px0_a, by + bar_h_a / 2.0, 3.0, fill=PAPER, stroke=INK, sw=1.20))
            body.append(fill_rect(px0_a + 6.0, by + 0.8, 120.0, bar_h_a - 1.4, PAPER))
            body.append(
                text(
                    px0_a + 8.0,
                    text_y1,
                    f"0/12 (0.0%) {MIDDOT} {deliv_k}/{n_arm} deliv., {nov_k}/{n_arm} novel",
                    size=8.0,
                    fill=GRAY_DARK,
                    anchor="start",
                )
            )

        # Capped 95% Wilson CI whisker directly beneath the bar for unobstructed monochrome contrast
        body.extend(draw_whisker(sx_a(lo * 100.0), sx_a(rate * 100.0), sx_a(hi * 100.0), yw, cap_half=2.4))

        # Aligned two-line right summary readout (joint k/12 + CI, mean margin + median AST)
        body.append(
            text(
                right,
                text_y1,
                f"{jk}/{n_arm} {MIDDOT} CI [{lo_s}, {hi_s}]",
                size=8.0,
                weight="bold" if style_kind == "single" else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                text_y2,
                f"Margin {margin_s} {MIDDOT} AST {ast_s}",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel A bottom x-axis, ticks, and axis title
    body.append(line(px0_a, py1_a, px1_a, py1_a, stroke=INK, sw=1.05))
    for tv in A_TICKS:
        tx = sx_a(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.8, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.6, f"{tv}%", size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0_a + px1_a) / 2.0,
            py1_a + 23.8,
            "Joint pass rate on same pre-committed bytes (%)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel A E7-10 dev-overfitting callout box
    cb_a_y = 217.5
    cb_a_h = 28.5
    body.append(stroked_rect(mx, cb_a_y, content_w, cb_a_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_a_y, 3.4, cb_a_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            cb_a_y + 11.4,
            [
                ("E7-10 (stream watermark): ", "bold"),
                ("iterative loop overfit visible dev and dropped", "normal"),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_a_y + 22.8,
            [
                ("held-out margin from ", "normal"),
                (f"{e7_10_ss_s}", "bold"),
                (" to ", "normal"),
                (f"{e7_10_it_s} (FAIL < +10%).", "bold"),
            ],
            size=8.0,
        )
    )

    # =========================================================================
    # PANEL DIVIDER
    # =========================================================================
    body.append(line(mx, 253.5, right, 253.5, stroke=GRAY_LIGHT, sw=0.85))

    # =========================================================================
    # PANEL B: Paired held-out utility margin difference forest strip
    # =========================================================================
    body.extend(panel_tag(mx, 260.0, "B"))
    body.append(
        text(
            mx + 17.5,
            269.8,
            "Paired held-out utility margin difference (bootstrap 95% CIs, n = 12)",
            size=8.5,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel B legend row
    leg_b_y = 284.0
    # Swatch 1: vs. Catalog (filled accent diamond on solid bar)
    body.append(line(mx, leg_b_y - 3.0, mx + 13.0, leg_b_y - 3.0, stroke=INK, sw=1.40))
    body.append(diamond(mx + 6.5, leg_b_y - 3.0, 3.4, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(text(mx + 16.5, leg_b_y, "vs. Catalog (McNemar p = 0.0005)", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: vs. Best-of-4 (hollow white square on solid bar)
    sb2_x = mx + 141.0
    body.append(line(sb2_x, leg_b_y - 3.0, sb2_x + 13.0, leg_b_y - 3.0, stroke=INK, sw=1.35))
    body.append(stroked_rect(sb2_x + 3.5, leg_b_y - 6.0, 6.0, 6.0, fill=PAPER, stroke=INK, sw=1.15))
    body.append(text(sb2_x + 16.5, leg_b_y, "vs. Best-of-4", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: vs. Iter-4 (hollow white circle on dashed bar)
    sb3_x = mx + 209.0
    body.append(line(sb3_x, leg_b_y - 3.0, sb3_x + 13.0, leg_b_y - 3.0, stroke=INK, sw=1.30, dash="3.2,2.0"))
    body.append(circle(sb3_x + 6.5, leg_b_y - 3.0, 3.1, fill=PAPER, stroke=INK, sw=1.15))
    body.append(text(sb3_x + 16.5, leg_b_y, "vs. Iter-4", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: 0 pp null & negative zone
    sb4_x = mx + 263.0
    body.append(fill_rect(sb4_x, leg_b_y - 6.8, 13.0, 8.0, TINT))
    body.extend(clip_diag_hatch(sb4_x, leg_b_y - 6.8, 13.0, 8.0, step=5.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(sb4_x + 6.5, leg_b_y - 7.0, sb4_x + 6.5, leg_b_y + 1.4, stroke=INK, sw=1.25, dash="3.0,2.0"))
    body.append(text(sb4_x + 16.5, leg_b_y, "0 pp null & neg.", size=8.0, fill=INK, anchor="start"))

    # Panel B column & zone headers
    x_zero = sx_b(0.0)  # 130.4
    hdr_b_y = 298.0
    body.append(text(mx + 1.0, hdr_b_y, "Paired contrast", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(x_zero, hdr_b_y, "0 pp", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(px1_b - 1.5, hdr_b_y, "Single-shot ahead (> 0)", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(right, hdr_b_y, "Diff [95% CI]", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel B plot frame
    py0_b = 303.5
    cy_rows = (318.5, 355.0, 380.0)
    ins_y0 = 330.0
    ins_hdr_h = 11.5
    ins_ax_y = 389.0
    ins_y1 = 404.0
    py1_b = 409.0

    # Negative half-plane (x < 0): tint + upward diagonal vector hatch
    body.append(fill_rect(px0_b, py0_b, x_zero - px0_b, py1_b - py0_b, TINT))
    body.extend(clip_diag_hatch(px0_b, py0_b, x_zero - px0_b, py1_b - py0_b, step=6.4, slope=1, stroke=GRAY_LIGHT, sw=0.85))

    # Plot frame & vertical gridlines
    body.append(line(px0_b, py0_b, px1_b, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px0_b, py0_b, px0_b, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(px1_b, py0_b, px1_b, py1_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in B_TICKS:
        if tv in (int(B_X_MIN), 0):
            continue
        tx = sx_b(float(tv))
        body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))

    # Bold vertical dashed 0 pp reference line
    body.append(line(x_zero, py0_b - 1.5, x_zero, py1_b, stroke=PAPER, sw=2.50))
    body.append(line(x_zero, py0_b - 1.5, x_zero, py1_b, stroke=INK, sw=1.40, dash="4.4,2.6"))

    # Horizontal subtle row guides on main plot
    for cy in cy_rows:
        body.append(line(px0_b, cy, px1_b, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.6,2.8"))

    # Zoom source bracket around [-4, +4 pp] covering Rows 2 and 3 on main axis
    zb_x0 = sx_b(Z_X_MIN)  # 123.84
    zb_x1 = sx_b(Z_X_MAX)  # 136.96
    zb_y0 = 345.0
    zb_y1 = 387.5
    body.append(stroked_rect(zb_x0, zb_y0, zb_x1 - zb_x0, zb_y1 - zb_y0, fill="none", stroke=GRAY_DARK, sw=0.85, dash="1.6,1.8"))
    body.append(line(zb_x1, zb_y0, ins_x, ins_y0, stroke=GRAY_DARK, sw=0.85, dash="1.8,2.2"))
    body.append(line(zb_x1, zb_y1, ins_x, ins_y1, stroke=GRAY_DARK, sw=0.85, dash="1.8,2.2"))

    # Draw embedded zoom inset (-4 to +4 pp) in open lower-right plot area
    body.append(stroked_rect(ins_x, ins_y0, ins_w, ins_y1 - ins_y0, fill=PAPER, stroke=INK, sw=0.95))
    body.append(fill_rect(ins_x + 0.5, ins_y0 + 0.5, ins_w - 1.0, ins_hdr_h - 0.5, TINT))
    body.append(line(ins_x, ins_y0 + ins_hdr_h, ins_x + ins_w, ins_y0 + ins_hdr_h, stroke=GRAY_DARK, sw=0.85))
    body.append(
        text(
            ins_x + ins_w / 2.0,
            ins_y0 + 8.8,
            f"Zoom: {MINUS}4 to +4 pp",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    iz_zero = sx_z(0.0)  # 216.5
    ins_plot_y0 = ins_y0 + ins_hdr_h
    # Negative zone inside inset (x < 0)
    body.append(fill_rect(ins_px0, ins_plot_y0 + 0.5, iz_zero - ins_px0, ins_ax_y - ins_plot_y0 - 0.5, TINT))
    body.extend(
        clip_diag_hatch(
            ins_px0,
            ins_plot_y0 + 0.5,
            iz_zero - ins_px0,
            ins_ax_y - ins_plot_y0 - 0.5,
            step=6.4,
            slope=1,
            stroke=GRAY_LIGHT,
            sw=0.85,
        )
    )
    # Inset vertical guides at -4, -2, +2, +4 and dashed 0 pp null line
    for zv in (-4, -2, 2, 4):
        ztx = sx_z(float(zv))
        body.append(line(ztx, ins_plot_y0 + 0.5, ztx, ins_ax_y, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(iz_zero, ins_plot_y0 + 0.5, iz_zero, ins_ax_y, stroke=PAPER, sw=2.30))
    body.append(line(iz_zero, ins_plot_y0 + 0.5, iz_zero, ins_ax_y, stroke=INK, sw=1.25, dash="3.6,2.2"))

    # Inset row guides for Rows 2 & 3
    for cy in cy_rows[1:]:
        body.append(line(ins_px0, cy, ins_px1, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.5,2.6"))

    # Inset x-axis and ticks (-4, 0, +4)
    body.append(line(ins_px0, ins_ax_y, ins_px1, ins_ax_y, stroke=INK, sw=0.90))
    for zv in Z_TICKS:
        ztx = sx_z(float(zv))
        th = 3.6 if zv == 0 else 2.8
        body.append(line(ztx, ins_ax_y, ztx, ins_ax_y + th, stroke=INK, sw=0.90))
        body.append(
            text(
                ztx,
                ins_ax_y + 11.4,
                tick_pp(zv),
                size=8.0,
                weight="bold" if zv == 0 else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    # Render each contrast row (labels, true-scale main plot, zoom inset for Rows 2-3, right readouts)
    for idx, (ckey, clabel, ckind, dp) in enumerate(CONTRAST_SPECS):
        item = contrasts[ckey]
        diff_pp = float(item["margin_pct_diff"])
        lo_pp = float(item["margin_pct_boot_ci95"][0])
        hi_pp = float(item["margin_pct_boot_ci95"][1])
        p_val = float(item["joint_mcnemar_p"])
        cy = cy_rows[idx]

        if ckind == "catalog":
            sub_lbl = f"12/12 vs 0/12 {MIDDOT} p = {p_val:.4f}"
        elif ckind == "best4":
            sub_lbl = f"CI crosses 0 {MIDDOT} 4x adds +1.1 pp"
        else:
            sub_lbl = f"CI crosses 0 {MIDDOT} 1/12 dev overfit"

        # Two-line left label
        body.append(
            text(
                mx + 1.0,
                cy - 1.4,
                clabel,
                size=8.0,
                weight="bold" if ckind == "catalog" else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(text(mx + 1.0, cy + 9.2, sub_lbl, size=8.0, fill=GRAY_DARK, anchor="start"))

        # Main linear-axis marker & whisker
        x_lo = sx_b(lo_pp)
        x_hi = sx_b(hi_pp)
        x_pt = sx_b(diff_pp)

        if ckind == "catalog":
            cap_h = 3.8
            body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=3.10))
            body.append(line(x_lo, cy - cap_h - 0.5, x_lo, cy + cap_h + 0.5, stroke=PAPER, sw=2.50))
            body.append(line(x_hi, cy - cap_h - 0.5, x_hi, cy + cap_h + 0.5, stroke=PAPER, sw=2.50))
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.60))
            body.append(line(x_lo, cy - cap_h, x_lo, cy + cap_h, stroke=INK, sw=1.25))
            body.append(line(x_hi, cy - cap_h, x_hi, cy + cap_h, stroke=INK, sw=1.25))
            body.append(diamond(x_pt, cy, 5.7, fill=PAPER, stroke="none"))
            body.append(diamond(x_pt, cy, 4.5, fill=ACCENT, stroke=INK, sw=1.15))
        elif ckind == "best4":
            # Compact true-scale whisker + small hollow square on main axis
            cap_sm = 2.4
            body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.40))
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.25))
            body.append(line(x_lo, cy - cap_sm, x_lo, cy + cap_sm, stroke=INK, sw=1.00))
            body.append(line(x_hi, cy - cap_sm, x_hi, cy + cap_sm, stroke=INK, sw=1.00))
            ms = 4.2
            body.append(stroked_rect(x_pt - ms / 2.0, cy - ms / 2.0, ms, ms, fill=PAPER, stroke=INK, sw=1.05))

            # Full-detail zoomed whisker + hollow square inside zoom inset
            zx_lo, zx_pt, zx_hi = sx_z(lo_pp), sx_z(diff_pp), sx_z(hi_pp)
            zcap = 3.5
            body.append(line(zx_lo, cy, zx_hi, cy, stroke=PAPER, sw=3.00))
            body.append(line(zx_lo, cy - zcap - 0.5, zx_lo, cy + zcap + 0.5, stroke=PAPER, sw=2.40))
            body.append(line(zx_hi, cy - zcap - 0.5, zx_hi, cy + zcap + 0.5, stroke=PAPER, sw=2.40))
            body.append(line(zx_lo, cy, zx_hi, cy, stroke=INK, sw=1.50))
            body.append(line(zx_lo, cy - zcap, zx_lo, cy + zcap, stroke=INK, sw=1.20))
            body.append(line(zx_hi, cy - zcap, zx_hi, cy + zcap, stroke=INK, sw=1.20))
            zms = 6.6
            body.append(fill_rect(zx_pt - zms / 2.0 - 0.9, cy - zms / 2.0 - 0.9, zms + 1.8, zms + 1.8, PAPER))
            body.append(stroked_rect(zx_pt - zms / 2.0, cy - zms / 2.0, zms, zms, fill=PAPER, stroke=INK, sw=1.25))
        else:
            # Compact true-scale whisker + small hollow circle on main axis
            cap_sm = 2.4
            body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.40))
            body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.20, dash="2.4,1.6"))
            body.append(line(x_lo, cy - cap_sm, x_lo, cy + cap_sm, stroke=INK, sw=1.00))
            body.append(line(x_hi, cy - cap_sm, x_hi, cy + cap_sm, stroke=INK, sw=1.00))
            body.append(circle(x_pt, cy, 2.3, fill=PAPER, stroke=INK, sw=1.05))

            # Full-detail zoomed dashed whisker + hollow circle inside zoom inset
            zx_lo, zx_pt, zx_hi = sx_z(lo_pp), sx_z(diff_pp), sx_z(hi_pp)
            zcap = 3.5
            body.append(line(zx_lo, cy, zx_hi, cy, stroke=PAPER, sw=3.00))
            body.append(line(zx_lo, cy - zcap - 0.5, zx_lo, cy + zcap + 0.5, stroke=PAPER, sw=2.40))
            body.append(line(zx_hi, cy - zcap - 0.5, zx_hi, cy + zcap + 0.5, stroke=PAPER, sw=2.40))
            body.append(line(zx_lo, cy, zx_hi, cy, stroke=INK, sw=1.45, dash="3.8,2.2"))
            body.append(line(zx_lo, cy - zcap, zx_lo, cy + zcap, stroke=INK, sw=1.20))
            body.append(line(zx_hi, cy - zcap, zx_hi, cy + zcap, stroke=INK, sw=1.20))
            body.append(circle(zx_pt, cy, 4.4, fill=PAPER, stroke="none"))
            body.append(circle(zx_pt, cy, 3.4, fill=PAPER, stroke=INK, sw=1.25))

        # Two-line right readout: exact point diff and bootstrap 95% CI
        body.append(
            text(
                right,
                cy - 1.4,
                f"{signed_pp(diff_pp, dp)} pp",
                size=8.2,
                weight="bold" if ckind == "catalog" else "normal",
                fill=INK,
                anchor="end",
            )
        )
        body.append(
            text(
                right,
                cy + 9.2,
                f"[{signed_pp(lo_pp, dp)}, {signed_pp(hi_pp, dp)} pp]",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

    # Panel B bottom x-axis, ticks, and axis title
    body.append(line(px0_b, py1_b, px1_b, py1_b, stroke=INK, sw=1.05))
    for tv in B_TICKS:
        tx = sx_b(float(tv))
        tick_h = 5.0 if tv == 0 else 3.8
        tick_sw = 1.25 if tv == 0 else 0.90
        body.append(line(tx, py1_b, tx, py1_b + tick_h, stroke=INK, sw=tick_sw))
        body.append(
            text(
                tx,
                py1_b + 13.0,
                tick_pp(tv),
                size=8.0,
                weight="bold" if tv == 0 else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    body.append(
        text(
            (px0_b + px1_b) / 2.0,
            py1_b + 24.2,
            "Paired held-out utility margin difference (percentage points, pp)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel B bordered cryptographic receipt strip
    rc_y = 440.0
    rc_h = 29.0
    body.append(stroked_rect(mx, rc_y, content_w, rc_h, fill=TINT, stroke=INK, sw=0.95))
    body.append(fill_rect(mx, rc_y, 3.4, rc_h, INK))
    body.extend(draw_padlock(mx + 12.2, rc_y + 13.8))
    body.append(
        rich_text(
            mx + 21.5,
            rc_y + 11.6,
            [
                ("Ledger verified: ", "bold"),
                (
                    f"{int(lv['pre_commits'])}/{int(lv['post_results'])} pre-eval SHA-256 commits "
                    f"precede eval ({len(lv['errors'])} errors).",
                    "normal",
                ),
            ],
            size=8.0,
        )
    )
    body.append(
        text(
            mx + 21.5,
            rc_y + 23.2,
            "5th human-expert arm and third-party replay stay open.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # =========================================================================
    # FOOTER
    # =========================================================================
    body.append(line(mx, 476.5, right, 476.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            488.2,
            "12 unseen Python algorithmic families; automated 4-arm pilot only",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            499.2,
            "(human-expert arm stays pending). See caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT), W, H


def validate_svg_source(src_text: str) -> None:
    """Enforce KDP typography, stroke, zero-raster, zero-em-dash, and privacy invariants."""
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert "<pattern" not in src_text.lower(), "SVG <pattern> forbidden; use pure-vector hatching"
    text_only = re.sub(r"<[^>]+>", " ", src_text)
    assert not re.search(
        r"\b(?:GAP-\d+|[ARXBL]-\d+|E-\d+|T-\d+|EX\d+|COUNSEL)\b",
        text_only,
    ), "Ledger or experiment ID leaked into source SVG text"
    for bad in ("351", "216", "223", "96.8", "96.9"):
        assert bad not in text_only, f"Forbidden cohort number {bad} leaked into SVG text"
    for m in re.finditer(r'font-family="([^"]+)"', src_text):
        assert m.group(1) == FONT, f"Non-Biolinum font found: {m.group(1)}"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= MIN_PT, f"Font size below {MIN_PT} pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    summary, rows = load_data()
    dest = FIGURES / "ch17" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")

    src_text, w_pt, h_pt = draw(summary, rows)
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(
        fig_id=FIG_ID,
        slug=SLUG,
        title=TITLE,
        caption=CAPTION,
        alt=ALT,
        w=w_pt,
        h=h_pt,
        h_in=h_pt / PT_PER_IN,
    )
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    for bad in ("351", "216", "223", "96.8", "96.9"):
        assert bad not in spec_text, f"Forbidden cohort number {bad} leaked into spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch17_first_artifact_pilot: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
