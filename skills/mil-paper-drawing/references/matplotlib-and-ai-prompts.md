# Matplotlib Vector PDF, Editable SVG & AI Visual-Asset Prompts

Use **Matplotlib** when plots consume CSV/JSON experiment logs, dense heatmaps, or image-token mask overlays; use **Editable SVG** for Illustrator/Figma/PowerPoint hand-finishing; use **AI Image Prompts** strictly for illustrative visual strips/thumbnails or rapid concept ideation (never quantitative data charts).

---

## 1. Publication-Grade Matplotlib Style Module (`paper_plot_style.py`)

Lock `Arial` typography (verified against TwigVLM/TwigVLM++), italic math variables, and the exact **3-tier Soft Light-Pastel Palette** synced with `common_preamble.tex`:

```python
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# === MIL Paper Drawing: Arial + 3-Tier Soft Light-Pastel Style ===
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
    "legend.fontsize": 7.8,
    "axes.linewidth": 0.65,
    "axes.edgecolor": "#C4CCD8",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#E8ECF1",
    "grid.linewidth": 0.5,
    "axes.axisbelow": True,
    "xtick.color": "#556070",
    "ytick.color": "#556070",
    "text.color": "#1E2430",
    "pdf.fonttype": 42,       # Embed TrueType Arial cleanly in vector PDF
    "ps.fonttype": 42,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.03,
})

# Exact 3-Tier Soft Pastel Palette (Synced with TikZ common_preamble.tex)
PALETTE = {
    "sage":     {"bg": "#F4FAF7", "fill": "#C5E5D7", "line": "#3D8672", "text": "#1F5D4E"},
    "lavender": {"bg": "#F7F5FB", "fill": "#D8CDF0", "line": "#6E599B", "text": "#4E3D73"},
    "sky":      {"bg": "#F2F7FD", "fill": "#D2E4F8", "line": "#547DA8", "text": "#355C85"},
    "amber":    {"bg": "#FDF3E4", "fill": "#F7DFBD", "line": "#C98736", "text": "#A8641E"},
    "rose":     {"bg": "#FCEEEF", "fill": "#F6D2DA", "line": "#C85A6C", "text": "#A93B4E"},
    "sand":     {"bg": "#FAF7F3", "fill": "#EAE2D8", "line": "#7F6F62", "text": "#5E5247"},
    "slate":    {"bg": "#F5F7FA", "fill": "#DFE5EE", "line": "#7A8396", "text": "#556070"},
    "ink":      "#1E2430",
    "muted":    "#556070",
}

def plot_pastel_curve(ax, x, y, hue, label_text=None, ls="-", lw=1.6, ms=5.0, label_xy=None, va="bottom"):
    """Plot a clean pastel-filled-marker curve with deep-tier direct inline label."""
    c = PALETTE[hue]
    ax.plot(
        x, y, linestyle=ls, linewidth=lw, color=c["line"],
        marker="o", markersize=ms, markerfacecolor=c["fill"],
        markeredgecolor=c["text"], markeredgewidth=0.8, zorder=3,
    )
    if label_text and label_xy is not None:
        ax.text(label_xy[0], label_xy[1], label_text, color=c["text"],
                fontsize=7.6, fontweight="bold", ha="center", va=va)

def plot_pastel_hbars(ax, labels, values, hues, xlim=None):
    """Clean horizontal pastel bars with crisp darker outlines and direct raw values."""
    y = np.arange(len(labels))
    for i, (val, hue) in enumerate(zip(values, hues)):
        c = PALETTE[hue]
        ax.barh(i, val, height=0.62, color=c["fill"], edgecolor=c["line"], linewidth=0.85, zorder=3)
        ax.text(val + (0.015 * (xlim[1] - xlim[0]) if xlim else 0.3), i, f"{val:.1f}%",
                color=c["text"], fontsize=7.8, fontweight="bold", va="center", ha="left")
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)
    if xlim:
        ax.set_xlim(*xlim)

def add_curved_callout(ax, xy_dot, xy_text, text, hue, rad=0.22, ha="left"):
    """Add an unambiguous curved pastel-matched callout pointing to a scatter dot."""
    c = PALETTE[hue]
    ax.annotate(
        text, xy=xy_dot, xytext=xy_text, ha=ha, va="center",
        color=c["text"], fontsize=7.4, fontweight="bold",
        arrowprops=dict(arrowstyle="-|>", color=c["line"], lw=0.8,
                        connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=4),
    )

def save_vector_pdf(fig, out_path):
    """Save clean vector PDF (never low-res JPEG)."""
    fig.savefig(out_path, format="pdf")
    plt.close(fig)
```

### Standard `figsize` Presets (1:1 Print Scaling)
- **Single-column plot** (`3.25 in` wide): `figsize=(3.25, 2.2)` (single chart) or `figsize=(3.25, 1.85)` (compact horizontal bars).
- **Full two-column dual panel** (`6.75 in` wide): `figsize=(6.75, 2.35)` with `wspace=0.28–0.35`.
- **Never** rely on tiny `figsize` stretched up or giant `figsize=(14, 8)` shrunk down in LaTeX — both ruin font consistency!

---

## 2. Editable Vector SVG Specification (For Illustrator / Figma / PPTX)

When generating an editable `.svg` diagram:
- **Canvas**:
  - 1-col (`3.25 in`): `viewBox="0 0 650 480"`, label font `13–15px` (`~6.5–7.5pt` printed).
  - 2-col (`6.88 in`): `viewBox="0 0 1400 760"`, label font `14–16px` (`~7–8pt` printed).
- **Typography**: `font-family="Arial, Helvetica, sans-serif"`, math tokens in `<tspan font-style="italic">K</tspan>`.
- **Structure**:
  - Centralize `<defs>` arrowheads (`#arrow-ink`, `#arrow-sage`, `#arrow-plum`) and shared CSS classes matching the 3-tier soft pastel HEX tokens above.
  - Snap all coordinates to a `4px` or `8px` layout grid.
  - Mark any embedded photograph/keyframe slots with cleanly clipped `<image>` tags or labeled dashed placeholders if the author will insert real high-res PNG frames manually.

---

## 3. Structured AI Visual-Asset & Concept Prompt Templates

**Scope Rule:**
- **Best use**: Generating a clean, consistent **illustrative visual strip / concrete example scene** (e.g., 3-frame cartoon/realistic sequence showing an early repeated object, a brief mid-video cue, and a final scene change) to embed inside vector TikZ/SVG figures!
- **Secondary use**: Rapid rough layout ideation of a Teaser or Framework diagram when the user explicitly requests AI image generation (`image-generator` / Nano Banana / GPT-Image).
- **Forbidden**: NEVER use AI image generation for bar charts, line charts, Pareto plots, or any quantitative data.

### Template A: Concrete Illustrative Scene Strip (For Embedding Inside TikZ/SVG)
```text
Create a clean, cohesive 3-panel horizontal sequence illustration (aspect ratio 16:4, pure flat margins, no text, no captions, no speech bubbles) depicting one continuous concrete visual story for an academic computer-vision paper:
- Panel 1 (left): [CONCRETE EARLY REPEATED SCENE, e.g., a cute stylized bakery counter with a plain cream cake]
- Panel 2 (middle): [CONCRETE BRIEF TRANSIENT CUE IN THE SAME SETTING, e.g., a single bright red strawberry briefly placed on the cake]
- Panel 3 (right): [CONCRETE FINAL SCENE CHANGE IN THE SAME SETTING, e.g., a closed pastel-green pastry box covering the cake]
Visual Style: Soft, warm, clean flat editorial illustration with clear recognizable silhouettes even when cropped into tiny thumbnails; consistent camera angle, lighting, and pastel palette across all 3 panels; ZERO text, ZERO watermarks, ZERO borders between panels other than crisp thin spacing.
```

### Template B: Flat-Vector Academic Diagram Prompt (Concept Ideation Only)
```text
Create a clean, flat 2D publication-ready ICML/CVPR academic vector diagram on a pure solid white background (#FFFFFF), aspect ratio [16:9 wide 2-column OR 4:3 compact 1-column].

Locked Typography & Soft Light-Pastel Style:
- Crisp Arial / Helvetica sans-serif typography only; italicize mathematical variables (K, L, ℓ); upright bold for headers and numbers. Zero handwritten or decorative fonts.
- 3-Tier Soft Light-Pastel Palette (light pastel fills, medium crisp 1.2pt strokes, deep dark high-contrast text — NEVER pale text on pale fill, NEVER dark saturated blocks):
  - Frozen base / encoder: pale sky-blue fill (#D2E4F8), steel border (#547DA8), deep navy text (#1E2430), tiny snowflake icon.
  - Proposed Stage 1 / primary module: pale sage-mint fill (#E1F0EA / #C5E5D7), medium sage border (#3D8672), deep sage text (#1F5D4E).
  - Proposed Stage 2 / secondary module: pale lavender fill (#EAE3F6 / #D8CDF0), medium plum border (#6E599B), deep plum text (#4E3D73).
  - Complementary / secondary accent: pale peach-amber (#F7DFBD), ochre border (#C98736), deep amber text (#A8641E).
  - Pruned / evicted items: faded translucent tile with dashed rose border (#C85A6C) and small rose circle cross (×).

Exact Layout & Connections:
- Left column (~30%): Vertical backbone-agnostic model overview ([Encoder] → [Tokens] → [Decoder]).
- Dotted translucent pastel zoom cones originating DIRECTLY FROM the highlighted sub-box inside the left backbone to the corresponding right detail panel.
- Right top panel: [(1) Exact Stage 1 visual mechanism with 2–5 word labels + concrete frame example].
- Right bottom panel: [(2) Exact Stage 2 visual mechanism connected by downward arrow from Stage 1] + sleek 1-line bottom implementation strip.

Strict Negative Constraints:
- NO 3D boxes, NO drop shadows, NO glossy/rainbow gradients, NO neon glows, NO dark theme, NO clipart robots/brains, NO misspelled or gibberish text, NO walls of prose, NO crossing arrows, NO extra frame around the entire canvas.
```
