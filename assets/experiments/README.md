# 实验图素材 (`assets/experiments/`)

存放用于 **定量实验结果与消融分析** 的可复现矢量图模板（XeLaTeX PGFPlots 与 Matplotlib）。所有模板共享 `../themes/` 中的 `Arial` 字体锁与 5 套三阶淡彩主题，改一行主题即可与框架图统一配色。

## PGFPlots 矢量模板预览（点击编号查看 `.tex` 源码）

| 模板 | 适用场景 | 渲染预览 |
| :--- | :--- | :--- |
| [`E1_scaling_curves`](./tikz/E1_scaling_curves.tex) | 预算/时长多曲线缩放（直标曲线、高对比强调区、差距箭头） | ![E1](./previews/E1_scaling_curves.png) |
| [`E2_pareto_frontier`](./tikz/E2_pareto_frontier.tex) | 速度–精度帕累托前沿（优势象限、演化虚线弧、防遮挡弯曲箭头） | ![E2](./previews/E2_pareto_frontier.png) |
| [`E3_stacked_latency_bar`](./tikz/E3_stacked_latency_bar.tex) | 分阶段延迟横向堆叠柱（基线参考线 + 防压线文字遮罩） | ![E3](./previews/E3_stacked_latency_bar.png) |
| [`E4_incremental_hbars`](./tikz/E4_incremental_hbars.tex) | 模块逐步叠加横向柱状图（去冗余标注、清爽单行标签） | ![E4](./previews/E4_incremental_hbars.png) |
| [`E5_grouped_regime_bars`](./tikz/E5_grouped_regime_bars.tex) | 多场景分组柱状图（含全量基线参考线） | ![E5](./previews/E5_grouped_regime_bars.png) |

## Matplotlib 矢量脚本（直接读 CSV/JSON 日志出 PDF）
- [`matplotlib/E6_grouped_bars_and_ci.py`](./matplotlib/E6_grouped_bars_and_ci.py)：带配对 bootstrap 95% 置信区间误差棒的分组柱状图。
- [`matplotlib/E7_radar_and_heatmap_grid.py`](./matplotlib/E7_radar_and_heatmap_grid.py)：多维度能力雷达图 + 2D 超参敏感性热图双联模板。

> 自己新增的实验图模板请放入 `../custom/experiments/` 并在 `../catalog.yaml` 登记。
