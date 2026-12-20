"""
Generate diagram: Master-Slave (Primary/Replica) pattern.
Requires: pip install matplotlib
"""
from pathlib import Path

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
ICON_DIR = Path(__file__).resolve().parent.parent / "icons"

BG = "#FAFAF8"
BLUE = "#4A6FA5"
GREEN = "#3F8A5B"
RED = "#B85C5C"
GRAY = "#6B7280"
DARK = "#1F2937"
LIGHT_BLUE = "#EDF3FA"
LIGHT_RED = "#FBECEC"


def place_icon(ax, name, x, y, zoom=0.55):
    p = ICON_DIR / name
    if not p.exists():
        return
    img = mpimg.imread(str(p))
    ab = AnnotationBbox(OffsetImage(img, zoom=zoom), (x, y), frameon=False)
    ax.add_artist(ab)


def box(ax, x, y, w, h, color=LIGHT_BLUE, edge=BLUE):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                          linewidth=1.8, edgecolor=edge, facecolor=color)
    ax.add_patch(rect)


def arrow(ax, x1, y1, x2, y2, color=GRAY, lw=1.8, text=None, text_dx=0.1, text_dy=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw})
    if text:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx + text_dx, my + text_dy, text, ha="left", va="center", fontsize=9, color=GRAY,
                bbox={"boxstyle": "round,pad=0.12", "fc": BG, "ec": "none", "alpha": 0.95})


fig, ax = plt.subplots(figsize=(12, 6.8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 7.2)
ax.axis("off")
ax.set_facecolor(BG)
fig.patch.set_facecolor(BG)
ax.text(5, 6.9, "Master-Slave (Primary/Replica) Pattern", ha="center", va="top",
        fontsize=18, fontweight="bold", color=DARK)

# Primary at top (center)
box(ax, 3.6, 5.1, 2.8, 1.2, LIGHT_RED, RED)
place_icon(ax, "db.png", 4.2, 5.7, zoom=0.72)
ax.text(5.4, 5.72, "Primary\n(Master)", ha="center", va="center", fontsize=12, fontweight="bold", color=DARK)
ax.text(5.0, 5.25, "Writes", ha="center", fontsize=10, color=GRAY)

# App writes (left of primary)
place_icon(ax, "user.png", 1.5, 5.7, zoom=0.58)
ax.text(1.5, 5.05, "App Writes", ha="center", fontsize=11, fontweight="bold", color=DARK)
arrow(ax, 2.0, 5.7, 3.6, 5.7, color=GRAY)

# Replicas middle
replicas = [(0.7, "Replica 1"), (3.9, "Replica 2"), (7.1, "Replica 3")]
for x, name in replicas:
    box(ax, x, 3.0, 2.2, 1.1, LIGHT_BLUE, BLUE)
    place_icon(ax, "db.png", x+0.55, 3.55, zoom=0.62)
    ax.text(x+1.55, 3.55, f"{name}\nReads", ha="center", va="center", fontsize=10, fontweight="bold", color=DARK)

# Replication arrows down from primary
arrow(ax, 5.0, 5.1, 1.8, 4.1, color=GRAY, text="replicate")
arrow(ax, 5.0, 5.1, 5.0, 4.1, color=GRAY, text="replicate")
arrow(ax, 5.0, 5.1, 8.2, 4.1, color=GRAY, text="replicate")

# Many reads below (user reads -> arrows go UP to replicas)
place_icon(ax, "user.png", 5.0, 1.0, zoom=0.62)
ax.text(5.0, 0.35, "Many reads", ha="center", fontsize=12, fontweight="bold", color=DARK)
arrow(ax, 4.6, 1.35, 1.9, 3.0, color=GREEN, lw=1.8)
arrow(ax, 5.0, 1.35, 5.0, 3.0, color=GREEN, lw=1.8)
arrow(ax, 5.4, 1.35, 8.1, 3.0, color=GREEN, lw=1.8)

ax.text(5.0, -0.05, "Many reads? Use master-slave: one writer, many readers.",
        ha="center", va="center", fontsize=11.5, color="#5F6B7A", style="italic")

out = OUT / "db_master_slave.png"
fig.tight_layout(pad=0.5)
fig.savefig(out, dpi=180, bbox_inches="tight", facecolor=BG)
plt.close(fig)
print(f"saved {out}")
