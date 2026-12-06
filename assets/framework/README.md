# 框架图素材 (`assets/framework/`)

存放用于 **Teaser 与方法架构图** 的可复用图标、参数化 TikZ/SVG 组件和 7 种非模式化架构骨架。所有组件均绑定 `../themes/mil_theme_base.tex` 与任意一套 `theme_*.tex`（一行换色），不再写死单一配色或单一框架模板。

## 7 种架构骨架预览（点击编号查看 `.tex` 源码）

| 骨架 | 适用机制 | 渲染预览 |
| :--- | :--- | :--- |
| [`T1_linear_pipeline`](./topologies/T1_linear_pipeline.tex) | 多阶段流水线、Prompt/检索增强、Agent 编排 | ![T1](./previews/T1_linear_pipeline.png) |
| [`T2_dual_branch_compare`](./topologies/T2_dual_branch_compare.tex) | 双分支对比、跨模态对齐、师生蒸馏 | ![T2](./previews/T2_dual_branch_compare.png) |
| [`T3_macro_micro_zoom`](./topologies/T3_macro_micro_zoom.tex) | 冻结主干插拔模块、精确子框放大锥 | ![T3](./previews/T3_macro_micro_zoom.png) |
| [`T4_streaming_state_loop`](./topologies/T4_streaming_state_loop.tex) | 流式视频/在线记忆、定长状态循环 + 只读问答 | ![T4](./previews/T4_streaming_state_loop.png) |
| [`T5_routing_pruning_tree`](./topologies/T5_routing_pruning_tree.tex) | MoE 路由、动态剪枝树、投机验证分支 | ![T5](./previews/T5_routing_pruning_tree.png) |
| [`T6_multiscale_pyramid`](./topologies/T6_multiscale_pyramid.tex) | 多尺度金字塔、编解码跳跃连接、3D/分割 | ![T6](./previews/T6_multiscale_pyramid.png) |
| [`T7_train_infer_lifecycle`](./topologies/T7_train_infer_lifecycle.tex) | 训练与推理分阶段对比（三联同样例追踪） | ![T7](./previews/T7_train_infer_lifecycle.png) |

## 其他子目录
- `icons/mil_icons.tex` & `icons/svg/`：10 个 TikZ 矢量图标宏 + 8 个可直接拖入 Illustrator / Figma / PPT 的 SVG 图标。
- `primitives/mil_primitives.tex` & `svg_defs_template.svg`：参数化结构图元（模块块、Token 序列条、KV-Cache 槽位格、Patch 掩码网格、注意力矩阵、底部系统标签条）。
- `topologies/catalog_topologies.md`：机制到骨架的选型与混搭建议表。

> 自己新增的常用框架模块请放入 `../custom/framework/` 并在 `../catalog.yaml` 登记（或直接对 Agent 说“把这个模块收进素材库”）。
