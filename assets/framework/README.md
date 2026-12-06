# 框架图素材 (`assets/framework/`)

存放用于 **Teaser 与方法架构图** 的可复用矢量图标、参数化 TikZ/SVG 图元、**14 种非模式化架构骨架（`T1`–`T14`）**，以及精选的 **[顶会风格视觉参考库 (`references/`)](./references/README.md)**。所有 TikZ 素材均绑定 `../themes/mil_theme_base.tex` 与任意一套 `theme_*.tex`（一行换色）。

## 14 种架构骨架预览（点击编号查看 `.tex` 源码）

| 骨架 | 适用机制 | 渲染预览 |
| :--- | :--- | :--- |
| [`T1_linear_pipeline`](./topologies/T1_linear_pipeline.tex) | 多阶段流水线、Prompt/检索增强、顺序编排 | ![T1](./previews/T1_linear_pipeline.png) |
| [`T2_dual_branch_compare`](./topologies/T2_dual_branch_compare.tex) | 双分支对比、跨模态对齐、师生蒸馏 | ![T2](./previews/T2_dual_branch_compare.png) |
| [`T3_macro_micro_zoom`](./topologies/T3_macro_micro_zoom.tex) | 冻结主干插拔模块、精确子框放大锥 | ![T3](./previews/T3_macro_micro_zoom.png) |
| [`T4_streaming_state_loop`](./topologies/T4_streaming_state_loop.tex) | 流式视频/在线记忆、定长状态循环 + 只读问答 | ![T4](./previews/T4_streaming_state_loop.png) |
| [`T5_routing_pruning_tree`](./topologies/T5_routing_pruning_tree.tex) | MoE 路由、动态剪枝树、投机验证分支 | ![T5](./previews/T5_routing_pruning_tree.png) |
| [`T6_multiscale_pyramid`](./topologies/T6_multiscale_pyramid.tex) | 多尺度金字塔、编解码跳跃连接、3D/分割 | ![T6](./previews/T6_multiscale_pyramid.png) |
| [`T7_train_infer_lifecycle`](./topologies/T7_train_infer_lifecycle.tex) | 训练与推理分阶段对比（三联同样例追踪） | ![T7](./previews/T7_train_infer_lifecycle.png) |
| [`T8_twostage_contrast_intervene`](./topologies/T8_twostage_contrast_intervene.tex) | 两阶段虚线分栏（提取 \| 干预）、斜线视觉 vs 纯色文本 Token、底部统一图例 | ![T8](./previews/T8_twostage_contrast_intervene.png) |
| [`T9_sidebar_workspace_objective`](./topologies/T9_sidebar_workspace_objective.tex) | 左初始化侧栏 + 右多模块工作区（轨迹链、星标技能、微 Sigmoid）+ 底部总目标 | ![T9](./previews/T9_sidebar_workspace_objective.png) |
| [`T10_stacked_loop_with_bridge`](./topologies/T10_stacked_loop_with_bridge.tex) | 上下双层循环 + 跨阶段浮桥卡 + `§X.Y` 小节锚点 + 外围回流 | ![T10](./previews/T10_stacked_loop_with_bridge.png) |
| [`T11_three_column_evolution_loop`](./topologies/T11_three_column_evolution_loop.tex) | 三栏等高虚线演化闭环（交互 \| 演化 \| 优化 + 底部回流） | ![T11](./previews/T11_three_column_evolution_loop.png) |
| [`T12_header_dual_workspace_footer`](./topologies/T12_header_dual_workspace_footer.tex) | 三明治结构：顶总览条 + 中双粗竖条工作区（热图/变点分段/树）+ 底公式条 | ![T12](./previews/T12_header_dual_workspace_footer.png) |
| [`T13_three_zone_microchart_stack`](./topologies/T13_three_zone_microchart_stack.tex) | 无边框三区柔和底色 + 中央微图堆叠（衰减柱/高斯/门控）+ 右 `τ/R/A` 向量柱 | ![T13](./previews/T13_three_zone_microchart_stack.png) |
| [`T14_nested_loop_dual_unpack`](./topologies/T14_nested_loop_dual_unpack.tex) | 嵌套双循环（外演化 + 内更新）+ 代际叠层权重与进度条 + 底部双联 ①② 破线拆解 | ![T14](./previews/T14_nested_loop_dual_unpack.png) |

## 其他子目录
- [`references/`](./references/README.md)：**8 张精选顶会风格框架图参考库**（`ref_01`–`ref_08`）与版式亮点拆解。
- `icons/mil_icons.tex` & `icons/svg/`：**17 个 TikZ 矢量图标宏**（雪花、火焰、勾/叉、锁、剪刀、路由、时钟、GPU、放大锥、Agent 机器人、环境地球、漏斗、奖杯、星标、天平、技能文档）+ 8 个可编辑 SVG 图标。
- `primitives/mil_primitives.tex` & `svg_defs_template.svg`：**17 类参数化结构图元**（阶段卡片、左竖条标题卡+`§`锚点、虚线破线标题框、虚线竖栏、叠层权重块、进度条、斜线/纯色模态 Token、轨迹圆点链、KV 槽位格、Patch 掩码网格、对齐热图、向量竖柱、微型 Sigmoid/衰减柱/高斯/凸 U 曲线图、系统页脚条）。
- `topologies/catalog_topologies.md`：机制到骨架的选型与混搭建议表。

> 自己新增的框架参考图或常用模块，可以直接放入 `../custom/framework/` 或 `references/`，并在 `../catalog.yaml` 登记。
