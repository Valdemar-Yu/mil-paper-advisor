# Framework Diagram Topology Catalog (`T1`–`T14`)

Never force every paper into one skeleton. Match the paper's actual core mechanism to one (or a clean hybrid of two) of these **14 distinct topologies**, inspect visual exemplars in [`../references/`](../references/README.md), and confirm layout + micro-adaptations + theme (`../../themes/theme_*.tex`) with the user before coding.

| ID | Topology | Best Paper Mechanisms | Key Visual Differentiator |
| :--- | :--- | :--- | :--- |
| **`T1`** | [Linear Multi-Stage Pipeline](./T1_linear_pipeline.tex) | Prompting, retrieval-augmented QA, sequential pipelines | Clean horizontal stage cards connected by explicit handoff pills showing intermediate artifacts. |
| **`T2`** | [Symmetric Dual-Branch Compare](./T2_dual_branch_compare.tex) | Contrastive learning, cross-modal alignment, distillation | Mirrored branches meeting at an explicit fusion / contrastive bridge. |
| **`T3`** | [Macro-to-Micro Zoom Cone](./T3_macro_micro_zoom.tex) | Plug-in acceleration, KV/token pruning inside a frozen backbone | Backbone overview on left + exact-origin dotted cones expanding internal sub-boxes on right (`ref_02`). |
| **`T4`** | [Streaming Timeline & Bounded State Loop](./T4_streaming_state_loop.tex) | Online video, continual/streaming memory, fixed-VRAM agents | Horizontal arrival timeline (`t_1, t_2, ...`) feeding a bounded slot bank + async read-only query path. |
| **`T5`** | [Dynamic Routing / Pruning Tree](./T5_routing_pruning_tree.tex) | MoE routing, speculative decoding trees, conditional dropping | Explicit router gate + active kept branches (`✓`) contrasted against pruned branches (`×`). |
| **`T6`** | [Multi-Scale Pyramid / Encoder–Decoder](./T6_multiscale_pyramid.tex) | Dense prediction, segmentation, coarse-to-fine 3D/diffusion | Physically narrowing/expanding bars mirroring resolution changes + cross-scale skip bridges. |
| **`T7`** | [Train–Infer Multi-Panel Lifecycle](./T7_train_infer_lifecycle.tex) | Methods whose training objective and inference path differ | 3 equal-height panels routing one concrete input across Training → Inference Stage 1 → Stage 2. |
| **`T8`** | [Two-Stage Dashed Split (Extract \| Intervene)](./T8_twostage_contrast_intervene.tex) | Representation steering, activation/KV intervention, hallucination mitigation | Vertical dashed split (`Stage I | Stage II`), hatched visual vs. solid textual tokens, unified bottom legend (`ref_01`, `ref_02`). |
| **`T9`** | [Init Sidebar + Multi-Module Workspace + Objective](./T9_sidebar_workspace_objective.tex) | Cold-start SFT → self-bootstrapped RL / distillation agents | Left narrow init column + right 1-top/2-bottom workspace (trajectory chains, salient `★` skills, micro sigmoid) + bottom loss strip (`ref_03`). |
| **`T10`** | [Two-Tier Stacked Loop + Overlapping Bridge](./T10_stacked_loop_with_bridge.tex) | Multi-stage RL / diagnosis / credit pricing with shared weights | Top & bottom bands with `§X.Y` section anchors, center overlapping bridge card, worked step example, outer dashed `Next batch` loop (`ref_04`). |
| **`T11`** | [Three-Column Dashed Evolution Loop](./T11_three_column_evolution_loop.tex) | Agent safety/harness evolution, iterative self-improvement | 3 equal-height dashed pastel vertical columns (`Interaction | Evolution | Optimization`) closed by a full-width bottom return arrow (`ref_05`). |
| **`T12`** | [Sandwich: Top Macro Strip + Dual Workspace + Footer](./T12_header_dual_workspace_footer.tex) | Complex dual-module algorithms (alignment + credit assignment) | Compact macro pipeline header + two accent-bar (`┃ Title`) workspaces (heatmap, span curve, tree) + bottom policy loss + right return loop (`ref_06`). |
| **`T13`** | [Borderless 3-Zone + Micro-Chart Stack + Vector Pillars](./T13_three_zone_microchart_stack.tex) | Multi-turn RL / GRPO + continuous signal-processing distillation | Borderless pastel 3-zone split (Agent loop \| 3 white micro-chart cards: decay bars, Gaussian, sigmoid \| `τ/R/A` vertical pillars → combined loss) (`ref_07`). |
| **`T14`** | [Nested Outer/Inner Loop + Dual Side-by-Side Unpack](./T14_nested_loop_dual_unpack.tex) | Recursive self-improvement, weight editing / internalization, dual-timescale outer–inner loops | Break-in dashed editorial headers (`§4.1–§4.3` + italic subtitles), generation-by-generation stacked weight cakes + rising progress bars, nested inner/outer loops, and bottom dual unpack panels ① & ② (`ref_08`). |

## Hybrid Mixing Examples (Encouraged!)
- **Compact Multimodal Steering Teaser**: Left backbone with hatched visual / solid textual tokens (`T8`) + two exact-origin zoom panels (`T3` / `ref_02`).
- **Streaming Agent RL**: Top streaming timeline (`T4`) feeding a dual accent-bar workspace (`T12`) with embedded micro-charts (`T13`).
- **Self-Evolving Harness with Section Anchors**: 3 dashed vertical columns (`T11`) + `§X.Y` corner tags (`T10`) + bottom objective bar (`T9`).
