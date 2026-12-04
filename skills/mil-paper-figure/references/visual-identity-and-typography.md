# Visual Identity, Arial Typography Lock & 3-Tier Soft Pastel Color System

Every figure across a paper — Teaser, Framework, Pilot Study, Main Charts, and Ablation Table highlight — must look like it came from **one cohesive design system**, never a collage of mismatched styles.

---

## 1. Typography Standard (Verified From TwigVLM / TwigVLM++ Reference)

### Core Font Rule
- **Figure Interior Font (Diagrams, Labels, Axes, Tick Values, Bar Numbers)**: **`Arial`** (`ArialMT`, `Arial-BoldMT`, `Arial-ItalicMT`, `Arial-BoldItalicMT`).
  - Cross-platform fallback order: `["Arial", "Helvetica", "Liberation Sans", "Nimbus Sans", "DejaVu Sans"]`.
- **Mathematical Variables Inside Figures**: Use *italic* (`layer K`, `layer K+1`, `layer 1`, `D`, `L`, `\ell`, `B=4K`, `q_b`, `\kappa(j,m)`), contrasted cleanly against upright regular/bold prose labels and numbers (`77.0`, `96.0`, `97.7`, `FastV`, `TwigVLM`).
- **Subfigure / Figure Captions**:
  - When placed by LaTeX (`\caption`, `\subcaption`), inherit the conference body serif (`Times New Roman` / `Computer Modern`), matching `(a) TwigVLM` / `(b) TwigVLM++` beneath panels.
  - When panel headers are drawn *inside* a standalone multi-panel figure (e.g., `(a) RVS-Movie ...` above axes), use crisp **`Arial Bold`** uniformly across all panels in that paper.
- **Hard Bans**:
  - **NO playful / comic / handwritten fonts** (explicitly ban `Comic Sans MS`).
  - **NO serif body prose inside schematic boxes** (causes visual clutter at small print sizes).
  - **NO microscopic text**: At final printed width, keep primary titles `7.5–9pt`, axis/box labels `6.5–8pt`, ticks/sub-labels `5.8–7pt`, and compact tags `>= 5.0pt`.

### Quick Font Hierarchy Table (At Exact Final Printed Width)

| Element | Weight & Style | Size (TikZ / XeLaTeX) | Size (Matplotlib at exact `figsize`) |
| :--- | :--- | :--- | :--- |
| Panel / Section title | `Arial Bold` | `7.5–8.5 pt` | `9.0–9.5 pt` |
| Box main label / Axis label | `Arial Bold` or `Regular` | `6.4–7.4 pt` | `8.0–9.0 pt` |
| Curve label / Data value | `Arial Bold` (deep-tier color) | `5.8–6.8 pt` | `7.0–8.0 pt` |
| Axis tick / Sub-caption note | `Arial Regular` (`#556070`) | `5.6–6.8 pt` | `7.0–8.0 pt` |
| Compact chip / formula pill | `Arial Bold` + italic math | `4.8–5.8 pt` | `6.5–7.5 pt` |

---

## 2. The 3-Tier Soft Light-Pastel Palette System

**Core Aesthetic Rule:** Never mix an airy light-pastel framework diagram with heavy, dark-saturated charts — dark solid bars and bold primary lines look visually tiring and disconnected. Equally, never put pale colored text on a pale background.

Every color family strictly divides into **three luminance tiers**:
1. **Tier 1 — Light Pastel Fill / Zone (`L = 85–97%`)**: Background containers, bar interiors, scatter marker fills, soft zone shading, ablation table default row.
2. **Tier 2 — Crisp Medium Stroke / Line (`L = 45–62%`)**: Box borders, bar outlines, plot curves, callout arrows, dashed reference lines.
3. **Tier 3 — Deep High-Contrast Ink (`L = 22–38%`)**: ALL colored text, bold curve names, numeric callouts, and active badges — guaranteeing effortless legibility on white and pastel surfaces.

### Master Soft-Pastel Palette (Default Primary Accent: Botanical Sage Green)

| Semantic Role | Zone Tint (Bg) | Pastel Fill (Bars / Dots / Cards) | Medium Stroke / Line | Deep Text / Emphasis |
| :--- | :--- | :--- | :--- | :--- |
| **Ours / Primary Stage 1 (Botanical Sage)** | `#F4FAF7` (`s1Bg`) | `#C5E5D7` (`pGreenFill`) / `#E1F0EA` (`s1Header`) | `#3D8672` (`s1Mid`) / `#8CB9AB` (`s1Border`) | `#1F5D4E` (`s1Dark`) |
| **Secondary Stage 2 / Prefill (Soft Lavender)** | `#F7F5FB` (`s2Bg`) | `#D8CDF0` (`pPurpleFill`) / `#EAE3F6` (`pPurpleLight`) | `#6E599B` (`s2Mid`) / `#7A65A8` (`pPurpleLine`) | `#4E3D73` (`s2Dark`) |
| **Frozen Base / Encoder / Primary Rival (Pastel Sky Blue)** | `#F2F7FD` (`pBlueBg`) | `#D2E4F8` (`pBlueFill`) / `#DAEAF6` | `#547DA8` (`pBlueLine`) | `#355C85` (`pBlueDark`) |
| **Complementary Branch / Fast Variant / Cache (Pastel Peach-Amber)** | `#FDF3E4` (`dAmberBg`) | `#F7DFBD` (`pAmberFill`) | `#C98736` (`dAmberMid`) | `#A8641E` (`dAmber`) |
| **Pruned / Evicted / Naive Cliff / Warning (Pastel Blush-Rose)** | `#FCEEEF` (`dRoseBg`) | `#F6D2DA` (`pRoseFill`) | `#C85A6C` (`pRoseLine`) | `#A93B4E` (`dRose`) |
| **Secondary Neutral Baselines (Sand & Silver-Slate)** | — | `#EAE2D8` (`pSandFill`) / `#DFE5EE` (`pSlateFill`) | `#7F6F62` (`dCord`) / `#7A8396` (`dSlate`) | `#5E5247` / `#556070` |
| **Core Neutrals** | Canvas `#FFFFFF` | Chip `#EEF2F8` (`dChip`) | Spine `#C4CCD8` / Grid `#E8ECF1` | Ink `#1E2430` / Muted `#556070` |

### Paper-Wide Accent Lock Rule
- Pick **ONE** primary hue for `Ours` before drawing Figure 1 (default: **Botanical Sage Green**; optional swap to **Sky Blue**, **Soft Lavender**, or **Peach-Amber** if better suited to domain conventions) and lock that exact hue across:
  1. Figure 1 Teaser (`Ours` lane/bars),
  2. Framework Diagram (primary mechanism & highlights),
  3. Pilot Study & Main Result Plots (`Ours` curve/bars/Pareto dominance zone),
  4. LaTeX Ablation & Main Tables (`\definecolor{mildefault}{HTML}{E1F0EA}`).

---

## 3. Universal Flat-Vector Visual Grammar & Iconography

1. **Flat 2D Precision**: Pure white canvas (`#FFFFFF`), consistent subtle rounded corners (`1.0–2.5pt` in TikZ / `4–6px` in SVG), uniform crisp borders (`0.45–0.75pt` in TikZ / `1.0–1.2pt` in SVG). **Zero** 3D bevels, heavy drop shadows, glossy/rainbow gradients, glowing neon effects, or decorative background textures.
2. **Standard Scientific Icons** (crisp minimal vector glyphs only):
   - **Frozen weights**: clean pale-blue snowflake icon (or concise `Frozen weights` footer tag).
   - **Learnable weights**: clean minimal orange/red flame icon.
   - **Kept / Verified / Correct**: solid deep-sage circle with crisp white checkmark (`✓`).
   - **Pruned / Evicted / Wrong**: solid rose circle with crisp white cross (`×`) + faded translucent tile (`opacity=0.40`) inside a rose dashed border.
   - **Forward data flow**: solid crisp arrow (`->`, `Stealth` / `stealth`, `0.55–0.75pt`).
   - **Weight copy / attention guidance / progression**: densely dashed arrow (`densely dashed`).
   - **Macro-to-micro detail expansion**: translucent pastel trapezoid cone bordered by `densely dotted` color-matched lines.
3. **Grayscale & Print Safety**: Never differentiate two curves by hue alone — always pair hue with **distinct line style** (`solid` thicker `1.7pt` for Ours, `densely dashed`, `densely dotted`, `dashdotted` for baselines) and/or direct inline labels.

---

## 4. Standard Conference Column Widths (Design at Exact 1:1 Scale)

Design every figure directly at its final LaTeX column width so font sizes never distort when included via `\includegraphics[width=\linewidth]{...}`:

| Venue | Single-Column (`\columnwidth`) | Full Two-Column (`\textwidth`) |
| :--- | :--- | :--- |
| **ICML** | `3.25 in` (`82.5 mm`, use `84 mm` canvas) | `6.75 in` (`171.5 mm`, use `176–178 mm` canvas) |
| **CVPR / ICCV / ECCV** | `3.25 in` (`82.5 mm`) | `6.875 in` (`174.6 mm`) |
| **NeurIPS / ICLR** | *(single-column template: `5.5 in` = `139.7 mm` full width; half-width `2.65 in`)* | `5.5 in` (`139.7 mm`) |
