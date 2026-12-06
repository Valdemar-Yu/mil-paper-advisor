# Data Chart, Pilot Study & Visual Analysis Craft Guide

Every quantitative plot and visual-analysis panel combines **minimalist modern ML clarity** (small crisp markers, subtle spines, direct inline labels, airy whitespace) with our **Arial typography lock** and **paper-synced 3-tier soft pastel theme**.

---

## 1. Core Quantitative Chart Principles

1. **Crisp Small Pastel Markers (Never Giant Blobs)**:
   - PGFPlots: `mark size=1.6–1.7pt` on dense 24–32 point layer sweeps; `2.1–2.5pt` on sparse 4–8 point Pareto/scaling plots.
   - Matplotlib: `ms=4.5–5.5`, `markerfacecolor=c["fill"]`, `markeredgecolor=c["text"]`, `markeredgewidth=0.8`.
2. **Tight, Honest Axis Bounds**:
   - Do not compress a `45%–62%` comparison onto `0–100%`, and do not exaggerate tiny noise. Pick clean rounded bounds slightly beyond data extremes, and always include units + sample/protocol context (`ms / video-s, ↓ faster`, `%, N=1,465`).
3. **Direct Inline Labels Over Boxed Legends**:
   - For `≤ 5` curves, delete the legend box and place bold Tier-3 colored labels directly beside each curve in open whitespace.
   - Delete duplicate per-subplot legends when panels share series.
   - For multi-segment stacked bars, use a tiny borderless inline chip key (`■ Stage A  ■ Stage B  ■ Stage C`) floated cleanly above the bars.
4. **Curved Callouts & Lifted Zone Tags on Scatter / Pareto Plots**:
   - Never cram text directly onto clustered dots or draw crossing straight lines.
   - Route graceful curved arrows (`to[bend left=18]` / `arc3,rad=0.22`) onto the dot's outer rim from well-separated open quadrants.
   - Lift soft zone labels (`Beats SWA`, `Dominates all`, `2K > 8K`) high into the corner of the background pastel zone (`pgfonlayer{bg}` / `zorder=0`) so they never look like point labels.
5. **Ruthless Decluttering**:
   - No double-reporting raw values AND parenthetical deltas on every simple ascending horizontal bar unless delta is the sole point.
   - No cluttered two-line y-axis names when concise single-line names are self-explanatory.
   - Prefer symmetric real multi-point curves over mixing a full curve with a flat reference line when multi-point baseline data exist.
   - Protect text crossing dashed reference lines with tiny background fill masks (`fill=mPriBg, inner sep=1pt`) when needed.
6. **Subtle Spines & Grayscale Safety**:
   - Drop top & right spines; use thin `#C4CCD8` (`0.6pt`) spines and faint `#E8ECF1` (`0.45pt`) major gridlines.
   - Always pair color hue with distinct line styles (`solid` thicker `1.7pt` for Ours, `densely dashed`, `densely dotted`, `dashdotted` for baselines) so grayscale printing stays legible.

---

## 2. Visual Analysis & Qualitative Figure Principles (`assets/visualization/`)

1. **Contrastive Dual-Query / Layer-Depth Probes (`V1`)**:
   - Use **ONE real keyframe** + **TWO maximally distinct queries (`Q1` vs `Q2`)** across 2–3 depth tiers (`Shallow | Middle (Ours) | Deep`), paired beside a quantitative depth sweep curve. Every overlay must include a 2–4 word bottom diagnostic verdict (`Prompt-blind`, `Query-grounded`, `Sink drift`).
2. **Qualitative Failure/Rescue Case Grids (`V2`)**:
   - Organize cleanly as `Input + Prompt | Rival 1 | Rival 2 | Ours` for 2 representative cases; highlight exact kept tokens/regions and put explicit `✗` / `✓` badges beside predicted outputs.
3. **Behavioral Partition Pairs (`V3`)**:
   - Pair a 3-slice soft-pastel pie chart (direct rounded-pill `%` labels on slices, zero legend box) with a grouped rescue bar chart showing gains concentrate on genuinely hard cases.
4. **Attention / Patch-Mask Overlays (`V5`) & Feature Embeddings (`V6`)**:
   - When plotting real images with attention or patch-pruning overlays in Matplotlib, keep kept patches sharp/crisp and fade pruned patches (`alpha=0.35–0.45`) with subtle dashed rose borders; use perceptually calm colormaps or synced pastel tints rather than harsh rainbow `jet`.
   - For t-SNE/UMAP clusters (`V6`), use semi-transparent pastel dots (`alpha=0.72, s=14`) with deep-tier centroid markers and direct cluster labels — no noisy 15-entry side legends.

---

## 3. Exact 1:1 `figsize` Presets (Matplotlib)

- Single-column (`3.25 in` wide): `figsize=(3.25, 2.2)` (curves/scatter) or `figsize=(3.25, 1.85)` (compact horizontal bars).
- Two-column dual panel (`6.75 in` wide): `figsize=(6.75, 2.35)` with `wspace=0.28–0.35`.
- Two-column dense analysis / 2×2 grid: `figsize=(6.75, 4.2)`.
- Never design at giant `figsize=(14, 8)` and shrink in LaTeX — always render at exact final print width so `Arial` point sizes stay consistent across the entire paper.
