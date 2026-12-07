# Unified MIL Story Engine & Paper-Adaptive Structural Router

Distilled from flagship MILVLG papers (Prophet CVPR'23, TwigVLM ICCV'25) and refined through ICML/CVPR submission iterations into **one unified, adaptive storytelling methodology**.

> **Core Principle:** Every strong paper shares the **same 5-link causal spine**, while choosing its exact **diagnostic anchor, section order, and experiment rhythm** according to where the insight lives and where reviewers will push back first.

---

## 1. The Universal 5-Link Causal Spine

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

## 2. Paper-Adaptive Structural Router (根据论文特质推荐写法)

Diagnose the paper on **three axes**, then present the recommended configuration (and closest alternative if borderline) to the user for confirmation:

### Axis A: Diagnostic Anchor & Section Order

| Paper Profile (Where the Core Insight Lives) | Recommended Structure | Why It Fits |
| :--- | :--- | :--- |
| **Type 1: Hidden Empirical / Systems / Scaling Bottleneck**<br>*(acceleration, token/KV pruning, streaming memory, long-context, quantization, latency/VRAM limits)* | `1. Intro` → **`2. Preliminaries & Diagnostic Studies (1–2 Probes)`** → `3. Method` → `4. Experiments` → `5. Related Work` → `6. Conclusion` | Prior work failed because an overlooked regime or hardware/memory dynamic was invisible in standard metrics. Putting 1–2 cheap probes on Page 2–3 makes the Method feel inevitable. Moving Related Work to `§5` avoids delaying the discovery. |
| **Type 2: Paradigm / Pipeline / Formulation Blind Spot**<br>*(prompting, retrieval-augmented reasoning, multi-stage pipelines, agent orchestration, loss/objective reformulation)* | `1. Intro` → `2. Related Work` → **`3.1 Operating-Table Anatomy (Preliminaries)`** → `3.2–3.3 Method` → `4. Experiments` → `5. Conclusion` | The gap is structural rather than hidden in hardware profiling. Once `§3.1` puts the prior baseline's exact equation or template on the operating table and marks the missing slot, no extra `§2` detour is needed. |
| **Type 3: Representation / Mechanism Discovery + Plug-in Fix (Hybrid)**<br>*(layer selectivity, attention sink drift, feature collapse, grounding failures; or ICML/NeurIPS tracks expecting early Related Work)* | **Option 3a**: `1. Intro` → `2. Single Sharp Probe (§2.1 Setup + §2.2 Finding)` → `3. Method` → `4. Exp` → `5. Related Work`<br>**Option 3b** *(early Related Work)*: `1. Intro` → `2. Related Work` → `3.1 Preliminaries & Key Observation (1 compact probe)` → `3.2–3.3 Method` → `4. Exp` | When one contrastive observation motivates the entire design, 1 sharp probe beats padding a weak second study. |

### Axis B: Experiment Rhythm (`Main → Ablations` vs. `Ablations → Main`)

| Reviewer Skepticism Profile | Recommended Order in `§4` | Narrative Payoff |
| :--- | :--- | :--- |
| **Mechanism already established upstream** (via `§2` probes or clean derivation) | **`4.1 Setup` → `4.2 Main Results` → `4.3 Ablations & Analysis`** | Readers already buy *why* it should work and want the SOTA / Pareto headline first; ablations then verify each specific knob and hypothesis. |
| **High upfront skepticism on attribution** (no `§2` probes; multi-stage method where reviewers ask *"is this just Stage-1 or tuning?"*) | **`4.1 Setup` → `4.2 Ablations & Behavioral Dissection` → `4.3 Main Results`** | Disarms "just a stronger base / lucky prompt" objections first, proves *where* the gain comes from, locks defaults, then drops the SOTA table. |

### Axis C: Secondary Analytical Proof (Beyond Aggregate Accuracy)

- **Efficiency / Streaming / Bounded-Memory**: Controlled delay/forgetting curve + stage latency breakdown + speed–accuracy Pareto frontier + budget scaling.
- **Vision / Token / Attention / Grounding**: Single-sample contrastive dual-query visualization (`1 frame + Q1 vs. Q2`) paired with depth/layer curve + targeted failure-case visual grid.
- **Reasoning / Prompting / Multi-Stage Refinement**: Mutually exclusive behavioral partition (`preserved easy` / `corrected medium` / `rescued hard`) proving the method does not merely echo Stage-1.

---

## 3. The Mechanistic Abstraction Leap (从现象跃迁到机理)

Every Diagnostic Anchor must bridge raw observation to structural mechanism:

- *Attention depth*: Raw = "layer 18 attention beats layer 2" (dead end: running 18 layers wastes compute). **Leap** = *"later layers sit closer to the loss/prediction head, making attention prompt-aware"* → shallow branch with its own supervised head (`TwigVLM`, ICCV'25).
- *Decoding latency*: Raw = "visual pruning barely speeds up 32-token answers". **Leap** = *"KV-cache dilutes self-attention savings while FFN dominates decoding compute"* → parallel multi-token verification (`TwigVLM`, ICCV'25).
- *In-context oracle*: Raw = "GT-answer similarity selects better examples than image+question similarity". **Leap** = *"penultimate fused features before linear classification lie in a latent answer space"* → cosine retrieval over penultimate features (`Prophet`, CVPR'23).
- *Bounded streaming KV cache*: Raw = "50% pre-cache visual pruning improves 1-hour accuracy". **Leap** = *"under a fixed 4K KV cap, halving visual inflow doubles native cache span (22s → 44s) and halves cascading evictions per chunk"* → explains simultaneous accuracy gain AND end-to-end speedup (`Dionysius`, ICML'26).

---

## 4. Minimal Unified Design & Component Naming Discipline

1. **Converge to 2–3 Core Mechanisms Max**:
   - Check if two needs can share ONE lightweight carrier before adding separate modules.
   - Merge tightly coupled steps acting on the same bottleneck into one stage (`Allocation → Selection`).
   - Fold clean systems helpers (index sharing, CUDA stream overlap, read-only query snapshots) into 2–3 sentences inside `Implementation Details` and a compact diagram footer strip — never standalone headline modules.
2. **Naming Standard (ICML / NeurIPS / CVPR Spotlight Taste)**:
   - **Good**: Plain, mechanism-accurate names (`Complementary Token Pruning`, `Logarithmic Memory Allocation`, `Joint KV Selection`, `Answer Heuristics`).
   - **Bad**: Sensationalist metaphors, cryptic shorthand (`group.`, `temp.`), forced backronyms, or grand abstraction inflation (`Invariants`, `Unified Paradigm`).
   - **Consistency Lock**: Once approved by the user, use the exact same names verbatim across Abstract, Intro, Framework Figure, and every Ablation Table row.

---

## 5. Level-2 Subsection Baton Chains (二级标题接力)

Every `§X.Y` must follow **Catch → Do → Pass Baton**:

| Subsection Role | Catches | Strictly Scoped Duty | Passes Forward |
| :--- | :--- | :--- | :--- |
| **`Preliminaries`** | Intro's 1–2 gaps | **Toolmaker, not textbook.** Define *only* the notation, stage split, baseline operator, and fair-budget control ruler needed downstream. | Exact operators, baseline formulation, apples-to-apples control ruler. |
| **`Diagnostic Study / Anatomy`** | `Preliminaries` + Gap `(i)/(ii)` | Run 1–2 controlled probes (or dissect baseline template), state honest scope, end with a mechanistic hypothesis. | Concrete constraints cited back in `§3` (`As shown in §2.2...`) + hypotheses tested in `§4`. |
| **`Method Core (§3.1–§3.3)`** | Upstream constraints 1-to-1 | Present unified mechanisms with explicit callbacks; minimal purposeful equations; implementation helpers cleanly separated. | Named components, knobs, and falsifiable hypotheses handed to `§4`. |
| **`Experiments (§4)`** | `Method` promises + ruler | Follow chosen rhythm; close every planted hypothesis; pair with behavioral/visual proof. | Complete logical closure with zero untested claims or orphan modules. |

---

## 6. Four Reusable Diagnostic Probe Archetypes

| Archetype | What It Exposes | Execution Protocol |
| :--- | :--- | :--- |
| **1. Decoupled Oracle / Depth Sweep** | Where the ideal signal lives even if naive extraction is costly. | Freeze action point (`K=2` or fixed budget), sweep ONLY guidance signal (`layer D` or oracle similarity); disclose compute-decoupled scope upfront. |
| **2. Regime / Stage Breakdown** | Bottlenecks hidden by short benchmarks or FLOPs. | Sweep a realistic stress axis (response length `S`, query delay `0–256s`, video duration, budget `B`) and split wall-clock latency/error by stage. |
| **3. Contrastive Dual-Query Sensitivity** | Proves a representation is prompt-blind or drifting. | **ONE real frame + TWO maximally distinct queries (Q1 vs. Q2)** across depths (`Shallow / Middle / Deep`); near-identical masks expose prompt-blindness instantly. |
| **4. Operating-Table Template Anatomy** | Exposes a missing information slot at zero GPU cost. | Box the prior baseline's exact prompt template or formulation in `§3.1`, annotate its inputs, and highlight the missing carrier slot. |

**Anti-Patterns:** Never keep a decorative probe never cited in `§3`; never exceed 2 probes; never end a probe at a bare plot without a mechanistic hypothesis.

---

## 7. Compact Level-1 Section Checkpoints (For Advising Structural Edits)

- **Title**: Concrete mechanism + task, or crisp metaphor + clear goal. Zero empty prefixes (`Towards`, `Unleashing`, `Rethinking`).
- **Abstract (~150–190 words, 1 paragraph, 5 tight beats)**: Task & winning-arena constraint → 1–2 concrete gaps matching Intro 1-to-1 → unified method + exact component names → headline results + practicality edge.
- **Introduction (~1.2–1.5 pages + Page-1 Teaser)**: Tension → prior paradigms → 1–2 crisp gaps `(i), (ii)` → standalone italicized `We ask: *...*` → 1-to-1 unified method summary → verified results & scope (**avoid repetitive contribution bullets** unless venue requires them).
- **Related Work (2–3 bold-lead thematic paragraphs)**: Group by mechanism, never chronologically; end each paragraph on the structural gap we resolve.
- **Conclusion (~90–120 words, 1 paragraph)**: Core mechanism, verified headline gains, practical scope, and grounded outlook (put mandatory Limitations in its own clean neutral section, never as an apologetic dump in Conclusion).

---

## 8. Lightweight Multi-Session Anchor (`PAPER-STATE.md`, Strictly Optional)

Create or update a 1-page `PAPER-STATE.md` in the manuscript root **only** when the same paper spans multiple sessions or multi-section edits (never for quick single-passage queries). It is a compact regression guard shared across `mil-paper-story`, `mil-paper-exp`, and `mil-paper-review` — never copy long prose or chat transcripts into it:

```markdown
# Paper State — [Working Title / Venue]

## 1. Canonical Naming & Symbols
| Concept | Locked Term | Allowed Alias | Do Not Merge With |
| :--- | :--- | :--- | :--- |
| Core Stage 1 | Complementary Token Pruning | Comp. Prune | KV eviction |

## 2. Scientific Position Ledger (Keep Observations Separate From Decisions)
- [observation] Verified measurement + exact source path/table (never auto-upgrades to mechanism).
- [working] Position currently in draft (editing baseline; no confirmation needed for minor prose fixes).
- [accepted] Author-approved arena, mechanism framing, or scope boundary (cite when decided).
- [provisional] AI suggestion awaiting author approval (must NOT enter committed prose silently).

## 3. Superseded / Do Not Reintroduce (Auto-Checked by `tex_lint.py`)
- `old retired term` -> `locked canonical term` (reason/date)

## 4. Open Decisions & [TODO] Evidence Gaps
- [TODO] Missing probe / ablation / citation check + exact control needed.
```

**Precedence when sources disagree:** Primary logs/tables/code govern all facts and numbers; the author's latest explicit `[accepted]` decision governs framing and terminology within that evidence boundary; `PAPER-STATE.md` never overrides primary data.
