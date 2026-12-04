# MIL Paper Advisor (`mil-paper-writing` + `mil-paper-drawing`)

A paired two-skill Agent Suite for top-tier AI/CV/ML papers (CVPR, ICCV, ECCV, ICML, NeurIPS, ICLR, AAAI) — compatible with **Antigravity**, **Claude Code**, and **Codex**:

1. **`mil-paper-writing`** — Story architecture, Paper-Adaptive structural routing, Level-2 subsection baton chains, pragmatic English/LaTeX polishing (neither defensive nor over-packaged), fairness-hardened experimental & consolidated ablation design, and pre-submission audits.
2. **`mil-paper-drawing`** — Scientific paper figure studio with locked **`Arial`** typography (verified against TwigVLM/TwigVLM++), a paper-wide **3-tier soft light-pastel palette**, macro-to-micro zoom-cone architecture layouts, decluttered pastel data charts with curved callouts, reproducible **XeLaTeX TikZ/PGFPlots** & **Matplotlib** vector PDF templates, structured AI visual-asset prompts, and a mandatory **render-then-verify** visual QA loop.

---

## How the Two Skills Work Together

```text
  [mil-paper-writing]                                    [mil-paper-drawing]
  ──────────────────                                    ───────────────────
  1. Unified 5-Question Story Gate                      1. Lock Arial font + 3-tier soft pastel palette
  2. Paper-Adaptive Structural Router                      (synced with writing's LaTeX table highlight)
     (Pre-Study vs. Anatomy vs. Hybrid;                 2. Pick best backend per figure:
      Main->Ablation vs. Ablation->Main)                   • XeLaTeX TikZ/PGFPlots (primary vector PDF)
  3. Pragmatic Prose & Aligned Ablations                   • Matplotlib Vector PDF (CSV/JSON/heatmaps)
  4. Output Structured Figure Briefs ──── handoff ────►    • Editable SVG / AI visual-asset strips
                                                        3. Compile -> Rasterize PNG -> 10-Point Visual QA
```

### Why One Unified Writing School (Instead of Two Split Factions)
Earlier versions of `mil-paper-advisor` split writing guidance into separate "Prophet" vs. "TwigVLM" templates. Now `mil-paper-writing` fuses both into **one unified causal methodology** (`Arena & Tension → Diagnostic Anchor → Mechanistic Abstraction → Minimal Unified Design → Hypothesis Closure`) with a **Paper-Adaptive Structural Router** that recommends the right section order, probe type, and experiment rhythm based on each paper's actual contribution and where reviewers will push back first.

---

## Repository Structure

```text
mil-paper-advisor/
├── README.md
├── LICENSE
├── install.sh                                       # Safe idempotent symlink installer
└── skills/
    ├── mil-paper-writing/                            # Skill 1: Story, Prose, Experiments & Tables
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/
    │       ├── unified-story-engine.md              # Unified spine + Paper-Adaptive Router + probe archetypes
    │       ├── writing-style-and-polish.md          # Pragmatic prose, anti-defensive + anti-overpackaging, LaTeX style
    │       ├── experiment-and-ablation.md           # Fairness controls, aligned 2x2/2x3 ablation rules
    │       └── figure-handoff-contract.md           # Figure Brief handoff + synchronized booktabs tables
    └── mil-paper-drawing/                           # Skill 2: Diagrams, Data Charts & Visual QA
        ├── SKILL.md
        ├── agents/openai.yaml
        └── references/
            ├── visual-identity-and-typography.md    # Arial lock, 3-tier soft pastel palette, iconography
            ├── framework-and-teaser-blueprints.md   # Macro-to-micro zoom-cone architecture & teaser lanes
            ├── data-chart-and-pilot-craft.md        # Small pastel dots, curved callouts, decluttering, hybrid pilots
            ├── tikz-pgfplots-templates.md           # Shared XeLaTeX Arial + pastel common_preamble.tex & build_all.sh
            └── matplotlib-and-ai-prompts.md         # Vector PDF Matplotlib module, SVG spec, AI asset prompts
        └── scripts/
            └── render_and_check.sh                  # Compile .tex / rasterize .pdf -> .png for visual inspection
```

---

## Install

Clone the repository and run `./install.sh` to mount both skills cleanly via symlinks:

```bash
git clone https://github.com/Valdemar-Yu/mil-paper-advisor.git ~/mil-paper-advisor
cd ~/mil-paper-advisor

# Install both skills to Antigravity, Claude Code, and Codex (default)
./install.sh

# Or target a single tool
./install.sh --agy      # ~/.gemini/config/skills/
./install.sh --claude   # ~/.claude/skills/
./install.sh --codex    # ~/.codex/skills/

# Cleanly remove symlinks managed by this repo
./install.sh --uninstall
```

---

## Usage Examples

- **Adaptive Story & Subsection Restructuring (`mil-paper-writing`)**
  ```text
  用 mil-paper-writing 诊断这篇论文的 story，根据论文类型推荐最合适的章节顺序和实验节奏，梳理二级标题因果链，并把组件收敛到 2–3 个清晰命名。
  ```
- **Pragmatic Polishing & Aligned Ablations (`mil-paper-writing`)**
  ```text
  用 mil-paper-writing 精简润色 Abstract 和 Introduction（去防御腔也去过度包装），把零散消融整理成一张字体和行数对齐的 2×3 合并消融表，再输出各图的 Figure Brief。
  ```
- **Unified Pastel Vector Figures (`mil-paper-drawing`)**
  ```text
  用 mil-paper-drawing 按 Figure Brief 生成统一 Arial 字体 + 浅色系三层配色的 TikZ/PGFPlots 源码（含共享 common_preamble.tex），编译并渲染 PNG 自查无遮挡后给我预览。
  ```
- **Polishing Existing Charts (`mil-paper-drawing`)**
  ```text
  用 mil-paper-drawing 优化这组 Pareto 散点图和预算曲线：缩小数据点、用弯曲箭头清晰指向簇内各点、去掉冗余图例和重复涨跌幅标注，并把颜色统一到框架图的浅绿/浅紫/浅蓝色系。
  ```

---

## License

MIT. See [LICENSE](LICENSE).
