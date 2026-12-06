"""V5_attention_token_overlay.py — Real Image/Frame Patch Pruning Mask & Pastel Attention Overlay.

Run:
    python3 V5_attention_token_overlay.py [out.pdf] [theme_name]
"""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "themes"))
from paper_plot_style import apply_mil_theme, save_vector_pdf


def make_synthetic_frame(h: int = 96, w: int = 128) -> np.ndarray:
    """Clean synthetic placeholder frame (replace with plt.imread('real_frame.png'))."""
    yy, xx = np.mgrid[0:h, 0:w]
    img = np.ones((h, w, 3), dtype=float) * np.array([0.94, 0.96, 0.98])
    # Soft geometric foreground object for clean visual verification
    blob1 = ((xx - 44) ** 2 + (yy - 50) ** 2) < 22 ** 2
    blob2 = ((xx - 92) ** 2 + (yy - 42) ** 2) < 15 ** 2
    img[blob1] = np.array([0.76, 0.85, 0.82])
    img[blob2] = np.array([0.89, 0.77, 0.72])
    return img


def build_figure(out_pdf: Path, theme_name: str = "sage") -> None:
    T = apply_mil_theme(theme_name)
    img = make_synthetic_frame()
    h, w, _ = img.shape
    rows, cols = 6, 8
    rh, cw = h / rows, w / cols

    # Simulated attention weights peaking on object 1 (left) vs object 2 (right)
    yy, xx = np.mgrid[0:rows, 0:cols]
    attn_map = np.exp(-((xx - 2.4) ** 2 + (yy - 2.8) ** 2) / 3.2)
    attn_map = (attn_map - attn_map.min()) / (attn_map.max() - attn_map.min())
    keep_mask = attn_map >= np.median(attn_map)

    cmap = LinearSegmentedColormap.from_list(
        "mil_attn", [(1, 1, 1, 0.0), T["primary"]["fill"], T["primary"]["line"]]
    )

    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.05))
    titles = ["(a) Input Frame", "(b) Attention Density", "(c) Retained vs. Pruned (50%)"]

    for ax, title in zip(axes, titles):
        ax.imshow(img)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)
        for sp in ax.spines.values():
            sp.set_visible(True)
            sp.set_color(T["spine"])
            sp.set_linewidth(0.7)
        ax.set_title(title, fontsize=8.4, fontweight="bold", pad=5)

    # Panel (b): Upsampled smooth pastel attention heatmap
    axes[1].imshow(attn_map, cmap=cmap, alpha=0.68, extent=[0, w, h, 0], interpolation="bilinear")

    # Panel (c): Crisp kept patches vs faded dashed pruned patches
    for r in range(rows):
        for c in range(cols):
            if keep_mask[r, c]:
                rect = Rectangle(
                    (c * cw, r * rh), cw, rh,
                    facecolor="none", edgecolor=T["primary"]["line"], linewidth=0.75,
                )
            else:
                rect = Rectangle(
                    (c * cw, r * rh), cw, rh,
                    facecolor=T["alert"]["bg"], alpha=0.68,
                    edgecolor=T["alert"]["line"], linestyle="--", linewidth=0.55,
                )
            axes[2].add_patch(rect)

    fig.subplots_adjust(wspace=0.12)
    save_vector_pdf(fig, out_pdf)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/V5_attention_token_overlay.pdf")
    theme = sys.argv[2] if len(sys.argv) > 2 else "sage"
    build_figure(out, theme)
    print(f"Saved: {out}")
