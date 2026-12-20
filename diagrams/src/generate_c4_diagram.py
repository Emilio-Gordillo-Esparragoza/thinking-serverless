"""
Generate conceptual diagrams for README sections.
Requires: pip install matplotlib
"""
from pathlib import Path
import math
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Rectangle
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import matplotlib.image as mpimg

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
                arrowprops=dict(arrowstyle=style, color=color, lw=lw))
    if text:
        mx, my = (x1 + x2) / 2 + text_offset[0], (y1 + y2) / 2 + text_offset[1]
        ax.text(mx, my, text, ha="center", va="bottom", fontsize=fs, color=GRAY,
                bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.9))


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


def c4_model():
    fig, ax = setup("C4 Model (Stack View)", 10, 6)
    levels = [
        ("C4 - Code", "Classes / functions (optional)", "#F3F4F6", GRAY),
        ("C3 - Components", "Modules inside a container", LIGHT_ORANGE, ORANGE),
        ("C2 - Containers", "Apps, APIs, DBs, Lambdas", LIGHT_GREEN, GREEN),
        ("C1 - Context", "System + users + externals", LIGHT_BLUE, BLUE),
    ]
    y = 0.8
    w = 7.5  # same width for all
    x = (10 - w) / 2
    for i, (title, desc, fill, edge) in enumerate(levels):
        box(ax, x, y, w, 0.85, "", fill, edge, 10)
        ax.text(5.0, y+0.55, title, ha="center", va="center", fontsize=11, fontweight="bold", color=DARK)
        ax.text(5.0, y+0.2, desc, ha="center", va="center", fontsize=9, color=GRAY)
        y += 1.05
    ax.text(5.0, 0.25, "Zoom in: context -> code", ha="center", va="center", fontsize=11, color=GRAY, style="italic")
    save(fig, "c4_model")


if __name__ == "__main__":
    c4_model()
    print("done")
