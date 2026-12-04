# Standalone XeLaTeX TikZ / PGFPlots Templates (Arial + 3-Tier Soft Pastel)

Use standalone `.tex` figure files sharing **one `common_preamble.tex`** and **one `build_all.sh`** whenever you want zero-drift typography, infinite vector crispness, exact curved callout arrows, and native LaTeX math symbols across every figure in a paper.

---

## 1. Shared `fig_src/common_preamble.tex` (Copy Into Every Paper Repo)

This preamble locks **Arial** (with automatic Linux fallback to `Liberation Sans` / `TeX Gyre Heros`), italic math variables, the **3-tier Soft Light-Pastel Palette**, and clean minimalist PGFPlots defaults:

```latex
% Shared XeLaTeX standalone preamble: Clean Arial Typography (TwigVLM verified) + 3-Tier Soft Pastel Palette
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{mathspec}
\usepackage{ifplatform}

% --- Cross-platform Arial / Helvetica sans-serif lock ---
% macOS native Supplemental Arial; Linux falls back cleanly to Liberation Sans / TeX Gyre Heros
\IfFileExists{/System/Library/Fonts/Supplemental/Arial.ttf}{
  \setmainfont{Arial}[
    Path = /System/Library/Fonts/Supplemental/,
    UprightFont = {Arial.ttf},
    BoldFont = {Arial Bold.ttf},
    ItalicFont = {Arial Italic.ttf},
    BoldItalicFont = {Arial Bold Italic.ttf}
  ]
  \setsansfont{Arial}[
    Path = /System/Library/Fonts/Supplemental/,
    UprightFont = {Arial.ttf},
    BoldFont = {Arial Bold.ttf},
    ItalicFont = {Arial Italic.ttf},
    BoldItalicFont = {Arial Bold Italic.ttf}
  ]
  \setmathsfont(Digits,Latin)[
    Path = /System/Library/Fonts/Supplemental/,
    UprightFont = {Arial.ttf},
    BoldFont = {Arial Bold.ttf},
    ItalicFont = {Arial Italic.ttf},
    BoldItalicFont = {Arial Bold Italic.ttf}
  ]{Arial}
}{
  \setmainfont{TeX Gyre Heros}
  \setsansfont{TeX Gyre Heros}
  \setmathsfont(Digits,Latin){TeX Gyre Heros}
}

\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usetikzlibrary{arrows.meta,calc,positioning,shapes.geometric}
\usepackage{xspace}

% Paper-specific macros (customize per paper)
\newcommand{\method}{MethodName\xspace}
\newcommand{\vs}{\emph{vs.}\xspace}
\graphicspath{{../}}

% =============================================================================
% 3-Tier Soft Light-Pastel Palette (Fill / Medium Stroke / Deep Ink)
% =============================================================================
% Primary Accent — Botanical Sage Green (Ours / Stage 1)
\definecolor{s1Dark}{HTML}{1F5D4E}       % Tier 3: Deep legible text
\definecolor{s1Mid}{HTML}{3D8672}        % Tier 2: Crisp medium line & border
\definecolor{s1Border}{HTML}{8CB9AB}     % Light border / dashed guide
\definecolor{s1Header}{HTML}{E1F0EA}     % Header tint (also LaTeX \rowcolor{mildefault})
\definecolor{s1Bg}{HTML}{F4FAF7}         % Tier 1a: Softest zone background
\definecolor{pGreenFill}{HTML}{C5E5D7}   % Tier 1b: Pastel mint bar / dot fill
\definecolor{s1Cell}{HTML}{D5ECE2}       % Diagram cell fill

% Secondary — Soft Lavender / Plum (Stage 2 / Prefill)
\definecolor{s2Dark}{HTML}{4E3D73}
\definecolor{s2Mid}{HTML}{6E599B}
\definecolor{s2Border}{HTML}{AEA0CB}
\definecolor{pPurpleLine}{HTML}{7A65A8}
\definecolor{pPurpleLight}{HTML}{EAE3F6}
\definecolor{pPurpleFill}{HTML}{D8CDF0}
\definecolor{s2Bg}{HTML}{F7F5FB}
\definecolor{s2Cell}{HTML}{E4DDF2}

% Frozen Base / Encoder / Primary Rival — Pastel Sky Blue
\definecolor{pBlueDark}{HTML}{355C85}
\definecolor{pBlueLine}{HTML}{547DA8}
\definecolor{pBlueFill}{HTML}{D2E4F8}
\definecolor{pBlueBg}{HTML}{F2F7FD}

% Complementary / Fast Variant / Cache — Pastel Peach-Amber
\definecolor{dAmber}{HTML}{A8641E}
\definecolor{dAmberMid}{HTML}{C98736}
\definecolor{pAmberFill}{HTML}{F7DFBD}
\definecolor{dAmberBg}{HTML}{FDF3E4}

% Warning / Pruned / Evicted / Naive Cliff — Pastel Blush-Rose
\definecolor{dRose}{HTML}{A93B4E}
\definecolor{pRoseLine}{HTML}{C85A6C}
\definecolor{pRoseFill}{HTML}{F6D2DA}
\definecolor{dRoseBg}{HTML}{FCEEEF}
\definecolor{dRoseLine}{HTML}{DDA0AE}

% Secondary Neutral Baselines — Sand & Silver-Slate
\definecolor{dCord}{HTML}{7F6F62}
\definecolor{pSandFill}{HTML}{EAE2D8}
\definecolor{dSlate}{HTML}{7A8396}
\definecolor{pSlateFill}{HTML}{DFE5EE}

% Core Structural Neutrals
\definecolor{cInk}{HTML}{1E2430}
\definecolor{cMuted}{HTML}{556070}
\definecolor{cSpine}{HTML}{C4CCD8}
\definecolor{cGrid}{HTML}{E8ECF1}
\definecolor{dRule}{HTML}{CFD5E0}
\definecolor{dChip}{HTML}{EEF2F8}
\definecolor{dArchBg}{HTML}{F7FAFE}

% =============================================================================
% Shared Clean Axis & Small Pastel Dot Styles
% =============================================================================
\pgfplotsset{
  clean axis/.style={
    font=\sffamily,
    axis lines*=left,
    axis line style={draw=cSpine, line width=0.60pt},
    tick style={draw=cSpine, line width=0.46pt},
    major tick length=2.4pt,
    grid=major,
    major grid style={draw=cGrid, line width=0.44pt},
    label style={font=\sffamily\fontsize{7.4}{8.4}\selectfont, text=cInk},
    tick label style={font=\sffamily\fontsize{6.8}{7.8}\selectfont, text=cMuted},
    title style={font=\sffamily\bfseries\fontsize{8.2}{9.2}\selectfont, text=cInk, yshift=3pt},
    clip=false,
  },
  clean dot/.style={
    mark=*,
    mark size=2.0pt,
  },
}
```

---

## 2. Batch Build Script (`fig_src/build_all.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p ../figures /tmp/paper_fig_build

XELATEX="${XELATEX:-$(command -v xelatex || echo /Library/TeX/texbin/xelatex)}"
for f in "$@"; do
  name="${f%.tex}"
  echo "=== Building ${name}.pdf (XeLaTeX + Arial) ==="
  "${XELATEX}" -interaction=nonstopmode -output-directory=/tmp/paper_fig_build "${name}.tex" \
    > "/tmp/paper_fig_build/${name}.log" 2>&1 || {
      tail -n 35 "/tmp/paper_fig_build/${name}.log" >&2
      exit 1
    }
  cp "/tmp/paper_fig_build/${name}.pdf" "../figures/${name}.pdf"
done
ls -lh ../figures/*.pdf
```

---

## 3. Ready-to-Adapt PGFPlots Pattern Snippets

### Pattern A: Pastel Curve + Direct Inline Labels + Background Highlight Zone
```latex
\documentclass[border=2pt]{standalone}
\input{common_preamble}
\begin{document}
\begin{tikzpicture}[font=\sffamily]
  \pgfdeclarelayer{bg}
  \pgfsetlayers{bg,main}

  \begin{axis}[
    clean axis,
    width=8.5cm, height=4.2cm,
    xmin=1.55, xmax=9.05, ymin=51.8, ymax=65.4,
    xlabel={KV cache budget $B$ per layer},
    ylabel={Accuracy (\%, $N{=}1{,}465$)},
    xtick={2,4,6,8}, xticklabels={2K, 4K, 6K, 8K},
    title={(a) Tight-budget scaling (2K beats 8K baselines)},
  ]
    \coordinate (zBL) at (axis cs:1.60,51.8);
    \coordinate (zTR) at (axis cs:2.85,65.4);
    \draw[s1Border!75,densely dashed,line width=0.6pt] (axis cs:2.0,60.14) -- (axis cs:8.22,60.14);

    % Ours: thicker solid sage line + small pastel mint dots
    \addplot[color=s1Mid,line width=1.72pt,clean dot,mark size=2.25pt,
      mark options={solid,fill=pGreenFill,draw=s1Dark,line width=0.72pt}]
      coordinates {(2,60.14) (4,61.16) (6,60.96) (8,62.12)};

    % Baseline 1: dashed sky blue + pastel sky dots
    \addplot[color=pBlueLine,line width=1.40pt,densely dashed,clean dot,mark size=2.15pt,
      mark options={solid,fill=pBlueFill,draw=pBlueLine,line width=0.68pt}]
      coordinates {(2,56.59) (4,58.50) (6,59.66) (8,59.39)};

    % Baseline 2: dotted soft rose + pastel rose dots
    \addplot[color=pRoseLine,line width=1.35pt,densely dotted,clean dot,mark size=2.10pt,
      mark options={solid,fill=pRoseFill,draw=dRose,line width=0.66pt}]
      coordinates {(2,53.04) (4,55.77) (6,58.09) (8,58.29)};

    % Direct inline labels + lifted corner zone tag
    \node[font=\sffamily\bfseries\fontsize{6.2}{6.9}\selectfont,text=s1Dark,anchor=south] at (axis cs:5.6,63.3) {\method{}};
    \node[font=\sffamily\bfseries\fontsize{5.9}{6.6}\selectfont,text=pBlueDark,anchor=south] at (axis cs:3.0,58.4) {Baseline A};
    \node[font=\sffamily\bfseries\fontsize{5.9}{6.6}\selectfont,text=dRose,anchor=north] at (axis cs:5.4,55.1) {Baseline B};
    \node[font=\sffamily\fontsize{5.5}{6.1}\selectfont,text=s1Mid,anchor=north west] at (axis cs:1.68,65.1) {\emph{2K $>$ 8K baselines}};

    % Gap bracket at 8K
    \draw[<->,>=Stealth,s1Mid,line width=0.75pt] (axis cs:8.24,58.48) -- (axis cs:8.24,61.92);
    \node[font=\sffamily\bfseries\fontsize{5.8}{6.4}\selectfont,text=s1Dark,anchor=west] at (axis cs:8.32,60.20) {$+3.8^*$};
  \end{axis}

  \begin{pgfonlayer}{bg}
    \fill[s1Bg] (zBL) rectangle (zTR);
  \end{pgfonlayer}
\end{tikzpicture}
\end{document}
```

### Pattern B: Pareto Scatter With Curved Callout Arrows & Progression Arc
```latex
% Define graceful curved callout & progression styles on tikzpicture:
% callout/.style={->,>={Stealth[length=3.3pt,width=2.4pt]},line width=0.55pt,line cap=round},
% traj/.style={->,>={Stealth[length=4.0pt,width=3.0pt]},densely dashed,line width=0.90pt,line cap=round}

% Dominance zone in top-left (bg layer):
% \coordinate (mBL) at (axis cs:17.0,53.70); \coordinate (mTR) at (axis cs:24.1,58.8);
% \draw[s1Border!75,densely dashed,line width=0.6pt] (axis cs:17.0,53.70) -- (axis cs:24.1,53.70) -- (axis cs:24.1,58.8);
% \node[font=\sffamily\fontsize{5.6}{6.2}\selectfont,text=s1Mid,anchor=north west] at (axis cs:17.35,58.55) {\emph{Dominates all}};

% Curved progression arc (w/o prune -> Ours):
% \draw[traj,s1Mid] (axis cs:27.15,54.48) to[bend right=28] (axis cs:23.58,54.68);

% Unambiguous curved callout pointing cleanly onto dot rim:
% \node[font=\sffamily\bfseries\fontsize{6.0}{6.7}\selectfont,text=s1Dark,anchor=west,align=left]
%   at (axis cs:32.5,57.40) {\method{} (L15)\\[-1.5pt]\normalfont\fontsize{5.5}{6.1}\selectfont\color{cMuted}54.5\% · 22.8 ms};
% \draw[callout,s1Dark] (axis cs:32.1,57.50) to[bend right=24] (axis cs:22.84,55.20);
```

### Pattern C: Macro-to-Micro Zoom Cone (Exact Sub-Box Origin)
```latex
% Draw zoom cones AFTER the left backbone frame so they visibly start INSIDE the exact colored sub-box!
% Stage 1 green sub-box right edge at x=49.6, y=24.45..34.05 -> Panel (1) left edge at x=61.5, y=5.3..39.1
\fill[s1Header!75,opacity=0.44] (49.6,24.45) -- (61.5,5.3) -- (61.5,39.1) -- (49.6,34.05) -- cycle;
\draw[s1Dark!90,densely dotted,line width=0.72pt] (49.6,24.45) -- (61.5,5.3);
\draw[s1Dark!90,densely dotted,line width=0.72pt] (49.6,34.05) -- (61.5,39.1);
```
