# 框架图视觉参考库 (`assets/framework/references/`)

收录精选顶会风格框架图作为 **构图灵感与局部视觉设计参考**（供作者和 `mil-paper-diagram` 在共创提案阶段对照选型，**仅借鉴版式布局与图元表达逻辑，绝不抄袭具体论文内容**）。每张参考图的核心骨架和亮点图元均已抽象参数化到 `../topologies/T8`–`T13`、`../icons/mil_icons.tex` 和 `../primitives/mil_primitives.tex`。

| 编号 | 风格与核心结构 | 最值得复用的设计亮点 | 对应参数化模板 | 预览 |
| :--- | :--- | :--- | :--- | :--- |
| **`ref_01`** | **两阶段虚线分栏：提取 \| 下游干预** | 斜线填充（视觉 Token）vs 纯色填充（文本 Token）区分模态；底部全宽统一图例条；右侧紧凑输出对比（红错词 vs 绿正词） | [`T8_twostage_contrast_intervene`](../topologies/T8_twostage_contrast_intervene.tex) | ![ref01](./ref_01_twostage_contrastive_kv.jpg) |
| **`ref_02`** | **单栏双放大对比：基线 vs Ours** | 左侧精细 Decoder 层结构（Q/K/V、MHSA、FFN、Steering），右侧上下两块分别从不同子模块精准引出虚线放大锥，各自带微型图例 | [`T3`](../topologies/T3_macro_micro_zoom.tex) + [`T8`](../topologies/T8_twostage_contrast_intervene.tex) | ![ref02](./ref_02_compact_decoder_zoom_compare.jpg) |
| **`ref_03`** | **左初始化侧栏 + 右多模块工作区 + 底部总目标** | 轨迹圆点链（含 `✓/✗` 结果与 `★` 关键错误步下挂技能文档）；Student/Teacher 双行 Token 概率小柱图；模块内嵌微型 Sigmoid 曲线 | [`T9_sidebar_workspace_objective`](../topologies/T9_sidebar_workspace_objective.tex) | ![ref03](./ref_03_sidebar_workspace_distill_rl.jpg) |
| **`ref_04`** | **上下双层循环 + 跨阶段浮桥卡片** | 卡片右上角带 `§2.2 / §2.3 / §2.4` 正文小节锚点；中央跨阶段桥接卡连接上下层；内嵌具体步骤案例与比例归因条；外围 `Next batch` 虚线回流 | [`T10_stacked_loop_with_bridge`](../topologies/T10_stacked_loop_with_bridge.tex) | ![ref04](./ref_04_twotier_loop_bridge_pricing.jpg) |
| **`ref_05`** | **三栏虚线演化闭环** | 三块等高虚线淡彩竖栏（交互 \| 演化 \| 策略优化），内部统一虚线子卡；清晰 Agent↔Env 双向环、漏斗蒸馏图标、天平奖励图标；底部整条回环箭头 | [`T11_three_column_evolution_loop`](../topologies/T11_three_column_evolution_loop.tex) | ![ref05](./ref_05_three_col_evolution_loop.jpg) |
| **`ref_06`** | **三明治架构：顶总览条 + 中双工作区 + 底公式条** | 顶部一行浓缩全流程，中间左右两块带粗左竖条标题（`┃ Title`），内嵌跨轨迹对齐热图、变点分段曲线与层级树，右侧箭头回环闭合 | [`T12_header_dual_workspace_footer`](../topologies/T12_header_dual_workspace_footer.tex) | ![ref06](./ref_06_sandwich_dual_workspace_credit.jpg) |
| **`ref_07`** | **无边框三区 + 中央微图堆叠 + 右向量柱** | 三区柔和底色分区（左多轮 Agent 环 \| 中 3 张白底微图卡：指数衰减柱、高斯方差钟形、趋势斜率与连续门控 \| 右 `τ/R/A` 三列竖条汇总总损失） | [`T13_three_zone_microchart_stack`](../topologies/T13_three_zone_microchart_stack.tex) | ![ref07](./ref_07_three_zone_microchart_stack.jpg) |
| **`ref_08`** | **嵌套双循环（外演化 + 内更新）+ 底部双联模块拆解** | 虚线外框破线标题自带 `§4.1/4.2/4.3` 锚点与斜体副标题；代际叠层权重块 + 递增进度条；嵌套内外环；底部左右对开拆解 ①②（成对前向相减、低秩写入矩阵、1D 凸 U 型曲线寻优） | [`T14_nested_loop_dual_unpack`](../topologies/T14_nested_loop_dual_unpack.tex) | ![ref08](./ref_08_nested_loop_dual_unpack.jpg) |
