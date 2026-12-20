"""
Generate diagram: Replicas vs Snapshots vs Blue/Green.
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
ORANGE = "#C98A2A"
GRAY = "#6B7280"
DARK = "#1F2937"
LIGHT_BLUE = "#EDF3FA"
LIGHT_GREEN = "#EEF7F1"
LIGHT_ORANGE = "#FBF5E8"


def place_icon(ax, name, x, y, zoom=0.72):
    p = ICON_DIR / name
    if not p.exists():
        return
    img = mpimg.imread(str(p))
    ab = AnnotationBbox(OffsetImage(img, zoom=zoom), (x, y), frameon=False)
    ax.add_artist(ab)


def box(ax, x, y, w, h, color, edge, lw=1.4):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.1",
                          linewidth=lw, edgecolor=edge, facecolor=color)
    ax.add_patch(rect)


def arrow(ax, x1, y1, x2, y2, color=GRAY, text=None, lw=1.8):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw})
    if text:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my + 0.2, text, ha="center", va="bottom", fontsize=10.5, color=DARK,
                fontweight="bold", bbox={"boxstyle": "round,pad=0.15", "fc": BG, "ec": "none"})


fig, ax = plt.subplots(figsize=(14, 6.6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 6.8)
ax.axis("off")
ax.set_facecolor(BG)
fig.patch.set_facecolor(BG)
ax.text(6, 6.5, "Replicas vs Snapshots vs Blue/Green", ha="center", va="top", fontsize=18, fontweight="bold", color=DARK)

# Replicas
box(ax, 0.4, 4.3, 3.2, 0.75, LIGHT_BLUE, BLUE)
ax.text(2.0, 4.68, "Replicas", ha="center", va="center", fontsize=13, fontweight="bold", color=BLUE)
box(ax, 0.5, 2.2, 1.4, 1.6, "#FFFFFF", BLUE)
place_icon(ax, "rds.png", 1.2, 3.25, zoom=0.72)
ax.text(1.2, 2.45, "Primary", ha="center", fontsize=11, fontweight="bold", color=DARK)
box(ax, 2.1, 2.2, 1.4, 1.6, "#FFFFFF", BLUE)
place_icon(ax, "rds.png", 2.8, 3.25, zoom=0.72)
ax.text(2.8, 2.45, "Replica", ha="center", fontsize=11, fontweight="bold", color=DARK)
arrow(ax, 1.9, 3.0, 2.1, 3.0, text="sync")
ax.text(2.0, 1.65, "Live copy\nRead scaling / HA", ha="center", fontsize=10.5, color="#5F6B7A")

# Snapshots
box(ax, 4.4, 4.3, 3.2, 0.75, LIGHT_ORANGE, ORANGE)
ax.text(6.0, 4.68, "Snapshots", ha="center", va="center", fontsize=13, fontweight="bold", color=ORANGE)
box(ax, 4.5, 2.2, 1.4, 1.6, "#FFFFFF", ORANGE)
place_icon(ax, "rds.png", 5.2, 3.25, zoom=0.72)
ax.text(5.2, 2.45, "DB", ha="center", fontsize=11, fontweight="bold", color=DARK)
box(ax, 6.1, 2.2, 1.4, 1.6, "#FFFFFF", ORANGE)
place_icon(ax, "rds.png", 6.8, 3.25, zoom=0.72)
ax.text(6.8, 2.45, "Snapshot", ha="center", fontsize=11, fontweight="bold", color=DARK)
arrow(ax, 5.9, 3.0, 6.1, 3.0, text="point-in-time")
ax.text(6.0, 1.65, "Backup copy\nRestore / audit", ha="center", fontsize=10.5, color="#5F6B7A")

# Blue/Green
box(ax, 8.4, 4.3, 3.2, 0.75, LIGHT_GREEN, GREEN)
ax.text(10.0, 4.68, "Blue/Green", ha="center", va="center", fontsize=13, fontweight="bold", color=GREEN)
box(ax, 8.5, 2.2, 1.4, 1.6, "#EDF3FA", BLUE)
place_icon(ax, "rds.png", 9.2, 3.25, zoom=0.72)
ax.text(9.2, 2.45, "Blue (live)", ha="center", fontsize=11, fontweight="bold", color=DARK)
box(ax, 10.1, 2.2, 1.4, 1.6, "#EEF7F1", GREEN)
place_icon(ax, "rds.png", 10.8, 3.25, zoom=0.72)
ax.text(10.8, 2.45, "Green (new)", ha="center", fontsize=11, fontweight="bold", color=DARK)
arrow(ax, 9.9, 3.0, 10.1, 3.0, text="switch")
ax.text(10.0, 1.65, "Two environments\nSafe release/rollback", ha="center", fontsize=10.5, color="#5F6B7A")

# bottom orientation text (reserved accent color)
ax.text(6.0, 0.9, "Replica = availability", ha="center", va="center", fontsize=12, color=BLUE, fontweight="bold")
ax.text(6.0, 0.55, "Snapshot = backup", ha="center", va="center", fontsize=12, color=ORANGE, fontweight="bold")
ax.text(6.0, 0.2, "Blue/Green = safe deploy", ha="center", va="center", fontsize=12, color=GREEN, fontweight="bold")

out = OUT / "db_replication_bluegreen.png"
fig.tight_layout(pad=0.5)
fig.savefig(out, dpi=180, bbox_inches="tight", facecolor=BG)
plt.close(fig)
print(f"saved {out}")
