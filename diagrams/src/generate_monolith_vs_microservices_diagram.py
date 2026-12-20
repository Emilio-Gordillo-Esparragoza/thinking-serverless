"""
Generate diagram: Modular Monolith vs Microservices.
Requires: pip install matplotlib
"""
from pathlib import Path

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle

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


def place_icon(ax, name, x, y, zoom=0.40):
    p = ICON_DIR / name
    if not p.exists():
        return False
    img = mpimg.imread(str(p))
    ab = AnnotationBbox(OffsetImage(img, zoom=zoom), (x, y), frameon=False)
    ax.add_artist(ab)
    return True


def box(ax, x, y, w, h, color=LIGHT_BLUE, edge=BLUE, lw=2.0):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                          linewidth=1.4, edgecolor=edge, facecolor=color)
    ax.add_patch(rect)


def db_icon(ax, x, y, w=0.75, h=0.72, color="#7FB3FF", edge=BLUE, alpha=1.0):
    """DB cylinder with 3 visible rings/circles."""
    # body
    body = Rectangle((x - w/2, y - h*0.30), w, h*0.60, facecolor=color, edgecolor="none", alpha=alpha)
    ax.add_patch(body)
    # bottom ellipse
    bot = Ellipse((x, y - h*0.30), w, h*0.26, facecolor=color, edgecolor=edge, linewidth=1.4, alpha=alpha, zorder=2)
    ax.add_patch(bot)
    # middle ring 1
    mid1 = Ellipse((x, y - h*0.02), w, h*0.26, facecolor=color, edgecolor=edge, linewidth=1.2, alpha=alpha, zorder=2)
    ax.add_patch(mid1)
    # middle ring 2
    mid2 = Ellipse((x, y + h*0.18), w, h*0.26, facecolor=color, edgecolor=edge, linewidth=1.2, alpha=alpha, zorder=2)
    ax.add_patch(mid2)
    # top ellipse
    top = Ellipse((x, y + h*0.34), w, h*0.26, facecolor="#D7E8FF", edgecolor=edge, linewidth=1.4, alpha=alpha, zorder=3)
    ax.add_patch(top)
    # side lines
    ax.plot([x - w/2, x - w/2], [y - h*0.30, y + h*0.34], color=edge, linewidth=1.4, alpha=alpha, zorder=2)
    ax.plot([x + w/2, x + w/2], [y - h*0.30, y + h*0.34], color=edge, linewidth=1.4, alpha=alpha, zorder=2)


def money_icon(ax, x, y, size=0.42):
    circle = Ellipse((x, y), size, size, facecolor="#FEF3C7", edgecolor=ORANGE, linewidth=1.8, zorder=4)
    ax.add_patch(circle)
    ax.text(x, y, "$", ha="center", va="center", fontsize=15, fontweight="bold", color=ORANGE, zorder=5)


def orders_icon(ax, x, y):
    box(ax, x-0.22, y-0.18, 0.44, 0.36, "#FEF3C7", ORANGE, lw=1.6)
    ax.plot([x-0.22, x+0.22], [y+0.02, y+0.02], color=ORANGE, lw=1.4)
    ax.plot([x, x], [y+0.02, y+0.18], color=ORANGE, lw=1.4)


fig, ax = plt.subplots(figsize=(15, 6.6))
ax.set_xlim(0, 14)
ax.set_ylim(0, 7.0)
ax.axis("off")
ax.set_facecolor(BG)
fig.patch.set_facecolor(BG)
ax.text(7, 6.75, "Modular Monolith vs Microservices", ha="center", va="top", fontsize=18, fontweight="bold", color=DARK)

# --- Modular Monolith ---
box(ax, 0.4, 1.0, 5.0, 4.8, LIGHT_BLUE, BLUE)
ax.text(2.9, 5.45, "Modular Monolith", ha="center", va="center", fontsize=15, fontweight="bold", color=DARK)
ax.text(2.9, 5.1, "One deploy / clear modules", ha="center", va="center", fontsize=10.5, color="#5F6B7A")

# modules
modules = [(0.8, "Orders", "orders"), (2.25, "Users", "user"), (3.7, "Payments", "pay")]
for x, name, kind in modules:
    box(ax, x, 3.4, 1.2, 1.4, "#FFFFFF", BLUE, lw=1.2)
    ax.text(x+0.6, 4.5, name, ha="center", va="center", fontsize=10, fontweight="bold", color=DARK)
    if kind == "user":
        place_icon(ax, "user.png", x+0.6, 3.92, zoom=0.42)
    elif kind == "pay":
        money_icon(ax, x+0.6, 3.92, size=0.48)
    else:
        orders_icon(ax, x+0.6, 3.92)

ax.text(2.9, 3.0, "Shared deploy / runtime", ha="center", va="center", fontsize=10.5, color="#5F6B7A")
db_icon(ax, 2.9, 2.0, w=1.0, h=0.9, color="#8FB3D9", edge=BLUE)
ax.text(2.9, 1.25, "Shared DB", ha="center", va="center", fontsize=10, fontweight="bold", color=DARK)

for i, t in enumerate(["Simple start, one deploy", "Clear module boundaries"]):
    ax.text(2.9, 0.75 - i*0.30, f"• {t}", ha="center", va="center", fontsize=10.5, color=DARK)

# middle arrow
ax.annotate("", xy=(6.2, 3.4), xytext=(5.6, 3.4), arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 2.2})
ax.text(5.9, 3.75, "split when\nneeded", ha="center", va="bottom", fontsize=9.5, color="#5F6B7A")

# --- Microservices (separate boxes) + title tag
ax.text(10.05, 5.85, "Microservices", ha="center", va="center", fontsize=15, fontweight="bold", color=GREEN,
        bbox={"boxstyle": "round,pad=0.25", "fc": LIGHT_GREEN, "ec": GREEN, "linewidth": 1.6})
ax.text(10.05, 5.45, "Independent deploy / scale / ownership", ha="center", va="center", fontsize=10.5, color="#5F6B7A")

services = [
    (6.5, "Orders Service", "Orders", "orders", "Orders DB"),
    (9.0, "Users Service", "Users", "user", "Users DB"),
    (11.5, "Payments Service", "Payments", "pay", "Payments DB"),
]
for x, svc, name, kind, dbname in services:
    box(ax, x, 1.3, 2.1, 3.8, LIGHT_GREEN, GREEN, lw=1.4)
    ax.text(x+1.05, 4.8, svc, ha="center", va="center", fontsize=11, fontweight="bold", color=DARK)
    # icon
    if kind == "user":
        place_icon(ax, "user.png", x+1.05, 4.0, zoom=0.40)
    elif kind == "pay":
        money_icon(ax, x+1.05, 4.0, size=0.50)
    else:
        orders_icon(ax, x+1.05, 4.0)
    ax.text(x+1.05, 3.45, name, ha="center", va="center", fontsize=10, color=DARK)
    # one DB per service (3 rings)
    db_icon(ax, x+1.05, 2.55, w=0.82, h=0.76, color="#93C7A3", edge=GREEN)
    ax.text(x+1.05, 1.85, dbname, ha="center", va="center", fontsize=9.5, fontweight="bold", color=DARK)

for i, t in enumerate(["Independent deploy/scale", "Team ownership per service", "Consider latency & APIs"]):
    ax.text(10.05, 0.75 - i*0.30, f"• {t}", ha="center", va="center", fontsize=10.5, color=DARK)

ax.text(7.0, 0.1, "Start modular. Split when needed.", ha="center", va="center", fontsize=11.5, color="#5F6B7A", style="italic")

out = OUT / "monolith_vs_microservices.png"
fig.tight_layout(pad=0.4)
fig.savefig(out, dpi=180, bbox_inches="tight", facecolor=BG)
plt.close(fig)
print(f"saved {out}")
