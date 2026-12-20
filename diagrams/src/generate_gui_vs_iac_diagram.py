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


def gui_vs_iac():
    fig, ax = setup("GUI vs IaC", 11, 5.2)
    # GUI - AWS console mockup
    box(ax, 0.5, 1.2, 4.0, 3.6, "", "#FFFFFF", "#D1D5DB", 10)
    box(ax, 0.5, 4.2, 4.0, 0.6, "", AWS_DARK, AWS_DARK, 10)
    ax.text(0.7, 4.5, "aws", ha="left", va="center", fontsize=12, fontweight="bold", color=AWS_ORANGE)
    ax.text(2.6, 4.5, "AWS Console  (GUI)", ha="center", va="center", fontsize=10, fontweight="bold", color="white")
    box(ax, 0.6, 1.35, 0.9, 2.7, "", "#F3F4F6", "#D1D5DB", 8)
    for i, t in enumerate(["EC2", "S3", "Lambda", "RDS"]):
        ax.text(1.05, 3.7 - i*0.55, t, ha="center", va="center", fontsize=7.5, color=GRAY)
    box(ax, 1.7, 3.1, 2.5, 0.7, "Create resource", "#FFF7ED", AWS_ORANGE, 9, text_color=AWS_DARK)
    ax.text(2.95, 2.5, "[x] Click", ha="center", fontsize=10, color=DARK)
    ax.text(2.95, 2.0, "[x] Configure", ha="center", fontsize=10, color=DARK)
    ax.text(2.95, 1.5, "[x] Manual setup", ha="center", fontsize=10, color=DARK)

    # IaC - terminal mockup
    box(ax, 5.5, 1.2, 4.0, 3.6, "", "#111827", "#374151", 10)
    box(ax, 5.5, 4.2, 4.0, 0.6, "", "#1F2937", "#1F2937", 10)
    for i, c in enumerate(["#EF4444", "#F59E0B", "#22C55E"]):
        ax.add_patch(Circle((5.8 + i*0.25, 4.5), 0.08, color=c))
    ax.text(7.5, 4.5, "Terminal (IaC)", ha="center", va="center", fontsize=10, fontweight="bold", color="white")
    lines = [
        ("$ terraform plan", "#A7F3D0"),
        ("$ terraform apply", "#A7F3D0"),
        ("+ aws_lambda.fn", "#93C5FD"),
        ("+ aws_sqs.queue", "#93C5FD"),
        ("Apply complete! [ok]", "#86EFAC"),
    ]
    for i, (t, c) in enumerate(lines):
        ax.text(5.8, 3.7 - i*0.5, t, ha="left", va="center", fontsize=9, color=c, family="monospace")

    ax.text(5.0, 0.45, "Prefer IaC for automations, GUI for one time process",
            ha="center", va="center", fontsize=11.5, color=DARK, style="italic",
            bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_ORANGE, edgecolor=ORANGE))
    save(fig, "gui_vs_iac")


if __name__ == "__main__":
    gui_vs_iac()
    print("done")
