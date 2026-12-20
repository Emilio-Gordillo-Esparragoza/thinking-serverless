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


def event_driven_saga():
    fig, ax = setup("Saga / Orchestration Pattern", 12, 5.6)
    box(ax, 3.5, 4.1, 3.0, 1.0, "", LIGHT_ORANGE, "#C98A2A", 10)
    place_icon(ax, "stepfunctions.png", 4.1, 4.6, zoom=0.40)
    ax.text(5.35, 4.72, "Orchestrator", ha="center", va="center", fontsize=11, fontweight="bold", color=DARK)
    ax.text(5.35, 4.38, "AWS Step Functions", ha="center", va="center", fontsize=9, color=GRAY)

    steps = [("1. Reserve", 0.6), ("2. Pay", 3.0), ("3. Ship", 5.4), ("4. Confirm", 7.8)]
    for label, x in steps:
        box(ax, x, 2.6, 1.6, 0.9, label, LIGHT_BLUE, "#4A6FA5", 10)
    for x in [1.4, 3.8, 6.2, 8.6]:
        arrow(ax, 5.0, 4.1, x, 3.5, color=GRAY, lw=1.2)
    for x1, x2 in [(2.2,3.0),(4.6,5.4),(7.0,7.8)]:
        arrow(ax, x1, 3.05, x2, 3.05, color="#3F8A5B", text="ok")

    # Fail paths to compensations
    compensations = [("Compensate", 1.4), ("Refund", 3.8), ("Cancel ship", 6.2)]
    for (label, x) in compensations:
        box(ax, x-0.5, 1.0, 1.0, 0.7, label, LIGHT_RED, "#B85C5C", 8.5, fontweight="normal")
        # line down with "Fail" in middle
        ax.plot([x, x], [2.6, 1.7], color="#B85C5C", lw=1.6)
        ax.text(x+0.15, 2.15, "Fail", ha="left", va="center", fontsize=8.5, color="#B85C5C",
                bbox=dict(boxstyle="round,pad=0.12", fc=BG, ec="none"))

    ax.text(6.0, 0.35, "Saga: local steps + compensations on failure",
            ha="center", va="center", fontsize=11, color=GRAY, style="italic")
    save(fig, "event_driven_saga")


if __name__ == "__main__":
    event_driven_saga()
    print("done")
