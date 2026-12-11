"""Draw the Chapter 1 case study at its actual paperback column width."""
from pathlib import Path
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
fig, ax = plt.subplots(figsize=(367 / 72, 188 / 72))
fig.subplots_adjust(left=.05, right=.96, top=.92, bottom=.20)
ax.set(xlim=(38, 70), ylim=(-.42, 2.05))
ax.set_yticks([])
for side in ("top", "left", "right"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_linewidth(.85)
ax.set_xticks([40, 50, 60, 67], ["05:40", "05:50", "06:00", "06:07"], fontsize=8)
ax.set_xlabel("Customer’s local time  ·  July 15, 2026", fontsize=9)
ax.axvline(60, linestyle=(0, (4, 2)), color="0.28", linewidth=1.2)
ax.text(59.5, 1.85, "06:00 delivery deadline", ha="right", fontsize=9, weight="bold")
for y, end, style, name in [(1.05, 58, "o", "Internal job"), (.12, 67, "s", "Customer delivery")]:
    ax.hlines(y, 40, end, color="0.15", linewidth=1.6)
    ax.plot(end, y, marker=style, color=".05", markersize=6)
    ax.text(40, y+.14, name, weight="bold", fontsize=9)
ax.plot(40, 1.05, marker="D", mfc="white", mec=".1", mew=1.2, markersize=5)
ax.text(40, .80, "Warning decision", fontsize=8)
ax.text(58, 1.30, "Finished 05:58", ha="right", fontsize=9)
ax.text(67, .37, "Received 06:07", ha="right", fontsize=9)
ax.text(67, -.20, "7 min late", ha="right", fontsize=8)
fig.savefig(Path(__file__).with_name("two-clocks.pdf"), metadata={"CreationDate": None})
