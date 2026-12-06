# 可视化分析素材 (`assets/visualization/`)

存放用于 **先导探针可视化、定性对比案例、行为分桶拆解、Prompt/公式解剖、注意力与特征分布分析** 的可复用模板，全部与 `../themes/` 五套淡彩主题自动同步。

## TikZ 可视化分析模板预览（点击编号查看 `.tex` 源码）

| 模板 | 适用场景 | 渲染预览 |
| :--- | :--- | :--- |
| [`V1_dual_query_probe`](./tikz/V1_dual_query_probe.tex) | 单帧双问题深度分档探针 + 层深度定量折线图 | ![V1](./previews/V1_dual_query_probe.png) |
| [`V2_qualitative_case_grid`](./tikz/V2_qualitative_case_grid.tex) | 2 组定性案例对比网格（Input \| Rival 1 \| Rival 2 \| Ours + ✓/×） | ![V2](./previews/V2_qualitative_case_grid.png) |
| [`V3_behavioral_partition`](./tikz/V3_behavioral_partition.tex) | 难度分桶淡彩环形图 + 困难样本挽救对比柱状图 | ![V3](./previews/V3_behavioral_partition.png) |
| [`V4_prompt_template_anatomy`](./tikz/V4_prompt_template_anatomy.tex) | 手术台式 Prompt / 输入公式解剖（暴露缺失槽位与注入载体） | ![V4](./previews/V4_prompt_template_anatomy.png) |

## Matplotlib 可视化脚本（图像叠加与嵌入分布）
- [`matplotlib/V5_attention_token_overlay.py`](./matplotlib/V5_attention_token_overlay.py)：真实图像/视频帧上的柔和注意力热图与 Patch 留存/剪枝虚线网格叠加。
- [`matplotlib/V6_embedding_tsne_clusters.py`](./matplotlib/V6_embedding_tsne_clusters.py)：淡彩 t-SNE / UMAP 聚类分布图（带质心菱形标记与直标圆角标签）。

> 自己新增的可视化分析模板请放入 `../custom/visualization/` 并在 `../catalog.yaml` 登记。
