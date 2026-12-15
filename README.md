# MIL Paper Advisor (v2 Modular Suite + Categorized Figure Asset Library)

A **human-in-the-loop, modular 6-skill Agent Suite + GitHub-hosted Figure Asset Library** for top-tier AI/CV/ML papers (CVPR, ICCV, ECCV, ICML, NeurIPS, ICLR, AAAI) — compatible with **Antigravity**, **Claude Code**, and **Codex**.

## Core Philosophy (v2 Upgrade)

1. **Advisor First — Never Auto-Rewriting Unasked**: The writing skills (`story`, `exp`, `review`) act strictly as a candid advisor: they diagnose issues, suggest concrete directions & trade-offs, and proactively ask about ambiguous claims/details. Full paragraph rewrites happen **only** when you pick a direction or ask to draft.
2. **Human-in-the-Loop, Design-Spec-First Diagrams — Never Cookie-Cutter or Text-Bloated**: Framework diagrams (`mil-paper-diagram`) act strictly as clean visual pipeline scaffolds driven by a stripped-down Design Spec (isolated from experiment results, hyperparameters, code specifics, and math derivations, with zero explanatory mini-sentences), while quantitative plots (`mil-paper-chart`) bind tightly to verified logs. Before coding, both skills match your spec to **14+ combinable topologies** / curated visual references and **5 synced 3-tier pastel themes**, propose concrete visual choices for approval, and inspect rendered high-DPI pixels.
3. **GitHub-Hosted, Extensible Asset Library (`assets/`)**: Organized into `framework/` (框架图), `experiments/` (实验图), `visualization/` (可视化分析), `themes/` (5 套淡彩主题), and `custom/` (用户个人沉淀区), with one-line theme switching and automatic registration in `assets/catalog.yaml`.

---

## The 6 Modular Skills

| Group | Skill | Core Role | Default Behavior |
| :--- | :--- | :--- | :--- |
| **Writing Advisors** | [`mil-paper-story`](./skills/mil-paper-story/SKILL.md) | 故事与结构顾问 | 5-Question Story Gate, Paper-Adaptive section routing, diagnostic probes, minimal-frontier asking & optional `PAPER-STATE.md` multi-session anchor |
| | [`mil-paper-exp`](./skills/mil-paper-exp/SKILL.md) | 实验与消融顾问 | Fairness audits, aligned `2×2`/`2×3` ablation design, honest tie/trade-off handling, Figure-vs-Table allocation & Figure Briefs |
| | [`mil-paper-review`](./skills/mil-paper-review/SKILL.md) | 文本修改建议与审稿顾问 | Two-axis diagnosis (Scientific Fidelity → Argument/Rhythm), connector-removal bridge audit, function-first protection (**no unsolicited full rewrite**), plus `scripts/tex_lint.py` (`--style-audit` & post-edit fidelity `compare`) |
| **Figure Co-Design** | [`mil-paper-diagram`](./skills/mil-paper-diagram/SKILL.md) | 框架图与 Teaser 共创 | Design-spec-first pipeline schematics (isolated from experiments/hyperparams/derivations, zero prose clutter); matches `T1`–`T14` + `references/` and confirms details before coding |
| | [`mil-paper-chart`](./skills/mil-paper-chart/SKILL.md) | 实验图与可视化分析共创 | Confirms chart archetype, axes, callouts & theme before coding PGFPlots/Matplotlib PDFs from `assets/experiments/` & `assets/visualization/` |
| **Asset Library** | [`mil-paper-assets`](./skills/mil-paper-assets/SKILL.md) | 科研绘图素材库管理 | Browse `catalog.yaml`, render 240-DPI PNG previews, customize themes, and harvest new personal components into `assets/custom/` |

---

## Repository Structure

```text
mil-paper-advisor/
├── README.md
├── LICENSE
├── install.sh                                       # Safe idempotent symlink installer (auto-cleans v1 links)
├── assets/                                          # GitHub-hosted categorized figure asset library
│   ├── README.md
│   ├── catalog.yaml                                 # Machine-readable asset index
│   ├── themes/                                      # Arial lock + 5 synced 3-tier soft pastel themes (TikZ + Matplotlib)
│   ├── framework/                                   # 框架图素材: icons/ (TikZ+SVG), primitives/, topologies/ (T1–T14), references/ (ref_01–ref_08)
│   ├── experiments/                                 # 实验图素材: tikz/ (E1–E5) + matplotlib/ (E6–E7)
│   ├── visualization/                               # 可视化分析素材: tikz/ (V1–V4) + matplotlib/ (V5–V6)
│   ├── ai_prompts/                                  # Text-free illustrative scene strip & ideation prompts
│   └── custom/                                      # 用户自定义沉淀区: framework/, experiments/, visualization/
└── skills/
    ├── mil-paper-story/
    ├── mil-paper-exp/
    ├── mil-paper-review/                            # Includes zero-dep scripts/tex_lint.py (--style-audit & compare gate)
    ├── mil-paper-diagram/
    ├── mil-paper-chart/
    └── mil-paper-assets/                            # Links ../../assets + includes render_and_check.sh
```

---

## Install

```bash
git clone https://github.com/Valdemar-Yu/mil-paper-advisor.git ~/mil-paper-advisor
cd ~/mil-paper-advisor

# Install all 6 modular skills to Antigravity, Claude Code, and Codex (default)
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

- **Story & Structure Advice (`mil-paper-story`)**
  ```text
  用 mil-paper-story 诊断这篇论文的立意和章节顺序，给我 2 个结构方案并把需要我确认的模糊点列出来。
  ```
- **Paragraph Critique Without Auto-Rewriting (`mil-paper-review`)**
  ```text
  用 mil-paper-review 帮我看看这段 Introduction：指出逻辑跳步和过度包装的地方，告诉我建议怎么改（先别直接重写整段）。
  ```
- **Human-in-the-Loop Framework Co-Design (`mil-paper-diagram`)**
  ```text
  用 mil-paper-diagram 按这份框架设计稿画主框架图（不带实验数据和公式推导）：先结合素材库推荐骨架、配色和排版选项，我确认后再写 TikZ 编译预览。
  ```
- **Experiment Chart & Visual Analysis (`mil-paper-chart`)**
  ```text
  用 mil-paper-chart 帮我设计这组帕累托和注意力分析图：先确认图表形态、坐标范围和标注细节，再出矢量 PDF 并渲染自检。
  ```
- **Growing Your Asset Library (`mil-paper-assets`)**
  ```text
  用 mil-paper-assets 把刚才图里新画的 KV 槽位模块去掉论文专属名字、改成通用主题色，存进 assets/custom/framework/ 并更新索引。
  ```

---

## License

MIT. See [LICENSE](LICENSE).
