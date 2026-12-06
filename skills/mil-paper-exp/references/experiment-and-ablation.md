# Unified Experimental Design, Fairness Controls & Aligned Ablation Strategy

Every experiment in the paper must carry one explicit logical duty: **(1) isolate an overlooked bottleneck**, **(2) enforce apples-to-apples fairness**, **(3) establish broad SOTA/Pareto strength**, **(4) close every mechanistic hypothesis**, or **(5) dissect *where* and *why* gains happen**. Never dump miscellaneous logs.

---

## 1. Pre-Method Diagnostic Study Execution

When `mil-paper-story` places 1–2 diagnostic probes in `§2` (or `§3.1`), enforce:
1. **1-to-1 Alignment with Intro Gaps**: Study 1 isolates Gap `(i)`; Study 2 isolates Gap `(ii)`. Do not pad a disconnected third study.
2. **Clean Variable Control**: Hold backbone, budget, prompt protocol, and hardware fixed while sweeping ONE diagnostic axis (layer depth $\ell$, query delay $\Delta t$, response length $S$, budget $B$). If an oracle probe ignores compute cost, state that boundary upfront.
3. **Quantitative + Visual / Breakdown Pairing**: Never present a diagnostic study as a flat scalar table alone. Pair a trend curve with contrastive dual-query masks or a stage-by-stage latency/error breakdown.
4. **Plant a Downstream Verification Hook**: End every study with an explicit hypothesis (`We hypothesize that...`) that gets closed quantitatively in `§4`.

---

## 2. Fairness & Statistical Hygiene (Preempting Reviewer Attacks)

Neutralize the top 5 reviewer objections before they can be written:
1. **Exact Equivalent-Budget Control**: Define the apples-to-apples resource ruler in `Preliminaries` or `§4.1` (e.g., identical average retained tokens $\bar{R}$, fixed KV cap $B{=}4\text{K}$ per layer, identical fps).
2. **Same-Hardware, Same-Judge, Same-Protocol Pairing**: Never mix latency or accuracy across different GPU models, LLM judges, or mismatched protocols in one group without re-run reference rows. Mark subtle external-paper differences cleanly (`†`, `‡`).
3. **Transparent Base / Reference Anchors**: Always report the unpruned Upper Bound or standalone window/base baseline in muted gray or as the explicit reference row.
4. **Real Wall-Clock Efficiency (Not Just FLOPs)**: Report end-to-end wall-clock speed (`ms/video-s`, `tok/s`, standard first-token `TTFT`, peak VRAM) on idle, matched GPUs. Verify metric definitions directly against code so buggy logging never distorts your numbers.
5. **Statistical Significance & Honest Data Facts**:
   - Report uncertainty / significance (e.g., video/stream-clustered bootstrap 95% CI, marked `*`) where meaningful.
   - Verify dataset metadata facts (duration, frame count, span) against actual data rather than repeating hearsay from prior papers.

---

## 3. Main Results Matrix Design

1. **Group Baselines Logically** (by paradigm family OR by resource/compression regime):
   - *By paradigm*: e.g., `Query-time retrieval (unbounded O(T))` vs. `Fixed-budget streaming (O(1) KV)` → **`Ours`** at bottom.
   - *By budget / compression regime*: `Upper Bound (100%)` in muted gray → `Retain 192` → `Retain 128` → `Retain 64`.
2. **Prove Generality Across 2–3 Clean Axes**:
   - **Multi-backbone**: Put 2 primary backbones in the main table; move extra backbone validations to Appendix if main-body space is tight.
   - **Multi-regime**: Cover both general benchmarks and the stress regime where the mechanism shines, without padding low-signal datasets.
   - **Clean Consistent Abbreviations**: Keep short, natural labels consistent across prose, tables, and figures.

---

## 4. Consolidated Multi-Subtable Ablation Architecture (Kaiming-Style, Hardened)

**Never scatter ablations across 4–5 disconnected tables.** Consolidate core ablations into **ONE full-width `table*`** arranged as a **2×2 (4-subtable)** or **2×3 (6-subtable)** aligned grid.

### Slot Allocation: Hypothesis Closure First, Knobs Second

| Row / Slot | Purpose | Example |
| :--- | :--- | :--- |
| **Top Row `(a)–(c)` (Hypothesis & Component Proof)** | Directly closes core claims from `§2`/`§3`: **(a)** core mechanism / paradigm swap on identical base, **(b)** component build-up or dual-mechanism synergy, **(c)** scoring criterion / anchor depth / initialization proof. | `(a)` Backbone vs. Twig at fixed depth `D=K+T` OR `Baseline → +C1 → +C2 → Full`; `(b)` Synergy pair; `(c)` Anchor depth `L0..L26` or similarity kernel choice. |
| **Bottom Row `(d)–(f)` (Sensitivity, Boundary & Scaling)** | Maps capacity saturation, counter-intuitive boundary points (`N=0` collapse, `r=1.0` vs `r=0.5`), and trade-off sweet spots (`T`, `K`, pruning ratio, budget `B`). | `(d)` Ratio / depth sweep; `(e)` Key knob trade-off; `(f)` Secondary choice leave-one-out. |

### 6 Strict Ablation Quality Rules

1. **Visual Alignment & Equal Font Size**: Subtables in the same row MUST share the exact same font size (`\scriptsize` or `\footnotesize`), `\tabcolsep` discipline, and matched row counts so `\toprule` and `\bottomrule` align cleanly.
2. **Exact Nomenclature Lock with `§3`**:
   - Every ablation row MUST use a canonical component name defined in `§3` or a recognized baseline name.
   - **Ban** ad-hoc abbreviations (`w/o temp. group.`, `same intervals`) that invent phantom modules.
   - **Ban** bare cryptic `✓`/`×` inside row names unless a column header explicitly defines them.
3. **Consistent Logical Row Ordering**:
   - *Subtractive / replacement*: Default full method on Row 1 (or bottom highlighted row consistently across ALL subtables), descending systematically.
   - *Additive build-up*: Base baseline → `+ C1 → + C2 → + C3 (Full)`.
   - Use the **exact same default highlight row color** (`\rowcolor{mildefault}`, synced to the paper's chosen `assets/themes/` theme!) across every subtable.
4. **Do Not Waste Ablation Slots on Pure Systems Helpers**: Async CUDA stream overlap or index sharing belongs in `§3` Implementation Details / latency breakdown, not as a forced ablation table.
5. **Pair Diagnostic Columns When Available**: Adding `hit rate`, `ms/video-s`, or `RelSpd` next to accuracy makes causal attribution unmistakable.
6. **3-Step Prose Discussion Pattern per Subtable** (advised to the user before drafting):
   - *Control & Comparison* (1 sentence) → *Key Contrast* (1 sentence) → *Mechanism & Default Justification* (1–2 sentences).

---

## 5. Deep Behavioral & Qualitative Closure

Pair aggregate tables with **one** high-leverage visual/behavioral proof (executed via `mil-paper-chart`):
- **Controlled Stress / Scaling Visual**: Delay-forgetting curve, budget scaling (`2K–8K`), or speed–accuracy Pareto frontier.
- **Behavioral Partition Pair**: Split test cases by base-model outcome (`preserved easy` / `corrected medium` / `rescued hard`).
- **Contrastive Qualitative Visual Grid**: 2 clean cases (`Input + Prompt | Rival 1 | Rival 2 | Ours`) overlaying kept tokens/attention with predicted answer + `✗`/`✓`.
