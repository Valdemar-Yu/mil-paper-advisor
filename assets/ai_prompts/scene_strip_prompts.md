# Structured AI Visual-Asset Prompts (`assets/ai_prompts/`)

**Strict Scope Policy:**
- **Best use**: Generating clean, text-free illustrative thumbnails or multi-frame visual strips (e.g., 3-frame continuous sequence showing an early repeated object, a brief mid cue, and a final scene change) to embed inside vector TikZ/SVG diagrams.
- **Secondary use**: Rapid rough layout brainstorming when explicitly requested by the author.
- **HARD BAN**: NEVER use AI image generation for bar charts, line plots, Pareto frontiers, or any quantitative data.

---

## Prompt A: Clean 3-Frame Illustrative Scene Strip (For Embedding Inside TikZ / SVG)

```text
Create a clean, cohesive 3-panel horizontal sequence illustration (aspect ratio 16:4, pure flat margins, ZERO text, ZERO captions, ZERO speech bubbles) depicting one continuous concrete visual story for an academic computer-vision paper:
- Panel 1 (left): [CONCRETE EARLY REPEATED SCENE, e.g., a tidy kitchen counter with a plain white ceramic bowl]
- Panel 2 (middle): [CONCRETE BRIEF TRANSIENT CUE IN THE SAME SETTING, e.g., a single bright red strawberry briefly placed beside the bowl]
- Panel 3 (right): [CONCRETE FINAL SCENE CHANGE IN THE SAME SETTING, e.g., a closed pastel box covering the counter]
Visual Style: Soft, calm flat editorial illustration with immediately recognizable silhouettes even at small thumbnail size; identical camera angle, lighting, and soft pastel palette across all 3 panels; ZERO text, ZERO watermarks, ZERO decorative frames.
```

## Prompt B: Rough Diagram Ideation Prompt (For Human Co-Design Brainstorming Only)

```text
Create a clean flat 2D academic pipeline diagram sketch on a pure solid white background (#FFFFFF), aspect ratio [16:9 wide 2-column OR 4:3 compact 1-column], strictly from the stripped-down Design Spec below.
Typography & Style:
- Crisp Arial / Helvetica sans-serif only; short 1–4 word noun-phrase labels only. Zero comic or handwritten fonts.
- 3-tier soft light-pastel palette matching [THEME NAME: e.g., Slate Blue / Terracotta / Botanical Sage] — light pastel fills, crisp 1.2pt medium borders, deep high-contrast dark text.
Topology & Modules (High-Level Pipeline Only):
- Layout skeleton: [CHOSEN TOPOLOGY FROM T1–T14, e.g., T4 Streaming Timeline + Bounded State Loop / T5 Dynamic Routing Tree].
- Modules & flow arrows: [LIST 3–6 HIGH-LEVEL PIPELINE BLOCKS AND ARROWS FROM DESIGN SPEC].
Negative Constraints:
- NO explanatory mini-sentences, NO dense paragraphs, NO mathematical formulas or derivations, NO hyperparameters (lr, k, layer numbers, ratios), NO experimental scores or benchmark numbers, NO 3D boxes, NO drop shadows, NO glossy gradients, NO neon glow, NO dark background, NO robot/brain clipart, NO crossing arrows.
```
