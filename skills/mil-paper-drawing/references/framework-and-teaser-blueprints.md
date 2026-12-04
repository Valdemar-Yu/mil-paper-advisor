# Framework Diagram & Page-1 Teaser Blueprints

Distilled from multi-round ICML/CVPR architecture iterations and flagship MIL papers (TwigVLM, Prophet). Every rule below resolves a recurring failure mode encountered during real paper figure polishing.

---

## 1. Full-Width Framework Diagram: Macro-to-Micro Zoom-Cone Architecture

This is the highest-clarity blueprint for 2-column method figures (`178 mm × 92–100 mm` aspect ≈ `1.8:1`):

```text
┌───────────────────────────┐      ┌─────────────────────────────────────────────────────┐
│    Frozen / Base Model    │      │ (1) Stage 1 / Frontend Core Mechanism               │
│  [Concrete Input Strip]   │      │  [Graphic 1A] ──► [Concrete Frame Split] ──► [Out]  │
│            │              │      └──────────────────────────┬──────────────────────────┘
│  ┌─────────────────────┐  │   ...dotted pastel zoom cone    │ (explicit handoff arrow:
│  │ Encoder             │  │  /                              │  "50% inflow → 2× span")
│  │  ┌─ ─ ─ ─ ─ ─ ─ ─┐  │░░░/     ┌──────────────────────────▼──────────────────────────┐
│  │  │ Stage 1 Hook  │◄─┼──┘      │ (2)–(3) Stage 2 / Backend Core Mechanism            │
│  │  └─ ─ ─ ─ ─ ─ ─ ─┘  │         │  [Card (2): Visual Quota / Allocation Diagram]      │
│  └─────────────────────┘  │      │         │ (zoom funnel into highlighted unit)       │
│         [Tokens]          │      │  [Card (3): Concrete Visual Selection Comparison]   │
│  ┌─────────────────────┐  │      │  ─────────────────────────────────────────────────  │
│  │ Decoder (×L)        │  │      │  [1-Line Compact Implementation Footer Strip]       │
│  │  [Q] ┌─ ─ ─ ─ ─ ─┐  │░░░\     └─────────────────────────────────────────────────────┘
│  │      │ K  V Cache│◄─┼──\  ...dotted pastel zoom cone
│  │      └─ ─ ─ ─ ─ ─┘  │   \
│  │  [MHSA] → (+) → FFN │
│  └─────────────────────┘
└───────────────────────────┘
```

### 7 Hard Rules for Framework Diagrams

1. **Backbone-Agnostic Left Overview**:
   - Keep the left backbone column general (`ViT Encoder`, `LLM Decoder × L`, `Q / K / V`, `MHSA`, `FFN`) so the method clearly applies across backbones (e.g., Qwen-VL, LLaVA, etc.). **Never** bake model-specific architectural quirks into a general framework figure unless the paper's contribution specifically modifies that backbone.
2. **Exact-Origin Zoom Cones (Drawn Over Outer Frame)**:
   - Each zoom cone linking the left overview to a right detail panel MUST originate **directly from the exact color-matched dashed sub-box inside the backbone** (e.g., green `Global Block ℓ_v` box → green Stage 1 panel; purple `KV Cache` box → purple Stage 2 panel).
   - **Never** anchor zoom lines to the outside edge of the outer backbone container — that breaks the spatial connection to *where* each mechanism hooks into the model.
3. **Explicit Inter-Stage Causal Bridge**:
   - Connect Stage 1 (top-right) to Stage 2 (bottom-right) with a crisp arrow carrying a short pill explaining *why* Stage 1 helps Stage 2 (e.g., `50% KV inflow → 2× horizon`).
4. **90 / 10 Primary-vs-Secondary Real Estate Split**:
   - Dedicate ~90% of diagram space to the **2–3 core mechanisms** named in `§3`.
   - Compress secondary engineering properties (shared indices across layers, async CUDA stream overlap, read-only snapshot QA) into a **single sleek bottom icon-badge strip**.
   - **Never** put non-sequential system properties inside a numbered `1 / 2 / 3` sequential list — readers will misread them as pipeline steps!
5. **Visual-First, Formula-Minimal Explanation**:
   - Minimize inline equations and text paragraphs. Explain scoring/selection **graphically**: e.g., an attention matrix averaging into a `4×3` ranked grid + 12-bar top-50% cutoff; paired `s_K` / `s_V` horizontal progress bars showing the shorter bar dictating `min(s_K, s_V)`; visual water-filling bucket bars showing surplus flow.
   - Keep each box label to **2–5 crisp words** plus at most 1 compact formula pill where genuinely clarifying.
6. **One Concrete Visual Example per Distinct Operation (Zero Ambiguity)**:
   - Ground the diagram in **real, recognizable visual frames** (e.g., a continuous 3-frame video strip with concrete objects like cat/cake/strawberry/box, cropped directly into Stage 1 grids and Stage 2 token cards) rather than abstract colored circles or generic squares.
   - **Never merge two separate pruning/eviction operations onto the same example image**: if a reader sees crossed-out patches on one frame, they must immediately know *which* mechanism removed them. Give distinct operations separate side-by-side cards or distinct visual examples.
7. **Mandatory Code-to-Diagram Fidelity Audit**:
   - Before compiling, walk step-by-step through the actual code and `§3` prose and verify every box, arrow, order of operations, and edge label:
     - Does step A genuinely precede step B (or run jointly)?
     - Are there any phantom logical layers (`Logical tags on flat KV cache`) or non-existent operations left over from an earlier draft? **Delete immediately.**
     - Do every panel title and symbol match `§3` verbatim?

---

## 2. Page-1 Teaser Archetypes (Strictly 1-Column Width, `~84 mm / 3.25 in`)

Place at the top-right of Page 1 to deliver the paper's entire pitch in 5 seconds. Pick the archetype that matches the story:

### Archetype T1: Concrete Strip + Horizontal Paradigm Lanes
*Best for streaming, retrieval, prompting, or memory-management papers contrasting 3–4 paradigm families.*
- **Top Strip**: 1 crisp horizontal real-scene/video strip (3 keyframes with short numbered stage labels below, e.g., `1. Repeated bg (early)` | `2. Brief cue (mid)` | `3. Recent scene (last 22s)`).
- **Split Header**: Thin rule dividing left (`As input arrives` / processing side) vs. right (`When a query arrives` / inference side, separated by a thin rose vertical dashed line).
- **3–4 Stacked Rounded Lanes**:
  - Top 2–3 lanes: Competing paradigms in muted lavender / pale rose / light neutral gray, visually showing their exact failure (unbounded `O(T)` growth + slow retrieval; hard cliff cutting out the keyframe; near-copies crowding the cache and evicting the brief cue) → concrete mini Q&A box (`Cue? lost ×`).
  - Bottom lane: **`Method (Ours)`** in soft Botanical Sage fill (`s1Bg`) with crisp dark-sage border (`s1Dark`), visually showing the clean mechanism → concrete mini Q&A box (`Cue? correct ✓`, `Recent? correct ✓`) + **1–2 headline verified numbers** (`RVS-Ego 61.9%`, `1.12–1.27× SWA`).

### Archetype T2: Architecture Stack + Dual-Advantage Proof Cards (TwigVLM Fig. 1 Style)
*Best for plug-in modules, acceleration, or dual-payoff unified-carrier papers.*
- **Left Half (~40–44% width)**: Compact vertical stack of the frozen base model (pastel sky blue `#DAEAF6` + snowflake) with the lightweight proposed module branching cleanly beside it (pastel sage green `#E1F0EA` + flame).
- **Right Half (~56–60% width)**: Two stacked dashed-border advantage cards matching Intro Gaps `(i)` and `(ii)` 1-to-1:
  - *Card 1 (Accuracy / Quality)*: Mini visual comparison (Baseline misaligned focus vs. Ours sharp focus) + ultra-clean horizontal bar pair (`FastV 77.0` vs. `Ours 96.0`, vertical red dotted 100% reference line, bold `Arial` numbers).
  - *Card 2 (Efficiency / Speed)*: Mini schematic of the speedup mechanism + ultra-clean horizontal bar pair (`40.9` vs. `60.2`, bold `Arial` numbers).
- **Alternative Bottom Bar Row** (TwigVLM++ variant): Place `(a)` and `(b)` schematic comparisons across the top, centered serif sublabels `(a) Method` / `(b) Method++`, and two matching horizontal bar charts cleanly side-by-side underneath.

---

## 3. Alternative Lifecycle Layout (3-Panel Horizontal)

When the method has distinct **Training vs. Inference Phase 1 vs. Inference Phase 2** mechanics (without a deep nested backbone zoom), use a **3-panel equal-height horizontal layout** (`(a) Training` | `(b) Inference Stage 1` | `(c) Inference Stage 2`):
- Route the **exact same concrete input photo + prompt** at the bottom of all three panels so the reader tracks one example across the full lifecycle.
- Show weight initialization / guidance with `densely dashed` arrows, and token keep/prune/verify status with pastel chips + green `✓` / rose `×` badges.

---

## 4. Candidate-Preview Rule for Major Design Decisions

When introducing a brand-new result figure or restructuring a framework layout where 2–3 distinct designs are plausible (e.g., 3-panel full-width vs. compact 1-column; Pareto + Scaling vs. Pareto + Horizon Delta), **generate and render 2–3 compact previews first** and display them to the author side-by-side before wiring the winning design into the main LaTeX manuscript.
