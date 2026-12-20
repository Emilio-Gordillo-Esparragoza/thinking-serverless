"""
Generate conceptual diagrams for README sections.
Requires: pip install matplotlib
"""
import math
from pathlib import Path

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import FancyBboxPatch, Polygon

OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
ICON_DIR = Path(__file__).resolve().parent.parent / "icons"

BG = "#F7F9FC"
BLUE = "#2F6FED"
GREEN = "#2EAD6D"
ORANGE = "#F59E0B"
RED = "#E05A5A"
GRAY = "#6B7280"
DARK = "#1F2937"
LIGHT_BLUE = "#E8F1FF"
LIGHT_GREEN = "#EAF8F0"
LIGHT_ORANGE = "#FFF7E6"
LIGHT_RED = "#FDECEC"
LIGHT_GRAY = "#F1F5F9"
AWS_ORANGE = "#FF9900"
AWS_DARK = "#232F3E"


def load_icon(name):
    p = ICON_DIR / name
    if p.exists():
        return mpimg.imread(str(p))
    return None


def place_icon(ax, name, x, y, zoom=0.18):
    img = load_icon(name)
    if img is None:
        return False
    ab = AnnotationBbox(OffsetImage(img, zoom=zoom), (x, y), frameon=False)
    ax.add_artist(ab)
    return True


def box(ax, x, y, w, h, text, color=LIGHT_BLUE, edge=BLUE, fontsize=10.5,
        fontweight="bold", text_color=DARK, alpha=1.0, ls="-"):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                          linewidth=1.8, edgecolor=edge, facecolor=color, alpha=alpha, linestyle=ls)
    ax.add_patch(rect)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fontsize, fontweight=fontweight, color=text_color)


def arrow(ax, x1, y1, x2, y2, color=GRAY, text=None, lw=1.8, style="-|>", fs=9, text_offset=(0, 0.12)):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops={"arrowstyle": style, "color": color, "lw": lw})
    if text:
        mx, my = (x1 + x2) / 2 + text_offset[0], (y1 + y2) / 2 + text_offset[1]
        ax.text(mx, my, text, ha="center", va="bottom", fontsize=fs, color=GRAY,
                bbox={"boxstyle": "round,pad=0.15", "fc": BG, "ec": "none", "alpha": 0.9})


def setup(title, w=12, h=5, xlim=(0, 10), ylim=(0, 6)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.axis("off")
    ax.set_facecolor(BG)
    fig.patch.set_facecolor(BG)
    ax.text((xlim[0]+xlim[1])/2, ylim[1]-0.25, title, ha="center", va="top",
            fontsize=16, fontweight="bold", color=DARK)
    return fig, ax


def save(fig, name):
    path = OUT / f"{name}.png"
    fig.tight_layout(pad=0.5)
    fig.savefig(path, dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"saved {path}")


def hexagonal():
    fig, ax = setup("Hexagonal / Clean Architecture", 11, 6.5)
    cx, cy = 5.0, 3.1
    # Nested hexagons (each level enclosed)
    layers = [
        (2.35, "#F0F7FF", BLUE, "Adapters / Infrastructure"),
        (1.55, "#F2FBF6", GREEN, "Ports"),
        (0.85, "#FFFBEA", ORANGE, ""),
    ]
    for r, fill, edge, label in layers:
        pts = [(cx + r*math.cos(math.radians(90+60*i)), cy + r*math.sin(math.radians(90+60*i))*0.85) for i in range(6)]
        ax.add_patch(Polygon(pts, closed=True, facecolor=fill, edgecolor=edge, linewidth=2.2))
        if label:
            ax.text(cx, cy + r*0.72, label, ha="center", va="center", fontsize=9.5, fontweight="bold", color=edge)

    # Core text
    ax.text(cx, cy+0.1, "Domain Core", ha="center", va="center", fontsize=12, fontweight="bold", color=DARK)
    ax.text(cx, cy-0.35, "Business rules", ha="center", va="center", fontsize=9, color=DARK)

    # Labels around outer hexagon
    ax.text(1.2, 4.8, "API Gateway\nSQS / HTTP", ha="center", va="center", fontsize=9, color=DARK,
            bbox={"boxstyle": "round,pad=0.3", "fc": LIGHT_ORANGE, "ec": ORANGE})
    ax.text(8.8, 4.8, "DynamoDB\nEventBridge", ha="center", va="center", fontsize=9, color=DARK,
            bbox={"boxstyle": "round,pad=0.3", "fc": LIGHT_ORANGE, "ec": ORANGE})
    ax.text(1.2, 1.2, "Tests\nUnit / Integration", ha="center", va="center", fontsize=9, color=DARK,
            bbox={"boxstyle": "round,pad=0.3", "fc": LIGHT_GRAY, "ec": GRAY})
    ax.text(8.8, 1.2, "SAM / Terraform\nInfra", ha="center", va="center", fontsize=9, color=DARK,
            bbox={"boxstyle": "round,pad=0.3", "fc": LIGHT_GRAY, "ec": GRAY})

    # arrows
    arrow(ax, 2.2, 4.6, 3.1, 3.9, color=GRAY)
    arrow(ax, 7.8, 4.6, 6.9, 3.9, color=GRAY)
    arrow(ax, 2.2, 1.5, 3.1, 2.2, color=GRAY)
    arrow(ax, 7.8, 1.5, 6.9, 2.2, color=GRAY)

    ax.text(5.0, 0.35, "Domain stays clean. Adapters swap.",
            ha="center", va="center", fontsize=11, color=GRAY, style="italic")
    save(fig, "hexagonal_architecture")


if __name__ == "__main__":
    hexagonal()
    print("done")
