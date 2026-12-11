#!/usr/bin/env python3
"""Draw Figure 20-6: Clean-room technical regeneration drill receipt (W-17, 3 attempts).

Chapter 20 (Section 20.8, The Regeneration Drill) pure-vector three-attempt
empirical receipt built strictly with tools/figures/theme.py from verified
experiment output in experiments/e09_regen_drill/summary.json:

- Top badge: CLEAN-ROOM TECHNICAL DRILL (W-17)
- Shared shock strip: withdrawn zone_resolver.py (grant-tz-helper-v1,
  SHA 54522084) plus webhook sink upgrade to Envelope v2 inside an isolated
  clean-room workspace with an external sealed oracle.
- Band A (Attempt 1: Initial manifest, FAIL, 215.5 s): omitted service/__init__.py,
  taint purge PASS (0 old refs, Jaccard 0.0097), ImportError on COMPONENT_ID (rc=2).
- Band B (Attempt 2: Post-closure, AUDIT CATCH, 153.4 s): added service/__init__.py
  and passed 11/11 service & oracle locally, but independent cross-family audit caught
  that stop-use derivatives (predictor.py, wire.py) remained in the builder manifest
  and the v2 check inspected source literals rather than live dispatch.
- Band C (Attempt 3: Strict derivative-purged 9-file allowlist, PARTIAL HOLD, 119.3 s):
  excluded all 4 withdrawn/derivative modules (0 bytes supplied), rebuilt 5 modules
  (stdlib zoneinfo + Webhook v2), passed taint purge (0 old refs, Jaccard 0.1083) and
  live behavioral v2 dispatch (1/1 PASS; v1 negative control FAIL), passed 10/11
  service and 7/9 sealed oracle checks, and surfaced Closure Item #2: DeniedAction
  lived inside quarantined wire.py rather than surviving models.py / contract.
- Split bottom status bar: Technical drill PARTIAL HOLD (live v2 PASS; Closure #2 +
  2 ledger tests open) beside diagonally hatched Legal clean-room status OPEN
  (requires US/UK/EU counsel review).

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero raster tags, zero SVG
patterns, zero transparency attributes, zero ledger IDs inside artwork.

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
H = 538.0  # 7.47 in (<= 545.0 pt single-page KDP budget with caption)

TITLE = "Clean-room technical regeneration drill receipt on the W-17 Export Service across three attempts"
DISPLAY_TITLE = "Clean-room regeneration drill receipt"
BADGE_TEXT = "CLEAN-ROOM TECHNICAL DRILL (W-17)"
DISPLAY_SUBTITLE = (
    f"W-17 Export Service (Dec 11, 2026)  {MIDDOT}  "
    "A failed regeneration drill is a result, with a closure list"
)

CAPTION = (
    "Figure 20-6. Three-attempt clean-room technical regeneration drill receipt on "
    "the W-17 Export Service (Experiment E-9, December 11, 2026): Attempt 1 import "
    "failure, Attempt 2 derivative-inclusion audit catch, and Attempt 3 strict "
    "9-file derivative-purged rebuild (live v2 dispatch PASS, closure item on "
    "DeniedAction schema, legal counsel gate OPEN)."
)

ALT = (
    "Three-band stacked pure-vector empirical drill receipt titled Clean-room "
    "regeneration drill receipt with an inverted black top-right badge reading "
    "CLEAN-ROOM TECHNICAL DRILL (W-17) and a subtitle dating the W-17 Export "
    "Service drill to Dec 11, 2026 beside the maxim that a failed regeneration "
    "drill is a result, with a closure list. Below the header, a shaded context "
    "strip states the shared shocks: withdrawn grant grant-tz-helper-v1 on "
    "zone_resolver.py (SHA 54522084) removed plus webhook sink_client.py upgraded "
    "to Envelope v2 against an isolated external oracle. Band A at the top, with "
    "a dashed border and shaded gray header reading Attempt 1: Initial manifest, "
    "Wall 215.5 s, and a hatched-tab FAIL badge, holds three cards: Manifest "
    "withdrew zone_resolver.py and omitted service/__init__.py; Taint purge PASS "
    "with 0 old refs, Jaccard 0.0097, and distinct SHA 4f717203; Gate FAIL rc=2 "
    "hit ImportError on COMPONENT_ID and emitted Closure #1 to add __init__.py. "
    "Band B in the middle, with a dashed border and gray header reading Attempt 2: "
    "Post-closure manifest, Wall 153.4 s, and an AUDIT CATCH pill, holds three "
    "cards: Manifest added service/__init__.py while retaining derivatives "
    "predictor.py and wire.py; Local run scored 11/11 service and 11/11 oracle "
    "with 0 old refs and Jaccard 0.0635; Cross-family audit flagged that stop-use "
    "derivatives were not excluded and the v2 check inspected source literals "
    "rather than live dispatch. Band C below, framed in heavy black with a solid "
    "teal header reading Attempt 3: Strict 9-file derivative-purged, Wall 119.3 s, "
    "and a white PARTIAL HOLD pill, holds three cards above a closure strip: "
    "Strict 9-file input excluded 100 percent of zone_resolver, predictor, wire, "
    "and __init__; Rebuild and Taint PASS rebuilt 5 modules using stdlib zoneinfo "
    "and Webhook v2 with 0 old refs, Jaccard 0.1083, and distinct SHA 9ce6d282; "
    "Live Oracles passed 1/1 live behavioral v2 dispatch while v1 negative control "
    "failed, plus 10/11 service and 7/9 sealed oracle checks. Across the bottom of "
    "Band C, a shaded strip with a teal left bar labeled CLOSURE ITEM #2 reports "
    "that 3 behavioral failures (1 service and 2 sealed oracle) hit "
    "denied_actions[0].action because DeniedAction lived inside excluded wire.py, "
    "requiring promotion of CycleReport and DeniedAction into surviving models.py "
    "and contract. Beneath Band C sits a split bottom status bar: the left shaded "
    "half with a teal bar reads Technical drill: PARTIAL HOLD, live v2 PASS, "
    "Closure #2 and 2 governance tests open; the right diagonally hatched half "
    "with a white plate reads Legal clean-room status: OPEN, requires US/UK/EU "
    "counsel review. A four-item inline legend and two-line italic footer cite "
    "companion/w17-lab/ and experiments/e09_regen_drill/."
)

SPEC = """# Figure 20-6: {title}

- **Figure ID:** {fig_id} (`figures/ch20/{slug}.svg`)
- **Title:** {title}
- **Kind:** Three-band stacked empirical execution receipt with cross-family audit disclosure, emitted closure item, and split technical-versus-legal status bar
- **Elements:** Header with inverted top-right badge and subtitle; shared shock strip (withdrawn `zone_resolver.py` + Webhook Envelope v2 upgrade); Band A (Attempt 1 FAIL, 3 horizontal step cards, Closure #1 callout); Band B (Attempt 2 AUDIT CATCH, 3 cards documenting derivative leakage and literal v2 check); Band C (Attempt 3 PARTIAL HOLD, 3 cards for strict 9-file allowlist, rebuild/taint SHA, live v2 dispatch, plus Closure Item #2 banner); split bottom Technical (`PARTIAL HOLD`) versus diagonally hatched Legal (`OPEN`, US/UK/EU counsel) status bar; 4-item inline B&W-safe legend and 2-line italic footer.
- **Section:** 20.8 The Regeneration Drill (`20.8.4` Reading the Result, `s08-the-regeneration-drill.md`)
- **Purpose:** Present the complete three-attempt empirical clean-room drill on executable W-17 (`experiments/e09_regen_drill/summary.json`), showing Attempt 1's manifest-omission import failure, Attempt 2's cross-family derivative-inclusion audit catch, and Attempt 3's strict 9-file derivative-purged rebuild (which passed live behavioral Webhook v2 dispatch while surfacing an undocumented `DeniedAction` schema trapped in quarantined `service/wire.py`), keeping technical and legal gates strictly separated.
- **Data:** Read directly from `experiments/e09_regen_drill/summary.json`. Attempt 1 (`215.5 s`, FAIL, `ImportError: COMPONENT_ID`, Jaccard `0.0097`, SHA `4f717203`); Attempt 2 (`153.4 s`, AUDIT CATCH, `11/11` local service & oracle, Jaccard `0.0635`, cross-family audit flagged derivatives `predictor.py`/`wire.py` in manifest and literal v2 check); Attempt 3 (`119.25 s`, PARTIAL HOLD, 9 non-tainted files only with 4 excluded modules verified absent, 5 modules rebuilt, `0` old-grant refs, Jaccard `0.1083`, SHA `9ce6d282`, `1/1` live behavioral v2 dispatch PASS with v1 negative control FAIL, `10/11` service, `7/9` sealed oracle, `59/66` full lab suite, emitting Closure Item #2 to promote `CycleReport` and `DeniedAction` into surviving `service/models.py` and contract); US/UK/EU legal clean-room review OPEN (`[COUNSEL]`, `[A-06]`).
- **The one thing to see:** Strict derivative exclusion turns a seemingly green rebuild into a sharper engineering receipt: live Webhook v2 dispatch passes with zero tainted references while surfacing a hidden contract boundary (`DeniedAction` trapped inside a quarantined derivative), proving why failed or partial drills emit concrete closure lists and never substitute for legal review.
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


def clip_diag_hatch(
    x: float, y: float, w: float, h: float,
    step: float = 5.4, stroke: str = GRAY_DARK, sw: float = 0.85,
) -> list[str]:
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
    hl = 4.6
    hw = 2.6
    return [
        line(x1, y, x2 - hl, y, stroke=stroke, sw=sw),
        f'<polygon points="{x2:.2f},{y:.2f} {x2 - hl:.2f},{y - hw:.2f} {x2 - hl:.2f},{y + hw:.2f}" fill="{stroke}" stroke="none"/>',
    ]


def arrow_down(x: float, y1: float, y2: float, stroke: str = INK, sw: float = 1.25) -> list[str]:
    hl = 4.5
    hw = 2.8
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
    out: list[str] = []
    out.append(rect(x, y, w, h, fill=PAPER, stroke=border, sw=0.85, dash=dash))
    hh = 14.5
    out.append(rect(x, y, w, hh, fill=hdr_fill, stroke=border, sw=0.85))
    out.append(text(x + 4.5, y + 10.3, hdr, size=8.0, weight="bold", fill=hdr_text, anchor="start"))
    ly = y + hh + 11.4
    step = 11.2
    for ln in lines:
        out.append(text(x + 4.5, ly, ln, size=8.0, fill=INK, anchor="start"))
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

    mx = 7.6
    right = W - mx  # 359.6
    cw = right - mx  # 352.0
    body: list[str] = []

    # Opaque paper backdrop
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header
    body.append(text(mx, 16.0, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    bw, bh = 166.0, 14.5
    body.append(rect(right - bw, 5.5, bw, bh, fill=INK, stroke=INK, sw=0.90))
    body.append(text(right - bw / 2.0, 15.6, BADGE_TEXT, size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx, 28.8, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.5, right, 34.5, stroke=INK, sw=1.10))

    # Shared shock strip
    sy, sh = 39.5, 27.0
    body.append(rect(mx, sy, cw, sh, fill=SHADE, stroke=INK, sw=0.90))
    body.append(rect(mx, sy, 3.2, sh, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            mx + 8.0,
            sy + 10.8,
            f"Shared shocks: withdraw zone_resolver.py (grant-tz-helper-v1, SHA {withdrawn_sha})",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 8.0,
            sy + 22.0,
            "+ upgrade sink_client.py to Webhook Envelope v2 against isolated external oracle",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Card horizontal geometry (3 cards + 2 arrows inside inner band width 340.0 pt)
    ix = mx + 6.0  # 13.6
    card_w = 104.0
    gap = 14.0
    cx1 = ix
    cx2 = cx1 + card_w + gap
    cx3 = cx2 + card_w + gap  # ends at 13.6 + 312 + 28 = 353.6 (6 pt inside right=359.6)

    # =========================================================================
    # BAND A: Attempt 1 (Initial manifest -> FAIL)
    # =========================================================================
    ay, ah = 72.5, 86.0
    body.append(rect(mx, ay, cw, ah, fill=PAPER, stroke=INK, sw=1.05, dash="4.0,2.2"))
    body.append(rect(mx, ay, cw, 18.0, fill=SHADE, stroke=INK, sw=0.90))
    body.append(rect(mx + 4.5, ay + 2.5, 13.0, 13.0, fill=INK, stroke=INK, sw=0.85))
    body.append(text(mx + 11.0, ay + 11.8, "A", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx + 22.5, ay + 12.0, "Attempt 1: Initial manifest", size=8.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(right - 52.0, ay + 12.0, f"Wall: {a1_wall:.1f} s", size=8.0, fill=GRAY_DARK, anchor="end"))
    # FAIL pill
    body.append(rect(right - 46.0, ay + 2.4, 42.0, 13.2, fill=PAPER, stroke=INK, sw=0.95, rx=1.5))
    body.extend(circle_x(right - 38.0, ay + 9.0, 3.6, stroke=INK, fill=PAPER))
    body.append(text(right - 19.0, ay + 11.8, "FAIL", size=8.0, weight="bold", fill=INK, anchor="middle"))

    c_y = ay + 23.0
    c_h = 57.5
    body.extend(draw_card(cx1, c_y, card_w, c_h, "1. Initial manifest", [
        "Purged zone_resolver",
        "Omitted __init__.py",
        "from asset manifest",
    ]))
    body.extend(arrow_right(cx1 + card_w + 1.5, c_y + c_h / 2.0, cx2 - 1.5, stroke=INK))
    body.extend(draw_card(cx2, c_y, card_w, c_h, "2. Taint purge: PASS", [
        "0 old-grant refs",
        f"Jaccard {a1_jac:.4f}",
        f"New SHA {a1_sha}",
    ]))
    body.extend(arrow_right(cx2 + card_w + 1.5, c_y + c_h / 2.0, cx3 - 1.5, stroke=INK))
    body.extend(draw_card(cx3, c_y, card_w, c_h, "3. Gate: FAIL (rc=2)", [
        "ImportError:",
        "COMPONENT_ID",
        "Closure #1: +__init__",
    ], hdr_fill=INK, hdr_text=PAPER, border=INK))

    # Down bridge A -> B
    body.extend(arrow_down(mx + 60.0, ay + ah + 0.5, 169.5, stroke=INK))
    body.append(text(mx + 68.0, 166.5, "Applied Closure #1 (+service/__init__.py)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # =========================================================================
    # BAND B: Attempt 2 (Post-closure -> AUDIT CATCH)
    # =========================================================================
    by, bh2 = 170.5, 86.0
    body.append(rect(mx, by, cw, bh2, fill=PAPER, stroke=GRAY_DARK, sw=1.05, dash="2.2,2.2"))
    body.append(rect(mx, by, cw, 18.0, fill=SHADE, stroke=GRAY_DARK, sw=0.90))
    body.append(rect(mx + 4.5, by + 2.5, 13.0, 13.0, fill=GRAY_DARK, stroke=GRAY_DARK, sw=0.85))
    body.append(text(mx + 11.0, by + 11.8, "B", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(mx + 22.5, by + 12.0, "Attempt 2: Post-closure", size=8.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(right - 78.0, by + 12.0, f"Wall: {a2_wall:.1f} s", size=8.0, fill=GRAY_DARK, anchor="end"))
    # AUDIT CATCH pill
    body.append(rect(right - 72.0, by + 2.4, 68.0, 13.2, fill=PAPER, stroke=INK, sw=0.95, rx=1.5))
    body.append(text(right - 38.0, by + 11.8, "AUDIT CATCH", size=8.0, weight="bold", fill=INK, anchor="middle"))

    c_y = by + 23.0
    body.extend(draw_card(cx1, c_y, card_w, c_h, "1. Flawed manifest", [
        "Added __init__.py,",
        "but kept stop-use",
        "predictor & wire",
    ]))
    body.extend(arrow_right(cx1 + card_w + 1.5, c_y + c_h / 2.0, cx2 - 1.5, stroke=GRAY_DARK))
    body.extend(draw_card(cx2, c_y, card_w, c_h, "2. Local score only", [
        "11/11 svc & oracle",
        "0 old-grant refs",
        f"Jaccard {a2_jac:.4f}",
    ]))
    body.extend(arrow_right(cx2 + card_w + 1.5, c_y + c_h / 2.0, cx3 - 1.5, stroke=GRAY_DARK))
    body.extend(draw_card(cx3, c_y, card_w, c_h, "3. Cross-family audit", [
        "Derivatives leaked;",
        "v2 check read source",
        "instead of dispatch",
    ], hdr_fill=GRAY_DARK, hdr_text=PAPER, border=INK))

    # Down bridge B -> C
    body.extend(arrow_down(mx + 60.0, by + bh2 + 0.5, 267.5, stroke=ACCENT, sw=1.40))
    body.append(text(mx + 68.0, 264.5, "Purged all 4 derivatives + added live v2 dispatch test", size=8.0, weight="bold", fill=ACCENT, anchor="start"))

    # =========================================================================
    # BAND C: Attempt 3 (Strict 9-file derivative-purged -> PARTIAL HOLD)
    # =========================================================================
    cy, ch3 = 268.5, 143.0
    body.append(rect(mx, cy, cw, ch3, fill=PAPER, stroke=INK, sw=1.30))
    body.append(rect(mx, cy, cw, 18.5, fill=ACCENT, stroke=INK, sw=1.00))
    body.append(rect(mx + 4.5, cy + 2.8, 13.0, 13.0, fill=PAPER, stroke=INK, sw=0.85))
    body.append(text(mx + 11.0, cy + 12.1, "C", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))
    body.append(text(mx + 22.5, cy + 12.3, "Attempt 3: Strict 9-file clean room", size=8.4, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(right - 82.0, cy + 12.3, f"Wall: {a3_wall:.1f} s", size=8.0, fill=PAPER, anchor="end"))
    # PARTIAL HOLD pill
    body.append(rect(right - 76.0, cy + 2.6, 72.0, 13.3, fill=PAPER, stroke=INK, sw=0.95, rx=1.5))
    body.append(text(right - 40.0, cy + 12.0, "PARTIAL HOLD", size=8.0, weight="bold", fill=INK, anchor="middle"))

    c3_y = cy + 23.5
    c3_h = 71.0
    body.extend(draw_card(cx1, c3_y, card_w, c3_h, "1. Strict 9-file input", [
        "0 bytes of 4 purged",
        "files: zone_resolver,",
        "predictor, wire,",
        "and __init__.py",
    ], border=INK))
    body.extend(arrow_right(cx1 + card_w + 1.5, c3_y + c3_h / 2.0, cx2 - 1.5, stroke=ACCENT, sw=1.25))
    body.extend(draw_card(cx2, c3_y, card_w, c3_h, "2. Rebuild & Taint", [
        "Rebuilt 5 modules",
        "stdlib zoneinfo + v2",
        f"0 refs {MIDDOT} Jac {a3_jac:.4f}",
        f"New SHA {a3_sha}",
    ], border=INK))
    body.extend(arrow_right(cx2 + card_w + 1.5, c3_y + c3_h / 2.0, cx3 - 1.5, stroke=ACCENT, sw=1.25))
    body.extend(draw_card(cx3, c3_y, card_w, c3_h, "3. Live Oracles", [
        f"Live v2: {a3_v2} PASS",
        "v1 neg ctrl: FAIL",
        f"Svc {a3_svc} {MIDDOT} Ora {a3_ora}",
        f"Full lab: {a3_full}",
    ], hdr_fill=ACCENT, hdr_text=PAPER, border=INK))

    # Closure Item #2 strip inside Band C
    cl_y, cl_h = cy + 99.5, 37.5
    body.append(rect(ix, cl_y, cw - 12.0, cl_h, fill=SHADE, stroke=INK, sw=0.90))
    body.append(rect(ix, cl_y, 3.2, cl_h, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(ix + 7.5, cl_y + 4.5, 72.0, 12.5, fill=ACCENT, stroke=INK, sw=0.85, rx=1.2))
    body.append(text(ix + 43.5, cl_y + 13.4, "CLOSURE ITEM #2", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            ix + 85.0,
            cl_y + 13.4,
            "3 behavioral fails hit denied_actions[0].action (str vs obj)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            ix + 7.5,
            cl_y + 30.0,
            "Root cause: DeniedAction lived inside quarantined wire.py; promote into surviving models.py.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # =========================================================================
    # PROMINENT SPLIT BOTTOM STATUS BAR (Technical vs Legal)
    # =========================================================================
    sty, sth = 419.5, 56.0
    mid_x = mx + cw / 2.0
    # Left half: Technical status (PARTIAL HOLD)
    body.append(rect(mx, sty, cw / 2.0, sth, fill=SHADE, stroke="none", sw=0))
    body.append(rect(mx, sty, 3.6, sth, fill=ACCENT, stroke="none", sw=0))
    body.extend(circle_half(mx + 15.5, sty + 18.0, 5.2, stroke=INK, fill=ACCENT))
    body.append(text(mx + 26.5, sty + 20.8, "Technical: PARTIAL HOLD", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx + 10.5, sty + 35.8, "Live v2 dispatch PASS; taint PASS;", size=8.0, fill=INK, anchor="start"))
    body.append(text(mx + 10.5, sty + 48.0, "Closure #2 + 2 ledger tests open.", size=8.0, fill=INK, anchor="start"))

    # Right half: Legal clean-room status (hatched OPEN)
    body.append(rect(mid_x, sty, cw / 2.0, sth, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(mid_x, sty, cw / 2.0, sth, step=5.6, stroke=GRAY_LIGHT, sw=0.85))
    pl_x, pl_y, pl_w, pl_h = mid_x + 7.5, sty + 7.0, cw / 2.0 - 15.0, sth - 14.0
    body.append(rect(pl_x, pl_y, pl_w, pl_h, fill=PAPER, stroke=INK, sw=0.95))
    body.append(hollow_diamond(pl_x + 11.5, pl_y + 14.5, 4.6, stroke=INK, fill=PAPER))
    body.append(text(pl_x + 21.5, pl_y + 17.5, "Legal status: OPEN", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(pl_x + 8.5, pl_y + 33.5, "Requires US/UK/EU counsel", size=8.0, fill=INK, anchor="start"))

    # Outer heavy frame + center vertical divider
    body.append(rect(mx, sty, cw, sth, fill="none", stroke=INK, sw=1.30))
    body.append(line(mid_x, sty, mid_x, sty + sth, stroke=INK, sw=1.30))

    # Inline B&W-safe legend
    leg_y = 490.0
    body.extend(circle_x(mx + 6.0, leg_y - 2.8, 3.6, stroke=INK, fill=PAPER))
    body.append(text(mx + 13.5, leg_y, "Drill fail", size=8.0, fill=INK, anchor="start"))

    body.append(rect(mx + 62.0, leg_y - 6.8, 10.0, 8.0, fill=PAPER, stroke=INK, sw=0.90, dash="2.2,1.6"))
    body.append(text(mx + 76.0, leg_y, "Audit catch", size=8.0, fill=INK, anchor="start"))

    body.extend(circle_half(mx + 142.0, leg_y - 2.8, 3.6, stroke=INK, fill=ACCENT))
    body.append(text(mx + 149.5, leg_y, "Partial hold (closure)", size=8.0, fill=INK, anchor="start"))

    body.append(hollow_diamond(mx + 258.0, leg_y - 2.8, 3.8, stroke=INK, fill=PAPER))
    body.append(text(mx + 266.0, leg_y, "Counsel gate open", size=8.0, fill=INK, anchor="start"))

    # Subtle rule & italic footer
    body.append(line(mx, 499.0, right, 499.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            W / 2.0,
            512.5,
            "Executable W-17 companion lab (companion/w17-lab/ and experiments/e09_regen_drill/).",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    body.append(
        text(
            W / 2.0,
            525.0,
            "Production field drill and US/UK/EU legal clean-room review remain open.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def self_check_svg(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster <image> element forbidden"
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
    spec_path.write_text(
        SPEC.format(fig_id=FIG_ID, slug=SLUG, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch20_regen_drill_receipt: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {spec_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
