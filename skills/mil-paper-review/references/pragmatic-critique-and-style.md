# Pragmatic MIL Critique, Bridge Audit, Rhythm Protection & LaTeX Style Reference

Used by `mil-paper-review` to **diagnose drafts with scientific precision** (default Advisor Mode) and to **execute verified English/LaTeX edits** when explicitly authorized by the author.

---

## 1. Two-Axis Review Model (Fidelity Before Fluency)

Always keep two axes distinct when diagnosing a passage or section:

1. **Axis 1 — Scientific Fidelity (Hard Boundary, Always First)**:
   - **Exact content**: Numbers, units, signs, datasets, hardware conditions, citation keys, and `\ref` targets match primary logs/tables.
   - **Causal & scope calibration**: Keep `Observation` (what changed), `Intermediate Inference` (why), and `Claim / Implication` (scope) visibly distinct. Association, co-location, temporal order, or model fit does NOT independently prove causation or mechanism.
   - **Weakest-link rule**: A conclusion can never be stronger than the weakest supported link in its chain. Never mask a missing control or unverified citation behind smoother prose.
2. **Axis 2 — Argument, Rhythm & Naturalness (Inside Axis 1 Boundaries)**:
   - **Understated precision**: Describe concrete operations (`paired 50% pruning`, `single-layer anchor`), not marketing adjectives.
   - **Arena discipline**: Open Abstract and Intro strictly on the regime where our method genuinely wins.
   - **High signal density**: Cut throat-clearing openers (`In recent years, with the rapid development of...`); open paragraphs with concrete subjects, contrasts, or questions.

---

## 2. Sentence-Level Bridge Audit ("去连接词检验")

For substantive paragraphs (especially Method motivation, Diagnostic Study takeaways, and Experiment analysis), audit non-obvious adjacent sentence pairs before suggesting prose polish:

1. **State the shortest supported chain**: `Observation (E1) → Intermediate Inference → Claim`, marking each link `supported`, `provisional`, or `missing`.
2. **Connector-removal test**: Temporarily strip surface markers (`Therefore`, `However`, `Thus`, `Moreover`, `因此`, `基于此`). If the logical connection disappears, the draft is relying on a decorative connector to hide a missing inferential step.
3. **Repair rule**: Do NOT swap `Therefore` for `Consequently`. Either add the smallest content-bearing inference supported by the data, bound the claim down to observation (`increases` / `is consistent with`), or mark `[TODO: 补机制验证]`.

*Example:* `Accuracy rises by +3.4% under 4K KV. Therefore, our pruning eliminates attention sink drift.` → **Missing bridge**: aggregate accuracy gain does not prove sink-drift elimination unless linked to an explicit attention-mass or layer-probe measurement. Advise either inserting the anchor-layer probe callback (`§2.2`) or tightening the sentence to the measured effect.

---

## 3. Section-Scale Rhythm Audit & Function-First Protection

Single-sentence polishing misses the most recognizable AI-style defect: **cross-paragraph template repetition**. When auditing a subsection or `3+` connected paragraphs:

1. **Catch Repeated Paragraph Molds**: Flag adjacent paragraphs mechanically cycling through the same 4-beat machine (`topic sentence → raw metric dump → abstract interpretation → generic takeaway`) or consecutive `First, ... Second, ... Third, ...` scaffolds when the science is not genuinely parallel. Recommend recasting one into a causal chain, direct contrast, or grouped synthesis — **never disguise an unchanged mold by rotating synonyms**.
2. **Tiered Lexical Discipline (Zero False-Positive Banned-Word Hunting)**:
   - **Tier-1 Hype / AI-Slop (flag at count ≥ 1)**: `Without bells and whistles`, `delve`, `tapestry`, `unprecedented`, `revolutionary`, `game-changing`, `paradigm shift`, `meticulously`, `seamlessly`, `holistic`, `multifaceted`, `pivotal`, `paramount`, `underscore`, `showcase`, `intricate interplay`.
   - **Tier-1 Defensive Hedges (flag on *our* method)**: `unfortunately`, `regrettably`, `merely`, `only achieves a modest`, `falls short`, `suffers from severe limitations`.
   - **Tier-2 Common Academic Words (protect valid single use; flag ONLY when clustering)**: `crucial`, `comprehensive`, `robust`, `leverage`, `notably`, `importantly`, `highlight`, `remarkable`, `compelling`, `interplay`, `paradigm`, `landscape`. Keep `significant` when statistical and `robust` when naming a tested property.
   - **Structural Clutter**: Stacked em-dashes (`≥ 3` `---` in one paragraph), repeated trailing commentary participles (`, highlighting...`, `, underscoring...`), heavy parenthetical asides stuffed with multi-clause caveats, or code-like arrow chains (`24.5 → 11.2 → 3.8`) in prose where readable domain phrasing is clearer.
3. **Function-First Protection Before Recommending Any Deletion or Merge**:
   - Before suggesting cutting or compressing a redundant-looking sentence, name its **local AND cross-section function**:
     - Is it the **only** place a Figure, Table, Equation, or Appendix is introduced?
     - Does it carry a unique boundary condition, assumption, or citation that downstream sections rely on?
     - Will removing it leave a stranded demonstrative (`This process`, `These gains`) in the next sentence?
   - If nothing remaining absorbs that function, **repair the surface form instead of deleting the content**.

---

## 4. Seven Recurring Failure Modes to Diagnose

| Failure Mode | Typical Red Flag in Draft | Advisory Direction (What to Recommend) |
| :--- | :--- | :--- |
| **1. Defensive Apology** | *"Unfortunately, our method slightly trails Baseline X on Dataset C by 0.4%..."* | Lead with the dominant verified gain; frame the edge case neutrally as a concrete regime boundary (e.g., short clips already fitting inside a sliding window). |
| **2. Concept Inflation** | *"We propose a unified mechanistic paradigm enforcing spatiotemporal invariants..."* | Strip buzzwords to real operations (`paired 50% pruning + logarithmic quotas + joint-KV selection`). Inflated labels invite harsher theoretical attacks. |
| **3. Forced Spin on Ties ("不说输")** | *"Although ablation B drops only 0.2% (p=0.41), this proves indispensable synergy..."* | Recommend dropping/moving the micro-ablation to Appendix, or stating neutrally: *"Variants A and B perform within noise (-0.2%, n.s.); we retain the simpler parameter-free choice."* |
| **4. Work-Log Narration** | *"We first tried raw logits, which failed, so we then tested cosine similarity..."* | Flip chronology to causal hypothesis: explain *why* fused features retain semantics, then cite the ablation proving they outperform raw logits. |
| **5. Number-Reciting Ablation** | *"When T=1, acc is 93.9... When T=2, acc is 95.2... When T=3, acc is 96.0..."* | Compress row recitals into trajectory + saturation mechanism + default sweet spot. |
| **6. Contribution Bullet Dump** | *"Our main contributions are: (1)... (2)... (3)..."* | Unless venue mandates bullets, advise cutting them and closing Intro cleanly with gaps `(i)/(ii)` → `We ask:` → 1-to-1 mechanism summary → verified results & scope. |
| **7. Adversarial Related Work** | *"Method A is bad because it ignores decoding."* | Shift to respectful structural contrast (*"While these methods accelerate prefilling, decoding speedup saturates under KV caching..."*). |

---

## 5. Fast Deterministic Lint & Post-Edit Fidelity Gate (`scripts/tex_lint.py`)

Run automatically on local `.tex`/`.md` files during Mode B audits and Mode C edits (takes `<0.5s`, zero external dependencies):

```bash
# Pre-submission / section audit (auto-loads PAPER-STATE.md regression guards if present)
python3 ./scripts/tex_lint.py path/to/paper_dir --style-audit

# Deterministic post-edit fidelity check (catches dropped numbers, \cite, \ref, and modality drift)
python3 ./scripts/tex_lint.py compare path/before.tex path/after.tex
```

Always inspect any `[CHECK]` (mutated number/citation/ref) or `[ALERT]` (fewer hedges + more assertive verbs) from `compare` before handing back an approved edit.

---

## 6. Clean Academic Phrasebank & LaTeX House Conventions (For Hook Examples or Approved Edits)

- **Tension Pivot**: `Despite strong results on [regime A], existing approaches face two coupled limitations: (i) ...; and (ii) ...`
- **Diagnostic Question**: `We ask: *Can [simple mechanism] resolve both [gap i] and [gap ii] without [costly requirement]?*`
- **Method Intro**: `To address these limitations, we present **[Name]**, a [training-free / lightweight] framework for [task]. Specifically, [Component 1] addresses (i) by ..., while [Component 2] addresses (ii) by ...`
- **Verified Results & Scope**: `Across [N] benchmarks under identical [control], [Name] improves [Metric] by [+X.X] over [Baseline] while running [Y.Y]× faster.`
- **LaTeX Conventions**: Cross-refs `§\ref{sec:...}` / `Section~\ref{sec:...}`, `Eq.~(\ref{eq:...})`, `Figure~\ref{fig:...}`, `Table~\ref{tab:...}`; inline headers `\paragraph{Title.}`; tight math assignments `$K{=}10$`, `$B{=}4\text{K}$`; bold for method name on first Intro mention, inline headers, and best table numbers; italic for `We ask: *...*` and newly defined terms.
