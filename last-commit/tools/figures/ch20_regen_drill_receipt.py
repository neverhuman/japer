#!/usr/bin/env python3
"""Draw Figure 20-6: Clean-room technical regeneration drill receipt (W-17).

Chapter 20 (Section 20.8, The Regeneration Drill) pure-vector two-panel
empirical receipt built strictly with tools/figures/theme.py from verified
experiment output in experiments/e09_regen_drill/summary.json:

- Top badge: CLEAN-ROOM TECHNICAL DRILL (W-17)
- Shared shock strip: withdrawn zone_resolver.py (grant-tz-helper-v1,
  SHA 54522084) plus webhook sink upgrade to Envelope v2 inside an isolated
  clean-room workspace with an external sealed oracle.
- Panel A (Attempt 1: Initial Manifest, FAIL, 215.5 s):
  1. Initial Manifest: withdrew zone_resolver.py, omitted service/__init__.py.
  2. Rebuild & Taint: 0 old-grant refs, 5-word Jaccard 0.0097, taint purge
     PASS, distinct SHA 4f717203.
  3. Import Gate FAIL: ImportError on COMPONENT_ID re-exported by omitted
     service/__init__.py (rc = 2).
  4. Closure item emitted: add service/__init__.py to surviving asset manifest.
- Inter-panel closure bridge applying the closure item from Attempt 1 into
  Attempt 2.
- Panel B (Attempt 2: Post-Closure Manifest, TECHNICAL PASS, 153.4 s):
  1. Updated Manifest: added service/__init__.py; withdrawn file still excluded.
  2. Rebuild & Taint: rebuilt zone_resolver.py (stdlib zoneinfo) and
     sink_client.py (Envelope v2); 0 old-grant refs, 5-word Jaccard 0.0635,
     distinct SHA 1ce57c76.
  3. Oracles PASS: 11/11 sealed v2 oracle PASS (rc = 0) and 11/11 service
     tests PASS (rc = 0).
  4. Governance audit catch: 2/66 ledger tests failed (64/66 passed, rc = 1),
     still expecting replacement grant registration (grant-stdlib-zoneinfo-v2).
- Prominent split bottom status bar: Technical drill PASS (Attempt 2) beside
  diagonally hatched Legal clean-room status OPEN (requires US/UK/EU counsel
  review).
- Compact B&W-safe inline legend and footer citing companion/w17-lab/ and
  experiments/e09_regen_drill/.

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
    finish,
    line,
    rect,
    svg,
    text,
)

# KDP-compliant >= 10% black-ink gray shading (ch20 print standard)
SHADE = "#E6E6E3"
MIDDOT = "\u00b7"

FIG_ID = "fig-20-6"
SLUG = "fig-20-6-regen-drill-receipt"
SUMMARY_PATH = ROOT / "experiments" / "e09_regen_drill" / "summary.json"

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 536.0  # 7.44 in (<= 545.0 pt single-page KDP budget with caption)

TITLE = "Clean-room technical regeneration drill receipt on the W-17 Export Service"
DISPLAY_TITLE = "Clean-room regeneration drill receipt"
BADGE_TEXT = "CLEAN-ROOM TECHNICAL DRILL (W-17)"
DISPLAY_SUBTITLE = (
    f"W-17 Export Service (Dec 11, 2026)  {MIDDOT}  "
    "A failed regeneration drill is a result, with a closure list"
)

CAPTION = (
    "Figure 20-6. Empirical clean-room technical regeneration drill receipt on "
    "the W-17 Export Service (Experiment E-9, December 11, 2026), contrasting "
    "Attempt 1's manifest-omission import failure and emitted closure item "
    "against Attempt 2's technical pass (11/11 sealed v2 oracle and 11/11 "
    "service tests) alongside two governance-ledger catches and an open legal "
    "counsel gate (GAP-20, [A-06], [COUNSEL])."
)

ALT = (
    "Two-panel stacked pure-vector empirical drill receipt titled Clean-room "
    "regeneration drill receipt with an inverted black top-right badge reading "
    "CLEAN-ROOM TECHNICAL DRILL (W-17) and a subtitle dating the W-17 Export "
    "Service drill to Dec 11, 2026 beside the maxim that a failed regeneration "
    "drill is a result, with a closure list. Below the header, a shaded "
    "context strip records the shared drill shocks: withdrawn grant "
    "grant-tz-helper-v1 on zone_resolver.py (SHA 54522084) removed from the "
    "workspace, webhook sink_client.py upgraded to Envelope v2, and isolated "
    "clean-room execution against a sealed external oracle. Panel A at the top, "
    "framed by a dashed black border with a shaded gray header reading Attempt "
    "1: Initial Manifest, wall time 215.5 s, and a hatched-tab white FAIL badge "
    "carrying a circle X mark, traces three sequential cards left to right. "
    "Card 1, Initial Manifest, notes withdrawing zone_resolver.py while "
    "omitting service/__init__.py. Card 2, Rebuild and Taint, reports taint "
    "purge PASS with 0 old-grant references, 5-word Jaccard 0.0097, and "
    "distinct SHA 4f717203. Card 3, Gate FAIL with an inverted dark header and "
    "circle X mark, records ImportError on COMPONENT_ID because the omitted "
    "package export re-exported that symbol from the withdrawn module, exiting "
    "with rc = 2. Across the bottom of Panel A, a shaded closure strip marked "
    "CLOSURE ITEM states: Add service/__init__.py to surviving asset manifest, "
    "noting that the failure exposed a hidden package export boundary. A bold "
    "vertical teal arrow drops from Panel A into Panel B beside a teal-bordered "
    "pill reading Closure applied: added service/__init__.py to surviving "
    "manifest. Panel B beneath, framed by a heavy solid black border with a "
    "solid teal header reading Attempt 2: Post-Closure Manifest, wall time "
    "153.4 s, and a white TECHNICAL PASS pill carrying a teal checkmark circle, "
    "traces three aligned cards left to right. Card 1, Updated Manifest, records "
    "adding service/__init__.py while keeping withdrawn zone_resolver.py "
    "excluded. Card 2, Rebuild and Taint, shows regenerated zone_resolver "
    "using stdlib zoneinfo and sink_client using Envelope v2, with 0 old-grant "
    "references, taint purge PASS, 5-word Jaccard 0.0635, and distinct SHA "
    "1ce57c76. Card 3, Oracles PASS with a solid teal header and checkmark, "
    "lists 11/11 sealed v2 oracle PASS (rc = 0) and 11/11 service tests PASS "
    "(rc = 0). Across the bottom of Panel B, a dashed shaded strip labeled "
    "GOVERNANCE AUDIT with a half-filled circle reports catching 2/66 ledger "
    "tests (64/66 passed, rc = 1) because the lineage ledger still expects "
    "replacement grant registration for grant-stdlib-zoneinfo-v2. Beneath Panel "
    "B sits a prominent full-width split status bar framed in heavy black: the "
    "left solid teal half with a white circle checkmark reads Technical drill: "
    "PASS (Attempt 2), and the right half uses pure-vector diagonal hatching "
    "around a white bordered plate with a hollow diamond reading Legal "
    "clean-room status: OPEN (requires US/UK/EU counsel review). A four-item "
    "inline legend decodes drill fail, technical pass, governance catch, and "
    "counsel gate open, above a two-line italic footer pointing to the "
    "executable W-17 companion lab in companion/w17-lab/ and "
    "experiments/e09_regen_drill/ and stating that the legal counsel gate "
    "remains open."
)

SPEC = """# Figure 20-6: {title}

- **Figure ID:** {fig_id} (`figures/ch20/{slug}.svg`)
- **Title:** {title}
- **Kind:** Two-panel stacked empirical execution receipt with inter-panel closure handoff and split technical-versus-legal verdict status bar (horizontal sentence-case labels throughout)
- **Section:** 20.8 The Regeneration Drill (`20.8.4` Reading the Result, `s08-the-regeneration-drill.md`; empirical companion receipt to protocol Figure 20-5 and scorecard Table 20-3)
- **Purpose:** Present the live clean-room technical regeneration drill receipt on the executable W-17 Export Service, demonstrating concretely that a failed first drill is an actionable engineering result that emits a closure item, that applying that closure item yields a verified technical pass on Attempt 2 while still surfacing governance-ledger work, and that a technical drill pass remains strictly separate from legal clean-room sign-off.
- **Data:** Empirical drill record read directly from `experiments/e09_regen_drill/summary.json` (committed at `68cfd89`, paired with `experiments/e09_regen_drill/attempt1_summary.json`, `taint_audit.json`, `test_e09.py`, and executable lab `companion/w17-lab/`; pre-registration commit `e3902a8`, Experiment `E-9`, executed December 11, 2026; isolated frontier architect + mid builder with zero disk read access and externally executed sealed oracle). **Shared shocks:** withdrawn grant `grant-tz-helper-v1` on `service/zone_resolver.py` (withdrawn SHA-256 `54522084fad0d795a9b8bf51c56642c888c4bb7e0a8cef1447263f7d4527dd28`, physically excluded from clean-room workspace) plus external webhook sink upgrade from Envelope v1 to Envelope v2 (`schema_version=2.0`, `idempotency_key`, `envelope_sha256`). **Attempt 1 (initial manifest, FAIL, `215.5 s` wall):** regenerated `service/zone_resolver.py` (SHA-256 `4f717203a065bc2ca5b81b377d80f6ac265739f31b4f1058057efb29daeb44ec`, hash distinct `true`, `0` old-grant references, 5-word shingle Jaccard `0.0097`, taint purge `true`) and `service/sink_client.py`, but failed during test collection (`rc = 2`, `ImportError` on `COMPONENT_ID`) because `service/__init__.py` re-exported `COMPONENT_ID` from the withdrawn module and had been omitted from the surviving asset manifest; emitted closure item adding `service/__init__.py` to the surviving asset manifest. **Attempt 2 (post-closure manifest, TECHNICAL PASS, `153.36 s` total wall / `153.4 s` displayed, `151.36 s` builder):** regenerated `service/zone_resolver.py` using stdlib `zoneinfo` (SHA-256 `1ce57c767192cf8d678a94e921f2b5b377c263735dc04a82afca7f5c65c030f7`, hash distinct `true`, `0` old-grant references, 5-word shingle Jaccard `0.0635`, taint purge `true`) and `service/sink_client.py` (Envelope v2); passed `11/11` sealed v2 oracle tests (`rc = 0`) and `11/11` service tests (`rc = 0`); full lab suite passed `64/66` (`rc = 1`), catching `2/66` governance ledger tests expecting replacement grant registration (`grant-stdlib-zoneinfo-v2`). **Open legal gate (`[A-06]`, `[COUNSEL]`, `GAP-20`, `B-07`):** technical drill passed on Attempt 2, while US/UK/EU legal counsel review of lawful clean-room reconstruction remains OPEN.
- **Elements:** Opaque white `{w:.1f} x {h:.1f} pt` (`5.10 x {h_in:.2f} in`) backdrop (`stroke="none"`, `sw = 0`). **Header:** bold `10.0 pt` display title `{display_title}`, right-aligned inverted monochrome `INK` badge `{badge}`, `8.0 pt` gray subtitle dating W-17 Export Service to Dec 11, 2026 alongside the core maxim, and a `1.15 pt` full-width ink divider. **Context strip:** shaded (`#E6E6E3`) bordered strip with solid `INK` left rail naming the withdrawn grant (`zone_resolver.py`, `grant-tz-helper-v1`, SHA `54522084`), Envelope v2 interface shift, and isolated clean-room execution. **Panel A (`Attempt 1: Initial Manifest`, dashed `1.10 pt` `INK` border, `#E6E6E3` header, inverted `A` badge, `Wall: 215.5 s`, and hatched-tab `FAIL` badge with circle-X glyph):** three left-to-right cards linked by solid `INK` arrows (bare shafts `>= 13.0 pt`): `1. Initial Manifest` (withdrew `zone_resolver.py`, omitted `service/__init__.py`), `2. Rebuild & Taint` (`Taint purge: PASS`, `Old-grant refs: 0`, `5-word Jaccard: 0.0097`, `Distinct SHA: 4f717203`), and `3. Gate: FAIL` (inverted dark header with white circle-X, `ImportError: COMPONENT_ID`, `Re-export missing in rebuilt module (rc = 2)`); bottom `#E6E6E3` strip with solid teal left rail and inverted teal `CLOSURE ITEM` pill stating `Add service/__init__.py to surviving asset manifest`. **Inter-panel closure bridge:** bold vertical solid teal arrow (`sw = 1.45 pt`, bare shaft `14.8 pt`) dropping from Attempt 1's manifest column directly into Attempt 2's manifest column beside a teal-bordered white pill `Closure applied: added service/__init__.py to surviving manifest`. **Panel B (`Attempt 2: Post-Closure Manifest`, heavy solid `1.35 pt` `INK` border, solid `#16697A` teal header, white `B` badge, `Wall: 153.4 s`, white `TECHNICAL PASS` pill with teal circle-check):** three vertically aligned cards linked by solid teal arrows (bare shafts `>= 13.0 pt`): `1. Updated Manifest` (`+ service/__init__.py` added, withdrawn file still excluded), `2. Rebuild & Taint` (`zone_resolver (zoneinfo)`, `sink_client (Envelope v2)`, `0 old-grant refs (PASS)`, `5-word Jaccard: 0.0635`, `Distinct SHA: 1ce57c76`), and `3. Oracles: PASS` (solid teal header with white checkmark, teal-checked rows `11/11 sealed v2 oracle PASS (rc = 0)` and `11/11 service tests PASS (rc = 0)`); bottom dashed `#E6E6E3` strip with dark-gray left rail, half-filled circle glyph, and `GOVERNANCE AUDIT` pill noting `Caught 2/66 ledger tests (64/66 passed, rc = 1)` expecting replacement grant registration (`grant-stdlib-zoneinfo-v2`). **Prominent split bottom status bar (`1.35 pt` solid `INK` frame):** left solid teal compartment with white circle checkmark reading `Technical drill: PASS (Attempt 2)`, separated by a `1.35 pt` vertical `INK` divider from the right compartment filled with analytically clipped pure-vector 45-degree `GRAY_DARK` diagonal hatching (`step = 5.2 pt`, `sw = 0.85 pt`) framing an opaque white `0.95 pt` `INK`-bordered plate with a hollow diamond gate reading `Legal clean-room status: OPEN (requires US/UK/EU counsel review)`. **Inline legend and footer:** four monochrome-safe swatches (`Drill fail`, `Technical pass`, `Governance catch`, `Counsel gate open`), subtle `0.85 pt` rule, and centered two-line italic `8.0 pt` footer `Executable W-17 companion lab (companion/w17-lab/ and experiments/e09_regen_drill/); legal counsel gate remains open.` All labels use horizontal `Linux Biolinum O` (`8.0` to `10.0 pt`), every non-zero stroke is `>= 0.85 pt`, zero em dashes, zero raster tags, zero SVG `<pattern>` elements, and zero transparency attributes.
- **The one thing to see:** Attempt 1 failed at import not because regeneration failed, but because the surviving asset manifest omitted `service/__init__.py`; applying that emitted closure item turned Attempt 2 into a clean `11/11` technical pass while still catching `2/66` unregistered-grant ledger tests and leaving the legal clean-room gate open for counsel.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_regen_drill_receipt.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Double quote in ALT"
assert "{" not in ALT and "}" not in ALT, "Brace in ALT"
for _field in (TITLE, DISPLAY_TITLE, BADGE_TEXT, DISPLAY_SUBTITLE, CAPTION, ALT):
    assert "\u2014" not in _field, f"Em dash found in {_field!r}"

ARROW_CHECKS: list[tuple[str, float]] = []
HEAD_LEN = 5.4
HEAD_HALF_W = 2.65
STROKE_TUCK = 0.35


def load_summary() -> dict[str, Any]:
    """Read and validate E-9 drill summary JSON."""
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["experiment"] == "E-9"
    a1 = data["attempt_1_initial_manifest"]
    a2 = data["attempt_2_post_closure"]
    assert a1["technical_drill_passed"] is False
    assert a1["taint_audit"]["taint_purge_passed"] is True
    assert a1["taint_audit"]["old_grant_references_remaining"] == 0
    assert "COMPONENT_ID" in a1["failure_reason"]
    assert a2["technical_drill_passed"] is True
    assert a2["verification"]["sealed_oracle_passed"] == 11
    assert a2["verification"]["sealed_oracle_failed"] == 0
    assert a2["verification"]["service_suite_passed"] == 11
    assert a2["verification"]["service_suite_failed"] == 0
    assert a2["verification"]["full_lab_suite_passed"] == 64
    assert a2["verification"]["full_lab_suite_failed"] == 2
    assert a2["taint_audit"]["taint_purge_passed"] is True
    assert a2["taint_audit"]["old_grant_references_remaining"] == 0
    assert a2["taint_audit"]["hash_distinct"] is True
    return data


def arrow_head(
    tx: float,
    ty: float,
    dx: float,
    dy: float,
    color: str = INK,
    length: float = HEAD_LEN,
    half_w: float = HEAD_HALF_W,
) -> str:
    """Emit a pure-vector filled triangular arrowhead pointing along (dx, dy)."""
    mag = math.hypot(dx, dy)
    ux, uy = dx / mag, dy / mag
    px, py = -uy, ux
    bx, by = tx - ux * length, ty - uy * length
    p1 = f"{tx:.2f},{ty:.2f}"
    p2 = f"{bx + px * half_w:.2f},{by + py * half_w:.2f}"
    p3 = f"{bx - px * half_w:.2f},{by - py * half_w:.2f}"
    return f'<polygon points="{p1} {p2} {p3}" fill="{color}" stroke="none"/>'


def h_arrow(
    label: str,
    x1: float,
    x2: float,
    y: float,
    color: str = INK,
    sw: float = 1.15,
    head_len: float = HEAD_LEN,
    min_shaft: float = 12.0,
) -> list[str]:
    """Horizontal vector arrow from x1 to arrowhead tip x2 at y."""
    direction = 1.0 if x2 > x1 else -1.0
    bare = abs(x2 - x1) - head_len
    assert bare >= min_shaft, f"{label}: bare horizontal shaft {bare:.2f} pt < {min_shaft} pt"
    ARROW_CHECKS.append((label, bare))
    line_end = x2 - direction * (head_len - STROKE_TUCK)
    return [
        line(x1, y, line_end, y, stroke=color, sw=sw),
        arrow_head(x2, y, direction, 0.0, color=color, length=head_len),
    ]


def v_arrow(
    label: str,
    x: float,
    y1: float,
    y2: float,
    color: str = ACCENT,
    sw: float = 1.45,
    head_len: float = 6.0,
    min_shaft: float = 12.0,
) -> list[str]:
    """Vertical vector arrow from y1 to arrowhead tip y2 at x."""
    direction = 1.0 if y2 > y1 else -1.0
    bare = abs(y2 - y1) - head_len
    assert bare >= min_shaft, f"{label}: bare vertical shaft {bare:.2f} pt < {min_shaft} pt"
    ARROW_CHECKS.append((label, bare))
    line_end = y2 - direction * (head_len - STROKE_TUCK)
    return [
        line(x, y1, x, line_end, stroke=color, sw=sw),
        arrow_head(x, y2, 0.0, direction, color=color, length=head_len, half_w=3.0),
    ]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree (/) pure-vector hatch segments inside (x, y, w, h)."""
    assert step >= 5.0, f"Hatch step {step} < 5.0 pt"
    assert sw >= 0.85, f"Hatch stroke {sw} < 0.85 pt"
    dc = step * math.sqrt(2.0)
    x0, y0, x1, y1 = x, y, x + w, y + h
    c_min = x0 + y0 + dc * 0.45
    c_max = x1 + y1 - dc * 0.15
    segs: list[str] = []
    c = c_min
    while c <= c_max:
        pts: list[tuple[float, float]] = []
        for xv in (x0, x1):
            yv = c - xv
            if y0 - 1e-6 <= yv <= y1 + 1e-6:
                pts.append((xv, max(y0, min(y1, yv))))
        for yv in (y0, y1):
            xv = c - yv
            if x0 - 1e-6 <= xv <= x1 + 1e-6:
                pts.append((max(x0, min(x1, xv)), yv))
        uniq: list[tuple[float, float]] = []
        for pt in pts:
            if not any(math.hypot(pt[0] - q[0], pt[1] - q[1]) < 0.05 for q in uniq):
                uniq.append(pt)
        if len(uniq) == 2 and math.hypot(uniq[0][0] - uniq[1][0], uniq[0][1] - uniq[1][1]) >= 1.0:
            segs.append(line(uniq[0][0], uniq[0][1], uniq[1][0], uniq[1][1], stroke=stroke, sw=sw))
        c += dc
    return segs


def top_band_rect(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Rectangle rounded only on its top-left and top-right corners (no clipPath)."""
    r = min(rx, w * 0.5, h)
    d = (
        f"M{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def left_band_rect(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Rectangle rounded only on its top-left and bottom-left corners."""
    r = min(rx, w, h * 0.5)
    d = (
        f"M{x + w:.2f},{y:.2f} "
        f"L{x + r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x:.2f},{y + r:.2f} "
        f"L{x:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x + r:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def circle_check(
    cx: float,
    cy: float,
    r: float,
    fill_bg: str = ACCENT,
    rim: str = INK,
    chk_col: str = PAPER,
    sw_rim: float = 0.95,
    sw_chk: float = 1.30,
) -> list[str]:
    """Circle carrying a crisp vector checkmark."""
    circ = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill_bg}" stroke="{rim}" stroke-width="{sw_rim:.2f}"/>'
    )
    chk_d = (
        f"M{cx - r * 0.48:.2f},{cy + r * 0.04:.2f} "
        f"L{cx - r * 0.12:.2f},{cy + r * 0.42:.2f} "
        f"L{cx + r * 0.52:.2f},{cy - r * 0.36:.2f}"
    )
    chk = (
        f'<path d="{chk_d}" fill="none" stroke="{chk_col}" '
        f'stroke-width="{sw_chk:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [circ, chk]


def circle_cross(
    cx: float,
    cy: float,
    r: float,
    fill_bg: str = PAPER,
    rim: str = INK,
    x_col: str = INK,
    sw_rim: float = 1.00,
    sw_x: float = 1.25,
) -> list[str]:
    """Circle carrying a crisp vector X mark."""
    circ = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill_bg}" stroke="{rim}" stroke-width="{sw_rim:.2f}"/>'
    )
    arm = r * 0.46
    x_d = (
        f"M{cx - arm:.2f},{cy - arm:.2f} L{cx + arm:.2f},{cy + arm:.2f} "
        f"M{cx - arm:.2f},{cy + arm:.2f} L{cx + arm:.2f},{cy - arm:.2f}"
    )
    cross = (
        f'<path d="{x_d}" fill="none" stroke="{x_col}" '
        f'stroke-width="{sw_x:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [circ, cross]


def half_circle(cx: float, cy: float, r: float, sw_rim: float = 1.00) -> list[str]:
    """Half-filled circle icon distinguishing governance catches in B&W print."""
    base = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{PAPER}" stroke="none"/>'
    )
    left_half = (
        f'<path d="M{cx:.2f},{cy - r:.2f} '
        f'A{r:.2f},{r:.2f} 0 0 0 {cx:.2f},{cy + r:.2f} Z" '
        f'fill="{INK}" stroke="none"/>'
    )
    rim = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="{sw_rim:.2f}"/>'
    )
    return [base, left_half, rim]


def diamond_gate(
    cx: float,
    cy: float,
    r: float,
    fill_bg: str = PAPER,
    stroke: str = INK,
    sw: float = 1.10,
) -> str:
    """Hollow diamond open-gate symbol."""
    pts = (
        f"{cx:.2f},{cy - r:.2f} "
        f"{cx + r:.2f},{cy:.2f} "
        f"{cx:.2f},{cy + r:.2f} "
        f"{cx - r:.2f},{cy:.2f}"
    )
    return f'<polygon points="{pts}" fill="{fill_bg}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def build_svg(data: dict[str, Any]) -> str:
    ARROW_CHECKS.clear()
    a1 = data["attempt_1_initial_manifest"]
    a2 = data["attempt_2_post_closure"]

    a1_wall = float(a1["wall_s"])
    a1_refs = int(a1["taint_audit"]["old_grant_references_remaining"])
    a1_jacc = float(a1["taint_audit"]["five_word_shingle_jaccard_vs_withdrawn"])
    a1_sha = str(a1["taint_audit"]["regenerated_sha256"])[:8]
    withdrawn_sha = str(a1["taint_audit"]["withdrawn_sha256"])[:8]
    withdrawn_grant = str(a1["taint_audit"]["withdrawn_grant_id"])

    a2_wall = float(a2["timings_seconds"]["total_wall_s"])
    a2_refs = int(a2["taint_audit"]["old_grant_references_remaining"])
    a2_jacc = float(a2["taint_audit"]["five_word_shingle_jaccard_vs_withdrawn"])
    a2_sha = str(a2["taint_audit"]["regenerated_sha256"])[:8]
    a2_oracle_pass = int(a2["verification"]["sealed_oracle_passed"])
    a2_oracle_tot = a2_oracle_pass + int(a2["verification"]["sealed_oracle_failed"])
    a2_svc_pass = int(a2["verification"]["service_suite_passed"])
    a2_svc_tot = a2_svc_pass + int(a2["verification"]["service_suite_failed"])
    a2_lab_pass = int(a2["verification"]["full_lab_suite_passed"])
    a2_lab_fail = int(a2["verification"]["full_lab_suite_failed"])
    a2_lab_tot = a2_lab_pass + a2_lab_fail

    mx = 7.6
    right = W - mx  # 359.6 pt
    cw = right - mx  # 352.0 pt
    cx_mid = W * 0.5  # 183.6 pt
    body: list[str] = []

    # ------------------------------------------------------------------
    # 0. Opaque white paper backdrop (KDP print compliance)
    # ------------------------------------------------------------------
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ------------------------------------------------------------------
    # 1. Header bar: title, inverted top-right badge, subtitle, rule
    # ------------------------------------------------------------------
    body.append(text(mx, 17.6, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))

    badge_w, badge_h = 166.0, 15.6
    badge_x, badge_y = right - badge_w, 6.2
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(
        text(
            badge_x + badge_w * 0.5,
            badge_y + 10.6,
            BADGE_TEXT,
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    body.append(text(mx, 31.8, DISPLAY_SUBTITLE, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 38.6, right, 38.6, stroke=INK, sw=1.15))

    # ------------------------------------------------------------------
    # 2. Shared shock context strip (y = 43.8 to 68.2)
    # ------------------------------------------------------------------
    ctx_y, ctx_h = 43.8, 24.4
    rail_w = 3.6
    body.append(rect(mx, ctx_y, cw, ctx_h, fill=SHADE, stroke="none", sw=0, rx=2.0))
    body.append(left_band_rect(mx, ctx_y, rail_w, ctx_h, 2.0, INK))
    body.append(rect(mx, ctx_y, cw, ctx_h, fill="none", stroke=GRAY_DARK, sw=0.85, rx=2.0))
    body.append(
        text(
            mx + 9.0,
            ctx_y + 10.2,
            f"Withdrawn grant: zone_resolver.py ({withdrawn_grant}, SHA {withdrawn_sha}) removed from workspace",
            size=8.0,
            weight="normal",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 9.0,
            ctx_y + 20.2,
            f"Interface shift: sink_client.py upgraded to Envelope v2  {MIDDOT}  Isolated clean-room + sealed oracle",
            size=8.0,
            weight="normal",
            fill=INK,
            anchor="start",
        )
    )

    # Shared three-card column coordinates inside Panels A and B
    c_pad = 5.5
    c1_x, c1_w = mx + c_pad, 92.0        # 13.1 .. 105.1
    c_gap = 20.5
    c2_x, c2_w = c1_x + c1_w + c_gap, 110.0  # 125.6 .. 235.6
    c3_x, c3_w = c2_x + c2_w + c_gap, 98.0   # 256.1 .. 354.1
    clear = 0.95

    # ------------------------------------------------------------------
    # 3. Panel A: Attempt 1 (Initial Manifest - FAIL, 215.5 s)
    # ------------------------------------------------------------------
    pa_y, pa_h = 74.5, 157.5
    pa_hdr_h = 22.0
    pa_sw = 1.15
    body.append(rect(mx, pa_y, cw, pa_h, fill=PAPER, stroke="none", sw=0, rx=2.5))
    body.append(top_band_rect(mx, pa_y, cw, pa_hdr_h, 2.5, SHADE))
    body.append(line(mx + 0.5, pa_y + pa_hdr_h, right - 0.5, pa_y + pa_hdr_h, stroke=INK, sw=0.95))
    body.append(rect(mx, pa_y, cw, pa_h, fill="none", stroke=INK, sw=pa_sw, rx=2.5, dash="5.0,2.8"))

    # Panel A header contents
    body.append(rect(mx + 5.5, pa_y + 3.8, 15.0, 14.4, fill=INK, stroke=INK, sw=0.85, rx=1.8))
    body.append(text(mx + 13.0, pa_y + 13.8, "A", size=8.4, weight="bold", fill=PAPER))
    body.append(
        text(
            mx + 25.5,
            pa_y + 14.0,
            "Attempt 1: Initial Manifest",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            268.0,
            pa_y + 14.0,
            f"Wall: {a1_wall:.1f} s",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Panel A FAIL status badge (hatched left tab + crisp white plate + circle-X)
    f_bx, f_by, f_bw, f_bh = 274.0, pa_y + 3.2, 80.2, 15.6
    f_tab = 10.5
    body.append(rect(f_bx, f_by, f_bw, f_bh, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.extend(clip_diag_hatch(f_bx, f_by, f_tab, f_bh, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(line(f_bx + f_tab, f_by, f_bx + f_tab, f_by + f_bh, stroke=INK, sw=0.85))
    body.append(rect(f_bx, f_by, f_bw, f_bh, fill="none", stroke=INK, sw=1.00, rx=1.8))
    body.extend(circle_cross(f_bx + f_tab + 8.2, f_by + f_bh * 0.5, 4.3, fill_bg=PAPER, rim=INK, x_col=INK, sw_rim=0.95, sw_x=1.15))
    body.append(
        text(
            f_bx + f_tab + 15.6,
            f_by + 10.6,
            "FAIL (import)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A cards (y = 103.0 to 186.5, height 83.5)
    ac_y, ac_h = 103.0, 83.5
    ac_hdr_h = 16.5
    ac_mid = ac_y + ac_h * 0.5

    # Card A1: Initial Manifest
    body.append(rect(c1_x, ac_y, c1_w, ac_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(top_band_rect(c1_x, ac_y, c1_w, ac_hdr_h, 2.0, SHADE))
    body.append(line(c1_x, ac_y + ac_hdr_h, c1_x + c1_w, ac_y + ac_hdr_h, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(c1_x, ac_y, c1_w, ac_h, fill="none", stroke=GRAY_DARK, sw=0.95, rx=2.0))
    body.append(text(c1_x + c1_w * 0.5, ac_y + 11.2, "1. Initial Manifest", size=8.0, weight="bold", fill=INK))
    a1_lines = [
        ("Withdrew:", "normal", GRAY_DARK),
        ("zone_resolver.py", "normal", INK),
        ("Omitted from list:", "bold", INK),
        ("service/__init__.py", "bold", INK),
    ]
    ly = ac_y + 30.8
    for s, wt, col in a1_lines:
        body.append(text(c1_x + c1_w * 0.5, ly, s, size=8.0, weight=wt, fill=col))
        ly += 12.6

    # Arrow A1 -> A2
    body.extend(
        h_arrow(
            "a1_to_a2",
            c1_x + c1_w + 0.475 + clear,
            c2_x - 0.50 - clear,
            ac_mid,
            color=INK,
            sw=1.15,
        )
    )

    # Card A2: Rebuild & Taint Audit
    body.append(rect(c2_x, ac_y, c2_w, ac_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(top_band_rect(c2_x, ac_y, c2_w, ac_hdr_h, 2.0, SHADE))
    body.append(line(c2_x, ac_y + ac_hdr_h, c2_x + c2_w, ac_y + ac_hdr_h, stroke=ACCENT, sw=0.85))
    body.append(rect(c2_x, ac_y, c2_w, ac_h, fill="none", stroke=ACCENT, sw=1.00, rx=2.0))
    body.append(text(c2_x + c2_w * 0.5, ac_y + 11.2, "2. Rebuild & Taint", size=8.0, weight="bold", fill=INK))
    a2_lines = [
        ("Taint purge: PASS", "bold", ACCENT),
        (f"Old-grant refs: {a1_refs}", "normal", INK),
        (f"5-word Jaccard: {a1_jacc:.4f}", "normal", INK),
        (f"Distinct SHA: {a1_sha}", "normal", GRAY_DARK),
    ]
    ly = ac_y + 30.8
    for s, wt, col in a2_lines:
        body.append(text(c2_x + c2_w * 0.5, ly, s, size=8.0, weight=wt, fill=col))
        ly += 12.6

    # Arrow A2 -> A3
    body.extend(
        h_arrow(
            "a2_to_a3",
            c2_x + c2_w + 0.50 + clear,
            c3_x - 0.575 - clear,
            ac_mid,
            color=INK,
            sw=1.15,
        )
    )

    # Card A3: Import Gate FAIL
    body.append(rect(c3_x, ac_y, c3_w, ac_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(top_band_rect(c3_x, ac_y, c3_w, ac_hdr_h, 2.0, INK))
    body.append(rect(c3_x, ac_y, c3_w, ac_h, fill="none", stroke=INK, sw=1.15, rx=2.0, dash="4.4,2.4"))
    body.extend(circle_cross(c3_x + 11.5, ac_y + ac_hdr_h * 0.5, 4.3, fill_bg=INK, rim=PAPER, x_col=PAPER, sw_rim=0.90, sw_x=1.15))
    body.append(text(c3_x + 20.0, ac_y + 11.2, "3. Gate: FAIL", size=8.0, weight="bold", fill=PAPER, anchor="start"))
    a3_lines = [
        ("ImportError:", "bold", INK),
        ("COMPONENT_ID", "bold", INK),
        ("Re-export missing", "normal", INK),
        ("at collect (rc = 2)", "normal", GRAY_DARK),
    ]
    ly = ac_y + 30.8
    for s, wt, col in a3_lines:
        body.append(text(c3_x + c3_w * 0.5, ly, s, size=8.0, weight=wt, fill=col))
        ly += 12.6

    # Panel A bottom strip: Closure Item Emitted (y = 192.8 to 225.8, h = 33.0)
    cl_y, cl_h = 192.8, 33.0
    cl_x, cl_w = c1_x, right - c_pad - c1_x  # 341.0 pt
    body.append(rect(cl_x, cl_y, cl_w, cl_h, fill=SHADE, stroke="none", sw=0, rx=2.0))
    body.append(left_band_rect(cl_x, cl_y, 3.8, cl_h, 2.0, ACCENT))
    body.append(rect(cl_x, cl_y, cl_w, cl_h, fill="none", stroke=INK, sw=0.95, rx=2.0))

    pill_x, pill_y, pill_w, pill_h = cl_x + 8.0, cl_y + 3.6, 76.0, 13.6
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=ACCENT, stroke=INK, sw=0.85, rx=1.8))
    body.append(text(pill_x + pill_w * 0.5, pill_y + 9.6, "CLOSURE ITEM", size=8.0, weight="bold", fill=PAPER))
    body.append(
        text(
            pill_x + pill_w + 6.5,
            cl_y + 13.3,
            "Add service/__init__.py to surviving asset manifest",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            cl_x + 8.0,
            cl_y + 27.6,
            "Exposed hidden package export boundary; drill failure emitted an exact fix.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ------------------------------------------------------------------
    # 4. Inter-panel closure bridge (y = 232.0 to 257.0)
    # ------------------------------------------------------------------
    pb_y, pb_h = 257.0, 171.0
    bridge_x = c1_x + c1_w * 0.5  # 59.1 pt, aligned with Manifest column!
    body.extend(
        v_arrow(
            "closure_handoff",
            bridge_x,
            pa_y + pa_h + pa_sw * 0.5 + 1.0,
            pb_y - 0.675 - 1.0,
            color=ACCENT,
            sw=1.45,
            head_len=6.0,
            min_shaft=12.0,
        )
    )

    br_pill_x = bridge_x + 13.0
    br_pill_w = right - c_pad - br_pill_x  # 282.0 pt
    br_pill_y = pa_y + pa_h + 4.4
    br_pill_h = 16.2
    body.append(rect(br_pill_x, br_pill_y, br_pill_w, br_pill_h, fill=PAPER, stroke=ACCENT, sw=1.05, rx=2.0))
    body.append(
        text(
            br_pill_x + br_pill_w * 0.5,
            br_pill_y + 11.0,
            "Closure applied: added service/__init__.py to surviving manifest",
            size=8.0,
            weight="bold",
            fill=ACCENT,
        )
    )

    # ------------------------------------------------------------------
    # 5. Panel B: Attempt 2 (Post-Closure Manifest - TECHNICAL PASS, 153.4 s)
    # ------------------------------------------------------------------
    pb_hdr_h = 22.0
    pb_sw = 1.35
    body.append(rect(mx, pb_y, cw, pb_h, fill=PAPER, stroke="none", sw=0, rx=2.5))
    body.append(top_band_rect(mx, pb_y, cw, pb_hdr_h, 2.5, ACCENT))
    body.append(line(mx + 0.5, pb_y + pb_hdr_h, right - 0.5, pb_y + pb_hdr_h, stroke=INK, sw=1.00))
    body.append(rect(mx, pb_y, cw, pb_h, fill="none", stroke=INK, sw=pb_sw, rx=2.5))

    # Panel B header contents
    body.append(rect(mx + 5.5, pb_y + 3.8, 15.0, 14.4, fill=PAPER, stroke=INK, sw=0.90, rx=1.8))
    body.append(text(mx + 13.0, pb_y + 13.8, "B", size=8.4, weight="bold", fill=INK))
    body.append(
        text(
            mx + 25.5,
            pb_y + 14.0,
            "Attempt 2: Post-Closure Manifest",
            size=8.8,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )
    body.append(
        text(
            246.5,
            pb_y + 14.0,
            f"Wall: {a2_wall:.1f} s",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="end",
        )
    )

    # Panel B TECHNICAL PASS badge (white pill + solid teal circle checkmark)
    p_bx, p_by, p_bw, p_bh = 252.5, pb_y + 3.2, 101.7, 15.6
    body.append(rect(p_bx, p_by, p_bw, p_bh, fill=PAPER, stroke=INK, sw=1.00, rx=1.8))
    body.extend(circle_check(p_bx + 9.4, p_by + p_bh * 0.5, 4.5, fill_bg=ACCENT, rim=INK, chk_col=PAPER, sw_rim=0.90, sw_chk=1.20))
    body.append(
        text(
            p_bx + 17.5,
            p_by + 10.6,
            "TECHNICAL PASS",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel B cards (y = 285.0 to 378.0, height 93.0)
    bc_y, bc_h = 285.0, 93.0
    bc_hdr_h = 16.5
    bc_mid = bc_y + bc_h * 0.5

    # Card B1: Updated Manifest
    body.append(rect(c1_x, bc_y, c1_w, bc_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(top_band_rect(c1_x, bc_y, c1_w, bc_hdr_h, 2.0, SHADE))
    body.append(line(c1_x, bc_y + bc_hdr_h, c1_x + c1_w, bc_y + bc_hdr_h, stroke=ACCENT, sw=0.85))
    body.append(rect(c1_x, bc_y, c1_w, bc_h, fill="none", stroke=ACCENT, sw=1.05, rx=2.0))
    body.append(text(c1_x + c1_w * 0.5, bc_y + 11.2, "1. Updated Manifest", size=8.0, weight="bold", fill=INK))
    b1_lines = [
        ("+ service/__init__.py", "bold", ACCENT),
        ("added to manifest", "normal", INK),
        ("zone_resolver.py", "normal", INK),
        ("still excluded", "normal", GRAY_DARK),
        ("(grant withdrawn)", "normal", GRAY_DARK),
    ]
    ly = bc_y + 29.8
    for s, wt, col in b1_lines:
        body.append(text(c1_x + c1_w * 0.5, ly, s, size=8.0, weight=wt, fill=col))
        ly += 12.1

    # Arrow B1 -> B2
    body.extend(
        h_arrow(
            "b1_to_b2",
            c1_x + c1_w + 0.525 + clear,
            c2_x - 0.525 - clear,
            bc_mid,
            color=ACCENT,
            sw=1.25,
        )
    )

    # Card B2: Rebuild & Taint Audit
    body.append(rect(c2_x, bc_y, c2_w, bc_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(top_band_rect(c2_x, bc_y, c2_w, bc_hdr_h, 2.0, SHADE))
    body.append(line(c2_x, bc_y + bc_hdr_h, c2_x + c2_w, bc_y + bc_hdr_h, stroke=ACCENT, sw=0.85))
    body.append(rect(c2_x, bc_y, c2_w, bc_h, fill="none", stroke=ACCENT, sw=1.05, rx=2.0))
    body.append(text(c2_x + c2_w * 0.5, bc_y + 11.2, "2. Rebuild & Taint", size=8.0, weight="bold", fill=INK))
    b2_lines = [
        ("zone_resolver (zoneinfo)", "normal", INK),
        ("sink_client (Envelope v2)", "normal", INK),
        (f"Old-grant refs: {a2_refs} (PASS)", "bold", ACCENT),
        (f"5-word Jaccard: {a2_jacc:.4f}", "normal", INK),
        (f"Distinct SHA: {a2_sha}", "normal", GRAY_DARK),
    ]
    ly = bc_y + 29.8
    for s, wt, col in b2_lines:
        body.append(text(c2_x + c2_w * 0.5, ly, s, size=8.0, weight=wt, fill=col))
        ly += 12.1

    # Arrow B2 -> B3
    body.extend(
        h_arrow(
            "b2_to_b3",
            c2_x + c2_w + 0.525 + clear,
            c3_x - 0.575 - clear,
            bc_mid,
            color=ACCENT,
            sw=1.25,
        )
    )

    # Card B3: Oracles PASS
    body.append(rect(c3_x, bc_y, c3_w, bc_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(top_band_rect(c3_x, bc_y, c3_w, bc_hdr_h, 2.0, ACCENT))
    body.append(line(c3_x, bc_y + bc_hdr_h, c3_x + c3_w, bc_y + bc_hdr_h, stroke=INK, sw=0.85))
    body.append(rect(c3_x, bc_y, c3_w, bc_h, fill="none", stroke=INK, sw=1.15, rx=2.0))
    body.extend(circle_check(c3_x + 11.5, bc_y + bc_hdr_h * 0.5, 4.3, fill_bg=PAPER, rim=INK, chk_col=ACCENT, sw_rim=0.85, sw_chk=1.25))
    body.append(text(c3_x + 19.5, bc_y + 11.2, "3. Oracles: PASS", size=8.0, weight="bold", fill=PAPER, anchor="start"))

    # Two passing suite blocks inside Card B3
    row1_y = bc_y + 33.4
    body.extend(circle_check(c3_x + 10.5, row1_y + 2.8, 4.2, fill_bg=ACCENT, rim=INK, chk_col=PAPER, sw_rim=0.85, sw_chk=1.15))
    body.append(text(c3_x + 18.2, row1_y, f"{a2_oracle_pass}/{a2_oracle_tot} sealed v2", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(c3_x + 18.2, row1_y + 11.2, "oracle PASS (rc=0)", size=8.0, weight="normal", fill=ACCENT, anchor="start"))

    body.append(line(c3_x + 7.0, bc_y + 56.2, c3_x + c3_w - 7.0, bc_y + 56.2, stroke=GRAY_LIGHT, sw=0.85))

    row2_y = bc_y + 68.8
    body.extend(circle_check(c3_x + 10.5, row2_y + 2.8, 4.2, fill_bg=ACCENT, rim=INK, chk_col=PAPER, sw_rim=0.85, sw_chk=1.15))
    body.append(text(c3_x + 18.2, row2_y, f"{a2_svc_pass}/{a2_svc_tot} service", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(text(c3_x + 18.2, row2_y + 11.2, "tests PASS (rc=0)", size=8.0, weight="normal", fill=ACCENT, anchor="start"))

    # Panel B bottom strip: Governance Audit Catch (y = 384.5 to 421.5, h = 37.0)
    gov_y, gov_h = 384.5, 37.0
    body.append(rect(cl_x, gov_y, cl_w, gov_h, fill=SHADE, stroke="none", sw=0, rx=2.0))
    body.append(left_band_rect(cl_x, gov_y, 3.8, gov_h, 2.0, GRAY_DARK))
    body.append(rect(cl_x, gov_y, cl_w, gov_h, fill="none", stroke=INK, sw=1.00, rx=2.0, dash="4.4,2.4"))

    gp_x, gp_y, gp_w, gp_h = cl_x + 8.0, gov_y + 4.0, 105.0, 14.2
    body.append(rect(gp_x, gp_y, gp_w, gp_h, fill=PAPER, stroke=INK, sw=0.90, rx=1.8))
    body.extend(half_circle(gp_x + 8.6, gp_y + gp_h * 0.5, 4.1, sw_rim=0.95))
    body.append(text(gp_x + 16.0, gp_y + 9.9, "GOVERNANCE AUDIT", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            gp_x + gp_w + 6.5,
            gov_y + 13.9,
            f"Caught {a2_lab_fail}/{a2_lab_tot} ledger tests ({a2_lab_pass}/{a2_lab_tot} pass, rc = 1)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            cl_x + 8.0,
            gov_y + 30.2,
            "Ledger tests still expect replacement grant registration (grant-stdlib-zoneinfo-v2).",
            size=8.0,
            weight="normal",
            fill=INK,
            anchor="start",
        )
    )

    # ------------------------------------------------------------------
    # 6. Prominent split bottom status bar (y = 434.5 to 482.5, h = 48.0)
    # ------------------------------------------------------------------
    sb_y, sb_h = 434.5, 48.0
    split_x = 158.0
    left_w = split_x - mx       # 150.4 pt
    right_w = right - split_x   # 201.6 pt

    # White base + left solid accent fill + right diagonally hatched fill
    body.append(rect(mx, sb_y, cw, sb_h, fill=PAPER, stroke="none", sw=0, rx=2.0))
    body.append(left_band_rect(mx, sb_y, left_w, sb_h, 2.0, ACCENT))
    body.extend(clip_diag_hatch(split_x, sb_y, right_w, sb_h, step=5.2, stroke=GRAY_DARK, sw=0.85))

    # Left half: Technical drill: PASS (Attempt 2)
    body.extend(
        circle_check(
            mx + 16.0,
            sb_y + sb_h * 0.5,
            6.2,
            fill_bg=PAPER,
            rim=INK,
            chk_col=ACCENT,
            sw_rim=0.95,
            sw_chk=1.45,
        )
    )
    body.append(
        text(
            mx + 27.5,
            sb_y + 21.0,
            "Technical drill: PASS",
            size=8.5,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )
    body.append(
        text(
            mx + 27.5,
            sb_y + 33.8,
            "(Attempt 2)",
            size=8.2,
            weight="bold",
            fill=PAPER,
            anchor="start",
        )
    )

    # Right half: Opaque white inner plate over diagonal hatch
    rp_pad_x, rp_pad_y = 8.4, 6.2
    rp_x = split_x + rp_pad_x
    rp_y = sb_y + rp_pad_y
    rp_w = right_w - 2.0 * rp_pad_x
    rp_h = sb_h - 2.0 * rp_pad_y
    body.append(rect(rp_x, rp_y, rp_w, rp_h, fill=PAPER, stroke=INK, sw=0.95, rx=1.6))
    body.append(diamond_gate(rp_x + 11.5, rp_y + rp_h * 0.5, 5.2, fill_bg=PAPER, stroke=INK, sw=1.15))
    body.append(
        text(
            rp_x + 21.8,
            rp_y + 14.8,
            "Legal clean-room status: OPEN",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            rp_x + 21.8,
            rp_y + 27.6,
            "(requires US/UK/EU counsel review)",
            size=8.0,
            weight="normal",
            fill=INK,
            anchor="start",
        )
    )

    # Vertical split bar + heavy outer frame drawn last for crisp corners
    body.append(line(split_x, sb_y, split_x, sb_y + sb_h, stroke=INK, sw=1.35))
    body.append(rect(mx, sb_y, cw, sb_h, fill="none", stroke=INK, sw=1.35, rx=2.0))

    # ------------------------------------------------------------------
    # 7. Compact B&W-safe inline legend + two-line footer
    # ------------------------------------------------------------------
    leg_y = 496.5
    # Swatch 1: Drill fail
    lx1 = 14.0
    body.extend(circle_cross(lx1 + 4.5, leg_y, 4.3, fill_bg=PAPER, rim=INK, x_col=INK, sw_rim=0.95, sw_x=1.15))
    body.append(text(lx1 + 12.5, leg_y + 2.8, "Drill fail", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Technical pass
    lx2 = 76.0
    body.extend(circle_check(lx2 + 4.5, leg_y, 4.3, fill_bg=ACCENT, rim=INK, chk_col=PAPER, sw_rim=0.90, sw_chk=1.20))
    body.append(text(lx2 + 12.5, leg_y + 2.8, "Technical pass", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Governance catch
    lx3 = 165.0
    body.extend(half_circle(lx3 + 4.5, leg_y, 4.3, sw_rim=0.95))
    body.append(text(lx3 + 12.5, leg_y + 2.8, "Governance catch", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: Counsel gate open (mini hatched swatch + hollow diamond)
    lx4 = 266.0
    body.append(rect(lx4, leg_y - 4.5, 11.0, 9.0, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx4, leg_y - 4.5, 11.0, 9.0, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(lx4, leg_y - 4.5, 11.0, 9.0, fill="none", stroke=INK, sw=0.85))
    body.append(diamond_gate(lx4 + 17.5, leg_y, 4.3, fill_bg=PAPER, stroke=INK, sw=1.05))
    body.append(text(lx4 + 25.0, leg_y + 2.8, "Counsel gate open", size=8.0, fill=INK, anchor="start"))

    body.append(line(mx, 507.5, right, 507.5, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            cx_mid,
            518.4,
            "Executable W-17 companion lab (companion/w17-lab/ and experiments/e09_regen_drill/);",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )
    body.append(
        text(
            cx_mid,
            528.8,
            "legal counsel gate remains open.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )

    doc = svg(W, H, body, TITLE, ALT)
    _self_check_src(doc)
    return doc


def _self_check_src(doc: str) -> None:
    """Assert KDP typography, stroke, raster, transparency, and em-dash invariants."""
    assert "\u2014" not in doc, "Unicode em dash detected in SVG source"
    assert "<image" not in doc.lower(), "Raster <image> tag detected"
    assert "<pattern" not in doc.lower(), "SVG <pattern> tag detected"
    assert "opacity" not in doc.lower(), "Opacity attribute detected"
    fonts = [float(f) for f in re.findall(r'font-size="([0-9.]+)"', doc)]
    assert fonts and min(fonts) >= MIN_PT, f"Font below {MIN_PT} pt: {min(fonts)}"
    strokes = [float(s) for s in re.findall(r'stroke-width="([0-9.]+)"', doc) if float(s) > 0]
    assert strokes and min(strokes) >= 0.85, f"Non-zero stroke below 0.85 pt: {min(strokes)}"
    assert ARROW_CHECKS and min(v for _, v in ARROW_CHECKS) >= 12.0, (
        f"Arrow bare shaft below 12.0 pt: {ARROW_CHECKS}"
    )
    for f_fam in re.findall(r'font-family="([^"]+)"', doc):
        assert f_fam == FONT, f"Unexpected font-family: {f_fam!r}"
    # Guard against forbidden ledger IDs appearing in visible SVG text
    visible_text = " ".join(re.findall(r"<text\b[^>]*>(.*?)</text>", doc, flags=re.S))
    for tok in ("[A-06]", "[COUNSEL]", "GAP-20", "B-07"):
        assert tok not in visible_text, f"Ledger ID {tok!r} leaked into visible SVG text"
    assert f"<title>{escape(TITLE)}</title>" in doc


def main() -> int:
    data = load_summary()
    out_dir = FIGURES / "ch20"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(build_svg(data), encoding="utf-8")
    finish(src_svg)

    spec_text = SPEC.format(
        fig_id=FIG_ID,
        slug=SLUG,
        title=TITLE,
        display_title=DISPLAY_TITLE,
        badge=BADGE_TEXT,
        w=W,
        h=H,
        h_in=H / PT_PER_IN,
        caption=CAPTION,
        alt=ALT,
    )
    assert "\u2014" not in spec_text, "Unicode em dash detected in spec"
    spec_md.write_text(spec_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
