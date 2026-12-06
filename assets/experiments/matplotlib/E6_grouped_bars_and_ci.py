"""E6_grouped_bars_and_ci.py — Grouped Pastel Bars with Bootstrap 95% CI Whiskers.

Run:
    python3 E6_grouped_bars_and_ci.py [out.pdf] [theme_name]
"""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "themes"))
from paper_plot_style import apply_mil_theme, save_vector_pdf


def build_figure(out_pdf: Path, theme_name: str = "slate_blue") -> None:
    T = apply_mil_theme(theme_name)
    fig, ax = plt.subplots(figsize=(3.4, 2.25))

    benchmarks = ["Bench A", "Bench B", "Bench C", "Avg."]
    means = {
        "Rival A": [55.8, 53.7, 58.1, 55.9],
        "Rival B": [58.5, 51.1, 57.8, 55.8],
        "Ours":    [61.9, 54.5, 60.9, 59.1],
    }
    ci95 = {
        "Rival A": [1.1, 1.3, 1.0, 0.8],
        "Rival B": [1.0, 1.4, 1.1, 0.9],
        "Ours":    [0.9, 1.1, 0.9, 0.7],
    }
    roles = {"Rival A": T["base"], "Rival B": T["secondary"], "Ours": T["primary"]}

    x = np.arange(len(benchmarks))
    width = 0.25
    offsets = [-width, 0.0, width]

    for (name, vals), dx in zip(means.items(), offsets):
        c = roles[name]
        errs = ci95[name]
        bars = ax.bar(
            x + dx, vals, width=width * 0.92,
            color=c["fill"], edgecolor=c["text"] if name == "Ours" else c["line"],
            linewidth=0.9 if name == "Ours" else 0.7,
            yerr=errs, capsize=2.0,
            error_kw=dict(ecolor=c["text"], elinewidth=0.75, capthick=0.75),
            label=name, zorder=3,
        )
        if name == "Ours":
            for b, v, e in zip(bars, vals, errs):
                ax.text(
                    b.get_x() + b.get_width() / 2.0, v + e + 0.45, f"{v:.1f}",
                    ha="center", va="bottom", fontsize=6.8, fontweight="bold", color=c["text"],
                )

    ax.set_xticks(x)
    ax.set_xticklabels(benchmarks)
    ax.set_ylim(47.5, 66.2)
    ax.set_ylabel("Accuracy (% ± 95% CI)")
    ax.set_title("Multi-benchmark comparison (paired bootstrap CI)")
    ax.grid(axis="x", visible=False)
    ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.01), handlelength=1.1, columnspacing=1.0)

    save_vector_pdf(fig, out_pdf)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/E6_grouped_bars_and_ci.pdf")
    theme = sys.argv[2] if len(sys.argv) > 2 else "slate_blue"
    build_figure(out, theme)
    print(f"Saved: {out}")
