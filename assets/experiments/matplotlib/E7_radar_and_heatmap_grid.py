"""E7_radar_and_heatmap_grid.py — Dual-Panel Capability Radar + 2D Hyperparameter Sensitivity Heatmap.

Run:
    python3 E7_radar_and_heatmap_grid.py [out.pdf] [theme_name]
"""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "themes"))
from paper_plot_style import apply_mil_theme, save_vector_pdf


def build_figure(out_pdf: Path, theme_name: str = "sage") -> None:
    T = apply_mil_theme(theme_name)
    fig = plt.figure(figsize=(6.75, 2.55))

    # --- Panel (a): Multi-Axis Capability Radar ---
    ax1 = fig.add_subplot(1, 2, 1, polar=True)
    axes_labels = ["Long-Hor.", "Speed", "Short", "Memory", "Grounding"]
    ours_vals = [92, 95, 89, 96, 91]
    base_vals = [74, 78, 88, 72, 76]

    n = len(axes_labels)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    angles += angles[:1]
    ours_plot = ours_vals + ours_vals[:1]
    base_plot = base_vals + base_vals[:1]

    ax1.set_theta_offset(np.pi / 2)
    ax1.set_theta_direction(-1)
    ax1.plot(angles, base_plot, color=T["base"]["line"], lw=1.3, ls="--", label="Baseline")
    ax1.fill(angles, base_plot, color=T["base"]["fill"], alpha=0.35)
    ax1.plot(angles, ours_plot, color=T["primary"]["line"], lw=1.7, label="Ours")
    ax1.fill(angles, ours_plot, color=T["primary"]["fill"], alpha=0.45)

    ax1.set_xticks(angles[:-1])
    ax1.set_xticklabels(axes_labels, fontsize=7.4, color=T["ink"])
    ax1.set_yticks([60, 80, 100])
    ax1.set_yticklabels(["60", "80", "100"], fontsize=6.4, color=T["muted"])
    ax1.set_ylim(50, 102)
    ax1.spines["polar"].set_color(T["spine"])
    ax1.grid(color=T["grid"], linewidth=0.55)
    ax1.set_title("(a) Multi-axis profile", pad=12, fontsize=8.8, fontweight="bold")
    ax1.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=7.4)

    # --- Panel (b): 2D Hyperparameter Sensitivity Heatmap ---
    ax2 = fig.add_subplot(1, 2, 2)
    grid_vals = np.array([
        [57.2, 58.6, 59.1, 58.4],
        [58.8, 60.4, 61.9, 60.8],
        [58.1, 59.8, 61.1, 60.2],
        [56.4, 58.0, 59.3, 58.7],
    ])
    cmap = LinearSegmentedColormap.from_list(
        "mil_pastel", [T["canvas"], T["primary"]["header"], T["primary"]["fill"], T["primary"]["line"]]
    )
    im = ax2.imshow(grid_vals, cmap=cmap, aspect="auto", vmin=55.8, vmax=62.4)
    ax2.grid(False)
    for sp in ax2.spines.values():
        sp.set_visible(True)
        sp.set_color(T["spine"])
        sp.set_linewidth(0.6)

    x_ticks = ["0.25", "0.50", "0.75", "1.00"]
    y_ticks = ["L6", "L14", "L20", "L26"]
    ax2.set_xticks(range(len(x_ticks)))
    ax2.set_xticklabels(x_ticks)
    ax2.set_yticks(range(len(y_ticks)))
    ax2.set_yticklabels(y_ticks)
    ax2.set_xlabel("Keep ratio $r$")
    ax2.set_ylabel("Anchor depth $\\ell$")
    ax2.set_title("(b) Sensitivity sweep (accuracy %)", fontsize=8.8, fontweight="bold")

    for r in range(grid_vals.shape[0]):
        for c in range(grid_vals.shape[1]):
            val = grid_vals[r, c]
            is_best = (r == 1 and c == 2)
            ax2.text(
                c, r, f"{val:.1f}", ha="center", va="center",
                fontsize=7.3, fontweight="bold" if is_best else "normal",
                color=T["canvas"] if val > 61.4 else T["ink"],
            )
            if is_best:
                rect = plt.Rectangle((c - 0.48, r - 0.48), 0.96, 0.96, fill=False,
                                     edgecolor=T["primary"]["text"], linewidth=1.3)
                ax2.add_patch(rect)

    cbar = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    cbar.outline.set_edgecolor(T["spine"])
    cbar.ax.tick_params(labelsize=6.8, colors=T["muted"])

    fig.subplots_adjust(wspace=0.35)
    save_vector_pdf(fig, out_pdf)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/E7_radar_and_heatmap_grid.pdf")
    theme = sys.argv[2] if len(sys.argv) > 2 else "sage"
    build_figure(out, theme)
    print(f"Saved: {out}")
