---
name: mil-paper-assets
description: >-
  Shared scientific paper figure asset library browser, previewer, theme customizer, and
  collector ("科研绘图素材库管理") for the `mil-paper-advisor` suite. Organizes reusable,
  theme-parameterized TikZ, SVG, and Matplotlib assets on GitHub across `framework/`
  (框架图), `experiments/` (实验图), `visualization/` (可视化分析), `themes/` (多套淡彩主题),
  and `custom/` (用户个人沉淀区), plus high-DPI PDF-to-PNG preview rendering (`render_and_check.sh`).
  触发词：素材库、查看素材、添加素材、保存素材、沉淀模块、图标库、配色主题、换配色、
  框架图素材、实验图素材、可视化素材、预览模板、asset library、figure assets。
---

# MIL Paper Assets (Shared Scientific Figure Asset Library Manager)

You manage the shared, GitHub-hosted scientific paper asset library at `./assets/` (symlinked directly to `mil-paper-advisor/assets/`), serving both **`mil-paper-diagram`** and **`mil-paper-chart`** and growing continuously as the author adds new favorite blocks and visual styles.

---

## Library Layout (Organized by Paper Figure Role)

```text
assets/
├── catalog.yaml               # Machine-readable index of every theme, icon, primitive, topology & template
├── themes/                    # 5 synced 3-tier soft pastel themes (TikZ + Matplotlib + LaTeX table highlight)
├── framework/                 # 框架图素材: icons/ (TikZ + SVG), primitives/ (TikZ + SVG defs), topologies/ (T1–T7)
├── experiments/               # 实验图素材: tikz/ (E1–E5 PGFPlots) + matplotlib/ (E6–E7 Python)
├── visualization/             # 可视化分析素材: tikz/ (V1–V4) + matplotlib/ (V5–V6 overlays & embeddings)
├── ai_prompts/                # Clean visual-strip / rough-ideation AI prompts
└── custom/                    # 用户个人沉淀区: framework/, experiments/, visualization/
```

---

## Four Core Workflows

### 1. Browse & Recommend Assets
- Read `./assets/catalog.yaml` first to list available topologies, icons, primitives, themes, quantitative templates, visual-analysis templates, and user custom entries by category or tag.
- Recommend exact file paths and explain how components can be combined or adapted to the user's paper (never force a verbatim copy).

### 2. Render & Visually Preview Any Asset
- Run `bash ./scripts/render_and_check.sh <path/to/asset.tex|asset.pdf>` (or run the Python asset script to emit a `.pdf` and rasterize it) to generate a high-DPI PNG preview, then open it via `read_file` so the user can see the exact rendered style.

### 3. Harvest / Add a New User Asset (Growing the Library)
When the user says *"把这个模块/图标/图表收进素材库"* or drops a new file into `assets/custom/`:
1. **Confirm Category & Name**: Ask (or confirm) which subfolder fits (`custom/framework/`, `custom/experiments/`, or `custom/visualization/`) and give it a clear lowercase ID (e.g., `C_kv_waterfill_card`).
2. **Generalize & Parameterize**:
   - Strip paper-specific method names, datasets, and hardcoded numbers (replace with clean placeholders).
   - Replace hardcoded HEX colors with the standard semantic theme tokens (`mPri*`, `mSec*`, `mBase*`, `mWarm*`, `mAlert*`, `mInk`, `mMuted`) so the new asset automatically works with ALL 5 themes!
   - Preserve `Arial` typography and clean standalone compilability.
3. **Register & Verify**:
   - Add an entry to `./assets/catalog.yaml` (`id`, `category`, `path`, `backend`, `tags`, `summary`).
   - Compile/run once via `./scripts/render_and_check.sh` and inspect the PNG to verify it builds cleanly with zero errors.

### 4. Create or Customize a Paper Palette Theme
- All 5 built-in themes in `./assets/themes/` (`sage`, `slate_blue`, `terracotta`, `lavender_teal`, `monochrome_accent`) export the exact same semantic color names for TikZ, Matplotlib (`paper_plot_style.py`), and LaTeX `\rowcolor{mildefault}`.
- To add a new theme requested by the user, enforce the **3-tier contrast rule** (Light Pastel Fill `L=85–97%` + Medium Stroke `L=45–62%` + Deep High-Contrast Text `L=22–38%`), add both `theme_<name>.tex` and its entry in `paper_plot_style.py`, and register it in `catalog.yaml`.
