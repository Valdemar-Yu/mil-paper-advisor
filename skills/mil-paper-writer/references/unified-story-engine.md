# Unified MIL Story Engine & Paper-Adaptive Structural Router

Distilled from flagship MILVLG papers (Prophet CVPR'23, TwigVLM ICCV'25) and refined through ICML/CVPR submission iterations into **one unified research-storytelling methodology**.

> **Core Principle:** Do NOT force a paper into "School A" or "School B." Every strong paper shares the **same 5-link causal spine**, while choosing its exact **diagnostic anchor, section order, and experiment rhythm** according to where the insight lives and where reviewers will push back first.

---

## 1. The Universal 5-Link Causal Spine (Invariant Across All Papers)

```text
[Link 1: Arena & Structural Tension]
  Ground the paper in an arena where our method genuinely wins; expose 1–2
  orthogonal gaps (i) & (ii) of prior paradigms with concrete evidence.
        │
        ▼
[Link 2: Diagnostic Anchor ("We ask: ...?")]
  Use the lightest decisive evidence (controlled Pre-Study, operating-table
  formulation anatomy, or a single hybrid probe) to isolate root causes.
        │
        ▼
[Link 3: Mechanistic Abstraction Leap]   <-- PIVOTAL STEP
  Elevate raw observations into a structural mechanism that opens a new design
  space (instead of a brittle surface patch).
        │
        ▼
[Link 4: Minimal Unified Design (2–3 Core Mechanisms, Ideally 1 Carrier)]
  Resolve Gaps (i) & (ii) 1-to-1 with minimal, clearly named components; keep
  engineering helpers in brief implementation notes rather than new modules.
        │
        ▼
[Link 5: Closed-Loop Verification & Honest Scope]
  Directly test every hypothesis planted in Links 2–4 under fair controls,
  show where the gain comes from, and state boundaries cleanly.
```

---

## 2. Paper-Adaptive Structural Router (根据论文特质自动选型)

Diagnose the paper on **three axes** to recommend the single best structural configuration — never pick a structure out of habit:

### Step A: Choose the Diagnostic Anchor & Section Order

| Paper Profile (Where the Core Insight Lives) | Recommended Structure | Why It Fits |
| :--- | :--- | :--- |
| **Type 1: Hidden Empirical / Systems / Scaling Bottleneck**<br>*(acceleration, token/KV pruning, streaming memory, long-context, quantization, latency/VRAM limits)* | `1. Intro` → **`2. Preliminaries & Diagnostic Studies (1–2 Probes)`** → `3. Method` → `4. Experiments` → `5. Related Work` → `6. Conclusion` | Prior work failed because an overlooked regime or hardware/memory dynamic was invisible in standard metrics. Putting 1–2 cheap probes on Page 2–3 makes the Method feel mathematically inevitable. Moving Related Work to `§5` avoids delaying the core discovery. |
| **Type 2: Paradigm / Pipeline / Formulation Blind Spot**<br>*(prompting, retrieval-augmented reasoning, multi-stage pipelines, agent orchestration, loss/objective reformulation)* | `1. Intro` → `2. Related Work` → **`3.1 Operating-Table Anatomy (Preliminaries)`** → `3.2–3.3 Method` → `4. Experiments` → `5. Conclusion` | The gap is structural rather than hidden in hardware profiling. Once `§3.1` lays the prior baseline's exact equation or template on the operating table and highlights the missing slot, no extra `§2` detour is needed. |
| **Type 3: Representation / Mechanism Discovery + Plug-in Fix (Hybrid)**<br>*(layer selectivity, attention sink drift, feature collapse, grounding failures; or ICML/NeurIPS tracks where readers expect early Related Work)* | **Option 3a**: `1. Intro` → `2. Single Sharp Probe (§2.1 Setup + §2.2 Finding)` → `3. Method` → `4. Exp` → `5. Related Work`<br>**Option 3b** *(early Related Work)*: `1. Intro` → `2. Related Work` → `3.1 Preliminaries & Key Observation (1 compact probe)` → `3.2–3.3 Method` → `4. Exp` | When one single contrastive observation (e.g., middle-layer peak vs. shallow blindness & deep sink drift) motivates the entire design, 1 sharp probe beats padding a fake second study. |

### Step B: Choose the Experiment Rhythm (`Main → Ablations` vs. `Ablations → Main`)

| Reviewer Skepticism Profile | Recommended Order in `§4` | Narrative Payoff |
| :--- | :--- | :--- |
| **Mechanism already established upstream** (via `§2` Diagnostic Studies or obvious causal derivation) | **`4.1 Setup` → `4.2 Main Results` → `4.3 Ablations & Analysis`** | Readers already buy *why* the idea should work and immediately want the SOTA / Pareto headline; ablations then close each specific hypothesis and sweep key knobs. |
| **High upfront skepticism on attribution** (no `§2` probes; multi-stage method where reviewers immediately ask *"is the gain just from Stage-1, stronger backbone, or prompt tuning?"*) | **`4.1 Setup` → `4.2 Ablations & Behavioral Dissection` → `4.3 Main Results`** | Disarms "just a stronger base model / tuning trick" objections first, proves *where* the gain comes from, locks the default hyperparameters cleanly, and then drops the full SOTA table with full credibility. |

### Step C: Choose the Secondary Analytical Proof (Beyond Aggregate Accuracy)

- **Efficiency / Streaming / Bounded-Memory Papers**: Controlled delay/forgetting curve + stage latency breakdown + speed–accuracy Pareto frontier + budget scaling (`2K–8K`).
- **Vision / Token / Attention / Grounding Papers**: Single-sample contrastive dual-query visualization (`1 image/frame + Q1 vs. Q2`) paired with depth/layer quantitative curve + targeted failure-case visual grid.
- **Reasoning / Prompting / Multi-Stage Refinement Papers**: Mutually exclusive behavioral partition (`preserved easy` vs. `corrected medium` vs. `rescued hard`, e.g., `beyond top-K` jump) proving the method does not merely echo Stage-1.

---

## 3. The Mechanistic Abstraction Leap (从现象跃迁到机理)

Students frequently stall between an empirical plot and the proposed method because they stop at *what* happened instead of stating *why*. Every Diagnostic Anchor must cross this bridge:

- **Observation → Dead End vs. Mechanistic Leap**:
  - *Attention depth*: Raw observation = "layer 18 attention beats layer 2" (dead end: running 18 layers just to prune layer 2 wastes compute). **Leap** = *"later layers sit closer to the prediction head/loss, making attention prompt-aware"* → unlocks a shallow branch attached to its own loss-supervised head (`TwigVLM`, ICCV'25).
  - *Decoding latency*: Raw observation = "visual pruning barely speeds up 32-token answers" (dead end: prune even harder and destroy accuracy). **Leap** = *"KV-cache dilutes self-attention savings while FFN dominates decoding compute"* → dictates parallel multi-token verification (`TwigVLM`, ICCV'25).
  - *In-context oracle*: Raw observation = "GT-answer similarity selects better examples than image+question similarity" (dead end: no GT answers at test time). **Leap** = *"the penultimate fused feature before linear classification lies in a latent answer space"* → unlocks cosine retrieval over penultimate features (`Prophet`, CVPR'23).
  - *Bounded streaming KV cache*: Raw observation = "50% pre-cache visual pruning improves 1-hour accuracy instead of hurting it" (dead end: looks like a lucky dataset quirk). **Leap** = *"under a fixed 4K KV budget, halving visual inflow doubles native cache span (22s → 44s) and halves cascading evictions per chunk"* → explains simultaneous accuracy gain AND end-to-end speedup (`Dionysius`, ICML'26).

---

## 4. Minimal Unified Design & Component Discipline

### The Convergence Rule (2–3 Core Mechanisms Max)
When a draft accumulates 4–6 modules, buckets, thresholds, and runtime tricks, **do not write all of them as equal headline contributions**. Consolidate relentlessly:
1. **Unify dual needs onto ONE carrier where possible**: Before bolting on `Module A + Module B`, ask whether two facets of ONE lightweight carrier resolve Gap `(i)` and Gap `(ii)` 1-to-1 (e.g., one `twig` → token pruning + speculative drafting; one `vanilla VQA model` → answer candidates + latent-space example retrieval).
2. **Merge tightly coupled sub-steps**: If two mechanisms act on the same bottleneck (e.g., temporal allocation + intra-interval selection inside KV consolidation), frame them as one structured stage or two crisp sequential steps (`Allocation → Selection`), not four competing buzzwords.
3. **Demote engineering details to implementation notes**: Single-layer index sharing, async CUDA stream overlap, or read-only query snapshots are clean systems execution — state them in 2–3 crisp sentences inside `Implementation Details` (and a 1-line footer strip in the framework figure), NEVER as bloated standalone method sections or mandatory ablation tables.

### Component Naming Standard (ICML / NeurIPS / CVPR Spotlight Taste)
- **Good**: Plain, self-explanatory, mechanism-accurate names (`Complementary Token Pruning`, `Logarithmic Memory Allocation`, `Joint KV Selection`, `Answer Heuristics`, `Twig-Guided Token Pruning`).
- **Bad**: Sensationalist metaphors ("缓存换血"), opaque nicknames ("水桶", "group."), forced tortured backronyms, or grand abstract inflation (`Invariants`, `Unified Paradigm`, `Mechanistic Meta-Framework`).
- **Consistency Lock**: Once named in `§3`, those EXACT names must be used verbatim in the Abstract, Intro, Framework Figure, and every Ablation Table row.

---

## 5. Level-2 Subsection Baton Chains (二级标题接力闭环)

No Level-2 subsection may exist in isolation. Every `§X.Y` must obey **Catch → Do → Pass Baton**:

| Subsection Role | What It Catches | What It Must Do (Strictly Scoped) | What Baton It Passes Forward |
| :--- | :--- | :--- | :--- |
| **`Preliminaries`** | Intro's 1–2 structural gaps | **Toolmaker, never a textbook.** Define *only* the exact notation, stage split, baseline operator, and fair-budget control ruler needed immediately downstream. | Exact operators, baseline template/formulation, and apples-to-apples fairness equation. |
| **`Diagnostic Study / Anatomy`** | `Preliminaries` tools + Intro Gap `(i)/(ii)` | Run 1–2 tightly controlled probes (or lay bare the baseline template), state honest scope if oracle-style, and close with an explicit mechanistic hypothesis. | Concrete design constraints cited back in `§3` (`As shown in §2.2...`) + testable hypotheses paid off in `§4`. |
| **`Method Core (§3.1–§3.3)`** | Upstream constraints 1-to-1 | Present the unified architecture/stages with explicit callbacks to each constraint; keep formulas minimal and purposeful; separate minor engineering notes cleanly. | Exact named components, free knobs, and falsifiable hypotheses handed to `§4`. |
| **`Experiments (§4)`** | `Method` promises + fairness ruler | Follow the chosen rhythm (`Main → Ablation` or `Ablation → Main`); close every planted hypothesis; finish with targeted behavioral or visual proof. | Complete logical closure with zero untested claims and zero orphan modules. |

---

## 6. Four Reusable Diagnostic Probe Archetypes

Use these to build a sharp Diagnostic Anchor from existing or 1-day experiments:

| Archetype | What It Exposes | Execution Protocol |
| :--- | :--- | :--- |
| **1. Decoupled Oracle / Depth Sweep** | Shows *where* the ideal signal lives even if naive extraction is costly. | Freeze the action point (`K=2` or fixed budget), sweep ONLY the guidance signal (`layer D` or oracle similarity), and disclose upfront that the probe measures signal quality independently of compute. |
| **2. Regime / Stage Breakdown** | Uncovers a bottleneck hidden by short benchmarks or aggregate FLOPs. | Sweep a realistic stress axis (response length `S`, query delay `0–256s`, video duration, budget `B`) and decompose wall-clock latency or error by stage (`ViT / Prefill / Cache` or `Prefilling / Decoding`). |
| **3. Contrastive Dual-Query Sensitivity** | Visually proves a baseline representation is query-blind or drifting. | Take **ONE concrete image/keyframe** with **TWO maximally distinct queries (Q1 vs. Q2)**; compare selected tokens/attention across depths (`Shallow / Middle / Deep`) — near-identical masks prove prompt-blindness immediately. |
| **4. Operating-Table Template / Formulation Anatomy** | Exposes a missing information carrier with zero extra GPU cost. | Box the prior paradigm's exact input formulation or prompt template in `§3.1`, mark its inputs explicitly, and point straight to the missing signal slot. |

**Probe Anti-Patterns:** Never include a "decorative" pre-study whose finding is never cited in `§3`; never exceed 2 pre-studies; never end a probe at a bare plot without a mechanistic hypothesis.

---

## 7. Compact Level-1 Section Blueprints

- **Title**: Concrete mechanism + task (`Prompting LLMs with Answer Heuristics for Knowledge-based VQA`) OR crisp metaphor + clear goal (`Growing a Twig to Accelerate Large VLMs`). Zero empty prefixes (`Towards`, `Unleashing`, `Rethinking`).
- **Abstract (~150–190 words, 1 paragraph, 5 tight beats)**:
  1. Task context + real-world constraint (1 sentence, strictly aligned with our winning arena).
  2. Prior paradigms + 1–2 concrete bottlenecks matching Intro's studies 1-to-1 (1–2 sentences).
  3. Unified method introduction (`To address these limitations, we present [Name], ...`) with exact core mechanism names (2 sentences).
  4. Quantitative headline across primary benchmarks + efficiency/practicality edge (1–2 sentences).
  *(Never let the Abstract bloat past ~200 words or introduce gaps disconnected from Intro!)*
- **Introduction (~1.2–1.5 pages, with compact Page-1 Teaser)**:
  Context & tension → Prior paradigm summary → Exactly 1–2 crisp shortcomings `(i), (ii)` tied to Fig. 1 / concrete numbers → Standalone italicized **`We ask: *...*`** → 1-to-1 unified method overview → Concrete verified results + scope/practicality closer (**no repetitive bulleted contribution list** unless venue-mandated).
- **Related Work (2–3 bold-lead thematic paragraphs)**: Group by *mechanism*, never chronologically; close each paragraph with the exact structural limitation our method resolves. Place at `§2` or `§5` per Step A above.
- **Conclusion (~90–120 words, 1 paragraph)**: Summarize the simple core mechanism, main verified gains, and clear practical scope; close with a grounded forward-looking sentence. Do not append an apologetic Limitations dump inside Conclusion (place venue-required Limitations/Broader Impact in their dedicated section cleanly and neutrally).
