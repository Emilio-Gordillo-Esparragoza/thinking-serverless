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


def databases_sql_nosql():
    fig, ax = setup("Databases: SQL vs NoSQL", 12, 5.4)
    box(ax, 0.5, 3.4, 3.6, 1.0, "SQL (Relational)", LIGHT_BLUE, BLUE, 12)
    for i, t in enumerate(["Structured schema + joins", "ACID transactions", "RDS / Aurora"]):
        ax.text(2.3, 2.8 - i*0.55, f"• {t}", ha="center", va="center", fontsize=10.5, color=DARK)

    box(ax, 5.9, 3.4, 3.6, 1.0, "NoSQL", LIGHT_GREEN, GREEN, 12)
    for i, t in enumerate(["Flexible schema, key-value", "High scale, low latency", "DynamoDB"]):
        ax.text(7.7, 2.8 - i*0.55, f"• {t}", ha="center", va="center", fontsize=10.5, color=DARK)

    box(ax, 4.0, 0.6, 2.0, 0.9, "Choose by\naccess pattern", LIGHT_ORANGE, ORANGE, 10.5)
    arrow(ax, 3.2, 1.05, 4.0, 1.05, color=GRAY)
    arrow(ax, 6.8, 1.05, 6.0, 1.05, color=GRAY)
    save(fig, "databases_basics")


if __name__ == "__main__":
    databases_sql_nosql()
    print("done")
