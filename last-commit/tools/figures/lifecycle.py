#!/usr/bin/env python3
"""The lifecycle figure, drawn once and reused.

Drawn as `tips/03-format-spec.md` section 6.1 draws it, which `docs/02-spine.md`
names as the figure's specification, within the rules of `docs/04-format.md`:
six equal boxes, left to right, Intent, Planning, Execution, Verification,
Integration, Learning; solid forward arrows; one solid arrow from Learning back
to Intent, above the stages, labeled "learning feeds the next intent". Below the
stages, dashed and labeled: a failed check leaves Verification and returns to
Execution; an impossible objective leaves Verification and returns to Intent; a
dotted line from Integration runs back beneath every stage, labeled "an escaped
defect reopens the stage that let it through". Then one band for the substrate,
the canonical codebase, and one band with the six undercurrents in spine order.
The current chapter's stage is filled. The figure is not redrawn or relabeled.

    python3 tools/figures/lifecycle.py        # master and every chapter variant
"""

from __future__ import annotations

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

STAGES = ["Intent", "Planning", "Execution", "Verification", "Integration", "Learning"]
UNDERCURRENTS = ["Accountability", "Security", "Provenance", "Observability", "Economics", "Entropy"]

# docs/04-format.md: which stage each chapter fills.
HIGHLIGHT: dict[int, set[str]] = {
    6: {"substrate"},
    7: {"Intent"},
    8: {"Planning"},
    9: {"Execution"},
    10: {"Execution"},
    11: {"Verification"},
    12: {"Integration"},
    13: {"Learning"},
    14: {"Learning"},
    15: {"Execution", "Learning"},
    16: {"Execution", "Learning"},
    17: {"Execution", "Learning"},
    18: {"Intent"},
}

TITLE = "The agentic engineering lifecycle"
ALT = (
    "Six equal boxes in a row, Intent, Planning, Execution, Verification, Integration and Learning, joined by solid "
    "forward arrows. A solid arrow runs above them from Learning back to Intent, labeled learning feeds the next "
    "intent. Below them, two dashed arrows leave Verification: one, labeled failed check, returns to Execution; the "
    "other, labeled impossible objective, returns to Intent. A dotted line leaves Integration and runs back beneath "
    "every stage, labeled an escaped defect reopens the stage that let it through. Beneath the stages a band reads "
    "substrate, the canonical codebase, and beneath that a band holds the six undercurrents: Accountability, "
    "Security, Provenance, Observability, Economics and Entropy."
)

ELEMENTS = (
    "six equal stage boxes, left to right, Intent, Planning, Execution, Verification, Integration, Learning; solid "
    "forward arrows; one solid arrow above the stages from Learning back to Intent, labeled \"learning feeds the next "
    "intent\"; below the stages, two dashed, labeled return paths that leave Verification (\"failed check\" to "
    "Execution; \"impossible objective\" to Intent) and one dotted path that leaves Integration and runs back beneath "
    "every stage, labeled \"an escaped defect reopens the stage that let it through\"; a band reading \"SUBSTRATE: the "
    "canonical codebase\"; a band of six cells holding the undercurrents in spine order. Drawn as "
    "tips/03-format-spec.md section 6.1 draws it (docs/02-spine.md)."
)


def draw(highlight: set[str] | None = None) -> str:
    hl = highlight or set()
    W = TEXT_WIDTH_IN * PT_PER_IN
    mx, gap = 0.6, 7.6
    bw = (W - 2 * mx - 5 * gap) / 6
    bh = 30.0
    y0 = 30.0  # top of the stage boxes
    yb = y0 + bh  # bottom of the stage boxes
    cx = [mx + bw / 2 + i * (bw + gap) for i in range(6)]
    body: list[str] = [rect(0, 0, W, 10, fill=PAPER, stroke="none", sw=0)]

    # Above the stages: learning feeds the next intent (solid).
    yt = 16.0
    body.append(path(
        f"M{cx[5]:.2f},{y0:.2f} L{cx[5]:.2f},{yt:.2f} L{cx[0]:.2f},{yt:.2f} L{cx[0]:.2f},{y0 - 1.5:.2f}",
        sw=0.9, marker="arrow",
    ))
    body.append(text((cx[0] + cx[5]) / 2, yt - 4, "learning feeds the next intent", size=8.5, style="italic", fill=INK))

    # The stages and the forward arrows.
    for i, name in enumerate(STAGES):
        x = mx + i * (bw + gap)
        on = name in hl
        body.append(rect(x, y0, bw, bh, fill=ACCENT if on else PAPER, stroke=INK, sw=1.6 if on else 0.8))
        body.append(text(cx[i], y0 + bh / 2 + 3.1, name, size=9, weight="bold", fill=PAPER if on else INK))
        if i < 5:
            body.append(line(x + bw + 0.6, y0 + bh / 2, x + bw + gap - 0.8, y0 + bh / 2, sw=0.9, marker="arrow"))

    # Below the stages: the return paths.
    def back(i_from: int, dx_from: float, i_to: int, depth: float, label: str, dash: str) -> None:
        sx, ex, y = cx[i_from] + dx_from, cx[i_to], yb + depth
        body.append(path(
            f"M{sx:.2f},{yb:.2f} L{sx:.2f},{y:.2f} L{ex:.2f},{y:.2f} L{ex:.2f},{yb + 1.5:.2f}",
            stroke=GRAY_DARK, sw=0.9, dash=dash, marker="arrow-gray",
        ))
        body.append(text((sx + ex) / 2, y - 3.5, label, size=8.5, style="italic", fill=GRAY_DARK))

    back(3, -8, 2, 16, "failed check", "3.2 2.2")
    back(3, 8, 0, 35, "impossible objective", "3.2 2.2")

    # An escaped defect: a dotted line from Integration back beneath every stage.
    ye = yb + 55
    body.append(path(
        f"M{cx[4]:.2f},{yb:.2f} L{cx[4]:.2f},{ye:.2f} L{mx + 3:.2f},{ye:.2f}",
        stroke=GRAY_DARK, sw=0.9, dash="0.9 2.1", marker="arrow-gray",
    ))
    body.append(text((mx + cx[4]) / 2, ye - 3.5, "an escaped defect reopens the stage that let it through",
                     size=8.5, style="italic", fill=GRAY_DARK))

    # The substrate band.
    ys = ye + 10
    sub_on = "substrate" in hl
    body.append(rect(mx, ys, W - 2 * mx, 24, fill=ACCENT if sub_on else TINT, stroke=INK if sub_on else GRAY_LIGHT,
                     sw=1.6 if sub_on else 0.8))
    body.append(text(W / 2, ys + 15.6, "SUBSTRATE: the canonical codebase", size=9, weight="bold",
                     fill=PAPER if sub_on else INK))

    # The undercurrents band: six cells, in spine order.
    yu = ys + 30
    cw = (W - 2 * mx) / 6
    for k, name in enumerate(UNDERCURRENTS):
        body.append(rect(mx + k * cw, yu, cw, 22, fill=PAPER, stroke=GRAY_LIGHT, sw=0.8))
        body.append(text(mx + k * cw + cw / 2, yu + 14.2, name, size=8.5, fill=INK))
    H = yu + 23
    body[0] = rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)
    return svg(W, H, body, TITLE, ALT)


SPEC = """# Figure {fid}: {title}

- **Figure id:** {fid}
- **Title:** {title}
- **Kind:** diagram, drawn once and reused (docs/04-format.md, Figures)
- **Purpose:** {purpose}
- **Data:** none; a diagram makes no claim
- **Elements:** {elements}{hl_line}
- **The one thing to see:** {see}
- **Alt text:** {alt}
- **Source:** `tools/figures/lifecycle.py`. Do not redraw or relabel; change the generator.
"""


# Control-system role and nested loop time-constant banner metadata for Chapters 6-18.
CHAPTER_CONTROL_META: dict[int, tuple[str, str]] = {
    6:  ("Plant (Canonical Substrate)", "Continuous Static Gate"),
    7:  ("Setpoint (Contract + Check)", "Task Entry"),
    8:  ("Workplan & DAG Decomposer", "Pre-Execution Gate"),
    9:  ("Controller & Interlocks", "Turn (s) / Task (min)"),
    10: ("Fleet Controller & Governor", "Multi-Agent Shift (hr)"),
    11: ("Independent Sensor & Witness", "Per-Candidate Check"),
    12: ("Actuator & Historian (Forge)", "Merge (hr) / Release (d)"),
    13: ("Learning Loop (Eval -> Canon)", "Weekly / Release"),
    14: ("Model Specialization Loop", "Quarterly Retrain"),
    15: ("Outer Optimization Loop", "Campaign (hr-wk)"),
    16: ("Campaign Portfolio Ledger", "Multi-Campaign"),
    17: ("Offline Search -> First Lock", "Compile / Single Lock"),
    18: ("Voice Setpoint & Interrupts", "Sub-Second Turn / Task"),
}


def draw_compact_banner(chapter_num: int, highlight: set[str]) -> str:
    """Compact horizontal Control-Loop Stage Locator Banner for Chapters 6-18 (62pt tall)."""
    hl = highlight or set()
    W = TEXT_WIDTH_IN * PT_PER_IN
    mx, gap = 0.6, 7.6
    bw = (W - 2 * mx - 5 * gap) / 6
    bh = 24.0
    y0 = 2.0
    cx = [mx + bw / 2 + i * (bw + gap) for i in range(6)]
    role_lbl, loop_lbl = CHAPTER_CONTROL_META.get(chapter_num, ("Lifecycle Stage", "Closed Control Loop"))
    H = 62.0
    body: list[str] = [rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)]

    # Row 1: Six compact stage pills with forward arrows
    for i, name in enumerate(STAGES):
        x = mx + i * (bw + gap)
        on = name in hl
        body.append(rect(x, y0, bw, bh, fill=ACCENT if on else PAPER, stroke=INK if on else GRAY_DARK, sw=1.5 if on else 0.8))
        body.append(text(cx[i], y0 + bh / 2 + 3.0, name, size=8.5, weight="bold" if on else "normal", fill=PAPER if on else INK))
        if i < 5:
            body.append(line(x + bw + 0.6, y0 + bh / 2, x + bw + gap - 0.8, y0 + bh / 2, sw=0.85, stroke=GRAY_DARK, marker="arrow-gray"))

    # Row 2: Compact Control-Loop Role + Substrate/Time-Constant Telemetry Strip
    ys = y0 + bh + 6.0
    sub_on = "substrate" in hl
    strip_fill = ACCENT if sub_on else TINT
    strip_stroke = INK if sub_on else GRAY_LIGHT
    strip_txt = PAPER if sub_on else INK
    body.append(rect(mx, ys, W - 2 * mx, 26.0, fill=strip_fill, stroke=strip_stroke, sw=1.4 if sub_on else 0.8))
    label = f"Ch {chapter_num}  ·  {role_lbl}  ·  {loop_lbl}"
    body.append(text(W / 2, ys + 15.8, label, size=8.2, weight="bold", fill=strip_txt))

    alt = (
        f"Compact horizontal control-loop locator banner for Chapter {chapter_num}. "
        f"Highlights {', '.join(sorted(hl))} across the six stages (Intent, Planning, Execution, Verification, Integration, Learning) "
        f"above a telemetry bar stating Control Role: {role_lbl} and Loop Cadence: {loop_lbl}."
    )
    return svg(W, H, body, f"Chapter {chapter_num} control-loop stage locator", alt)


def write(dest: Path, fid: str, highlight: set[str] | None, purpose: str, see: str, compact_ch: int | None = None) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw_compact_banner(compact_ch, highlight or set()) if compact_ch is not None else draw(highlight))
    finish(src)
    hl_line = ""
    alt = ALT
    if highlight:
        names = " and ".join(sorted(highlight, key=lambda s: (STAGES + ["substrate"]).index(s)))
        hl_line = f" Filled, with a heavier border: {names}."
        if compact_ch is not None:
            role_lbl, loop_lbl = CHAPTER_CONTROL_META.get(compact_ch, ("Lifecycle Stage", "Closed Control Loop"))
            alt = f"Compact control-loop locator banner highlighting {names}; Control Role: {role_lbl}; Loop Cadence: {loop_lbl}."
        else:
            alt = ALT + f" The {names} {'band is' if highlight == {'substrate'} else 'stage is'} filled and outlined more heavily."
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fid=fid, title=TITLE + (f", {names} highlighted" if highlight else ""), purpose=purpose,
                    elements=ELEMENTS, hl_line=hl_line, see=see, alt=alt)
    )


def drafted_chapters() -> set[int]:
    """Chapters with draft atoms; a variant is drawn only when a chapter needs it."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from manuscript_lib import DRAFT

    return {int(d.name[2:4]) for d in DRAFT.glob("part-*/ch[0-9][0-9]-*") if any(d.glob("*.md"))}


def main(all_variants: bool = False) -> int:
    write(FIGURES / "shared" / "lifecycle", "shared", None,
          "the master figure, for reuse", "Work moves left to right, and failed work has named ways back.")
    write(FIGURES / "ch02" / "fig-02-1-lifecycle", "2-1", None,
          "introduce the lifecycle once, completely, with its return paths, substrate and undercurrents",
          "Work moves left to right, and failed work has named ways back.")
    wanted = set(HIGHLIGHT) if all_variants or "--all" in sys.argv else drafted_chapters() | {10}
    done = []
    for n, hl in HIGHLIGHT.items():
        if n not in wanted:
            continue
        names = " and ".join(sorted(hl, key=lambda s: (STAGES + ["substrate"]).index(s)))
        write(FIGURES / f"ch{n:02d}" / f"fig-{n:02d}-1-lifecycle", f"{n}-1", hl,
              f"locate Chapter {n} on the control-loop lifecycle", f"Where Chapter {n} sits: {names}.",
              compact_ch=n)
        done.append(n)
    print(f"lifecycle: master, Figure 2-1, and variants for chapters {done}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
