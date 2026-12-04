# Figure Handoff Contract (`mil-paper-writing` → `mil-paper-drawing`) & LaTeX Table Blueprints

`mil-paper-writing` owns the **narrative role, claim verification, and table structure**. Once the story spine and data are locked, hand off every visual figure to the companion skill **`mil-paper-drawing`** using the contract below.

---

## 1. Figure vs. Table Allocation Guide

Before commissioning figures, decide whether each piece of evidence belongs in a **Figure** or a **Table**:

| Evidence Type | Best Format | Rationale |
| :--- | :--- | :--- |
| Paradigm contrast or 2-advantage overview (Page 1) | **Figure 1 (1-col Teaser)** | Instant 5-second visual hook; concrete sample beats prose. |
| Method architecture & 2–3 core mechanisms | **Framework Figure (2-col)** | Macro-to-micro zoom-cone walkthrough of backbone + core stages. |
| Diagnostic Pre-Study (layer sweep, delay cliff, latency split) | **Pilot Study Figure (1-col or 2-col)** | Trends, cliffs, and contrastive token masks are unreadable in tables. |
| Speed–accuracy trade-off or budget scaling (`2K–8K`) | **Pareto / Scaling Figure (2-col pair)** | Immediately shows Pareto dominance ("up and left") and flat/rising scaling. |
| Multi-backbone / multi-benchmark main SOTA numbers | **Main Comparison Table (`booktabs`)** | Exact multi-column numeric precision across 5–10 baselines. |
| Component ablations (4–6 controlled checks) | **Consolidated 2×2 / 2×3 Ablation `table*`** | Compact, row-aligned hypothesis closure + knob sweeps on half a page. |
| Dense incremental gain + scaling summary (when replacing a redundant mini-table) | **Dual-Panel Result Figure** | Frees table space and gives Section 4 visual rhythm (e.g., horizontal step-up bars + budget curves). |

---

## 2. The Structured Figure Brief (Handoff Payload to `mil-paper-drawing`)

Whenever `mil-paper-writing` finishes planning or revising a paper's figures, output one concise **Figure Brief** per figure for `mil-paper-drawing` to execute:

```markdown
### Figure Brief — Fig. X: [Short Descriptive Title]
- **Story Duty**: [Which §X.Y claim/gap/hypothesis this figure proves]
- **Placement & Span**: [Page N | 1-col (~3.25 in / 84 mm) OR 2-col (~6.88 in / 178 mm)]
- **Figure Archetype**: [Teaser Lane Comparison | Teaser Arch+Bars | Macro-Micro Framework | Hybrid Pilot (Qualitative+Curve) | Dual-Panel Pareto | Bar+Scaling Pair | Behavioral Pie+Bar]
- **Locked Paper Accent**: [Default: Botanical Sage Green (`#C5E5D7` fill / `#3D8672` line / `#1F5D4E` text), soft light-pastel system; Typography: Arial + italic math]
- **Concrete Grounding Sample** *(for Teaser / Framework / Qualitative)*: [Exact real frame/image scenario, Q1/Q2 text, concrete kept vs. pruned tokens, baseline `✗` vs. ours `✓`]
- **Primary vs. Secondary Content** *(for Framework)*:
  - Primary (90% area): [Exact 2–3 named mechanisms from §3 — backbone-agnostic]
  - Secondary (1-line footer strip): [Engineering details kept out of main boxes]
- **Verified Data & Exact Labels** *(for Quantitative Plots)*:
  - [Exact verified numbers, axis titles with units, sample size N, protocol/GPU note, exact method names matching §3/Tables]
  - [Explicitly flag any excluded/non-comparable rows so they are never mixed]
- **Caption Draft (1–2 sentences)**: [Self-contained takeaway tested against every plotted point/row]
```

---

## 3. Synchronized LaTeX `booktabs` Table Blueprints

Keep table highlight colors **100% locked** to `mil-paper-drawing`'s chosen paper accent (default: Botanical Sage `#E1F0EA`, matching `s1Header` in `common_preamble.tex`).

### Blueprint A: Consolidated 2×3 Aligned Ablation Grid (`booktabs` + `subcaption` + `colortbl`)

Rules: **ZERO vertical lines (`|`)**, identical font size across all subtables, matched row counts per row, canonical §3 component names, default row highlighted identically in every subtable.

```latex
\definecolor{mildefault}{HTML}{E1F0EA} % Locked to mil-paper-drawing s1Header (Botanical Sage)
\newcommand{\defaultrow}{\rowcolor{mildefault}}

\begin{table*}[t]
\centering
\scriptsize
\setlength{\tabcolsep}{4pt}
% --- Top Row: Hypothesis & Mechanism Closure (equal row counts across a, b, c) ---
\begin{subtable}[t]{0.31\linewidth}
  \centering
  \begin{tabular}{lcc}
    \toprule
    Variant & Metric 1 & Metric 2 \\
    \midrule
    \defaultrow \textbf{Method (default)} & \textbf{61.9} & \textbf{54.5} \\
    w/o Component 1 & 60.7 & 54.0 \\
    w/o Component 2 & 58.7 & 51.8 \\
    Baseline (matched) & 58.5 & 51.1 \\
    \bottomrule
  \end{tabular}
  \caption{\textbf{Core components.} Takeaway sentence.}
  \label{tab:abl_a}
\end{subtable}\hfill
\begin{subtable}[t]{0.31\linewidth}
  \centering
  % Same font size & same 4 data rows so \toprule / \bottomrule align cleanly
  \begin{tabular}{lcc}
    \toprule
    Criterion & Metric 1 & Metric 2 \\
    \midrule
    \defaultrow \textbf{Joint KV (default)} & \textbf{61.9} & \textbf{54.5} \\
    Key-only similarity & 60.1 & 53.2 \\
    Value-only norm & 59.4 & 52.6 \\
    HERMES + Log-Time & 58.7 & 51.4 \\
    \bottomrule
  \end{tabular}
  \caption{\textbf{Selection criterion.} Takeaway sentence.}
  \label{tab:abl_b}
\end{subtable}\hfill
\begin{subtable}[t]{0.31\linewidth}
  \centering
  % Same font size & same 4 data rows
  \begin{tabular}{lcc}
    \toprule
    Anchor Layer & Metric 1 & Metric 2 \\
    \midrule
    Shallow ($\ell{=}0$) & 60.3 & 53.1 \\
    Early ($\ell{=}2$) & 60.0 & 52.9 \\
    \defaultrow \textbf{Middle ($\ell{=}14$)} & \textbf{60.9} & \textbf{54.5} \\
    Deep ($\ell{=}26$) & 60.7 & 53.6 \\
    \bottomrule
  \end{tabular}
  \caption{\textbf{Anchor depth.} Takeaway sentence.}
  \label{tab:abl_c}
\end{subtable}

\vspace{6pt}
% --- Bottom Row: subtables (d), (e), (f) with equal row counts ---
\caption{\textbf{Ablation studies on [Backbone] under fixed [Control].} Best results are in \textbf{bold}; the default configuration ([params]) is shaded in \colorbox{mildefault}{sage}.}
\label{tab:ablation}
\end{table*}
```

### Blueprint B: Grouped Main Comparison Table (`Upper Bound` + Shaded Regime Bands)

```latex
\definecolor{bandgray}{HTML}{F2F4F7}
\definecolor{mildefault}{HTML}{E1F0EA}
\definecolor{sageText}{HTML}{1F5D4E}

\begin{table*}[t]
\centering
\scriptsize
\setlength{\tabcolsep}{4.5pt}
\begin{tabular}{lccccccc}
\toprule
\textbf{Method} & \textbf{Budget} & \textbf{Bench 1} & \textbf{Bench 2} & \textbf{Bench 3} & \textbf{Avg.} & \textbf{Latency (ms/s)} & \textbf{TTFT (ms)} \\
\midrule
\rowcolor{bandgray}
\multicolumn{8}{l}{\textit{Backbone A (e.g., Qwen2.5-VL-7B, matched GPU \& judge)}} \\
\textcolor{gray}{Upper Bound / Full} & \textcolor{gray}{$O(T)$} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} \\
SWA & 4K & 55.8 & 53.7 & 58.1 & 55.9 & 45.6 & 35.2 \\
HERMES & 4K & 58.5 & 51.1 & 57.8 & 55.8 & 57.4 & 36.5 \\
\rowcolor{mildefault}
\textbf{Ours (Default)} & 4K & \textbf{61.2} & \textbf{54.5} & \textbf{60.9} & \textbf{58.9} & \textbf{37.7} & \textbf{35.0} \\
\bottomrule
\end{tabular}
\caption{\textbf{Main comparison under identical $B{=}4\text{K}$ KV budget and matched hardware.} Best fixed-budget results are in \textbf{bold}.}
\label{tab:main}
\end{table*}
```
