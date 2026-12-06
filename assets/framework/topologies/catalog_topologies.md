# Framework Diagram Topology Catalog (`T1`–`T7`)

Never force every paper into one skeleton. Match the paper's actual core mechanism to one (or a clean hybrid of two) of these 7 topologies, then micro-adapt geometry, visual metaphors, and theme (`../../themes/theme_*.tex`) with the user before coding.

| ID | Topology | Best Paper Mechanisms | Key Visual Differentiator |
| :--- | :--- | :--- | :--- |
| **`T1`** | [Linear Multi-Stage Pipeline](./T1_linear_pipeline.tex) | Prompting, retrieval-augmented QA, multi-step agents, sequential refinement | Clean horizontal stage cards connected by explicit handoff pills showing intermediate artifacts. |
| **`T2`** | [Symmetric Dual-Branch Compare](./T2_dual_branch_compare.tex) | Contrastive learning, cross-modal alignment, teacher–student distillation, rival vs. ours teaser | Mirrored top/bottom or left/right branches meeting at an explicit fusion / alignment bridge. |
| **`T3`** | [Macro-to-Micro Zoom Cone](./T3_macro_micro_zoom.tex) | Plug-in acceleration, KV/token pruning inside a frozen backbone, layer-level hooks | General backbone overview on left + exact-origin dotted cones expanding internal sub-boxes on right. |
| **`T4`** | [Streaming Timeline & Bounded State Loop](./T4_streaming_state_loop.tex) | Online video, continual/streaming memory, fixed-VRAM state-space / recurrent agents | Horizontal arrival timeline (`t_1, t_2, ...`) feeding a bounded slot memory bank + async read-only query path. |
| **`T5`** | [Dynamic Routing / Pruning Tree](./T5_routing_pruning_tree.tex) | MoE routing, speculative decoding trees, adaptive early-exit, conditional token dropping | Explicit router gate + active kept branches (`✓`) contrasted visually against pruned branches (`×` faded). |
| **`T6`** | [Multi-Scale Pyramid / Encoder–Decoder](./T6_multiscale_pyramid.tex) | Dense prediction, segmentation, coarse-to-fine 3D/diffusion, hierarchical feature fusion | Physically narrowing/expanding horizontal bars mirroring resolution changes + skip connections. |
| **`T7`** | [Train–Infer Multi-Panel Lifecycle](./T7_train_infer_lifecycle.tex) | Methods whose training objective and inference pipeline differ structurally | 2–3 equal-height panels routing the **same concrete input example** across Training → Inference Stage 1 → Stage 2. |

## Hybrid Mixing Examples (Encouraged!)
- **Streaming VLM Acceleration**: Top bar of `T4` (streaming chunks) + right detail cards of `T3` (zoom into encoder/cache).
- **Speculative Multimodal Pruning**: Left frozen base + twig branch (`T3`) + right speculative verification tree (`T5`).
- **Prompting + Latent Retrieval**: Left dual-branch contrastive retrieval (`T2`) feeding right boxed prompt pipeline (`T1`).
