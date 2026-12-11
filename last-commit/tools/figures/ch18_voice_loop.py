#!/usr/bin/env python3
"""Draw Figure 18-2: Real-time voice loop, stage latency budget, and six-lane turn slice.

Chapter 18 signature exhibit (Section 18.2, s02-the-real-time-loop.md; cross-referenced in
18.4.1, 18.7.2, and 18.9.1) built using tools/figures/theme.py:
- Panel A: Seven-stage synchronous cascade arranged in two left-to-right reading-order rows
  (Input stages: 1 Capture -> 2 Transport -> 3 Streaming ASR -> 4 Turn control; stepped solid
  transfer path labeled "floor yielded: text boundary"; Output stages: 5 Reasoning ->
  6 Streaming TTS -> 7 Playback). Each card carries a monochrome-safe claim-status encoding:
  - Target or unrun (T): opaque PAPER fill, dashed GRAY_DARK border, hollow dashed T chip
    (Capture, Transport, Reasoning).
  - Reported component (R): opaque PAPER body with TINT header band, solid INK left stripe,
    solid INK border, inverted white-on-INK R chip (Streaming ASR: 160 ms chunk, JSR live
    mode on 1 Zen 2 core; Turn control: 160 to 900 ms ISR hangover and 300 ms merge;
    Streaming TTS: 82.9 ms M4 Max and 87.0 ms Zen 2 True Audible TTFA on 1 core for XSR
    v1.1).
  - Reported synthetic benchmark (R*): opaque PAPER body with TINT header band, analytically
    clipped 45-degree diagonal-hatched left stripe, solid INK border, inverted GRAY_DARK R*
    chip (Playback: software M8 onset on synthetic PCM, loopback E-6b open).
  - Beneath Row 2 runs a dashed GRAY_DARK barge-in return rail emerging from Turn control
    down the clear right channel (zero wire crossings with the forward pipeline) and sending
    three dashed upward cancel arrows into Playback, Streaming TTS, and Reasoning, labeled
    with a PAPER knockout "barge-in cancels output".
  - A compact claim-status strip along the bottom of Panel A explicitly states that zero
    stages carry an M (measured) end-to-end acoustic bar because loopback E-6b is open, warns
    against summing heterogeneous stage bounds across chips and metrics, and defines TTFA.
- Inter-panel bridge: A 0.85 pt GRAY_LIGHT horizontal separator rule crossed at x = 236.0 pt
  by a vertical 1.35 pt ACCENT dash-dot interrupt line launched from a filled ACCENT/INK
  diamond hub on the barge-in return rail and tagged with an ACCENT-bordered PAPER pill
  reading "t_int: hard interrupt".
- Panel B: Six synchronized horizontal record lanes (heard, known, thought, did, said, meta;
  lane names from the full-duplex runtime record) sharing an illustrative non-scaled turn
  time axis (t0 to t_end) for one generic read-only query (not the chapter Lab case). The
  continuous vertical interrupt line t_int aligns the brief voice-onset stub and user
  barge-in on heard, halts streaming draft reply on thought with a crisp vertical stop bar,
  runs alongside the completed bold-outlined read-only query block on did, splits said cleanly
  at the playout cursor into solid ACCENT "spoken audio" (white bold text) and analytically
  clipped diagonal-hatched "unspoken text saved" (PAPER knockout label), and meets the bold
  ACCENT/INK diamond marker "interrupt logged" on meta between "local mode" and "sealed".
- Bottom single-row monochrome-safe lane legend and a bordered two-line scope note reporting
  the narrowed ISR synthetic benchmark scope without embedding ledger IDs in SVG text.

Amazon KDP paperback compliance: exact 367.2 pt width (5.10 in printed text block), 530.0 pt
height (<= 540.0 pt so figure plus caption fit one 7 x 10 in page), opaque PAPER backdrop,
pure vector with zero raster <image> elements and zero <pattern> fills, Linux Biolinum O
exclusively at font-size >= 8.0 pt on every <text> and <tspan>, every non-zero stroke-width
>= 0.85 pt (> 0.80 pt floor > KDP 0.75 pt minimum), zero Unicode em dashes (U+2014), visible
bare arrow shafts >= 12.0 pt stopping 0.70 pt clear of box edges, PAPER knockout halos where
labels cross lines, and redundant non-color encodings for black-ink printing.
"""

from __future__ import annotations

import math
import re
import sys
import xml.etree.ElementTree as ET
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

WIDTH_PT = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in text block)
HEIGHT_PT = 530.0  # <= 540.0 pt (fits one 7 x 10 in KDP page with caption)

MARGIN_X = 4.0
INNER_X0 = MARGIN_X
INNER_X1 = WIDTH_PT - MARGIN_X
INNER_W = INNER_X1 - INNER_X0  # 359.2 pt

EDGE_GAP = 0.70  # arrows start and stop 0.70 pt clear of box borders
HEAD_LEN = 5.20  # filled triangular arrowhead length
HEAD_HALF_W = 2.80  # filled triangular arrowhead half-width
SHAFT_TUCK = 0.85  # tuck shaft into arrowhead base to avoid seam artifacts
MIN_STROKE_PT = 0.80
X_INT = 236.0  # shared vertical interrupt coordinate aligning Panel A and Panel B

SLUG = "fig-18-2-loop-latency-record"
OUT_DIR = FIGURES / "ch18"

TITLE = "Real-time voice loop, stage latency budget, and six-lane turn slice"
SUBTITLE = "Reported component bounds and unrun gaps above one illustrative interrupted turn"

CAPTION = (
    "Figure 18-2. Stages of the real-time voice loop with project-reported component timings, "
    "unrun end-to-end targets, and an illustrative interrupted six-lane turn slice, from records "
    "read December 10, 2026 (R-VX-01, R-VX-06, R-VX-07, R-VX-08, E-6)."
)

# Zero double quotes, curly braces, square brackets, or em dashes in ALT (also used as SVG <desc>).
ALT = (
    "Two stacked panels connected by a vertical dash-dot accent interrupt line labeled t sub int: "
    "hard interrupt. Panel A shows a seven-stage synchronous voice cascade in two left-to-right "
    "rows. The input row links Capture, marked T for target and unpinned mic and ADC with no "
    "loopback, via solid black arrows to Transport, marked T for target and unpinned local default "
    "with codec and jitter, to Streaming ASR, marked R for reported with 160 ms chunk for JSR live "
    "mode on 1 Zen 2 core, to Turn control, marked R for reported with 160 to 900 ms ISR hangover "
    "and 300 ms merge. A solid stepped connector labeled floor yielded: text boundary leads down "
    "and left from Turn control to the output row, linking Reasoning, marked T for target with "
    "conversational budget unset and no fixed ms limit, to Streaming TTS, marked R for reported "
    "with 82.9 ms M4 Max and 87.0 ms Zen 2 XSR v1.1 time to first audible audio on 1 core, to "
    "Playback, marked R star for synthetic benchmark with software M8 onset, synthetic PCM, and "
    "E-6b loopback open. Target cards use dashed gray borders; reported cards use solid black "
    "borders with tinted headers and solid black left stripes; Playback pairs a solid border with "
    "a diagonally hatched left stripe. A dashed dark gray return rail drops from Turn control down "
    "the right margin, runs left beneath the output row with label barge-in cancels output, and "
    "sends upward dashed cancel arrows into Playback, Streaming TTS, and Reasoning. A status strip "
    "at the bottom of Panel A decodes M for measured as none because E-6b is open, R for reported, "
    "R star for synthetic PCM, and T for target or unrun, and notes not to sum stage bounds "
    "because chips and metrics differ. Panel B aligns six horizontal record lanes labeled heard, "
    "known, thought, did, said, and meta along an illustrative turn time axis from t sub 0 to "
    "t sub end for one generic read-only query. Before the interrupt line sit user request on "
    "heard, policy scope on known, plan and draft reply on thought stopping at a vertical cancel "
    "bar at the interrupt line, and a bold double-left-bordered read-only query block on did. "
    "After a short dashed speech-onset stub on heard, user barge-in runs right from the interrupt "
    "line. On the said lane, the interrupt line splits a solid accent spoken audio bar on the left "
    "from a diagonally hatched unspoken text saved bar on the right. On the meta lane baseline, "
    "diamond markers log local mode at start, interrupt logged at the vertical interrupt line, and "
    "sealed near the end. A bottom legend matches spoken audio, unspoken saved, read-only tool "
    "call, and meta event swatches above a bordered note stating that neither ISR bench plays via "
    "speaker and mic because they use synthetic PCM and 32 ms 3-tap simulated echo, that the "
    "bottom lanes depict an illustrative generic read-only turn, and to see the sources in the "
    "caption."
)

SPEC_MD = f"""# Figure 18-2: Real-time voice loop, stage latency budget, and six-lane turn slice

- **Figure ID:** fig-18-2 (`figures/ch18/{SLUG}.svg`)
- **Title:** {TITLE}
- **Kind:** hybrid architecture and synchronized timeline diagram (signature exhibit: two stacked panels at full 5.10 in print text width linked by a continuous vertical interrupt cursor, with monochrome-safe claim-status badges, analytically clipped pure-vector diagonal hatching, and horizontal sentence-case Linux Biolinum O labels at least 8.0 pt; `docs/04-format.md`, Figures)
- **Section:** 18.2 (end of Section 18.2, `s02-the-real-time-loop.md`; cross-referenced in Sections 18.4.1, 18.7.2, and 18.9.1)
- **Purpose:** show the full seven-stage synchronous voice cascade together with each stage's claim-status latency tag (separating project-reported component figures from synthetic benchmarks and unrun acoustic targets) stacked above one synchronized, interrupted generic turn across the six causal record lanes
- **Data:** `R-VX-01` (`JSR` README v4.1.0 live-mode row, unchanged at rev `5b69bf1a9250` where crate is `5.2.0`: `160 ms` chunks on one pinned Zen 2 core), `R-VX-06` (`XSR` v1.1.0, rev `491381dfeba2`: `82.9 ms` M4 Max and `87.0 ms` Zen 2 True Audible TTFA on one core, compute-side; no human listening panel), `R-VX-07` (`ISR`, rev `325a57409e15`: local by default, dynamic end-of-turn hangover `160` to `900 ms`, `300 ms` merge window, and six verbatim lane names `heard`, `known`, `thought`, `did`, `said`, `meta`), `R-VX-08` (`ISR` synthetic `bench_e2e` software M8 onset on synthesized PCM and `bench_interrupt` `32 ms` delayed 3-tap simulated room echo; neither benchmark plays audio through a loudspeaker and microphone), and `E-6` (`E-6b` end-to-end acoustic loopback experiment not run); all records read December 10, 2026; Panel B turn slice is strictly illustrative (generic read-only query, not Lab order `W-17`)
- **Elements:** opaque white backdrop (`367.2 pt` wide by `530.0 pt` tall, zero stroke); header with `10.0 pt` bold title, `8.0 pt` subtitle, and full-width `0.95 pt` solid black rule. **Panel A** (`359.2` by `265.0 pt`, `rx = 4.0`, `1.05 pt` solid black frame, tinted header bar with inverted black `A` chip, `8.5 pt` bold label `Seven-stage loop and stage latency status`, and italic `Synchronous cascade`): two left-to-right reading-order rows of stage cards (`68.0 pt` tall) separated by a `33.0 pt` transfer moat. Row 1 (input stages, separated by `19.4 pt` gaps carrying `1.15 pt` solid black horizontal forward arrows with `12.8 pt` visible bare shafts stopping `0.70 pt` clear of box borders): `Stage 1` `Capture` (`64.0 pt` wide, dashed gray `T` target frame: `Unpinned`, `Mic and ADC`, `no loopback`), `Stage 2` `Transport` (`68.0 pt` wide, dashed gray `T` target frame: `Unpinned`, `Local default`, `codec, jitter`), `Stage 3` `Streaming ASR` (`78.5 pt` wide, solid black `R` reported frame with tinted top strip and `3.2 pt` solid black left stripe: `160 ms chunk`, `JSR live mode`, `1 Zen 2 core`), and `Stage 4` `Turn control` (`78.5 pt` wide, solid black `R` reported frame with tinted top strip and `3.2 pt` solid black left stripe: `160 to 900 ms`, `ISR hangover`, `300 ms merge`). A solid black stepped orthogonal forward path leaves `Turn control` at `x = 308.0 pt`, travels left across the moat beneath a white-knockout label `floor yielded: text boundary`, and drops into `Reasoning` (`14.1 pt` bare final vertical shaft). Row 2 (output stages, leaving a clear right margin channel at `x = 351.0 pt` and separated by `20.0 pt` gaps with `13.4 pt` bare shafts): `Stage 5` `Reasoning` (`94.0 pt` wide, dashed gray `T` target frame: `Conversational`, `budget (unset)`, `no fixed ms limit`), `Stage 6` `Streaming TTS` (`102.0 pt` wide, solid black `R` reported frame with tinted top strip and `3.2 pt` solid black left stripe: `82.9 ms M4 Max`, `87.0 ms Zen 2`, `XSR v1.1 TTFA, 1 core`), and `Stage 7` `Playback` (`96.0 pt` wide, solid black `R*` synthetic-benchmark frame with tinted top strip and `5.4 pt` analytically clipped 45-degree diagonal dark-gray hatched left stripe at `5.0 pt` step and `0.85 pt` stroke: `Software M8 only`, `Synthetic PCM`, `E-6b loopback open`). A dashed dark-gray barge-in return rail drops cleanly from `Turn control` at `x = 351.0 pt` (zero wire crossings with the forward pipeline), turns left at `y = 259.5 pt` beneath Row 2 with directional chevron and white-knockout label `barge-in cancels output`, and sends three upward dashed cancel arrows (`13.6 pt` bare shafts) into `Playback`, `Streaming TTS`, and `Reasoning`. A bottom tinted status strip separated by a `0.85 pt` light-gray rule and split cleanly around `x = 236.0 pt` decodes `M` (`Measured: none (E-6b)` in inverted accent bordered by black), `R` (`Reported`), `R*` (`Synth. PCM`), and `T` (`Target or unrun`), plus italic notes warning not to sum stage bounds across differing chips and metrics and expanding `TTFA: first audible audio.`. **Inter-panel bridge** (`y = 301.5` to `321.5 pt`): full-width `0.85 pt` light-gray divider crossed by a continuous vertical `1.35 pt` accent dash-dot interrupt line (`x = 236.0 pt`) starting from a filled accent diamond hub outlined in black on the barge-in rail and carrying a rounded accent-bordered white pill `t_int: hard interrupt`. **Panel B** (`359.2` by `152.5 pt`, `rx = 4.0`, `1.05 pt` solid black frame, tinted header bar with inverted black `B` chip, `8.5 pt` bold `Six-lane turn slice (interrupted generic query)`, and italic `Illustrative, not to scale`): left `54.0 pt` lane-label gutter holding `8.5 pt` bold lowercase `heard`, `known`, `thought`, `did`, `said`, and `meta` across six `17.5 pt` rows divided by `0.85 pt` light-gray horizontal tracks with subtle alternating tint fill. Event blocks (`13.2 pt` tall): `heard` carries tinted `user request` (`x = 65.0` to `131.0 pt`), a `10.0 pt` dashed accent voice-onset lead-in stub (`226.0` to `236.0 pt`), and accent-bordered tinted `user barge-in` (`236.0` to `316.0 pt`); `known` carries outlined `policy scope` (`92.0` to `154.0 pt`); `thought` carries tinted italic `plan and draft reply` (`112.0` to `236.0 pt`) capped cleanly on `t_int` by a `1.65 pt` solid black stop bar; `did` carries a `1.45 pt` solid black outlined block with inner double left rule reading `read-only query` (`124.0` to `204.0 pt`); `said` is split precisely at `t_int = 236.0 pt` by a `1.65 pt` solid black cursor seam into solid accent `spoken audio` (`162.0` to `236.0 pt`, bold white text) and diagonally hatched `unspoken text saved` (`236.0` to `343.0 pt`, `5.5 pt` step, `0.85 pt` dark-gray pure-vector lines over white with white knockout label); `meta` carries a `0.90 pt` dark-gray horizontal baseline with diamond markers and white-knockout labels `local mode` (`68.0 pt`), bold `interrupt logged` (`236.0 pt`, accent diamond with black outline), and `sealed` (`345.0 pt`). A shared bottom horizontal time arrow carries ticks `t0`, `t_int`, and `t_end` plus `Turn time (illustrative)`. Below Panel B sit a centered four-item monochrome-safe swatch legend (`Spoken audio`, `Unspoken saved`, `Tool call (read-only)`, `Meta event`) and a `0.85 pt` dark-gray bordered tinted two-line footer note summarizing the narrowed synthetic benchmark caveat and pointing readers to the sources in the caption without embedded ledger IDs.
- **The one thing to see:** Component reports leave unmeasured gaps across the loop, and a hard interrupt splits `said` into spoken and unspoken text along the same timeline as `did`.
- **Caption:** {CAPTION}
- **Alt text:** {ALT}
- **Source:** `tools/figures/ch18_voice_loop.py`. Do not redraw or relabel; change the generator.
"""


def no_stroke_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a pure filled rectangle with stroke disabled."""
    r_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{r_attr} fill="{fill}" stroke="none"/>'


def top_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Path data for a rectangle with rounded top corners and crisp square bottom corners."""
    r = min(r, w / 2.0, h)
    return (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"Q{x + w:.2f},{y:.2f} {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )


def bottom_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Path data for a rectangle with square top corners and rounded bottom corners."""
    r = min(r, w / 2.0, h)
    return (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h - r:.2f} "
        f"Q{x + w:.2f},{y + h:.2f} {x + w - r:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"Q{x:.2f},{y + h:.2f} {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y:.2f} Z"
    )


def left_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Path data for a left indicator stripe with rounded outer corners and square inner edge."""
    r = min(r, w, h / 2.0)
    return (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"Q{x:.2f},{y + h:.2f} {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"Q{x:.2f},{y:.2f} {x + r:.2f},{y:.2f} Z"
    )


def diag_hatch_lines(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.5,
    sw: float = 0.85,
    stroke: str = GRAY_DARK,
    inset: float = 0.55,
    phase: float | None = None,
) -> str:
    """Analytically clipped 45-degree diagonal pure-vector hatching (zero <pattern> tags)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= MIN_STROKE_PT, f"hatch stroke below {MIN_STROKE_PT} pt: {sw}"
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    if iw <= 0.5 or ih <= 0.5:
        return ""
    segs: list[str] = []
    c = step * 0.5 if phase is None else phase
    limit = iw + ih
    while c < limit:
        u1 = max(0.0, c - ih)
        v1 = c - u1
        u2 = min(iw, c)
        v2 = c - u2
        if math.hypot(u2 - u1, v2 - v1) >= 0.9:
            segs.append(f"M{ix + u1:.2f},{iy + v1:.2f} L{ix + u2:.2f},{iy + v2:.2f}")
        c += step
    if not segs:
        return ""
    return f'<path d="{" ".join(segs)}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="butt"/>'


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled triangular arrowhead with stroke disabled."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_head(
    tx: float,
    ty: float,
    direction: str,
    fill: str,
    length: float = HEAD_LEN,
    half_w: float = HEAD_HALF_W,
) -> str:
    """Emit a filled triangular arrowhead whose apex lands exactly at (tx, ty)."""
    if direction == "right":
        pts = [(tx - length, ty - half_w), (tx - length, ty + half_w), (tx, ty)]
    elif direction == "left":
        pts = [(tx + length, ty - half_w), (tx + length, ty + half_w), (tx, ty)]
    elif direction == "down":
        pts = [(tx - half_w, ty - length), (tx + half_w, ty - length), (tx, ty)]
    elif direction == "up":
        pts = [(tx - half_w, ty + length), (tx + half_w, ty + length), (tx, ty)]
    else:
        raise ValueError(f"unsupported arrow direction: {direction!r}")
    return filled_triangle(pts, fill)


def straight_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
) -> list[str]:
    """Axis-aligned arrow from (x1, y1) to tip (x2, y2), asserting bare visible shaft >= 12.0 pt."""
    assert sw >= MIN_STROKE_PT, f"arrow stroke below {MIN_STROKE_PT} pt: {sw}"
    dx, dy = x2 - x1, y2 - y1
    bare = math.hypot(dx, dy) - HEAD_LEN
    assert bare >= 12.0, f"bare arrow shaft {bare:.2f} pt < 12.0 pt for ({x1},{y1})->({x2},{y2})"
    if abs(dx) >= abs(dy):
        direction = "right" if dx > 0 else "left"
        sign = 1.0 if dx > 0 else -1.0
        sx2 = x2 - sign * (HEAD_LEN - SHAFT_TUCK)
        seg = line(x1, y1, sx2, y2, stroke=stroke, sw=sw, dash=dash)
    else:
        direction = "down" if dy > 0 else "up"
        sign = 1.0 if dy > 0 else -1.0
        sy2 = y2 - sign * (HEAD_LEN - SHAFT_TUCK)
        seg = line(x1, y1, x2, sy2, stroke=stroke, sw=sw, dash=dash)
    return [seg, arrow_head(x2, y2, direction, stroke)]


def diamond(cx: float, cy: float, r: float, fill: str, stroke: str = INK, sw: float = 0.90) -> str:
    """Emit a crisp diamond marker centered at (cx, cy) with half-diagonal r."""
    assert sw >= MIN_STROKE_PT, f"diamond stroke below {MIN_STROKE_PT} pt: {sw}"
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def t_sub_text(
    x: float,
    y: float,
    sub: str,
    suffix: str = "",
    size: float = 8.0,
    weight: str = "normal",
    fill: str = INK,
    anchor: str = "middle",
) -> str:
    """Render italic t with an 8.0 pt lowered subscript tspan so no glyph drops below MIN_PT."""
    assert size >= MIN_PT, f"subscript base size below {MIN_PT} pt"
    suf = f'<tspan font-style="normal" dy="-1.50" font-size="{size:.1f}">{escape(suffix)}</tspan>' if suffix else ""
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size:.1f}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">'
        f'<tspan font-style="italic" font-size="{size:.1f}">t</tspan>'
        f'<tspan font-style="normal" dy="1.50" font-size="{size:.1f}">{escape(sub)}</tspan>'
        f"{suf}</text>"
    )


def status_chip(x: float, y: float, w: float, h: float, kind: str) -> list[str]:
    """Draw a monochrome-safe claim-status pill (M, R, R*, or T) with top-left (x, y)."""
    out: list[str] = []
    cx = x + w / 2.0
    ty = y + h / 2.0 + 2.65
    if kind == "M":
        out.append(rect(x, y, w, h, fill=ACCENT, stroke=INK, sw=0.95, rx=2.0))
        out.append(text(cx, ty, "M", size=8.0, weight="bold", fill=PAPER))
    elif kind == "R":
        out.append(rect(x, y, w, h, fill=INK, stroke=INK, sw=0.90, rx=2.0))
        out.append(text(cx, ty, "R", size=8.0, weight="bold", fill=PAPER))
    elif kind == "R*":
        out.append(rect(x, y, w, h, fill=GRAY_DARK, stroke=INK, sw=0.95, rx=2.0))
        out.append(text(cx, ty, "R*", size=8.0, weight="bold", fill=PAPER))
    elif kind == "T":
        out.append(rect(x, y, w, h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=2.0, dash="2.2,1.5"))
        out.append(text(cx, ty, "T", size=8.0, weight="bold", fill=INK))
    else:
        raise ValueError(f"unknown status chip kind: {kind!r}")
    return out


def stage_card(
    x: float,
    y: float,
    w: float,
    h: float,
    num: int,
    kind: str,
    title: str,
    line1: str,
    line2: str,
    line3: str,
    line2_bold: bool = False,
) -> list[str]:
    """Render one stage card in Panel A with B&W-redundant border, left stripe, and status chip."""
    out: list[str] = []
    r = 2.6
    top_h = 15.6

    if kind == "T":
        stripe_w = 0.0
        out.append(no_stroke_rect(x, y, w, h, fill=PAPER, rx=r))
        out.append(rect(x, y, w, h, fill="none", stroke=GRAY_DARK, sw=1.05, rx=r, dash="3.8,2.4"))
        inner_left = x + 3.2
    elif kind == "R":
        stripe_w = 3.2
        out.append(no_stroke_rect(x, y, w, h, fill=PAPER, rx=r))
        out.append(f'<path d="{top_rounded_rect_path(x, y, w, top_h, r)}" fill="{TINT}" stroke="none"/>')
        out.append(f'<path d="{left_rounded_rect_path(x, y, stripe_w, h, r)}" fill="{INK}" stroke="none"/>')
        out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=1.10, rx=r))
        inner_left = x + stripe_w + 2.8
    elif kind == "R*":
        stripe_w = 5.4
        out.append(no_stroke_rect(x, y, w, h, fill=PAPER, rx=r))
        out.append(f'<path d="{top_rounded_rect_path(x, y, w, top_h, r)}" fill="{TINT}" stroke="none"/>')
        out.append(no_stroke_rect(x + 0.5, y + 0.5, stripe_w - 0.5, h - 1.0, fill=PAPER))
        out.append(diag_hatch_lines(x, y, stripe_w, h, step=5.0, sw=0.85, stroke=GRAY_DARK, inset=0.55))
        out.append(line(x + stripe_w, y + 0.5, x + stripe_w, y + h - 0.5, stroke=INK, sw=0.85))
        out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=1.10, rx=r))
        inner_left = x + stripe_w + 2.8
    else:
        raise ValueError(f"unknown stage kind: {kind!r}")

    inner_right = x + w - 3.2
    cx = (inner_left + inner_right) / 2.0

    # Top strip: step indicator on left, claim-status chip on right.
    out.append(text(inner_left + 0.8, y + 10.6, f"Stage {num}", size=8.0, fill=GRAY_DARK, anchor="start"))
    chip_w = 15.0 if kind == "R*" else 12.6
    chip_h = 10.6
    out.extend(status_chip(inner_right - chip_w, y + 2.5, chip_w, chip_h, kind))

    # Stage title and subtle horizontal rule separating label from timing bound.
    out.append(text(cx, y + 26.8, title, size=8.0, weight="bold", fill=INK))
    out.append(line(inner_left + 0.6, y + 31.4, inner_right - 0.6, y + 31.4, stroke=GRAY_LIGHT, sw=0.85))

    # Three compact body lines: primary figure or budget, mechanism/runtime, scope qualifier.
    l1_fill = GRAY_DARK if kind == "T" else INK
    l2_weight = "bold" if line2_bold else "normal"
    l2_fill = GRAY_DARK if (kind == "T" and line2_bold) else INK
    out.append(text(cx, y + 42.3, line1, size=8.0, weight="bold", fill=l1_fill))
    out.append(text(cx, y + 52.5, line2, size=8.0, weight=l2_weight, fill=l2_fill))
    out.append(text(cx, y + 62.6, line3, size=8.0, style="italic", fill=GRAY_DARK))
    return out


def panel_header(x: float, y: float, w: float, h: float, r: float, badge: str, heading: str, note: str) -> list[str]:
    """Emit a rounded top header strip for Panel A or Panel B."""
    out = [
        f'<path d="{top_rounded_rect_path(x, y, w, h, r)}" fill="{TINT}" stroke="none"/>',
        line(x + 0.4, y + h, x + w - 0.4, y + h, stroke=GRAY_LIGHT, sw=0.85),
        rect(x + 5.5, y + 3.6, 13.4, 11.8, fill=INK, stroke=INK, sw=0.85, rx=2.0),
        text(x + 12.2, y + 12.2, badge, size=8.0, weight="bold", fill=PAPER),
        text(x + 23.5, y + 12.4, heading, size=8.5, weight="bold", fill=INK, anchor="start"),
        text(x + w - 5.8, y + 12.3, note, size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
    ]
    return out


def build_svg() -> str:
    body: list[str] = []

    # 1. Opaque white full-canvas backdrop (zero stroke).
    body.append(no_stroke_rect(0.0, 0.0, WIDTH_PT, HEIGHT_PT, fill=PAPER))

    # 2. Title block.
    body.append(text(INNER_X0, 13.0, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(INNER_X0, 24.0, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(INNER_X0, 30.0, INNER_X1, 30.0, stroke=INK, sw=0.95))

    # 3. Panel A: Seven-stage real-time speech loop and stage latency status.
    pa_y = 36.5
    pa_h = 265.0
    pa_r = 4.0
    pa_hdr_h = 19.0
    pa_bot = pa_y + pa_h  # 301.5 pt
    body.append(no_stroke_rect(INNER_X0, pa_y, INNER_W, pa_h, fill=PAPER, rx=pa_r))
    body.extend(
        panel_header(
            INNER_X0,
            pa_y,
            INNER_W,
            pa_hdr_h,
            pa_r,
            badge="A",
            heading="Seven-stage loop and stage latency status",
            note="Synchronous cascade",
        )
    )

    # Bottom tinted claim-status band background (drawn before outer panel border & vertical t_int line).
    stat_y = 270.0
    stat_h = pa_bot - stat_y  # 31.5 pt
    body.append(f'<path d="{bottom_rounded_rect_path(INNER_X0, stat_y, INNER_W, stat_h, pa_r)}" fill="{TINT}" stroke="none"/>')
    body.append(line(INNER_X0 + 0.4, stat_y, INNER_X1 - 0.4, stat_y, stroke=GRAY_LIGHT, sw=0.85))

    # Row 1: Input stages (speech to floor decision).
    r1_y = 70.0
    card_h = 68.0
    r1_mid_y = r1_y + card_h / 2.0  # 104.0 pt
    r1_bot = r1_y + card_h  # 138.0 pt
    body.append(text(10.0, 65.8, "Input stages (speech to floor decision)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    r1_gap = 19.4  # 19.4 - 2*0.70 - 5.20 = 12.80 pt bare visible shaft
    r1_specs = [
        (64.0, 1, "T", "Capture", "Unpinned", "Mic and ADC", "no loopback", False),
        (68.0, 2, "T", "Transport", "Unpinned", "Local default", "codec, jitter", False),
        (78.5, 3, "R", "Streaming ASR", "160 ms chunk", "JSR live mode", "1 Zen 2 core", False),
        (78.5, 4, "R", "Turn control", "160 to 900 ms", "ISR hangover", "300 ms merge", False),
    ]
    r1_boxes: list[tuple[float, float]] = []
    cx_cursor = 10.0
    for w, num, kind, stitle, l1, l2, l3, l2b in r1_specs:
        body.extend(stage_card(cx_cursor, r1_y, w, card_h, num, kind, stitle, l1, l2, l3, line2_bold=l2b))
        r1_boxes.append((cx_cursor, cx_cursor + w))
        cx_cursor += w + r1_gap
    assert abs(r1_boxes[-1][1] - 357.2) < 0.05

    for i in range(3):
        x_start = r1_boxes[i][1] + EDGE_GAP
        x_end = r1_boxes[i + 1][0] - EDGE_GAP
        body.extend(straight_arrow(x_start, r1_mid_y, x_end, r1_mid_y, stroke=INK, sw=1.15))

    # Row 2: Output stages (reasoning to audio playback), leaving x = 351.0 clear on the right.
    r2_y = 171.0
    r2_mid_y = r2_y + card_h / 2.0  # 205.0 pt
    r2_bot = r2_y + card_h  # 239.0 pt
    body.append(text(124.0, 166.5, "Output stages (reasoning to audio playback)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    r2_gap = 20.0  # 20.0 - 2*0.70 - 5.20 = 13.40 pt bare visible shaft
    r2_specs = [
        (94.0, 5, "T", "Reasoning", "Conversational", "budget (unset)", "no fixed ms limit", True),
        (102.0, 6, "R", "Streaming TTS", "82.9 ms M4 Max", "87.0 ms Zen 2", "XSR v1.1 TTFA, 1 core", True),
        (96.0, 7, "R*", "Playback", "Software M8 only", "Synthetic PCM", "E-6b loopback open", False),
    ]
    r2_boxes: list[tuple[float, float]] = []
    cx_cursor = 10.0
    for w, num, kind, stitle, l1, l2, l3, l2b in r2_specs:
        body.extend(stage_card(cx_cursor, r2_y, w, card_h, num, kind, stitle, l1, l2, l3, line2_bold=l2b))
        r2_boxes.append((cx_cursor, cx_cursor + w))
        cx_cursor += w + r2_gap
    assert abs(r2_boxes[-1][1] - 342.0) < 0.05

    for i in range(2):
        x_start = r2_boxes[i][1] + EDGE_GAP
        x_end = r2_boxes[i + 1][0] - EDGE_GAP
        body.extend(straight_arrow(x_start, r2_mid_y, x_end, r2_mid_y, stroke=INK, sw=1.15))

    # Stepped solid orthogonal forward connector from Stage 4 (Turn control) to Stage 5 (Reasoning).
    fwd_x0 = 308.0
    fwd_mid_y = 149.8
    fwd_x1 = (r2_boxes[0][0] + r2_boxes[0][1]) / 2.0  # 57.0 pt
    fwd_tip_y = r2_y - EDGE_GAP  # 170.3 pt (final vertical leg = 20.5 pt; bare shaft = 15.3 pt)
    assert (fwd_tip_y - fwd_mid_y) - HEAD_LEN >= 12.0
    fwd_d = (
        f"M{fwd_x0:.2f},{r1_bot + EDGE_GAP:.2f} "
        f"L{fwd_x0:.2f},{fwd_mid_y:.2f} "
        f"L{fwd_x1:.2f},{fwd_mid_y:.2f} "
        f"L{fwd_x1:.2f},{fwd_tip_y - (HEAD_LEN - SHAFT_TUCK):.2f}"
    )
    body.append(path(fwd_d, stroke=INK, sw=1.15))
    body.append(arrow_head(fwd_x1, fwd_tip_y, "down", INK))

    # PAPER knockout label centered on the inter-row transfer segment.
    ko_x, ko_w, ko_h = 131.5, 102.0, 11.4
    body.append(no_stroke_rect(ko_x, fwd_mid_y - ko_h / 2.0, ko_w, ko_h, fill=PAPER, rx=2.0))
    body.append(text(ko_x + ko_w / 2.0, fwd_mid_y + 2.7, "floor yielded: text boundary", size=8.0, fill=INK))

    # Dashed dark-gray barge-in return rail (clear right vertical channel -> bottom bus -> 3 upward cancel arrows).
    rail_x_right = 351.0
    rail_y = 259.5
    s5_cx = (r2_boxes[0][0] + r2_boxes[0][1]) / 2.0  # 57.0 pt
    s6_cx = (r2_boxes[1][0] + r2_boxes[1][1]) / 2.0  # 175.0 pt
    s7_cx = (r2_boxes[2][0] + r2_boxes[2][1]) / 2.0  # 294.0 pt
    rail_d = (
        f"M{rail_x_right:.2f},{r1_bot + EDGE_GAP:.2f} "
        f"L{rail_x_right:.2f},{rail_y:.2f} "
        f"L{s5_cx:.2f},{rail_y:.2f}"
    )
    body.append(path(rail_d, stroke=GRAY_DARK, sw=1.15, dash="4.0,2.5"))
    # Small leftward chevron confirming right-to-left cancel flow between right drop and Playback.
    body.append(arrow_head(320.0, rail_y, "left", GRAY_DARK, length=4.8, half_w=2.5))

    for cx_target in (s7_cx, s6_cx, s5_cx):
        # 259.5 -> 239.7 = 19.8 pt span; bare shaft = 14.6 pt >= 12.0 pt
        body.extend(straight_arrow(cx_target, rail_y, cx_target, r2_bot + EDGE_GAP, stroke=GRAY_DARK, sw=1.05, dash="3.2,2.1"))

    # PAPER knockout pill for the barge-in return rail, centered cleanly between Reasoning and Streaming TTS.
    bi_cx = (s5_cx + s6_cx) / 2.0  # 116.0 pt
    bi_w, bi_h = 85.0, 11.4
    body.append(no_stroke_rect(bi_cx - bi_w / 2.0, rail_y - bi_h / 2.0, bi_w, bi_h, fill=PAPER, rx=2.0))
    body.append(text(bi_cx, rail_y + 2.7, "barge-in cancels output", size=8.0, fill=GRAY_DARK))

    # Panel A bottom claim-status bar (cleanly parted around X_INT = 236.0 so zero text is crossed).
    chip_row_y = 274.2
    chip_h = 10.6
    label_row1_y = chip_row_y + 7.95
    body.extend(status_chip(10.0, chip_row_y, 12.2, chip_h, "M"))
    body.append(text(25.4, label_row1_y, "Measured: none (E-6b)", size=8.0, fill=INK, anchor="start"))

    body.extend(status_chip(108.5, chip_row_y, 11.8, chip_h, "R"))
    body.append(text(123.5, label_row1_y, "Reported", size=8.0, fill=INK, anchor="start"))

    body.extend(status_chip(162.5, chip_row_y, 14.8, chip_h, "R*"))
    body.append(text(180.5, label_row1_y, "Synth. PCM", size=8.0, fill=INK, anchor="start"))

    body.extend(status_chip(245.5, chip_row_y, 11.8, chip_h, "T"))
    body.append(text(260.5, label_row1_y, "Target or unrun", size=8.0, fill=INK, anchor="start"))

    label_row2_y = 295.4
    body.append(
        text(
            10.0,
            label_row2_y,
            "Do not sum stage bounds: chips and metrics differ.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            245.5,
            label_row2_y,
            "TTFA: first audible audio.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Outer border for Panel A (drawn last over tinted top/bottom fills for sharp rounded edges).
    body.append(rect(INNER_X0, pa_y, INNER_W, pa_h, fill="none", stroke=INK, sw=1.05, rx=pa_r))

    # 4. Inter-panel horizontal separator rule (bridge gap: y = 301.5 .. 321.5).
    bridge_y = 311.5
    body.append(line(INNER_X0, bridge_y, INNER_X1, bridge_y, stroke=GRAY_LIGHT, sw=0.85))

    # 5. Panel B: Synchronized interrupted six-lane turn slice (illustrative generic read-only query).
    pb_y = 321.5
    pb_h = 152.5
    pb_r = 4.0
    pb_hdr_h = 19.0
    pb_bot = pb_y + pb_h  # 474.0 pt
    body.append(no_stroke_rect(INNER_X0, pb_y, INNER_W, pb_h, fill=PAPER, rx=pb_r))
    body.extend(
        panel_header(
            INNER_X0,
            pb_y,
            INNER_W,
            pb_hdr_h,
            pb_r,
            badge="B",
            heading="Six-lane turn slice (interrupted generic query)",
            note="Illustrative, not to scale",
        )
    )

    gutter_x = 58.0
    lanes_top = pb_y + pb_hdr_h + 1.5  # 342.0 pt
    row_h = 17.4
    lanes = ["heard", "known", "thought", "did", "said", "meta"]
    lanes_bot = lanes_top + len(lanes) * row_h  # 446.4 pt

    # Subtle alternating lane fills and horizontal row dividers across the lane body.
    for idx, name in enumerate(lanes):
        ry = lanes_top + idx * row_h
        if idx % 2 == 1:
            body.append(no_stroke_rect(INNER_X0 + 0.6, ry, INNER_W - 1.2, row_h, fill=TINT))
        if idx > 0:
            body.append(line(INNER_X0 + 0.5, ry, INNER_X1 - 0.5, ry, stroke=GRAY_LIGHT, sw=0.85))
        body.append(text(gutter_x - 5.5, ry + row_h / 2.0 + 2.8, name, size=8.5, weight="bold", fill=INK, anchor="end"))

    body.append(line(gutter_x, lanes_top - 1.5, gutter_x, lanes_bot, stroke=GRAY_DARK, sw=0.95))
    body.append(line(INNER_X0 + 0.5, lanes_bot, INNER_X1 - 0.5, lanes_bot, stroke=GRAY_LIGHT, sw=0.85))

    # Shared continuous vertical interrupt cursor t_int running behind Panel B's event bar pills.
    axis_y = 453.2
    body.append(line(X_INT, rail_y, X_INT, axis_y + 3.2, stroke=ACCENT, sw=1.35, dash="5.5,2.2,1.6,2.2"))

    # Anchor diamond hub on Panel A's barge-in return rail and knockout pill in the inter-panel bridge.
    body.append(diamond(X_INT, rail_y, 4.3, fill=ACCENT, stroke=INK, sw=0.95))
    pill_w, pill_h = 84.0, 14.0
    body.append(
        rect(
            X_INT - pill_w / 2.0,
            bridge_y - pill_h / 2.0,
            pill_w,
            pill_h,
            fill=PAPER,
            stroke=ACCENT,
            sw=1.20,
            rx=7.0,
        )
    )
    body.append(t_sub_text(X_INT, bridge_y + 2.4, "int", ": hard interrupt", size=8.0, weight="bold", fill=INK))

    # Helper vertical band bounds for each lane's event bar.
    bar_h = 13.0

    def lane_bar_y(row_idx: int) -> tuple[float, float]:
        ry = lanes_top + row_idx * row_h
        by = ry + (row_h - bar_h) / 2.0
        return by, ry + row_h / 2.0 + 2.65

    # Lane 0: heard (initial request, brief dashed voice-onset stub, user barge-in from t_int).
    by, ty = lane_bar_y(0)
    body.append(rect(65.0, by, 66.0, bar_h, fill=TINT, stroke=INK, sw=0.95, rx=1.6))
    body.append(f'<path d="{left_rounded_rect_path(65.0, by, 2.8, bar_h, 1.6)}" fill="{GRAY_DARK}" stroke="none"/>')
    body.append(text(99.4, ty, "user request", size=8.0, fill=INK))

    body.append(rect(226.0, by + 1.0, 10.0, bar_h - 2.0, fill=PAPER, stroke=ACCENT, sw=0.90, dash="2.2,1.6"))
    body.append(rect(X_INT, by, 80.0, bar_h, fill=TINT, stroke=ACCENT, sw=1.15, rx=1.4))
    body.append(no_stroke_rect(X_INT + 0.5, by + 0.5, 2.8, bar_h - 1.0, fill=ACCENT))
    body.append(text(X_INT + 41.4, ty, "user barge-in", size=8.0, weight="bold", fill=INK))

    # Lane 1: known (policy scope retrieved while streaming recognition closes).
    by, ty = lane_bar_y(1)
    body.append(rect(92.0, by, 62.0, bar_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=1.6))
    body.append(text(123.0, ty, "policy scope", size=8.0, fill=INK))

    # Lane 2: thought (plan and streaming draft halted cleanly on t_int by perpendicular stop bar).
    by, ty = lane_bar_y(2)
    stop_x = X_INT
    body.append(rect(112.0, by, stop_x - 112.0, bar_h, fill=TINT, stroke=GRAY_DARK, sw=0.95, rx=1.5))
    body.append(line(stop_x, by - 0.9, stop_x, by + bar_h + 0.9, stroke=INK, sw=1.65))
    body.append(text((112.0 + stop_x) / 2.0, ty, "plan and draft reply", size=8.0, style="italic", fill=INK))

    # Lane 3: did (bold dark outline block with double left border for gated read-only query).
    by, ty = lane_bar_y(3)
    did_x, did_w = 124.0, 80.0
    body.append(rect(did_x, by, did_w, bar_h, fill=PAPER, stroke=INK, sw=1.45, rx=1.4))
    body.append(line(did_x + 3.6, by + 0.6, did_x + 3.6, by + bar_h - 0.6, stroke=INK, sw=0.95))
    body.append(text(did_x + 1.8 + did_w / 2.0, ty, "read-only query", size=8.0, weight="bold", fill=INK))

    # Lane 4: said (split at t_int into solid ACCENT spoken audio and hatched unspoken text saved).
    by, ty = lane_bar_y(4)
    sp_x0, sp_x1 = 162.0, X_INT
    un_x0, un_x1 = X_INT, 343.0
    body.append(rect(sp_x0, by, sp_x1 - sp_x0, bar_h, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(text((sp_x0 + sp_x1) / 2.0, ty, "spoken audio", size=8.0, weight="bold", fill=PAPER))

    body.append(no_stroke_rect(un_x0, by, un_x1 - un_x0, bar_h, fill=PAPER))
    body.append(diag_hatch_lines(un_x0, by, un_x1 - un_x0, bar_h, step=5.5, sw=0.85, stroke=GRAY_DARK, inset=0.55))
    body.append(rect(un_x0, by, un_x1 - un_x0, bar_h, fill="none", stroke=INK, sw=1.05))
    un_cx = (un_x0 + un_x1) / 2.0
    un_ko_w = 74.0
    body.append(no_stroke_rect(un_cx - un_ko_w / 2.0, by + 1.6, un_ko_w, bar_h - 3.2, fill=PAPER, rx=1.2))
    body.append(text(un_cx, ty, "unspoken text saved", size=8.0, fill=INK))
    # Heavy solid INK playout cursor seam marking the exact split inside said (crisp in B&W).
    body.append(line(X_INT, by - 1.2, X_INT, by + bar_h + 1.2, stroke=INK, sw=1.65))

    # Lane 5: meta (append-only baseline with diamond event ticks and tint-matched knockout halos).
    meta_cy = lanes_top + 5 * row_h + row_h / 2.0
    meta_ty = meta_cy + 2.65
    body.append(line(64.0, meta_cy, 347.0, meta_cy, stroke=GRAY_DARK, sw=0.90))

    body.append(diamond(68.0, meta_cy, 3.8, fill=GRAY_DARK, stroke=INK, sw=0.85))
    body.append(no_stroke_rect(73.6, meta_cy - 5.1, 39.5, 10.2, fill=TINT))
    body.append(text(75.4, meta_ty, "local mode", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(diamond(X_INT, meta_cy, 4.5, fill=ACCENT, stroke=INK, sw=1.00))
    body.append(no_stroke_rect(X_INT + 6.4, meta_cy - 5.3, 64.2, 10.6, fill=TINT))
    body.append(text(X_INT + 8.2, meta_ty, "interrupt logged", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.append(diamond(345.0, meta_cy, 3.8, fill=INK, stroke=INK, sw=0.85))
    body.append(no_stroke_rect(314.8, meta_cy - 5.1, 24.4, 10.2, fill=TINT))
    body.append(text(337.4, meta_ty, "sealed", size=8.0, fill=GRAY_DARK, anchor="end"))

    # Shared illustrative time axis beneath the six lanes.
    t0_x, tend_x = 64.0, 345.0
    body.extend(straight_arrow(t0_x, axis_y, 355.5, axis_y, stroke=INK, sw=0.95))
    body.append(line(t0_x, axis_y - 3.0, t0_x, axis_y + 3.0, stroke=INK, sw=0.95))
    body.append(line(X_INT, axis_y - 3.3, X_INT, axis_y + 3.3, stroke=ACCENT, sw=1.25))
    body.append(line(tend_x, axis_y - 3.0, tend_x, axis_y + 3.0, stroke=INK, sw=0.95))

    axis_lbl_y = 466.0
    body.append(t_sub_text(t0_x, axis_lbl_y, "0", size=8.0, fill=INK, anchor="start"))
    body.append(text((t0_x + X_INT) / 2.0, axis_lbl_y, "Turn time (illustrative)", size=8.0, style="italic", fill=GRAY_DARK))
    body.append(t_sub_text(X_INT, axis_lbl_y, "int", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(t_sub_text(tend_x + 2.0, axis_lbl_y, "end", size=8.0, fill=INK, anchor="end"))

    # Outer border for Panel B.
    body.append(rect(INNER_X0, pb_y, INNER_W, pb_h, fill="none", stroke=INK, sw=1.05, rx=pb_r))

    # 6. Single-row monochrome-safe swatch legend for Panel B lane marks.
    leg_y = 480.8
    sw_w, sw_h = 11.5, 7.8
    leg_ty = leg_y + 6.7

    lx = 19.8
    body.append(rect(lx, leg_y, sw_w, sw_h, fill=ACCENT, stroke=INK, sw=0.90))
    body.append(text(lx + sw_w + 4.0, leg_ty, "Spoken audio", size=8.0, fill=INK, anchor="start"))

    lx = 101.8
    body.append(no_stroke_rect(lx, leg_y, sw_w, sw_h, fill=PAPER))
    body.append(diag_hatch_lines(lx, leg_y, sw_w, sw_h, step=5.0, sw=0.85, stroke=GRAY_DARK, inset=0.45, phase=3.2))
    body.append(rect(lx, leg_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.90))
    body.append(text(lx + sw_w + 4.0, leg_ty, "Unspoken saved", size=8.0, fill=INK, anchor="start"))

    lx = 192.8
    body.append(rect(lx, leg_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.35))
    body.append(line(lx + 2.9, leg_y + 0.5, lx + 2.9, leg_y + sw_h - 0.5, stroke=INK, sw=0.85))
    body.append(text(lx + sw_w + 4.0, leg_ty, "Tool call (read-only)", size=8.0, fill=INK, anchor="start"))

    lx = 297.8
    body.append(diamond(lx + 4.2, leg_y + sw_h / 2.0, 3.9, fill=ACCENT, stroke=INK, sw=0.90))
    body.append(text(lx + 12.2, leg_ty, "Meta event", size=8.0, fill=INK, anchor="start"))

    # 7. Bordered two-line footer note (zero ledger IDs inside SVG text).
    foot_y, foot_h = 496.5, 28.0
    body.append(rect(INNER_X0, foot_y, INNER_W, foot_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.2))
    body.append(
        text(
            INNER_X0 + 5.8,
            foot_y + 11.2,
            "Neither ISR bench plays via speaker and mic (synthetic PCM, 32 ms 3-tap simulated echo).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            INNER_X0 + 5.8,
            foot_y + 22.0,
            "Bottom lanes show one illustrative generic read-only turn. See the sources in the caption.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(WIDTH_PT, HEIGHT_PT, body, TITLE, ALT)


def validate_source(src: str) -> None:
    """Assert typography, stroke floor, pure-vector, em-dash, ledger-ID, and alt-text invariants."""
    assert abs(WIDTH_PT - 367.2) < 0.2, f"unexpected width: {WIDTH_PT}"
    assert HEIGHT_PT <= 540.0, f"height exceeds 540.0 pt: {HEIGHT_PT}"
    assert "\u2014" not in src, "em dash U+2014 found in source SVG"
    assert "\u2014" not in ALT, "em dash U+2014 found in alt text"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "forbidden quote or brace in alt text"
    assert "<image" not in src.lower(), "raster <image> tag found"
    assert "<pattern" not in src.lower(), "<pattern> tag found"

    root = ET.fromstring(src)
    ledger_re = re.compile(r"\b(?:R-[A-Z0-9]+|X-\d+|L-\d+)\b")
    for elem in root.iter():
        tag = elem.tag.split("}", 1)[-1]
        if tag in ("text", "tspan"):
            ff = elem.attrib.get("font-family")
            if tag == "text":
                assert ff == FONT, f"unexpected font-family: {ff!r}"
            elif ff is not None:
                assert ff == FONT, f"unexpected tspan font-family: {ff!r}"
            fs_raw = elem.attrib.get("font-size")
            if fs_raw is not None:
                fs = float(fs_raw.replace("pt", "").strip())
                assert fs >= MIN_PT, f"font-size {fs} pt below {MIN_PT} pt"
            txt = "".join(elem.itertext())
            assert not ledger_re.search(txt), f"ledger ID leaked into SVG text: {txt!r}"
        sw_raw = elem.attrib.get("stroke-width")
        stroke = elem.attrib.get("stroke", "")
        if sw_raw is not None and stroke != "none":
            sw = float(sw_raw.replace("pt", "").strip())
            if sw > 0.0:
                assert sw >= MIN_STROKE_PT, f"stroke-width {sw} pt below {MIN_STROKE_PT} pt"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    src_svg = OUT_DIR / f"{SLUG}.src.svg"
    spec_md = OUT_DIR / f"{SLUG}.spec.md"

    content = build_svg()
    validate_source(content)
    src_svg.write_text(content, encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(SPEC_MD, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
