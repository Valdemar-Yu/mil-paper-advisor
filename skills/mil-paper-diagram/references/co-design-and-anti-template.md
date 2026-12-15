# Framework & Teaser Co-Design Guide (Design-Spec-First & Anti-Clutter Craft)

This guide keeps framework figures focused on **high-level pipeline clarity** (never bloated with explanatory sentences, hyperparameters, math derivations, or experimental tables) while preserving `Arial` typography, 3-tier soft pastel contrast, and tailored visual structure.

---

## 1. Anti-Cookie-Cutter Principle: Pipeline Scaffold, Not Information Dump

Before sketching, ask: **"Can a reader grasp the overall pipeline in 5 seconds without reading any mini-sentences or equations?"**

A framework diagram supports the prose by visualizing **stages, modules, and data flow** — leave exact implementation details, mathematical derivations, hyperparameters, and experimental results to the paper text and tables. Pick a base skeleton from `../mil-paper-assets/assets/framework/topologies/catalog_topologies.md` and **adapt it specifically to the pipeline in the Design Spec**:

| Paper Mechanism | Avoid This Cookie-Cutter Trap | Tailored Visual Move |
| :--- | :--- | :--- |
| **Plugin / Acceleration on Frozen VLM** | Generic 3-box flowchart hiding where hooks attach | `T3` Macro-Micro Zoom with **exact-origin** dotted cones starting *inside* the exact modified layer/cache sub-box + tiny snowflake/flame weight badges. |
| **Streaming / Online Memory / Video** | Static left-to-right batch pipeline | `T4` Temporal Streaming Timeline (`t_1, t_2, ..., t_n`) feeding a bounded fixed-slot memory bank + separate `Query Arrival` read-only branch. |
| **Routing / MoE / Speculative / Pruning** | Flat uniform boxes with text labels | `T5` Branching Tree / Gated Router visually showing active vs. pruned paths (faded tiles + rose `×` vs. active paths + sage `✓`). |
| **Multi-Modal / Contrastive / Alignment** | Single merged encoder block | `T2` Symmetric Dual-Branch with explicit cross-interaction bridge (cosine matrix / cross-attention / contrastive pull-push arrows). |
| **Coarse-to-Fine / Spatial / 3D / Segmentation** | Equal-sized generic rectangles | `T6` Multi-Scale Pyramid where box widths/resolutions physically narrow and expand to mirror feature resolution. |
| **Training vs. Inference Split** | Jamming training loss and test-time decoding into one crowded box | `T7` 2- or 3-Panel Lifecycle routing the **same concrete input example** across `(a) Training` → `(b) Inference`. |
| **Prompting / Agent / Multi-Stage Pipeline** | Heavy neural-net boxes when the contribution is workflow/orchestration | `T1` Clean Horizontal Pipeline paired with compact schematic artifact cards (short 1–3 word tags — never raw prompt paragraphs or JSON dumps). |

You can also **combine two skeletons cleanly** (e.g., `T4` streaming input strip on top + `T3` zoom panel for the core cache operator below).

---

## 2. Page-1 Teaser Archetypes (Usually `1-col` ~`84 mm / 3.25 in`)

Present the closest teaser archetype(s) to the user during the Design Proposal:
- **Teaser A — Paradigm Lanes Contrast**: Top real-scene/input strip → split header (`Processing` vs. `Query/Output`) → 3–4 stacked rounded lanes comparing competing paradigms' failure (`×`) against `Ours` (`✓`); include 1–2 headline numbers *only* if explicitly written into the Design Spec (never by scraping experiment logs).
- **Teaser B — Architecture + Dual-Advantage Proof Cards (TwigVLM Style)**: Compact frozen-base + branch schematic on the left (~40%) paired with two crisp mini visual+horizontal-bar proof cards on the right (~60%) matching Intro Gaps `(i)` and `(ii)` 1-to-1.
- **Teaser C — Problem Cliff + Single-Glance Visual Rescue**: Top half shows the concrete failure case / bottleneck cliff; bottom half shows our mechanism's concrete visual output + compact Pareto/speed badge.

---

## 3. Six Hard Craft Rules (Enforced During Coding & QA)

1. **Backbone-Agnostic Unless Backbone-Specific**: Keep base encoder/decoder blocks general (`Encoder`, `LLM × L`, `MHSA`, `FFN`) unless the paper explicitly modifies one specific backbone architecture.
2. **Exact-Origin Zoom Cones**: When using zoom cones (`\milZoomCone`), draw them *after* the outer backbone container so the dotted cone visibly starts directly on the inner colored sub-box edge — never floating on the outer border.
3. **Pipeline First, Systems Details Out by Default**: Give 90–100% of visual real estate to the core pipeline in the Design Spec. Leave engineering helpers (shared indices, async CUDA overlap, implementation tricks) to the prose by default; only add a sleek 1-line noun-phrase footer strip if the author explicitly requests it in the Design Spec.
4. **One Concrete Example per Distinct Operation**: Never pile two different pruning/eviction operations onto the same thumbnail image (readers cannot tell which step deleted which patch). Use real recognizable frames or clear schematic grids with distinct cards per operation.
5. **Visual-First, Zero-Prose Budget**: Communicate structure through geometry, flow arrows, and clean visual primitives (mini grids, slot banks, branching gates) — never prose walls or mini-sentences. Keep box and arrow labels to **1–4 crisp words**. **Ban** explanatory sentences, mathematical derivations, hyperparameter values (`lr`, `k`, layer indices, ratios), and experimental metrics inside framework diagrams; default to **zero formulas** and include a bare symbol only if explicitly listed in the Design Spec.
6. **Design-Spec Fidelity & Input Isolation**: Draw strictly from the confirmed **Design Spec** (never pull raw codebase files, experiment tables, hyperparameter configs, or `§3` derivations into figure generation). Verify every box, arrow, and label matches the Design Spec 1-to-1 with zero phantom blocks and zero leaked implementation/numeric clutter.

---

## 4. Standard Conference Print Widths (Design at Exact 1:1 Scale)

| Venue | Single-Column (`\columnwidth`) | Two-Column (`\textwidth`) |
| :--- | :--- | :--- |
| **ICML** | `3.25 in` (`82.5–84 mm`) | `6.75 in` (`171.5–178 mm`) |
| **CVPR / ICCV / ECCV** | `3.25 in` (`82.5 mm`) | `6.875 in` (`174.6 mm`) |
| **NeurIPS / ICLR** | `2.65 in` (half-width) | `5.5 in` (`139.7 mm` full text width) |

### Font Size Hierarchy at 1:1 Printed Scale (`Arial`)
- Panel / section header: `Arial Bold`, `7.5–8.5 pt`
- Box main label: `Arial Bold` / `Regular`, `6.2–7.4 pt`
- Sub-label / short tag (1–3 words max, no sentences): `Arial Regular`, `5.6–6.6 pt`
- Optional bare symbol tag *(only if explicitly present in Design Spec)*: `Arial Bold` + italic symbol, `5.0–5.8 pt` (hard floor `~4.8 pt`)

---

## 5. Editable SVG Guidelines (When User Requests Illustrator / Figma / PPTX Finishing)

- Start from `../mil-paper-assets/assets/framework/primitives/svg_defs_template.svg` and icons under `../mil-paper-assets/assets/framework/icons/svg/`.
- Canvas `viewBox`: `1-col` → `0 0 650 480` (`13–15px` labels); `2-col` → `0 0 1400 760` (`14–16px` labels).
- Typography: `font-family="Arial, Helvetica, sans-serif"`, italic math in `<tspan font-style="italic">K</tspan>`.
- Snap box coordinates to a `4px` or `8px` grid; keep `<image>` slots cleanly clipped with `<clipPath>`.
