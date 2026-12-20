"""
Generate diagram: When to use Lambda vs EC2.
Requires: pip install matplotlib
"""
from pathlib import Path

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import FancyBboxPatch, Polygon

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
LIGHT_ORANGE = "#FBF5E8"
AWS_ORANGE = "#C97A00"


def place_icon(ax, name, x, y, zoom=0.72):
    p = ICON_DIR / name
    if not p.exists():
        return
    img = mpimg.imread(str(p))
    ab = AnnotationBbox(OffsetImage(img, zoom=zoom), (x, y), frameon=False)
    ax.add_artist(ab)


def box(ax, x, y, w, h, color=LIGHT_BLUE, edge=BLUE):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                          linewidth=1.4, edgecolor=edge, facecolor=color)
    ax.add_patch(rect)


def arrow(ax, x1, y1, x2, y2, color=GRAY, lw=2.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops={"arrowstyle": "-|>", "color": color, "lw": lw})


fig, ax = plt.subplots(figsize=(13.5, 5.8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 6)
ax.axis("off")
ax.set_facecolor(BG)
fig.patch.set_facecolor(BG)
ax.text(6, 5.75, "When to use Lambda vs EC2", ha="center", va="top",
        fontsize=18, fontweight="bold", color=DARK)

# Lambda box
box(ax, 0.5, 1.1, 3.7, 4.0, LIGHT_ORANGE, AWS_ORANGE)
ax.text(2.35, 4.7, "AWS Lambda", ha="center", va="center", fontsize=14, fontweight="bold", color=DARK)
ax.text(2.35, 4.3, "Serverless compute", ha="center", va="center", fontsize=10, color=GRAY)
place_icon(ax, "lambda.png", 2.35, 3.45, zoom=0.72)
for i, t in enumerate(["< 15 min, event-driven", "Auto-scale, pay per use", "No server management"]):
    ax.text(2.35, 2.45 - i*0.55, f"• {t}", ha="center", va="center", fontsize=11, color=DARK)

# EC2 box
box(ax, 7.8, 1.1, 3.7, 4.0, LIGHT_ORANGE, AWS_ORANGE)
ax.text(9.65, 4.7, "Amazon EC2", ha="center", va="center", fontsize=14, fontweight="bold", color=DARK)
ax.text(9.65, 4.3, "Virtual servers", ha="center", va="center", fontsize=10, color=GRAY)
place_icon(ax, "ec2.png", 9.65, 3.45, zoom=0.72)
for i, t in enumerate(["Long-running workloads", "Full OS/runtime control", "Steady predictable load"]):
    ax.text(9.65, 2.45 - i*0.55, f"• {t}", ha="center", va="center", fontsize=11, color=DARK)

# Diamond middle
cx, cy = 6.0, 3.1
d = 0.72
diamond = Polygon([(cx, cy+d), (cx+d*1.35, cy), (cx, cy-d), (cx-d*1.35, cy)],
                  closed=True, facecolor=LIGHT_BLUE, edgecolor=BLUE, linewidth=1.6)
ax.add_patch(diamond)
ax.text(cx, cy, "Need more\ncontrol/time?", ha="center", va="center", fontsize=10, fontweight="bold", color=DARK)

arrow(ax, 4.2, 3.1, 5.0, 3.1)
arrow(ax, 7.8, 3.1, 7.0, 3.1)
ax.text(4.6, 3.4, "simple", ha="center", fontsize=10, color=GREEN, fontweight="bold",
        bbox={"boxstyle": "round,pad=0.15", "fc": BG, "ec": "none"})
ax.text(7.4, 3.4, "complex", ha="center", fontsize=10, color=BLUE, fontweight="bold",
        bbox={"boxstyle": "round,pad=0.15", "fc": BG, "ec": "none"})

ax.text(6.0, 0.4, "Start with Lambda. Move when limits hit.",
        ha="center", va="center", fontsize=11.5, color="#5F6B7A", style="italic")

out = OUT / "lambda_vs_ec2_ecs.png"
fig.tight_layout(pad=0.5)
fig.savefig(out, dpi=180, bbox_inches="tight", facecolor=BG)
plt.close(fig)
print(f"saved {out}")
