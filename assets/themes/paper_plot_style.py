"""MIL Paper Assets — Synced Matplotlib Theme Module (Arial + 5 Soft Pastel Themes).

Usage:
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "themes"))
    from paper_plot_style import apply_mil_theme, plot_pastel_curve, add_curved_callout, save_vector_pdf

    T = apply_mil_theme("slate_blue")  # sage | slate_blue | terracotta | lavender_teal | monochrome_accent
"""

from __future__ import annotations

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

NEUTRALS = {
    "canvas": "#FFFFFF",
    "ink": "#1E2430",
    "muted": "#556070",
    "spine": "#C4CCD8",
    "grid": "#E8ECF1",
    "chip": "#EEF2F8",
    "sand": {"bg": "#FAF7F3", "fill": "#EAE2D8", "line": "#7F6F62", "text": "#5E5247"},
    "slate": {"bg": "#F5F7FA", "fill": "#DFE5EE", "line": "#7A8396", "text": "#4A5568"},
}

THEMES = {
    "sage": {
        "primary": {"bg": "#F4FAF7", "header": "#E1F0EA", "fill": "#C5E5D7", "line": "#3D8672", "text": "#1F5D4E"},
        "secondary": {"bg": "#F7F5FB", "header": "#EAE3F6", "fill": "#D8CDF0", "line": "#6E599B", "text": "#4E3D73"},
        "base": {"bg": "#F2F7FD", "header": "#E3EFFB", "fill": "#D2E4F8", "line": "#547DA8", "text": "#355C85"},
        "warm": {"bg": "#FDF3E4", "header": "#FBEAD0", "fill": "#F7DFBD", "line": "#C98736", "text": "#A8641E"},
        "alert": {"bg": "#FCEEEF", "header": "#FAE0E5", "fill": "#F6D2DA", "line": "#C85A6C", "text": "#A93B4E"},
    },
    "slate_blue": {
        "primary": {"bg": "#F3F8FD", "header": "#E3EDF7", "fill": "#C8DFF4", "line": "#3D6FA1", "text": "#214A75"},
        "secondary": {"bg": "#F2FAFA", "header": "#DFF2F0", "fill": "#C2E6E2", "line": "#36847E", "text": "#1E5A56"},
        "base": {"bg": "#F5F6FA", "header": "#EAECEF", "fill": "#DCE1EE", "line": "#697592", "text": "#414B63"},
        "warm": {"bg": "#FEF6E8", "header": "#FCECD1", "fill": "#F9E3BF", "line": "#C4872E", "text": "#996015"},
        "alert": {"bg": "#FDF0F0", "header": "#FBE1E3", "fill": "#F7D4D6", "line": "#C75B62", "text": "#A13840"},
    },
    "terracotta": {
        "primary": {"bg": "#FDF7F1", "header": "#F9ECE0", "fill": "#F4D7BE", "line": "#C46B3B", "text": "#8F421C"},
        "secondary": {"bg": "#F4F9F3", "header": "#E3F0E1", "fill": "#CBE3C8", "line": "#4B8247", "text": "#2E5B2B"},
        "base": {"bg": "#F2F6FB", "header": "#E3ECF7", "fill": "#D4E1F2", "line": "#5978A3", "text": "#365278"},
        "warm": {"bg": "#FEF9E9", "header": "#FBF1D0", "fill": "#F7E9B8", "line": "#B8922A", "text": "#856514"},
        "alert": {"bg": "#FCEEEF", "header": "#F9DEE3", "fill": "#F5CFD6", "line": "#BF5064", "text": "#962E43"},
    },
    "lavender_teal": {
        "primary": {"bg": "#F8F5FC", "header": "#ECE6F7", "fill": "#DAD0F0", "line": "#6C56A1", "text": "#493678"},
        "secondary": {"bg": "#F2FAF9", "header": "#DFF2EE", "fill": "#C2E6DF", "line": "#2F857A", "text": "#1B5B53"},
        "base": {"bg": "#F3F7FD", "header": "#E4EEF9", "fill": "#D4E3F7", "line": "#567BA8", "text": "#345680"},
        "warm": {"bg": "#FDF4EB", "header": "#FAE8D7", "fill": "#F7DEC6", "line": "#C77E42", "text": "#995823"},
        "alert": {"bg": "#FCEEF2", "header": "#F9DFE6", "fill": "#F4CFD9", "line": "#C25772", "text": "#993550"},
    },
    "monochrome_accent": {
        "primary": {"bg": "#F3F9F9", "header": "#E6F2F2", "fill": "#C7E2E2", "line": "#2F7C7E", "text": "#1A5457"},
        "secondary": {"bg": "#F6F7F9", "header": "#EAEDF2", "fill": "#D8DEE8", "line": "#5C687D", "text": "#364052"},
        "base": {"bg": "#F8F7F5", "header": "#EFECE8", "fill": "#E6E2DC", "line": "#7A736A", "text": "#4E4841"},
        "warm": {"bg": "#FCF6EB", "header": "#F8EBD4", "fill": "#F2E0BE", "line": "#B58432", "text": "#855C18"},
        "alert": {"bg": "#FDF1F0", "header": "#FAE2DF", "fill": "#F6D3CF", "line": "#C4574E", "text": "#96342C"},
    },
}


def apply_mil_theme(theme_name: str = "sage") -> dict:
    """Apply locked Arial typography + clean axes + return the chosen 3-tier pastel palette."""
    if theme_name not in THEMES:
        raise ValueError(f"Unknown theme '{theme_name}'. Choose from: {', '.join(THEMES)}")

    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "Nimbus Sans", "DejaVu Sans"],
        "mathtext.fontset": "custom",
        "mathtext.rm": "Arial",
        "mathtext.it": "Arial:italic",
        "mathtext.bf": "Arial:bold",
        "font.size": 8.5,
        "axes.titlesize": 9.0,
        "axes.titleweight": "bold",
        "axes.labelsize": 8.5,
        "xtick.labelsize": 7.8,
        "ytick.labelsize": 7.8,
        "legend.fontsize": 7.6,
        "axes.linewidth": 0.65,
        "axes.edgecolor": NEUTRALS["spine"],
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": NEUTRALS["grid"],
        "grid.linewidth": 0.5,
        "axes.axisbelow": True,
        "xtick.color": NEUTRALS["muted"],
        "ytick.color": NEUTRALS["muted"],
        "text.color": NEUTRALS["ink"],
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
    })

    merged = dict(NEUTRALS)
    merged.update(THEMES[theme_name])
    return merged


def plot_pastel_curve(
    ax, x, y, role_dict: dict, label_text: str | None = None,
    ls: str = "-", lw: float = 1.6, ms: float = 4.8,
    label_xy: tuple[float, float] | None = None, ha: str = "center", va: str = "bottom"
):
    """Plot a clean pastel-filled-marker curve with optional direct deep-tier inline label."""
    ax.plot(
        x, y, linestyle=ls, linewidth=lw, color=role_dict["line"],
        marker="o", markersize=ms, markerfacecolor=role_dict["fill"],
        markeredgecolor=role_dict["text"], markeredgewidth=0.8, zorder=3,
    )
    if label_text and label_xy is not None:
        ax.text(
            label_xy[0], label_xy[1], label_text, color=role_dict["text"],
            fontsize=7.5, fontweight="bold", ha=ha, va=va,
        )


def add_curved_callout(ax, xy_dot, xy_text, text: str, role_dict: dict, rad: float = 0.22, ha: str = "left"):
    """Add an unambiguous curved callout arrow pointing onto a scatter dot."""
    ax.annotate(
        text, xy=xy_dot, xytext=xy_text, ha=ha, va="center",
        color=role_dict["text"], fontsize=7.3, fontweight="bold",
        arrowprops=dict(
            arrowstyle="-|>", color=role_dict["line"], lw=0.8,
            connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=4,
        ),
    )


def save_vector_pdf(fig, out_path):
    """Save clean publication vector PDF."""
    fig.savefig(out_path, format="pdf")
    plt.close(fig)
