# Data Chart, Pareto, Scaling & Hybrid Pilot Study Craft

Every quantitative figure must combine **modern visual restraint** (inspired by clean minimalist ML plots: crisp small markers, subtle light gridlines, direct inline labels, airy whitespace) with our **paper-wide soft light-pastel palette** and **`Arial` typography**.

---

## 1. Core Data-Chart Principles (Learned From Real Iteration Feedback)

1. **Crisp Small Markers — Never Giant Blobs**:
   - Keep circular data dots restrained: `mark size=1.8–2.5pt` in PGFPlots (`1.6–1.7pt` on dense 28-layer curves; `2.1–2.7pt` on sparse 4–8 point Pareto/scaling plots) or `ms=4.5–5.5` in Matplotlib.
   - Style markers with **light pastel fill + darker crisp rim** (`fill=pGreenFill, draw=s1Dark, line width=0.72pt`) so they feel airy yet sharp, matching the framework diagram!
2. **Tight, Honest Axis Bounds That Show Real Gaps**:
   - Do NOT squash a 45%–62% comparison onto a `0–100%` y-axis where curves collapse into an unreadable ribbon.
   - Choose clean, natural tick bounds slightly wider than the data span (`ymin=44.5, ymax=58.8` with ticks every `3` or `5` units) so meaningful margins read effortlessly without exaggerating noise.
   - Always include **units and sample size/protocol** cleanly in axis labels (`Idle-A800 ingestion latency (ms / video-s, ↓ faster)`, `RVS-Ego accuracy (%, 1,465 Q)`).
3. **Direct Inline Labels Over Bulky Legend Boxes**:
   - Whenever a line plot has `≤ 5` curves, **delete the boxed legend** and place bold colored curve labels directly beside each curve in open whitespace (using Tier-3 deep-tier ink matching the curve hue).
   - Delete redundant per-subplot legends when subpanels share the same series or direct labels already identify every line.
   - Only use a compact, **borderless inline chip key** (e.g., `■ ViT  ■ Prefill  ■ Cache` floated high in empty top-right space) for multi-segment stacked bars, ensuring wide clearance from bar numbers.
4. **Curved Callout Arrows & Lifted Zone Tags on Scatter / Pareto Plots**:
   - When multiple variants cluster near the Pareto frontier, **never cram raw text right on top of points** or use awkward crossing straight lines.
   - Use **graceful curved callout arrows** (`to[bend left=18]` / `to[bend right=24]`) in matching medium/deep color pointing cleanly onto the dot's outer rim from well-separated open quadrants.
   - Use **short, clean point names** (`Fast` instead of long redundant strings like `Dionysius-Fast (L7)` when the caption/text defines it).
   - Lift soft zone labels (`Beats SWA`, `Dominates all`, `2K > 8K HERMES & SWA`) **high into the top corner** of the tinted pastel zone so they can never be mistaken for a data point's label!
5. **Ruthless Decluttering (Less Ink, Higher Signal)**:
   - **No double-reporting on simple horizontal bars**: If horizontal bars already show ascending raw accuracy (`55.8% → 58.5% → 58.7% → 60.7% → 61.9%`), do NOT crowd extra `(+2.94*)` / `(+1.98*)` parenthetical deltas beside every number unless a specific delta is the sole focus.
   - **No noisy micro-subtitles under y-axis model names** unless every row genuinely requires an operational contrast (when plain names `SWA`, `HERMES`, `+ Log-Time Allocation`, `+ Joint KV Selection`, `+ 50% Comp. Prune` are self-explanatory, keep them single-line and crisp!).
   - **Prefer symmetric real curves over mixed curve + flat line**: When evaluating budget/horizon scaling (`2K, 4K, 6K, 8K`), plot the real multi-point curve for every primary baseline (e.g., `Dionysius`, `HERMES`, `SWA`) rather than reducing a key baseline to a single horizontal reference line if multi-point measurements exist.
   - **Zero collisions**: No label may touch a data dot, curve segment, vertical dashed divider, axis spine, or another number. Check the rendered PNG pixel-by-pixel!
6. **Subtle Spines & Airy Gridlines**:
   - Remove top and right spines (`axis lines*=left` in PGFPlots; `spines['top/right'].set_visible(False)` in Matplotlib).
   - Use thin light-gray spines (`#C4CCD8`, `0.6pt`) and faint major gridlines (`#E8ECF1`, `0.45pt`); never dark black boxes or heavy gray plot backgrounds.
   - Highlight key regimes (e.g., `Beyond 22s SWA window`, `Dominates all`, `2K budget`, `Middle layer sweet spot`) with **borderless soft pastel zone tints** (`s1Bg` `#F4FAF7` or `dRoseBg` `#FCEEEF`) drawn on the background layer (`pgfonlayer{bg}` / `zorder=0`).

---

## 2. Five Signature Quantitative Figure Layouts

### Layout C1: Dual-Panel Diagnostic Study (Delay/Forgetting Curve + Stage Latency Breakdown)
- **Panel (a) Left**: Multi-curve accuracy across a stress axis (`0s, 32s, 64s, 128s, 256s`), vertical dashed cliff divider (`22s SWA window`), soft mint shading (`s1Bg`) to the right, direct inline colored curve labels, and one crisp double-headed vertical gap arrow (`+11.6*`) at the farthest x-tick.
- **Panel (b) Right**: Horizontal stacked bar chart (`xbar stacked`) decomposing wall-clock latency into pastel segments (`ViT` pastel sky blue + `Prefill` pastel lavender + `Cache` pastel peach-amber, each with thin darker outline), vertical dashed baseline line (`SWA 45.6`), soft mint background band (`s1Bg`) behind our rows, direct right-end totals (`37.7 (1.21×)`), and tiny inline chip key cleanly above the bars.

### Layout C2: Hybrid Qualitative + Quantitative Pilot Study (TwigVLM Fig. 2 / Anchor-Layer Style)
*Ideal for proving representation selectivity, layer choice, or attention grounding.*
- **Left Half (~55% width)**:
  - Far left: 1 concrete real keyframe + metadata tag + two stacked query cards (`Q1` vs. `Q2` asking about maximally distinct spatial targets).
  - Right of keyframe: 2 or 3 vertical dashed pastel tier cards (`Shallow ℓ=0` pastel blue | `Middle ℓ=14 (Ours)` pastel sage | `Deep ℓ=26` pastel rose), each stacking Q1 overlay on top and Q2 overlay below, with 1 concise bottom diagnostic metric (`Prompt-blind`, `Query-grounded`, `Sink drift`).
- **Right Half (~45% width)**:
  - Clean 1- or 2-axis layer/depth sweep curve (`0..27`) with small pastel markers (`1.5–1.65pt`), enlarged highlight dot at the peak (`ℓ=14`), soft borderless vertical background zones (`s1Bg` middle sweet spot vs. `dRoseBg` deep drift zone), and 2 crisp short callouts (`#1 peak: 58.4%`, `40× spike`).

### Layout C3: Dual-Panel Speed–Accuracy Pareto Frontier
- Two side-by-side scatter plots (e.g., two primary benchmarks) with inverted-better x-axis (`latency ms/s, ↓ faster`) and higher-better y-axis (`accuracy %`).
- Soft pastel dominance quadrant (`s1Bg` bounded by dashed sage lines at the strongest baseline's latency & accuracy), lifted italic corner tag (`Beats SWA` / `Dominates all`).
- One curved dashed progression trajectory arrow (`w/o prune → Ours`) showing the exact shift "up and left", plus short labels connected via graceful curved colored callouts to clustered dots.

### Layout C4: Incremental Mechanism Bars + Budget Scaling Curve Pair
- **Panel (a) Left**: Clean single-line horizontal pastel bars stepping up from baselines (`SWA`, `HERMES`) through incremental mechanisms (`+ Log-Time`, `+ Joint KV`, `+ 50% Comp. Prune`), with crisp rounded corners (`1.2pt`), darker pastel borders, and bold right-end raw `%` values only.
- **Panel (b) Right**: Symmetric multi-point budget curves (`2K, 4K, 6K, 8K`) with subtle vertical highlight on the tightest regime (`2K`), thin horizontal parity dashed line showing `2K Ours > 8K Baselines`, clean value labels alternating above/below points with zero overlap, and one right-side vertical gap arrow (`+3.8*`).

### Layout C5: Behavioral Partition Pair (Pie + Paired Bar) OR Dual-Annotated Speed Bars
- **Behavioral Partition (1-column)**: `(a)` 3-slice soft-pastel pie chart with direct rounded-pill `%` labels on slices (zero legend box) + `(b)` 3-group paired pastel bar chart (`Base` vs. `Ours`) highlighting the hardest rescued bucket.
- **Short-vs-Long Regime Bars (1-column)**: Two compact grouped bar panels with shared horizontal dotted base-model line, direct stacked annotations (`black absolute value` over `deep-rose relative %`), and a single shared borderless legend cleanly centered underneath.

---

## 3. Correctness Guardrails for Quantitative Plots (Always Bind)

- **Excluded or abnormal rows never silently enter aggregates** — drop them or mark them visually distinct (open/hatched marker + explicit caption note).
- **Never plot incomparable protocols as visual peers** — mismatched GPUs, judges, or sampling rates must be separated into distinct panels or explicitly annotated.
- **Test every panel title and caption claim against EVERY plotted point** — if one regime ties instead of winning, qualify the title accurately (never overclaim on a figure!).
- **State `N` and fixed controls** in the axis label or caption (`1,465 Q`, `4K KV`, `Qwen2.5-VL-7B`, `A800`).
