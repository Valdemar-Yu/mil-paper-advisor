# Pragmatic MIL Writing Style, Anti-Overpackaging & LaTeX Polishing Guide

Distilled from MILVLG publications and hardened against both **defensive student writing** and **AI-slop over-packaging**.

---

## 1. Core Prose Ethos: Confident, Restraint-First Engineering Science

Strong AI/CV/ML papers sound neither timid nor like a product launch:
- **Understated Precision**: Describe the method through concrete actions (`paired 50% pruning`, `single-layer anchor`, `lightweight branch`), not marketing adjectives. Let controlled numbers and clean mechanisms carry authority.
- **Arena Discipline**: Open the Abstract and Introduction strictly on the problem axis where your method genuinely excels. Never lead with a buzzword regime (e.g., *"real-time streaming"*) if your numbers only tie or trail baselines on that axis while dominating on long-horizon accuracy under bounded memory.
- **High Signal Density**: Delete throat-clearing openers (`In recent years, with the rapid development of...`, `It is widely acknowledged that...`). Start paragraphs with concrete subjects, actions, or structural contrasts.
- **Visible Causal Signposting**: Make topic sentences and bold inline headers scannable (`Despite ...`, `We ask: ...`, `To this end, ...`, `To understand why ..., ...`). Never stop at reporting a delta (`A beats B by 2.4%`) without stating the mechanism (`This occurs because ...`, `which reflects two factors: (i) ..., and (ii) ...`).

---

## 2. Two-Sided Writing Guardrail: Anti-Defensive AND Anti-Overpackaging

When editing a manuscript, eliminate **both** extremes — timid self-sabotage AND inflated hype:

| Failure Mode | Typical Bad Draft | Pragmatic MIL Rewrite | Why It Works |
| :--- | :--- | :--- | :--- |
| **1. Defensive Apology** | "Unfortunately, our method slightly underperforms Baseline X on Dataset C by 0.4% and adds minor overhead." | "Across six benchmarks, our method achieves the highest overall accuracy (96.0% vs. 95.2%) while reducing ingestion latency to 37.7 ms/s; on short-horizon clips where a 22s sliding window already fits the full clip, performance matches SWA." | Leads with the dominant verified gain; states boundary conditions neutrally without apologizing. |
| **2. Concept Inflation / Over-Packaging** | "We propose a unified mechanistic paradigm enforcing spatiotemporal invariants through an adaptive memory-refresh framework." | "We combine paired complementary 50% visual pruning with logarithmic time-interval quotas and local joint-KV selection at a single middle layer." | Reviewers punish inflated abstraction with harsher theoretical scrutiny; plain mechanism wording earns immediate trust. |
| **3. Forced Spin on Ties ("不说输")** | "Although ablation B drops only 0.2% (p=0.41), this still demonstrates the indispensable synergy of our carefully engineered schedule." | *(Either drop the irrelevant micro-ablation / move to appendix, or write neutrally)*: "Variants A and B perform within statistical noise (-0.2%, n.s.); we retain the simpler parameter-free midpoint." | Refuses to fabricate significance out of noise; keeps claims strictly inside evidence bounds. |
| **4. Work-Log Narration** | "We first tried raw logits, which failed, so we later tested cosine similarity on fused features and observed better results." | "Because fused features are linearly projected for prediction, we hypothesize they preserve answer semantics alongside multimodal context. Table 1d confirms that fused-feature retrieval outperforms raw logits (60.84% vs. 60.40%)." | Leads with causal logic and turns earlier alternatives into clean ablation controls. |
| **5. Number-Reciting Ablation** | "When T=1, acc is 93.9 and speed is 154.1. When T=2, acc is 95.2 and speed is 152.6. When T=3, acc is 96.0..." | "A single layer (T=1) maximizes speed but limits token-selection accuracy. Increasing to T=3 reaches 96.0% with minimal latency change, while T=4 degrades both metrics as selection gains saturate and overhead grows linearly." | Compresses raw rows into trajectory + causal mechanism + default justification. |
| **6. Contribution Bullet Dump** | "Our main contributions are: (1) We identify... (2) We propose... (3) Extensive experiments show..." | *(Remove bullets)* Close Intro cleanly with gaps `(i)/(ii)` → `We ask:` → 1-to-1 mechanism paragraph → concrete verified results & practicality paragraph. | Avoids repeating the Abstract verbatim and saves 12–18 lines on Page 2. |
| **7. Adversarial / Vague Related Work** | "Method A is bad because it ignores decoding. Method B fails on long videos." | "While these methods accelerate prefilling, their decoding speedup remains limited under KV caching. Conversely, speculative methods require a separate small model sharing the exact vocabulary." | Respectful, structural critique that makes our design look necessary rather than hostile. |

### Banned Expressions & Style Traps
Flag and strip during polishing:
- **AI-slop & cliché hype**: `Without bells and whistles`, `delve`, `tapestry`, `unprecedented`, `revolutionary`, `game-changing`, `paradigm shift`, `meticulously`, `seamlessly`, `leverage the immense power of`, `intricate interplay`, `pivotal role`, `holistic landscape`, `comprehensive` / `exhaustive` (unless literally exhaustive).
- **Self-weakening hedges** (about *our* method): `unfortunately`, `regrettably`, `merely`, `only achieves a modest`, `falls short`, `suffers from severe limitations`.
- **Punctuation & Chinglish traps**:
  - Avoid **excessive em-dashes (`---` / `--`)** in prose (especially stacked pairs in one paragraph — use clean commas, parentheses, or separate sentences).
  - Eliminate colloquial or literal Chinese-to-English phrasing (e.g., *"do an experiment on"*, *"very obvious gap"*, *"a lot of"* → *"evaluate on"*, *"clear margin"*, *"substantial"*).
  - Never invent ad-hoc non-standard abbreviations for benchmarks or modules (`OVBench` → `OV` or full name consistently; drop noisy parenthetical baseline notes like `HERMES (+3PQ)` when 3 pseudo-queries are simply HERMES's default protocol).

---

## 3. Clean Academic Phrasebank (Structural Templates, Adapt Naturally)

### A. Opening & Tension Pivot
- `[Task/Models] must [core constraint], yet [structural bottleneck] limits performance once [realistic regime].`
- `Despite strong results on [regime A], existing approaches still face two coupled limitations: (i) ...; and (ii) ...`

### B. Diagnostic Question (`We ask:`)
- `We ask: *Can [simple mechanism] resolve both [gap i] and [gap ii] without [costly requirement]?*`
- `We ask: *Does [signal A] remain informative under [stress regime], and where does [baseline] break down?*`

### C. Introducing the Unified Method
- `To address these limitations, we present **[Name]**, a [training-free / lightweight / simple] framework for [task].`
- `Specifically, [Component 1] addresses (i) by ..., while [Component 2] addresses (ii) by ...`
- `Compared with prior [baseline family], [Name] both improves [Metric 1] by ... and reduces [Cost Metric] by ...`

### D. Reporting Verified Results & Scope
- `Across [N] benchmarks under identical [budget/hardware] controls, [Name] improves [Primary Metric] by [+X.X] over [Strongest Baseline] while running [Y.Y]× faster.`
- `Even at [1/4 budget, e.g., 2K], [Name] exceeds [Baseline] at [full budget, 8K] ([num] vs. [num]).`
- `On short-horizon inputs where the full clip fits within [window], [Name] matches [window baseline] while avoiding [cliff] once inputs exceed [threshold].`
- `Because [Name] requires no additional training or external calibration, it plugs directly into frozen [backbone families].`

### E. Analytical & Ablation Transitions
- `To isolate the source of this gain, we evaluate ...`
- `Table X reveals three trends. First, ... Second, ... Finally, ...`
- `We attribute this behavior to two factors: (i) ... saturates beyond ..., while (ii) ... grows linearly with ...`
- `These measurements confirm our hypothesis in §X.Y and motivate using [default] across all main experiments.`

---

## 4. LaTeX Micro-Conventions (House Style)

1. **Cross-references**: Sections `§\ref{sec:...}` (or `Section~\ref{sec:...}` if venue forbids `§`); equations `Eq.~(\ref{eq:...})` or `(\ref{eq:...})` consistently; figures and tables capitalized `Figure~\ref{fig:...}`, `Table~\ref{tab:...}`, `Table~\ref{tab:ablation}(a)`.
2. **Inline Paragraph Headers**: Use `\paragraph{Title.}` or `\noindent\textbf{Title.}` for Related Work themes, Method sub-steps, and per-subtable ablation discussions rather than burning vertical space on `\subsubsection`.
3. **Compact Math in Prose**: Keep inline hyperparameter assignments tight (`$K{=}10$`, `$B{=}4\text{K}$`, `$\ell{=}L/2$`, `$r{=}0.5$`) to prevent ugly line breaks.
4. **Emphasis Discipline**:
   - **Bold**: Method name at first appearance in Intro, inline paragraph headers, best verified numbers in tables (underline second-best only if genuinely helpful).
   - *Italic*: Standalone `We ask: *...*` question, newly defined technical terms on first use, and sparing lexical contrast (`a *single* middle layer`).
5. **High-Value Footnotes**: Use sparingly for notation simplifications, protocol clarifications (e.g., exact TTFT definition vs. prior repo logging), or compute reproducibility comparisons.
6. **Boxed Templates / Algorithms**: When the method modifies a prompt template or compact algorithm, show the exact structure in a clean single-rule `\fbox` / `algorithm` block with changed lines clearly highlighted.
