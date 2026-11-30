"""Generate simple monochrome vector diagrams for the IEEE manuscript."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


OUT = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def box(ax, x, y, w, h, text, fontsize=8, linewidth=0.9, style="round,pad=0.04"):
    patch = FancyBboxPatch(
        (x, y), w, h, boxstyle=style, facecolor="white", edgecolor="black",
        linewidth=linewidth,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color="black", fontsize=fontsize, wrap=True)


def arrow(ax, start, end, dashed=False, curve=0.0, linewidth=0.85):
    patch = FancyArrowPatch(
        start, end, arrowstyle="-|>", mutation_scale=9, color="black",
        linewidth=linewidth, linestyle="--" if dashed else "-",
        connectionstyle=f"arc3,rad={curve}", shrinkA=2, shrinkB=2,
    )
    ax.add_patch(patch)


def setup(ax, xlim, ylim):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_axis_off()
    ax.set_facecolor("white")
    ax.figure.patch.set_facecolor("white")


def architecture():
    fig, ax = plt.subplots(figsize=(15, 6.0))
    setup(ax, (0, 15.3), (0, 6.4))

    main_y, main_h = 4.4, 1.15
    boxes = [
        (0.25, 1.7, "Artisan / buyer\n(browser user)"),
        (2.25, 2.0, "Frontend\nHTML, CSS, JavaScript"),
        (4.65, 2.1, "Flask application\npage serving + sessions"),
        (7.15, 2.15, "Route blueprints\nauth, catalogue, orders, AI"),
        (9.75, 2.15, "AI registry and\nservice adapters"),
        (12.35, 2.5, "Execution methods\ntrained / pretrained\nrule-based / optimizer"),
    ]
    for x, w, label in boxes:
        box(ax, x, main_y, w, main_h, label, fontsize=7.8)
    for i in range(len(boxes) - 1):
        x, w, _ = boxes[i]
        nx, _, _ = boxes[i + 1]
        arrow(ax, (x + w, main_y + main_h / 2), (nx, main_y + main_h / 2))

    box(ax, 6.8, 1.3, 2.55, 1.15, "Supabase\nPostgreSQL + image storage", fontsize=7.8)
    box(ax, 9.95, 1.3, 2.35, 1.15, "Local CSV fixtures\nand model artifacts", fontsize=7.8)
    box(ax, 12.85, 1.3, 2.15, 1.15, "External OCR / speech\nservices", fontsize=7.8)
    arrow(ax, (8.2, main_y), (8.1, 2.46), dashed=True)
    arrow(ax, (10.85, main_y), (11.05, 2.46), dashed=True)
    arrow(ax, (13.6, main_y), (13.9, 2.46), dashed=True)
    ax.text(0.35, 0.55, "Solid arrows: application request/data flow.  Dashed arrows: persistence, local artifacts, or external dependencies.",
            fontsize=7.5, color="black", ha="left", va="center")
    fig.savefig(OUT / "fig1_system_architecture.pdf", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def request_workflow():
    fig, ax = plt.subplots(figsize=(3.45, 5.4))
    setup(ax, (0, 3.45), (0, 6.0))
    box(ax, 0.42, 5.12, 2.60, 0.63, "User submits fields or product image", fontsize=7.5)
    box(ax, 0.42, 4.15, 2.60, 0.63, "Flask route validates request", fontsize=7.5)
    box(ax, 0.42, 3.18, 2.60, 0.63, "Registry selects service adapter", fontsize=7.5)
    arrow(ax, (1.72, 5.12), (1.72, 4.78))
    arrow(ax, (1.72, 4.15), (1.72, 3.81))

    box(ax, 0.08, 1.86, 1.02, 0.78, "Fitted or\npretrained model", fontsize=6.8)
    box(ax, 1.22, 1.86, 1.02, 0.78, "Deterministic\nscore or rule", fontsize=6.8)
    box(ax, 2.36, 1.86, 1.02, 0.78, "External tool or\nroute solver", fontsize=6.8)
    arrow(ax, (1.35, 3.18), (0.6, 2.65), curve=0.12)
    arrow(ax, (1.72, 3.18), (1.72, 2.65))
    arrow(ax, (2.1, 3.18), (2.85, 2.65), curve=-0.12)

    box(ax, 0.42, 0.72, 2.60, 0.65, "JSON response with result or error status", fontsize=7.2)
    box(ax, 0.42, 0.04, 2.60, 0.48, "Browser displays output for review", fontsize=7.2)
    arrow(ax, (0.6, 1.86), (1.26, 1.37), curve=-0.08)
    arrow(ax, (1.72, 1.86), (1.72, 1.37))
    arrow(ax, (2.85, 1.86), (2.18, 1.37), curve=0.08)
    arrow(ax, (1.72, 0.72), (1.72, 0.52))
    fig.savefig(OUT / "fig2_ai_request_workflow.pdf", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


def evaluation_framework():
    fig, ax = plt.subplots(figsize=(13.5, 3.8))
    setup(ax, (0, 13.8), (0, 4.0))
    box(ax, 0.25, 2.45, 2.25, 1.0, "Repository evidence\ncode, data, split,\nartifact", fontsize=8)
    box(ax, 3.1, 2.45, 2.4, 1.0, "Validity screen\nsource, target,\nsplit independence", fontsize=8)
    box(ax, 6.1, 2.45, 5.6, 1.0,
        "Supported: prototype integration and fixture diagnostics\nNot established: real-world accuracy or market / income impact",
        fontsize=8)
    arrow(ax, (2.5, 2.95), (3.1, 2.95))
    arrow(ax, (5.5, 2.95), (6.1, 2.95))

    box(ax, 0.45, 0.55, 3.1, 0.9, "Current fixtures\nmostly synthetic or controlled", fontsize=8)
    box(ax, 4.15, 0.55, 4.2, 0.9,
        "Next: consented domain data\nwith frozen artisan- or time-held-out splits", fontsize=7.8)
    box(ax, 9.0, 0.55, 4.15, 0.9,
        "Report task baselines, uncertainty,\nsubgroup / error analysis, and environment", fontsize=7.8)
    arrow(ax, (3.55, 1.0), (4.15, 1.0))
    arrow(ax, (8.35, 1.0), (9.0, 1.0))
    arrow(ax, (4.25, 2.45), (2.15, 1.45), dashed=True, curve=-0.08)
    fig.savefig(OUT / "fig3_evaluation_framework.pdf", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


if __name__ == "__main__":
    architecture()
    request_workflow()
    evaluation_framework()
