# MIL Paper Figure Asset Library (`assets/`)

一套挂在 GitHub 上、按科研论文配图用途分类的**可复用 + 可参数化换肤 + 可持续沉淀**矢量素材库，配合 `mil-paper-diagram`、`mil-paper-chart` 和 `mil-paper-assets` 使用。

## 分类目录一览

| 目录 | 对应类别 | 收录内容 |
| :--- | :--- | :--- |
| [`themes/`](./themes/) | **全篇主题色板（5 套）** | `Arial` 字体锁 + 5 套三阶淡彩主题（TikZ `.tex` + Matplotlib `paper_plot_style.py` + LaTeX 表格行高亮同步），换一行即可全篇统一换肤 |
| [`framework/`](./framework/) | **框架图素材** | **14 种不同机制的架构骨架（`T1`–`T14`）** + **8 张精选视觉参考图（`references/`）** + 17 个 TikZ 矢量图标 + 8 个 SVG 图标 + 17 类参数化结构图元（含斜线/纯色模态 Token、轨迹链、叠层权重、破线标题框、微图等） |
| [`experiments/`](./experiments/) | **实验图素材** | 5 套 XeLaTeX PGFPlots 模板（`E1`–`E5`：缩放曲线、帕累托、堆叠延迟、增量柱、分组柱）+ 2 套 Matplotlib 脚本（`E6`–`E7`：CI 误差棒、雷达+热图） |
| [`visualization/`](./visualization/) | **可视化分析素材** | 4 套 TikZ 分析模板（`V1`–`V4`：双问题探针、定性对比网格、行为分桶图、Prompt 解剖盒）+ 2 套 Matplotlib 脚本（`V5`–`V6`：注意力/Patch 掩码叠加、t-SNE 聚类） |
| [`ai_prompts/`](./ai_prompts/) | **辅助底图 Prompt** | 仅用于生成干净无字的场景缩略图条（嵌入矢量框）或粗略构图发散 |
| [`custom/`](./custom/) | **用户自定义沉淀区** | 按 `framework/`、`experiments/`、`visualization/` 分好子文件夹，方便随时补充个人素材 |

## 快速预览任意素材

```bash
# 编译并生成 240 DPI 预览图（自动支持 pdftoppm / gs / macOS Swift PDFKit）
bash ../skills/mil-paper-assets/scripts/render_and_check.sh framework/topologies/T4_streaming_state_loop.tex
bash ../skills/mil-paper-assets/scripts/render_and_check.sh experiments/tikz/E2_pareto_frontier.tex
bash ../skills/mil-paper-assets/scripts/render_and_check.sh visualization/tikz/V1_dual_query_probe.tex
```

完整索引见 [`catalog.yaml`](./catalog.yaml)。
