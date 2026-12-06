# Pragmatic MIL Critique, Anti-Overpackaging & LaTeX Style Reference

Used by `mil-paper-review` both to **diagnose drafts accurately** (default Advisor Mode) and to **execute crisp English/LaTeX edits** when explicitly authorized by the author.

---

## 1. Core Prose Ethos: Understated, Evidence-Bound Engineering Science

- **Understated Precision**: Describe concrete mechanisms (`paired 50% pruning`, `single-layer anchor`, `lightweight branch`), not marketing adjectives.
- **Arena Discipline**: Abstract and Intro must open on the exact problem axis where the paper genuinely wins — never lead with a buzzword regime where baselines tie or beat us.
- **High Signal Density**: Cut throat-clearing openers (`In recent years...`, `It is widely acknowledged...`). Start paragraphs with concrete subjects, actions, or structural contrasts.
- **Visible Causal Signposting**: Make topic sentences scannable (`Despite ...`, `We ask: ...`, `To this end, ...`, `To understand why ..., ...`). Never stop at reporting a number delta without explaining *why* it happens.

---

## 2. Seven Recurring Failure Modes to Diagnose (Anti-Defensive AND Anti-Overpackaging)

| Failure Mode | Typical Red Flag in Draft | Advisory Direction (What to Recommend) |
| :--- | :--- | :--- |
| **1. Defensive Apology** | *"Unfortunately, our method slightly underperforms Baseline X on Dataset C by 0.4%..."* | Lead with the dominant verified win across matched benchmarks; reframe the edge case neutrally as an explicit regime boundary (e.g., short clips already fitting inside a sliding window). |
| **2. Concept Inflation / Over-Packaging** | *"We propose a unified mechanistic paradigm enforcing spatiotemporal invariants..."* | Strip buzzwords down to the real operations (`paired 50% pruning + logarithmic quotas + local joint-KV selection`). Inflated words trigger harsher reviewer scrutiny. |
| **3. Forced Spin on Ties ("不说输")** | *"Although ablation B drops only 0.2% (p=0.41), this confirms indispensable synergy..."* | Ask user whether to drop/move the micro-ablation to Appendix, or state neutrally: *"Variants A and B lie within noise (-0.2%, n.s.); we retain the simpler parameter-free choice."* |
| **4. Work-Log Narration** | *"We first tried raw logits, which failed, so we then tested cosine similarity..."* | Flip from chronology to causal hypothesis: state *why* fused features should preserve semantics, then cite the ablation proving they beat raw logits. |
| **5. Number-Reciting Ablation** | *"When T=1, acc is 93.9... When T=2, acc is 95.2... When T=3, acc is 96.0..."* | Compress row recitals into trajectory + saturation mechanism + why the default hits the sweet spot. |
| **6. Contribution Bullet Dump** | *"Our main contributions are: (1)... (2)... (3)..."* | Unless venue requires bullets, recommend cutting them and closing Intro with gaps `(i)/(ii)` → `We ask:` → 1-to-1 mechanism summary → verified results & scope. |
| **7. Adversarial / Vague Related Work** | *"Method A is bad because it ignores decoding."* | Shift to respectful structural contrast (*"While these methods accelerate prefilling, decoding speedup saturates under KV caching..."*). |

### Banned Expressions & Mechanical Traps (Flag in Review)
- **AI-slop hype**: `Without bells and whistles`, `delve`, `tapestry`, `unprecedented`, `revolutionary`, `game-changing`, `paradigm shift`, `meticulously`, `seamlessly`, `leverage the immense power of`, `intricate interplay`, `pivotal role`, `holistic landscape`, `comprehensive` / `exhaustive` (unless literally exhaustive).
- **Self-weakening hedges (about our method)**: `unfortunately`, `regrettably`, `merely`, `only achieves a modest`, `falls short`, `suffers from severe limitations`.
- **Punctuation & consistency traps**:
  - Stacked em-dashes (`---` / `--`) in the same paragraph → replace with commas, parentheses, or split sentences.
  - Literal Chinese-to-English phrasing (*"do an experiment on"*, *"very obvious gap"*, *"a lot of"* → *"evaluate on"*, *"clear margin"*, *"substantial"*).
  - Drifting abbreviations (`OVBench` vs `OV`, noisy parenthetical baseline defaults like `HERMES (+3PQ)`).

---

## 3. Pre-Submission Reviewer Audit Checklist (Mode B)

1. **Arena & Claim Alignment**: Does the Abstract promise anything that `§4` fails to win on? Does every Intro gap `(i)/(ii)` match an upstream probe and a downstream experiment?
2. **Orphan Audit**: Are there symbols introduced in `Preliminaries` never used in `§3`, modules in `§3` missing from `§4` ablations, or names in figures/tables that differ from `§3`?
3. **Fairness Attack Surface**: Any mixed GPUs, mismatched LLM judges, unstated sampling differences, or missing reference baselines?
4. **Prose & Visual Sync**: Does every figure caption hold true for *every* plotted point/row? Do tables and figures use the same method names and default shading?

---

## 4. Clean Academic Phrasebank (For Approved Edits or Short Hook Examples Only)

- **Tension Pivot**: `Despite strong results on [regime A], existing approaches face two coupled limitations: (i) ...; and (ii) ...`
- **Diagnostic Question**: `We ask: *Can [simple mechanism] resolve both [gap i] and [gap ii] without [costly requirement]?*`
- **Method Intro**: `To address these limitations, we present **[Name]**, a [training-free / lightweight] framework for [task]. Specifically, [Component 1] addresses (i) by ..., while [Component 2] addresses (ii) by ...`
- **Verified Results & Scope**: `Across [N] benchmarks under identical [control], [Name] improves [Metric] by [+X.X] over [Baseline] while running [Y.Y]× faster. On [short regime], [Name] matches [window baseline] while avoiding [cliff] once inputs exceed [threshold].`
- **Ablation Transition**: `Table X reveals three trends. First, ... Second, ... Finally, ... We attribute this behavior to two factors: (i) ..., while (ii) ...`

---

## 5. LaTeX House Conventions

- Cross-references: `§\ref{sec:...}` (or `Section~\ref{sec:...}` per venue), `Eq.~(\ref{eq:...})`, `Figure~\ref{fig:...}`, `Table~\ref{tab:...}`.
- Inline headers: `\paragraph{Title.}` or `\noindent\textbf{Title.}` rather than vertical-space-heavy `\subsubsection`.
- Tight inline assignments: `$K{=}10$`, `$B{=}4\text{K}$`, `$\ell{=}L/2$`, `$r{=}0.5$`.
- Emphasis: **Bold** for method name on first Intro mention, inline headers, and best verified table numbers; *Italic* for `We ask: *...*`, newly defined terms on first use, and sparing lexical contrast.
