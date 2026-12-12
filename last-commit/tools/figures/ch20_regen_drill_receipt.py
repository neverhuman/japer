#!/usr/bin/env python3
"""Draw Figure 20-6: Clean-room technical regeneration drill receipt (W-17, 3 attempts).

Chapter 20 (Section 20.8, The Regeneration Drill) de-cluttered pure-vector
three-attempt empirical progression built strictly with tools/figures/theme.py
from verified experiment output in experiments/e09_regen_drill/summary.json:
- Preserves the crisp 3-attempt engineering progression:
  * Band A (Attempt 1: Initial manifest -> FAIL, 215.5 s): missing __init__.py
    causes ImportError on COMPONENT_ID -> Closure #1.
  * Band B (Attempt 2: Post-closure -> AUDIT CATCH, 153.4 s): appeared green
    locally (11/11), but cross-family audit caught retained stop-use derivatives
    (predictor, wire) and a source-text v2 check instead of live dispatch.
  * Band C (Attempt 3: Strict 9-file clean room -> PARTIAL HOLD, 119.3 s):
    0 bytes of 4 purged modules, rebuilt 5 modules (stdlib zoneinfo + Webhook
    v2), live v2 dispatch PASS (1/1; v1 neg ctrl FAIL), and surfaced Closure #2
    (hidden interface dependency: DeniedAction lived inside quarantined wire.py).
- Preserves the split Technical (PARTIAL HOLD) vs. diagonally hatched Legal
  (OPEN: US/UK/EU counsel) status bar.
- Moves raw 8-char SHA digests (54522084, 4f717203, 9ce6d282) and 5-word
  Jaccard decimals (0.0097, 0.0635, 0.1083) OUT of the main reading path into
  a clean, quiet footer receipt strip, opening generous whitespace and raising
  main story typography to 8.2-8.8 pt.

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero rasters, zero opacity, zero
ledger IDs inside artwork.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch20_regen_drill_receipt.py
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
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    MIN_PT,
    PAPER,
    PT_PER_IN,
    ROOT,
    TEXT_WIDTH_IN,
    finish,
    line,
    rect,
    svg,
    text,
)

SHADE = "#E6E6E3"
MIDDOT = "\u00b7"

FIG_ID = "fig-20-6"
SLUG = "fig-20-6-regen-drill-receipt"
SUMMARY_PATH = ROOT / "experiments" / "e09_regen_drill" / "summary.json"

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 532.0  # 7.39 in (<= 545.0 pt single-page KDP budget with caption)

TITLE = "Clean-room technical regeneration drill progression on the W-17 Export Service across three attempts"
DISPLAY_TITLE = "Clean-room regeneration drill"
BADGE_TEXT = "W-17 TECHNICAL DRILL (3 ATTEMPTS)"
DISPLAY_SUBTITLE = (
    f"W-17 Export Service (Dec 11, 2026)  {MIDDOT}  "
    "A failed regeneration drill is a result, with a closure list"
)

CAPTION = (
    "Figure 20-6. Three-attempt clean-room technical regeneration drill on the W-17 "
    "Export Service (Experiment E-9, December 11, 2026): Attempt 1 import failure, "
    "Attempt 2 derivative-inclusion audit catch, and Attempt 3 strict 9-file clean-room "
    "rebuild (live v2 dispatch PASS, Closure Item #2 on hidden DeniedAction interface "
    "dependency, legal counsel gate OPEN; SHA-256 and Jaccard audit values in footer)."
)

ALT = (
    "Three-band stacked pure-vector empirical progression titled Clean-room regeneration "
    "drill with a top-right dark badge reading W-17 TECHNICAL DRILL (3 ATTEMPTS) and a "
    "subtitle dating the W-17 Export Service drill to Dec 11, 2026 beside the maxim that "
    "a failed regeneration drill is a result, with a closure list. Below the header, a "
    "shaded context strip states the shared shocks: withdraw zone_resolver.py under a "
    "withdrawn grant and upgrade sink_client.py to Webhook Envelope v2 against an external "
    "sealed oracle. Band A at the top (Attempt 1: Initial manifest, 215.5 seconds, FAIL) "
    "traces three cards: Initial manifest purged zone_resolver and omitted __init__.py; "
    "Clean-room check confirmed 0 old-grant refs; Gate FAIL (rc=2) hit ImportError on "
    "COMPONENT_ID and emitted Closure #1 to add __init__.py. Band B in the middle "
    "(Attempt 2: Post-closure, 153.4 seconds, AUDIT CATCH) traces three cards: Flawed "
    "manifest added __init__.py while retaining stop-use predictor and wire modules; "
    "Local run appeared green at 11 of 11 service and oracle checks; Cross-family audit "
    "caught leaked derivatives and a v2 test that inspected source text instead of live "
    "dispatch. Band C below (Attempt 3: Strict 9-file clean room, 119.3 seconds, PARTIAL "
    "HOLD) traces three cards above a closure strip: Strict 9-file input excluded 100 "
    "percent of the four purged modules; Rebuild and taint rebuilt 5 modules using stdlib "
    "zoneinfo and Webhook v2 with 0 old-grant refs; Live oracles passed 1 of 1 live v2 "
    "dispatch while v1 negative control failed, with 10 of 11 service and 7 of 9 sealed "
    "oracle checks. The Closure Item #2 strip reports 3 behavioral fails hitting "
    "denied_actions[0].action because DeniedAction lived inside quarantined wire.py, "
    "requiring promotion into surviving models.py. Beneath Band C sits a split status bar "
    "pairing Technical PARTIAL HOLD on the left with diagonally hatched Legal status OPEN "
    "for US/UK/EU counsel review on the right. A quiet footer receipt strip preserves the "
    "exact withdrawn and rebuilt 8-character SHA prefixes, five-word Jaccard similarity "
    "decimals across all three attempts, and full-lab 59 of 66 score out of the main visual path."
)

SPEC = """# Figure 20-6: {title}

- **Figure ID:** {fig_id} (`figures/ch20/{slug}.svg`)
- **Title:** {title}
- **Kind:** De-cluttered three-band empirical progression diagram with emitted closure list, split technical-versus-legal status bar, and subtle cryptographic/Jaccard audit receipt footer
- **Elements:** Header with bold `10.5 pt` title `Clean-room regeneration drill`, dark top-right badge `W-17 TECHNICAL DRILL (3 ATTEMPTS)`, subtitle, and rule; clean shared-shock context strip (withdrawn `zone_resolver.py` + Webhook Envelope v2 upgrade, free of raw hashes); Band A (Attempt 1 FAIL: missing export -> Closure #1); Band B (Attempt 2 AUDIT CATCH: local green 11/11 -> cross-family audit catches leaked derivatives & literal v2 check); Band C (Attempt 3 PARTIAL HOLD: strict 9-file input -> rebuild & taint PASS -> live v2 dispatch PASS -> prominent Closure Item #2 exposing hidden `DeniedAction` dependency in quarantined `wire.py`); split bottom Technical (`PARTIAL HOLD`) versus diagonally hatched Legal (`OPEN`, US/UK/EU counsel) status bar; compact inline legend; and a quiet two-line footer receipt strip housing raw 8-char SHA prefixes (`54522084`, `4f717203`, `9ce6d282`) and Jaccard decimals (`0.0097`, `0.0635`, `0.1083`) cleanly outside the main narrative flow. Every label horizontal `Linux Biolinum O` at `>= 8.0 pt` (main story cards `8.2-8.6 pt`), every non-zero stroke `>= 0.85 pt`, zero rasters, zero opacity.
- **Section:** 20.8 The Regeneration Drill (`20.8.4` Reading the Result, `s08-the-regeneration-drill.md`)
- **Purpose:** Tell the memorable three-attempt clean-room regeneration story cleanly (missing export -> false-green audit catch -> hidden interface dependency exposed) while moving raw SHA hashes and Jaccard decimals out of the main reading path into a subtle audit receipt strip and keeping technical and legal gates strictly separated.
- **Data:** Read directly from `experiments/e09_regen_drill/summary.json`. Attempt 1 (`215.5 s`, FAIL, `ImportError: COMPONENT_ID`, Jaccard `0.0097`, SHA `4f717203`); Attempt 2 (`153.4 s`, AUDIT CATCH, `11/11` local service & oracle, Jaccard `0.0635`); Attempt 3 (`119.3 s`, PARTIAL HOLD, 9-file allowlist with 4 excluded modules verified absent, 5 modules rebuilt, `0` old-grant refs, Jaccard `0.1083`, SHA `9ce6d282`, `1/1` live behavioral v2 dispatch PASS with v1 negative control FAIL, `10/11` service, `7/9` sealed oracle, `59/66` full lab suite, emitting Closure Item #2 on `DeniedAction` in quarantined `wire.py`); withdrawn `zone_resolver.py` SHA `54522084`; US/UK/EU legal clean-room review OPEN (`[COUNSEL]`, `[A-06]`).
- **The one thing to see:** Each clean-room drill attempt exposes a deeper layer of undocumented capability (a missing export, leaked derivatives hidden by a local green check, and a hidden `DeniedAction` interface inside quarantined code), yielding concrete closure items while leaving legal review cleanly separated.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_regen_drill_receipt.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT
assert "{" not in ALT and "}" not in ALT
for _n, _v in (("TITLE", TITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _v, f"Em dash found in {_n}"


def load_summary() -> dict[str, Any]:
    with SUMMARY_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def clip_diag_hatch(x: float, y: float, w: float, h: float, step: float = 5.4, stroke: str = GRAY_DARK, sw: float = 0.85) -> list[str]:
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


def circle_x(cx: float, cy: float, r: float, stroke: str = INK, fill: str = PAPER) -> list[str]:
    d = r * 0.52
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="1.05"/>',
        line(cx - d, cy - d, cx + d, cy + d, stroke=stroke, sw=1.05),
        line(cx - d, cy + d, cx + d, cy - d, stroke=stroke, sw=1.05),
    ]


def circle_half(cx: float, cy: float, r: float, stroke: str = INK, fill: str = ACCENT) -> list[str]:
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{stroke}" stroke-width="1.05"/>',
        f'<path d="M{cx:.2f},{cy - r:.2f} A{r:.2f},{r:.2f} 0 0,0 {cx:.2f},{cy + r:.2f} Z" fill="{fill}" stroke="none"/>',
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{stroke}" stroke-width="1.05"/>',
    ]


def hollow_diamond(cx: float, cy: float, r: float, stroke: str = INK, fill: str = PAPER) -> str:
    pts = f"{cx:.2f},{cy - r:.2f} {cx + r:.2f},{cy:.2f} {cx:.2f},{cy + r:.2f} {cx - r:.2f},{cy:.2f}"
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.15"/>'


def arrow_right(x1: float, y: float, x2: float, stroke: str = INK, sw: float = 1.15) -> list[str]:
    hl, hw = 4.6, 2.6
    return [
        line(x1, y, x2 - hl, y, stroke=stroke, sw=sw),
        f'<polygon points="{x2:.2f},{y:.2f} {x2 - hl:.2f},{y - hw:.2f} {x2 - hl:.2f},{y + hw:.2f}" fill="{stroke}" stroke="none"/>',
    ]


def arrow_down(x: float, y1: float, y2: float, stroke: str = INK, sw: float = 1.25) -> list[str]:
    hl, hw = 4.5, 2.8
    return [
        line(x, y1, x, y2 - hl, stroke=stroke, sw=sw),
        f'<polygon points="{x:.2f},{y2:.2f} {x - hw:.2f},{y2 - hl:.2f} {x + hw:.2f},{y2 - hl:.2f}" fill="{stroke}" stroke="none"/>',
    ]


def draw_card(
    x: float, y: float, w: float, h: float,
    hdr: str, lines: list[str],
    hdr_fill: str = SHADE, hdr_text: str = INK,
    border: str = GRAY_DARK, dash: str = "",
) -> list[str]:
    out: list[str] = [
        rect(x, y, w, h, fill=PAPER, stroke=border, sw=0.85, dash=dash),
        rect(x, y, w, 15.0, fill=hdr_fill, stroke=border, sw=0.85),
        text(x + 4.8, y + 10.6, hdr, size=8.2, weight="bold", fill=hdr_text, anchor="start"),
    ]
    ly = y + 26.8
    step = 11.8
    for ln in lines:
        out.append(text(x + 4.8, ly, ln, size=8.2, fill=INK, anchor="start"))
        ly += step
    return out


def draw(summary: dict[str, Any]) -> str:
    a1 = summary["attempt_1_initial_manifest"]
    a2 = summary["attempt_2_post_closure"]
    a3 = summary["attempt_3_strict_clean_room"]

    a1_wall = float(a1["wall_s"])
    a1_jac = float(a1["taint_audit"]["five_word_shingle_jaccard_vs_withdrawn"])
    a1_sha = a1["taint_audit"]["regenerated_sha256"][:8]
    withdrawn_sha = a3["taint_audit"]["withdrawn_sha256"][:8]

    a2_wall = float(a2["timings_seconds"]["total_wall_s"])
    a2_jac = float(a2["taint_audit"]["five_word_shingle_jaccard_vs_withdrawn"])

    a3_wall = float(a3["timings_seconds"]["total_wall_s"])
    a3_jac = float(a3["taint_audit"]["five_word_shingle_jaccard_vs_withdrawn"])
    a3_sha = a3["taint_audit"]["regenerated_sha256"][:8]
    a3_v = a3["verification"]
    a3_svc = f"{a3_v['service_suite_passed']}/{a3_v['service_suite_passed'] + a3_v['service_suite_failed']}"
    a3_ora = f"{a3_v['sealed_oracle_passed']}/{a3_v['sealed_oracle_passed'] + a3_v['sealed_oracle_failed']}"
    a3_v2 = f"{a3_v['v2_behavioral_dispatch_passed']}/{a3_v['v2_behavioral_dispatch_passed'] + a3_v['v2_behavioral_dispatch_failed']}"
    a3_full = f"{a3_v['full_lab_suite_passed']}/{a3_v['full_lab_suite_passed'] + a3_v['full_lab_suite_failed']}"

    mx = 6.0
    right = W - mx  # 361.2
    cw = right - mx  # 355.2
    body: list[str] = [rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16.5, DISPLAY_TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    bw, bh = 166.0, 15.0
    body.append(rect(right - bw, 5.0, bw, bh, fill=INK, stroke=INK, sw=0.90, rx=1.8))
    body.append(text(right - bw / 2.0, 15.5, BADGE_TEXT, size=8.1, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx, 29.6, DISPLAY_SUBTITLE, size=8.2, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.6, right, 35.6, stroke=INK, sw=1.05))

    # ── Shared shock strip (CLEAN — raw SHA moved to footer receipt strip!) ──
    sy, sh = 41.0, 26.5
    body.append(rect(mx, sy, cw, sh, fill=SHADE, stroke=INK, sw=0.90))
    body.append(rect(mx, sy, 3.4, sh, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            mx + 8.5,
            sy + 10.8,
            "Shared shocks: withdraw zone_resolver.py (withdrawn grant) + upgrade",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 8.5,
            sy + 22.0,
            "sink_client.py to Webhook Envelope v2 against an isolated external oracle.",
            size=8.2,
            fill=INK,
            anchor="start",
        )
    )

    # 3-card horizontal geometry inside band (cw = 355.2; 3 cards of 105 + 2 gaps of 14 = 343 -> 6.1 pt inset)
    ix = mx + 6.1
    card_w = 105.0
    gap = 14.0
    cx1 = ix
    cx2 = cx1 + card_w + gap
    cx3 = cx2 + card_w + gap

    # =========================================================================
    # BAND A: Attempt 1 (Initial manifest -> FAIL)
    # =========================================================================
    ay, ah = 73.5, 83.0
    body.append(rect(mx, ay, cw, ah, fill=PAPER, stroke=INK, sw=1.05, dash="4.0,2.2"))
    body.append(rect(mx, ay, cw, 18.0, fill=SHADE, stroke=INK, sw=0.90))
    body.append(rect(mx + 4.5, ay + 2.5, 13.0, 13.0, fill=INK, stroke=INK, sw=0.85, rx=1.4))
    body.append(text(mx + 11.0, ay + 11.8, "A", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx + 22.5, ay + 12.2, "Attempt 1: Initial manifest", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(right - 52.0, ay + 12.2, f"Wall: {a1_wall:.1f} s", size=8.1, fill=GRAY_DARK, anchor="end"))
    body.append(rect(right - 46.0, ay + 2.4, 42.0, 13.2, fill=PAPER, stroke=INK, sw=0.95, rx=1.5))
    body.extend(circle_x(right - 38.0, ay + 9.0, 3.6, stroke=INK, fill=PAPER))
    body.append(text(right - 19.0, ay + 11.9, "FAIL", size=8.1, weight="bold", fill=INK, anchor="middle"))

    c_y = ay + 22.5
    c_h = 55.5
    body.extend(draw_card(cx1, c_y, card_w, c_h, "1. Initial manifest", [
        "Purged zone_resolver",
        "Omitted __init__.py",
        "from asset manifest",
    ]))
    body.extend(arrow_right(cx1 + card_w + 1.5, c_y + c_h / 2.0, cx2 - 1.5, stroke=INK))
    body.extend(draw_card(cx2, c_y, card_w, c_h, "2. Taint check: PASS", [
        "0 old-grant refs",
        "Clean rebuild;",
        "no source carryover",
    ]))
    body.extend(arrow_right(cx2 + card_w + 1.5, c_y + c_h / 2.0, cx3 - 1.5, stroke=INK))
    body.extend(draw_card(cx3, c_y, card_w, c_h, "3. Gate: FAIL (rc=2)", [
        "Missing export:",
        "COMPONENT_ID",
        "Closure #1: +__init__",
    ], hdr_fill=INK, hdr_text=PAPER, border=INK))

    # Down bridge A -> B
    body.extend(arrow_down(mx + 58.0, ay + ah + 0.5, 168.0, stroke=INK))
    body.append(text(mx + 66.0, 164.6, "Applied Closure #1 (+service/__init__.py)", size=8.2, style="italic", fill=GRAY_DARK, anchor="start"))

    # =========================================================================
    # BAND B: Attempt 2 (Post-closure -> AUDIT CATCH)
    # =========================================================================
    by, bh2 = 169.0, 83.0
    body.append(rect(mx, by, cw, bh2, fill=PAPER, stroke=GRAY_DARK, sw=1.05, dash="2.2,2.2"))
    body.append(rect(mx, by, cw, 18.0, fill=SHADE, stroke=GRAY_DARK, sw=0.90))
    body.append(rect(mx + 4.5, by + 2.5, 13.0, 13.0, fill=GRAY_DARK, stroke=GRAY_DARK, sw=0.85, rx=1.4))
    body.append(text(mx + 11.0, by + 11.8, "B", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx + 22.5, by + 12.2, "Attempt 2: Post-closure", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(right - 78.0, by + 12.2, f"Wall: {a2_wall:.1f} s", size=8.1, fill=GRAY_DARK, anchor="end"))
    body.append(rect(right - 72.0, by + 2.4, 68.0, 13.2, fill=PAPER, stroke=INK, sw=0.95, rx=1.5))
    body.append(text(right - 38.0, by + 11.9, "AUDIT CATCH", size=8.1, weight="bold", fill=INK, anchor="middle"))

    c_y = by + 22.5
    body.extend(draw_card(cx1, c_y, card_w, c_h, "1. Flawed manifest", [
        "Added __init__.py,",
        "but kept stop-use",
        "predictor & wire",
    ]))
    body.extend(arrow_right(cx1 + card_w + 1.5, c_y + c_h / 2.0, cx2 - 1.5, stroke=GRAY_DARK))
    body.extend(draw_card(cx2, c_y, card_w, c_h, "2. Local score: green", [
        "11/11 svc & oracle",
        "0 old-grant refs",
        "Appeared green locally",
    ]))
    body.extend(arrow_right(cx2 + card_w + 1.5, c_y + c_h / 2.0, cx3 - 1.5, stroke=GRAY_DARK))
    body.extend(draw_card(cx3, c_y, card_w, c_h, "3. Cross-family audit", [
        "Derivatives leaked;",
        "v2 test read text,",
        "not live dispatch",
    ], hdr_fill=GRAY_DARK, hdr_text=PAPER, border=INK))

    # Down bridge B -> C
    body.extend(arrow_down(mx + 58.0, by + bh2 + 0.5, 263.5, stroke=ACCENT, sw=1.40))
    body.append(text(mx + 66.0, 260.0, "Purged all 4 derivatives + added live v2 dispatch test", size=8.3, weight="bold", fill=ACCENT, anchor="start"))

    # =========================================================================
    # BAND C: Attempt 3 (Strict 9-file clean room -> PARTIAL HOLD + Closure #2)
    # =========================================================================
    cy, ch3 = 264.5, 131.5
    body.append(rect(mx, cy, cw, ch3, fill=PAPER, stroke=INK, sw=1.30))
    body.append(rect(mx, cy, cw, 18.5, fill=ACCENT, stroke=INK, sw=1.00))
    body.append(rect(mx + 4.5, cy + 2.8, 13.0, 13.0, fill=PAPER, stroke=INK, sw=0.85, rx=1.4))
    body.append(text(mx + 11.0, cy + 12.1, "C", size=8.2, weight="bold", fill=ACCENT, anchor="middle"))
    body.append(text(mx + 22.5, cy + 12.4, "Attempt 3: Strict 9-file clean room", size=8.6, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(right - 82.0, cy + 12.4, f"Wall: {a3_wall:.1f} s", size=8.1, fill=PAPER, anchor="end"))
    body.append(rect(right - 76.0, cy + 2.6, 72.0, 13.3, fill=PAPER, stroke=INK, sw=0.95, rx=1.5))
    body.append(text(right - 40.0, cy + 12.1, "PARTIAL HOLD", size=8.1, weight="bold", fill=INK, anchor="middle"))

    c3_y = cy + 23.0
    c3_h = 58.5
    body.extend(draw_card(cx1, c3_y, card_w, c3_h, "1. Strict 9-file input", [
        "0 bytes of 4 purged",
        "modules supplied",
        "(taint-free input)",
    ], border=INK))
    body.extend(arrow_right(cx1 + card_w + 1.5, c3_y + c3_h / 2.0, cx2 - 1.5, stroke=ACCENT, sw=1.25))
    body.extend(draw_card(cx2, c3_y, card_w, c3_h, "2. Rebuild & taint", [
        "Rebuilt 5 modules",
        "stdlib zoneinfo + v2",
        "0 old-grant refs",
    ], border=INK))
    body.extend(arrow_right(cx2 + card_w + 1.5, c3_y + c3_h / 2.0, cx3 - 1.5, stroke=ACCENT, sw=1.25))
    body.extend(draw_card(cx3, c3_y, card_w, c3_h, "3. Live oracles", [
        f"Live v2: {a3_v2} PASS",
        "v1 neg ctrl: FAIL",
        f"Svc {a3_svc} {MIDDOT} Ora {a3_ora}",
    ], hdr_fill=ACCENT, hdr_text=PAPER, border=INK))

    # Closure Item #2 banner inside Band C
    cl_y, cl_h = cy + 87.5, 38.0
    body.append(rect(ix, cl_y, cw - 12.2, cl_h, fill=SHADE, stroke=INK, sw=0.90))
    body.append(rect(ix, cl_y, 3.4, cl_h, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(ix + 7.5, cl_y + 4.5, 74.0, 12.8, fill=ACCENT, stroke=INK, sw=0.85, rx=1.4))
    body.append(text(ix + 44.5, cl_y + 13.7, "CLOSURE ITEM #2", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            ix + 87.0,
            cl_y + 13.7,
            "3 fails hit denied_actions[0].action (str vs. obj)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            ix + 7.5,
            cl_y + 30.8,
            "Root cause: DeniedAction lived inside quarantined wire.py; promote into models.py.",
            size=8.2,
            fill=INK,
            anchor="start",
        )
    )

    # =========================================================================
    # SPLIT BOTTOM STATUS BAR (Technical vs. Legal)
    # =========================================================================
    sty, sth = 403.5, 54.0
    mid_x = mx + cw / 2.0
    body.append(rect(mx, sty, cw / 2.0, sth, fill=SHADE, stroke="none", sw=0))
    body.append(rect(mx, sty, 3.6, sth, fill=ACCENT, stroke="none", sw=0))
    body.extend(circle_half(mx + 15.5, sty + 17.5, 5.2, stroke=INK, fill=ACCENT))
    body.append(text(mx + 26.5, sty + 20.4, "Technical: PARTIAL HOLD", size=8.7, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx + 10.5, sty + 35.0, "Live v2 dispatch PASS; taint PASS;", size=8.2, fill=INK, anchor="start"))
    body.append(text(mx + 10.5, sty + 46.8, "Closure #2 + 2 ledger tests open.", size=8.2, fill=INK, anchor="start"))

    body.append(rect(mid_x, sty, cw / 2.0, sth, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(mid_x, sty, cw / 2.0, sth, step=5.6, stroke=GRAY_LIGHT, sw=0.85))
    pl_x, pl_y, pl_w, pl_h = mid_x + 7.5, sty + 6.5, cw / 2.0 - 15.0, sth - 13.0
    body.append(rect(pl_x, pl_y, pl_w, pl_h, fill=PAPER, stroke=INK, sw=0.95))
    body.append(hollow_diamond(pl_x + 11.5, pl_y + 14.0, 4.6, stroke=INK, fill=PAPER))
    body.append(text(pl_x + 21.5, pl_y + 17.0, "Legal status: OPEN", size=8.7, weight="bold", fill=INK, anchor="start"))
    body.append(text(pl_x + 8.5, pl_y + 32.5, "Requires US/UK/EU counsel", size=8.2, fill=INK, anchor="start"))

    body.append(rect(mx, sty, cw, sth, fill="none", stroke=INK, sw=1.30))
    body.append(line(mid_x, sty, mid_x, sty + sth, stroke=INK, sw=1.30))

    # Inline B&W-safe legend
    leg_y = 472.5
    body.extend(circle_x(mx + 6.0, leg_y - 2.8, 3.6, stroke=INK, fill=PAPER))
    body.append(text(mx + 13.5, leg_y, "Drill fail", size=8.2, fill=INK, anchor="start"))
    body.append(rect(mx + 62.0, leg_y - 6.8, 10.0, 8.0, fill=PAPER, stroke=INK, sw=0.90, dash="2.2,1.6"))
    body.append(text(mx + 76.0, leg_y, "Audit catch", size=8.2, fill=INK, anchor="start"))
    body.extend(circle_half(mx + 144.0, leg_y - 2.8, 3.6, stroke=INK, fill=ACCENT))
    body.append(text(mx + 151.5, leg_y, "Partial hold (closure)", size=8.2, fill=INK, anchor="start"))
    body.append(hollow_diamond(mx + 260.0, leg_y - 2.8, 3.8, stroke=INK, fill=PAPER))
    body.append(text(mx + 268.0, leg_y, "Counsel gate open", size=8.2, fill=INK, anchor="start"))

    # =========================================================================
    # SUBTLE FOOTER AUDIT RECEIPT STRIP (SHAs + Jaccard moved out of main path!)
    # =========================================================================
    body.append(line(mx, 482.5, right, 482.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            495.0,
            f"Audit receipt (SHAs & 5-word Jaccard): withdrawn {withdrawn_sha}  {MIDDOT}  Att. 1: {a1_sha} ({a1_jac:.4f})",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            506.2,
            f"Att. 2: ({a2_jac:.4f})  {MIDDOT}  Att. 3: {a3_sha} ({a3_jac:.4f}, full lab {a3_full}).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            520.0,
            "Companion lab drill (experiments/e09_regen_drill/); production drill and legal clean-room review remain open.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def self_check_svg(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert "opacity=" not in src_text.lower(), "Transparency forbidden for KDP print"
    assert not re.search(r"\b[ERXL]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    fonts = [float(m) for m in re.findall(r'font-size="([0-9.]+)"', src_text)]
    assert fonts and min(fonts) >= MIN_PT, f"Font below {MIN_PT} pt: {min(fonts) if fonts else None}"
    strokes = [float(m) for m in re.findall(r'stroke-width="([0-9.]+)"', src_text) if float(m) > 0.0]
    assert strokes and min(strokes) >= 0.85, f"Non-zero stroke below 0.85 pt: {min(strokes) if strokes else None}"


def main() -> int:
    summary = load_summary()
    dest = FIGURES / "ch20" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")

    src_text = draw(summary)
    self_check_svg(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_path = dest.with_name(dest.name + ".spec.md")
    spec_path.write_text(SPEC.format(fig_id=FIG_ID, slug=SLUG, title=TITLE, caption=CAPTION, alt=ALT), encoding="utf-8")
    print(f"ch20_regen_drill_receipt: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
