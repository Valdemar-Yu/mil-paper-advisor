# Unified Experimental Design, Fairness Controls & Aligned Ablation Strategy

Every experiment in the paper must carry one explicit logical duty: **(1) isolate an overlooked bottleneck**, **(2) enforce apples-to-apples fairness**, **(3) establish broad SOTA/Pareto strength**, **(4) close every mechanistic hypothesis**, or **(5) dissect *where* and *why* gains happen**. Never dump miscellaneous logs.

---

## 1. Pre-Method Diagnostic Study Execution

When the Paper-Adaptive Router places 1–2 diagnostic probes in `§2` (or `§3.1`), enforce:
1. **1-to-1 Alignment with Intro Gaps**: Study 1 isolates Gap `(i)`; Study 2 isolates Gap `(ii)`. Do not add a third disconnected study.
2. **Clean Variable Control**: Hold backbone, budget, prompt protocol, and hardware fixed while sweeping ONE diagnostic axis (layer depth $\ell$, query delay $\Delta t$, response length $S$, cache budget $B$). If an oracle probe ignores compute cost, state that boundary in one upfront sentence.
3. **Quantitative + Visual / Breakdown Pairing**: Never present a diagnostic study as a flat scalar table alone. Pair a trend curve with either contrastive dual-query visual masks (1 keyframe + Q1 vs. Q2) or a stage-by-stage latency/error breakdown (`ViT / Prefill / Cache` or `Prefilling / Decoding`).
4. **Plant a Downsteam Verification Hook**: Close every study with an explicit hypothesis (`We hypothesize that...`) that gets closed quantitatively in `§4` (e.g., middle-layer peak verified across `L0/L2/L8/L14/L20/L26`; latency bottleneck paid off on full end-to-end Pareto plot).

---

## 2. Fairness & Statistical Hygiene (Preempting Reviewer Attacks)

Neutralize the top 5 reviewer objections before they can be written:

1. **Exact Equivalent-Budget / Resource Control**: Define the apples-to-apples resource ruler in `Preliminaries` or `§4.1` (e.g., identical average retained tokens $\bar{R}$, identical fixed visual KV cap $B{=}4\text{K}$ per layer, identical frame sampling fps).
2. **Same-Hardware, Same-Judge, Same-Protocol Pairing**: Never compare latency or accuracy across different GPU models, different LLM judges, or mismatched input protocols in the same table group without explicit re-run reference rows. Mark any subtle external-paper protocol differences with clean footnotes (`†`, `‡`).
3. **Transparent Base / Reference Anchors**: Always report the unpruned Upper Bound or standalone base/window baseline (`SWA`, `Base-Model-7B`, or standalone `Stage-1`) in muted gray or as the explicit reference row so reviewers see the exact marginal gain.
4. **Real Wall-Clock Efficiency (Not Just FLOPs)**: Report end-to-end wall-clock speed (`ms/video-s`, `tok/s`, standard first-token `TTFT`, peak VRAM) measured on idle, matched GPUs. Verify metric definitions against code (e.g., standard first-token TTFT vs. second-token decode-inclusive timing) so you never penalize yourself with buggy logging!
5. **Statistical Significance & Honest Data Facts**:
   - Report uncertainty / significance (e.g., video/stream-clustered bootstrap 95% CI, marked with `*`) where appropriate.
   - Double-check dataset metadata facts (mean duration, frame count, query span) directly against actual data rather than repeating loose hearsay from prior papers.

---

## 3. Main Results Matrix Design

1. **Group Baselines Logically** (by paradigm family OR by resource/compression regime):
   - *By paradigm*: e.g., `Query-time retrieval (unbounded O(T))` vs. `Fixed-budget streaming (O(1) KV)` → **`Ours`** at bottom.
   - *By compression / memory regime*: `Upper Bound (100%)` in muted gray → `Retain 192` → `Retain 128` → `Retain 64` (showing our margin widens under tight budgets!).
2. **Prove Generality Across 2–3 Clean Axes**:
   - **Multi-backbone**: Put 2 primary backbones (e.g., `Qwen2.5-VL-7B` + `LLaVA-OV-7B`) in the main table; place extra backbone validations (e.g., `Qwen3-VL`) in Appendix if space is tight.
   - **Multi-regime**: Explicitly cover both short/general benchmarks and the long-horizon / stress regime where our core mechanism shines (e.g., `RVS-Ego` + `RVS-Movie` + `OVO-Bench`), without padding low-signal benchmarks that add clutter without new insight.
   - **Clean Benchmark Abbreviations**: Keep short, natural labels (`OV`, `RVS-Ego`, `RVS-Movie`, `StreamingBench`) consistent across prose, tables, and figures.

---

## 4. Consolidated Multi-Subtable Ablation Architecture (Kaiming-Style, Hardened)

**Never scatter ablations across 4–5 disconnected tables.** Consolidate all core ablations into **ONE full-width `table*`** arranged as a **2×2 (4-subtable)** or **2×3 (6-subtable)** aligned grid.

### Slot Allocation: Hypothesis Closure First, Knobs Second

| Row / Slot | Purpose | Example |
| :--- | :--- | :--- |
| **Top Row `(a)–(c)` (Hypothesis & Component Proof)** | Directly closes the core causal claims from `§2`/`§3`: **(a)** core mechanism / paradigm swap on identical base, **(b)** component build-up or synergy between dual mechanisms, **(c)** scoring criterion / anchor choice / initialization proof. | `(a)` Backbone vs. Twig at fixed depth `D=K+T` OR `HERMES` vs. `HERMES + Log-Time` vs. `+ Joint KV` vs. `+ Comp. Prune`; `(b)` Pruning vs. SSD synergy; `(c)` Anchor layer `L0/L2/L8/L14/L20/L26` or similarity kernel choice. |
| **Bottom Row `(d)–(f)` (Sensitivity, Boundary & Scaling)** | Maps capacity saturation, counter-intuitive boundary points (`N=0` collapse, `r=1.0` vs `r=0.5`), and trade-off sweet spots (`T`, `K`, pruning ratio, budget `B`). | `(d)` Pruning ratio / depth sweep; `(e)` Key knob trade-off (`K` or `N × T`); `(f)` Add-on / secondary choice leave-one-out. |

### 6 Strict Ablation Quality Rules (From Real Submission Audits)

1. **Visual Alignment & Equal Font Size**: Every subtable in the same row MUST share the **exact same font size** (`\scriptsize` or `\footnotesize`), **exact same `\tabcolsep` discipline**, and **matched row counts** so `\toprule`, `\midrule`, and `\bottomrule` align cleanly across the page!
2. **Exact Nomenclature Lock with `§3`**:
   - Every ablation row MUST use either an explicit component name defined in `§3` or a recognized baseline name (`HERMES`, `SWA`).
   - **Ban** ad-hoc invented abbreviations (`w/o temp. group.`, `same intervals`) that look like phantom modules never introduced in `§3`. Prefer transparent operational phrasing (`Single-pool eviction`, `HERMES + Log-Time Allocation`) and always use the canonical default method name (`Dionysius-0.75`, not internal shorthand like `Joint KV cov.`).
   - **Ban** cryptic bare `✓` / `×` markers in parentheses unless a dedicated column header explicitly defines what each checkmark toggles.
3. **Consistent Logical Row Ordering**:
   - *Subtractive / Replacement subtables*: Place our **default full method on Row 1** (or consistently on the bottom highlighted row across ALL subtables), descending systematically as one mechanism is removed or replaced — never scramble order arbitrarily.
   - *Additive build-up subtables*: Start from the base/window baseline (`SWA` / `Base`) and stack `+ Component 1 → + Component 2 → + Component 3 (Full)`.
   - Lock the **same default highlight row** (`\rowcolor{mildefault}`, synced to `mil-paper-drawing`'s signature pastel tint!) across EVERY subtable.
4. **Do NOT Waste Ablation Slots on Pure Engineering Helpers**: Engineering optimizations like async CUDA stream overlap belong in `§3` Implementation Details / runtime breakdown, not as a standalone ablation subtable (unless a reviewer explicitly questions them in rebuttal).
5. **Include Intermediate Diagnostic Metrics When Possible**: Pairing a diagnostic column (`hit rate`, `Stage-1 acc`, `ms/video-s`, `RelSpd`) alongside final accuracy makes causal attribution airtight.
6. **3-Step Prose Discussion per Subtable** (1 compact `\paragraph{Title.}` per subtable):
   - **Control & Comparison** (1 sentence): What is varied and what is held fixed.
   - **Key Contrast** (1 sentence): Default vs. decisive extreme / rival swap.
   - **Mechanism & Default Justification** (1–2 sentences): *Why* the curve saturates, drops, or peaks, and why the default choice holds.

---

## 5. Deep Behavioral & Qualitative Closure

Pair aggregate tables with **one** high-leverage visual/behavioral proof (handed to `mil-paper-drawing` for rendering):
- **Controlled Stress / Scaling Visual**: Delay-forgetting curve (`0–256s`), memory scaling (`2K–8K` showing `2K ours > 8K baseline`), or speed–accuracy Pareto frontier.
- **Behavioral Partition Pair**: Split test cases by base-model outcome (`keep top-1` / `top 2–K` / `beyond top-K`) to prove gains concentrate on genuinely hard rescues rather than luck.
- **Contrastive Failure-Case Visual Grid**: 2 clean cases (`Image + Prompt | Rival 1 | Rival 2 | Ours`) overlaying attention/kept tokens with explicit predicted answer + `✗`/`✓`.
