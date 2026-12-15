# Figure vs. Table Allocation, Handoff Briefs & Theme-Synced LaTeX Tables

`mil-paper-exp` advises on **whether evidence belongs in a Figure or a Table**, verifies numbers and fairness, and hands off figure specs to **`mil-paper-diagram`** (framework/teaser/concept) or **`mil-paper-chart`** (quantitative plots & visual analysis).

---

## 1. Figure vs. Table Allocation Guide

| Evidence Type | Best Format | Target Skill |
| :--- | :--- | :--- |
| Paradigm contrast or Page-1 hook | **Fig. 1 Teaser** (`1-col`) | `mil-paper-diagram` |
| Method architecture & core mechanisms | **Framework Diagram** (`2-col`) | `mil-paper-diagram` |
| Prompt / formulation operating-table anatomy | **Boxed Anatomy Schematic** (`1-col` or `2-col`) | `mil-paper-diagram` / `mil-paper-chart` |
| Diagnostic Pre-Study (layer sweep, delay cliff, latency split, dual-query probe) | **Pilot / Visual Analysis Figure** (`1-col` or `2-col`) | `mil-paper-chart` |
| Speed–accuracy Pareto, budget scaling, step-up gains, radar/heatmap | **Quantitative Chart** (`1-col` or `2-col`) | `mil-paper-chart` |
| Multi-backbone / multi-benchmark SOTA numbers | **Main Comparison `booktabs` Table** | `mil-paper-exp` |
| 4–6 controlled mechanism & sensitivity checks | **Consolidated 2×2 / 2×3 Ablation `table*`** | `mil-paper-exp` |

---

## 2. Structured Figure Briefs (Isolated Handoff Payloads)

Keep **framework diagrams** and **experimental charts** strictly separated at handoff so raw experiment numbers, hyperparameters, and math derivations never leak into framework figures (and never lock layout topology or theme blindly — let the drawing skill co-design with the user!):

### Payload A — Clean Design Spec Handoff (to `mil-paper-diagram`)
*Strip out all experimental metrics, ablation tables, hyperparameters, code specifics, and formula derivations before passing this payload.*

```markdown
### Framework Design Spec — Fig. X: [Short Descriptive Title]
- **Target Skill**: `mil-paper-diagram`
- **Suggested Span & Placement**: [Page N | 1-col (~84 mm) OR 2-col (~178 mm) — confirm with user]
- **Paper Theme Reference**: [Chosen theme from `assets/themes/` if already locked, else "Co-decide with user"]
- **Pipeline Skeleton (High-Level Flow Only)**:
  - Input → [Stage / Module 1 (1–4 words)] → [Stage / Module 2 (1–4 words)] → Output
  - Key Arrows / Feedback Loops: [Concise flow directions only; no explanatory sentences]
- **Visual Metaphor / Grounding** *(optional)*: [e.g., 3-frame strip, token grid, memory slots; no raw prose]
- **Explicitly Excluded**: No experimental scores, no hyperparameters, no math derivations, no implementation details. *(For a hybrid Page-1 Teaser mini-card only: list the 1–2 author-approved headline numbers explicitly here.)*
- **Open Visual Decisions to Confirm with User**: [e.g., real frames vs. schematic blocks; visually unpack Module B vs. keep as clean block]
```

### Payload B — Quantitative Chart Brief (to `mil-paper-chart`)

```markdown
### Chart Brief — Fig. X: [Short Descriptive Title]
- **Target Skill**: `mil-paper-chart`
- **Story Duty**: [Which §X.Y claim, gap, or hypothesis this plot proves]
- **Suggested Span & Placement**: [Page N | 1-col (~84 mm) OR 2-col (~178 mm) — confirm with user]
- **Paper Theme Reference**: [Chosen theme from `assets/themes/` if already locked, else "Co-decide with user"]
- **Verified Data & Controls**:
  - [Exact verified numbers, axis units, N, hardware/protocol note, exact §3/Table method names]
  - [Any excluded / incomparable rows explicitly flagged]
- **Open Visual Decisions to Confirm with User**: [e.g., axis bounds, direct labels vs. legend, reference dashed line]
```

---

## 3. Theme-Synced LaTeX `booktabs` Table Blueprints

Match `\definecolor{mildefault}` to the paper's chosen theme from `assets/themes/`:
- `theme_sage` → `#E1F0EA` (Botanical Sage)
- `theme_slate_blue` → `#E3EDF7` (Academic Slate Blue)
- `theme_terracotta` → `#F9ECE0` (Warm Terracotta)
- `theme_lavender_teal` → `#ECE6F7` (Soft Lavender-Teal)
- `theme_monochrome_accent` → `#ECF1F4` (Minimalist Graphite + Accent)

### Blueprint A: Consolidated 2×3 Aligned Ablation Grid (`booktabs` + `subcaption` + `colortbl`)

Rules: **ZERO vertical lines (`|`)**, identical font size across all subtables, matched row counts per row, canonical `§3` names, same `\defaultrow` across every subtable.

```latex
\definecolor{mildefault}{HTML}{E1F0EA} % Sync with chosen assets/themes/theme_*.tex (mPriHeader)
\newcommand{\defaultrow}{\rowcolor{mildefault}}

\begin{table*}[t]
\centering
\scriptsize
\setlength{\tabcolsep}{4pt}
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
  \caption{\textbf{Core components.} Concise takeaway.}
  \label{tab:abl_a}
\end{subtable}\hfill
\begin{subtable}[t]{0.31\linewidth}
  \centering
  \begin{tabular}{lcc}
    \toprule
    Criterion & Metric 1 & Metric 2 \\
    \midrule
    \defaultrow \textbf{Criterion A (default)} & \textbf{61.9} & \textbf{54.5} \\
    Criterion B & 60.1 & 53.2 \\
    Criterion C & 59.4 & 52.6 \\
    Baseline + Step 1 & 58.7 & 51.4 \\
    \bottomrule
  \end{tabular}
  \caption{\textbf{Scoring criterion.} Concise takeaway.}
  \label{tab:abl_b}
\end{subtable}\hfill
\begin{subtable}[t]{0.31\linewidth}
  \centering
  \begin{tabular}{lcc}
    \toprule
    Anchor Depth & Metric 1 & Metric 2 \\
    \midrule
    Shallow ($\ell{=}0$) & 60.3 & 53.1 \\
    Early ($\ell{=}2$) & 60.0 & 52.9 \\
    \defaultrow \textbf{Middle ($\ell{=}14$)} & \textbf{60.9} & \textbf{54.5} \\
    Deep ($\ell{=}26$) & 60.7 & 53.6 \\
    \bottomrule
  \end{tabular}
  \caption{\textbf{Anchor layer.} Concise takeaway.}
  \label{tab:abl_c}
\end{subtable}
\vspace{6pt}
% Bottom row (d)–(f) with identical font size & matched row count
\caption{\textbf{Ablation studies under fixed [Control].} Best results are in \textbf{bold}; default configuration is shaded.}
\label{tab:ablation}
\end{table*}
```

### Blueprint B: Grouped Main Comparison Table

```latex
\definecolor{bandgray}{HTML}{F2F4F7}
\definecolor{mildefault}{HTML}{E1F0EA} % Sync with chosen theme mPriHeader

\begin{table*}[t]
\centering
\scriptsize
\setlength{\tabcolsep}{4.5pt}
\begin{tabular}{lccccccc}
\toprule
\textbf{Method} & \textbf{Budget} & \textbf{Bench 1} & \textbf{Bench 2} & \textbf{Bench 3} & \textbf{Avg.} & \textbf{Latency} & \textbf{TTFT} \\
\midrule
\rowcolor{bandgray}
\multicolumn{8}{l}{\textit{Backbone A (matched GPU \& judge)}} \\
\textcolor{gray}{Upper Bound / Full} & \textcolor{gray}{$O(T)$} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} & \textcolor{gray}{--} \\
Baseline 1 & 4K & 55.8 & 53.7 & 58.1 & 55.9 & 45.6 & 35.2 \\
Baseline 2 & 4K & 58.5 & 51.1 & 57.8 & 55.8 & 57.4 & 36.5 \\
\rowcolor{mildefault}
\textbf{Ours (Default)} & 4K & \textbf{61.2} & \textbf{54.5} & \textbf{60.9} & \textbf{58.9} & \textbf{37.7} & \textbf{35.0} \\
\bottomrule
\end{tabular}
\caption{\textbf{Main comparison under identical budget and hardware.} Best fixed-budget results are in \textbf{bold}.}
\label{tab:main}
\end{table*}
```
