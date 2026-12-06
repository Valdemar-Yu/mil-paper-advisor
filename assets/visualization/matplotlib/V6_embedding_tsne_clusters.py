"""V6_embedding_tsne_clusters.py — Pastel Feature Cluster Visualization (t-SNE / UMAP) with Centroid Labels.

Run:
    python3 V6_embedding_tsne_clusters.py [out.pdf] [theme_name]
"""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "themes"))
from paper_plot_style import apply_mil_theme, save_vector_pdf


def build_figure(out_pdf: Path, theme_name: str = "terracotta") -> None:
    T = apply_mil_theme(theme_name)
    rng = np.random.default_rng(42)

    clusters = [
        ("Query-Grounded", (-2.2,  1.6), 0.55, T["primary"]),
        ("Background",     ( 2.1, -1.2), 0.72, T["base"]),
        ("Temporal Cue",   ( 1.8,  2.1), 0.50, T["secondary"]),
        ("Sink Tokens",    (-2.0, -2.0), 0.42, T["alert"]),
    ]

    fig, ax = plt.subplots(figsize=(3.35, 2.45))

    for name, (cx, cy), std, role in clusters:
        pts = rng.normal(loc=(cx, cy), scale=std, size=(48, 2))
        ax.scatter(
            pts[:, 0], pts[:, 1], s=18, alpha=0.78,
            facecolor=role["fill"], edgecolor=role["line"], linewidth=0.55, zorder=3,
        )
        # Clean centroid diamond + direct label
        mx, my = pts[:, 0].mean(), pts[:, 1].mean()
        ax.scatter([mx], [my], s=38, marker="D", facecolor=role["line"], edgecolor=T["canvas"], linewidth=0.7, zorder=4)
        ax.text(
            mx, my + 1.05, name, ha="center", va="bottom",
            fontsize=7.1, fontweight="bold", color=role["text"],
            bbox=dict(boxstyle="round,pad=0.18", facecolor=T["canvas"], edgecolor=role["line"], lw=0.5, alpha=0.92),
            zorder=5,
        )

    ax.set_xlabel("t-SNE Dim 1")
    ax.set_ylabel("t-SNE Dim 2")
    ax.set_xlim(-4.3, 4.3)
    ax.set_ylim(-3.8, 4.3)
    ax.set_title("Middle-layer feature separation")
    save_vector_pdf(fig, out_pdf)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/V6_embedding_tsne_clusters.pdf")
    theme = sys.argv[2] if len(sys.argv) > 2 else "terracotta"
    build_figure(out, theme)
    print(f"Saved: {out}")
