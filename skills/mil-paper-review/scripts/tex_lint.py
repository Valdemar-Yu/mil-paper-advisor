#!/usr/bin/env python3
"""tex_lint.py — Fast, zero-dependency LaTeX/Markdown manuscript hygiene scanner,
tiered AI-style/rhythm auditor, regression-term guard, and post-edit fidelity gate
for `mil-paper-review` (part of `mil-paper-advisor`).

Usage:
  # 1. Mechanical hygiene check (single .tex/.md file or manuscript directory)
  python3 tex_lint.py path/to/paper_or_sec_dir

  # 2. Full pre-submission audit (+ Tier-1/Tier-2 style, rhythm, & PAPER-STATE regression check)
  python3 tex_lint.py path/to/paper_dir --style-audit [--state PAPER-STATE.md] [--forbid "old term"]

  # 3. Deterministic post-edit fidelity gate (numbers, citations, refs, negation/direction/modality)
  python3 tex_lint.py compare before.tex after.tex
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import re
import sys


SUPPORTED_EXTS = {".tex", ".md", ".txt"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "sync_backups", "_build", "build", "fig_src"}

# --- Masking patterns (preserve line counts and column offsets) ---
LATEX_MATH_ENV = re.compile(
    r"(?s)\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?)\}.*?\\end\{\1\}"
)
LATEX_VERBATIM_ENV = re.compile(
    r"(?s)\\begin\{(verbatim\*?|lstlisting|minted)\}.*?\\end\{\1\}"
)
LATEX_TABLE_BIB_ENV = re.compile(
    r"(?s)\\begin\{(tabular\*?|longtable|thebibliography|tikzpicture)\}.*?\\end\{\1\}"
)
DISPLAY_DOLLAR = re.compile(r"(?s)\$\$.*?\$\$")
DISPLAY_BRACKET = re.compile(r"(?s)\\\[.*?\\\]")
INLINE_DOLLAR = re.compile(r"(?<!\\)\$(?!\s)([^\n$]*?\S)(?<!\\)\$")
INLINE_PAREN_MATH = re.compile(r"\\\(.*?\\\)")
LATEX_COMMENT = re.compile(r"(?m)(?<!\\)%[^\n]*")
LATEX_META_CMD = re.compile(
    r"\\(?:documentclass|usepackage|includegraphics|bibliographystyle|bibliography|"
    r"newcommand|renewcommand|providecommand|definecolor|hypersetup|geometry|input|include|"
    r"setlength|vspace|hspace|rowcolor)\*?(?:\[[^\]]*\])?(?:\{[^}]*\})+"
)
LATEX_REF_CMD = re.compile(r"\\(?:cite[a-zA-Z*]*|ref|eqref|autoref|cref|Cref|label)\*?(?:\[[^\]]*\])?\{[^}]*\}")
FENCE_BLOCK = re.compile(r"(?ms)^([ \t]*)(`{3,}|~{3,})[^\n]*\n.*?^\1\2[ \t\r]*$")
INLINE_CODE = re.compile(r"`[^`\n]+`")
URL_TOKEN = re.compile(r"https?://\S+")

# --- Mechanical hygiene patterns ---
LOCAL_PATH_RE = re.compile(r"(?<![A-Za-z0-9])(?:[A-Za-z]:[\\/]|/(?:Users|home|mnt|tmp)/)[^<>\r\n\t }]+")
PLACEHOLDER_PATTERNS = [
    re.compile(r"\b(?:TBD|TODO|FIXME|XXX)\b"),
    re.compile(r"(?<!\?)\?\?(?!\?)"),
    re.compile(r"\[[^\]]*(?:to be inserted|to be confirmed|to be added|待填入|待确认|待补充|补实验|补探针)[^\]]*\]", re.I),
    re.compile(r"\b(?:As requested,|Here is the revised|I have updated the manuscript)\b", re.I),
]
INFORMAL_TILDE_RE = re.compile(r"(?<![A-Za-z0-9~.\\])~\s*\d")
EM_DASH_RE = re.compile(r"—|(?<!-)---(?!-)")

US_UK_PAIRS = [
    ("modeling", "modelling"), ("modeled", "modelled"),
    ("optimization", "optimisation"), ("analyze", "analyse"),
    ("analyzed", "analysed"), ("analyzing", "analyzing" if False else "analysing"),
    ("color", "colour"), ("behavior", "behaviour"),
    ("center", "centre"), ("centered", "centred"),
    ("normalized", "normalised"), ("characterization", "characterisation"),
    ("generalize", "generalise"), ("summarize", "summarise"),
]

# --- Cross-reference extraction (for full-project label/ref integrity) ---
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
REF_RE = re.compile(r"\\(?:ref|eqref|autoref|cref|Cref)\{([^}]+)\}")
CITE_RE = re.compile(r"\\cite[a-zA-Z*]*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}")

# --- Tier-1 AI-slop hype & banned defensive hedges (flag at count >= 1) ---
TIER1_HYPE: tuple[tuple[str, str], ...] = (
    ("delve*", r"\bdelv(?:e[sd]?|ing)\b"),
    ("tapestry", r"\btapestry\b"),
    ("pivotal", r"\bpivotal\b"),
    ("meticulous*", r"\bmeticulous(?:ly)?\b"),
    ("seamless*", r"\bseamless(?:ly)?\b"),
    ("holistic", r"\bholistic(?:ally)?\b"),
    ("multifaceted", r"\bmultifaceted\b"),
    ("unprecedented", r"\bunprecedented\b"),
    ("revolutionary", r"\brevolutionary\b"),
    ("game-changing", r"\bgame[- ]changing\b"),
    ("without bells and whistles", r"\bwithout bells and whistles\b"),
    ("underscore*", r"\bunderscor(?:e[sd]?|ing)\b"),
    ("showcase*", r"\bshowcas(?:e[sd]?|ing)\b"),
    ("intricate", r"\bintricate(?:ly)?\b"),
    ("paramount", r"\bparamount\b"),
    ("testament", r"\btestament\b"),
    ("realm", r"\brealm\b"),
    ("foster*", r"\bfoster(?:s|ed|ing)?\b"),
)

TIER1_DEFENSIVE: tuple[tuple[str, str], ...] = (
    ("unfortunately", r"\bunfortunately\b"),
    ("regrettably", r"\bregrettably\b"),
    ("suffers from severe limitations", r"\bsuffers from severe limitations\b"),
    ("only achieves a modest", r"\bonly achieves a modest\b"),
)

# --- Tier-2 common academic words (silent on single valid use; flag only when clustering) ---
TIER2_CLUSTER: tuple[tuple[str, str], ...] = (
    ("crucial*", r"\bcrucial(?:ly)?\b"),
    ("comprehensive*", r"\bcomprehensive(?:ly)?\b"),
    ("robust*", r"\brobust(?:ness|ly)?\b"),
    ("leverage*", r"\bleverag(?:e[sd]?|ing)\b"),
    ("notably/notable", r"\bnotabl[ey]\b"),
    ("importantly", r"\bimportantly\b"),
    ("highlight*", r"\bhighlight(?:s|ed|ing)?\b"),
    ("remarkable/ly", r"\bremarkabl[ey]\b"),
    ("compelling", r"\bcompelling\b"),
    ("interplay", r"\binterplay\b"),
    ("paradigm", r"\bparadigm\b"),
    ("landscape", r"\blandscape\b"),
)

EMPTY_PREFACE_RE: tuple[tuple[str, str], ...] = (
    ("it is important/worth to note that", r"\bit is (?:important|worth|interesting) to note that\b"),
    ("play(s) a crucial/pivotal/key role", r"\bplays? a (?:crucial|pivotal|key|vital|important) role in\b"),
    ("pave(s) the way for", r"\bpaves? the way for\b"),
    ("shed(s) light on", r"\bsheds? (?:new )?light on\b"),
    ("provide(s) valuable insights into", r"\bprovides? (?:valuable|important|crucial|new) insights? into\b"),
    ("in recent years, with the rapid...", r"\bin recent years,\s+with the rapid\b"),
)

TRAILING_PARTICIPLE_RE = re.compile(
    r",\s+(?:highlighting|underscoring|showcasing|demonstrating|ensuring|"
    r"reflecting|fostering|paving|emphasizing|illustrating|revealing)\b",
    re.I,
)
ORDINAL_SCAFFOLD_RE = re.compile(r"\b(?:first(?:ly)?|second(?:ly)?|third(?:ly)?)\b", re.I)
STOCK_OPENERS_RE = re.compile(
    r"(?:^|[.!?]\s+)(However|Moreover|Furthermore|Additionally|Notably|Importantly|Consequently|Meanwhile),",
)

# --- Fidelity-gate patterns for `compare` ---
NUMBER_RE = re.compile(r"(?<![A-Za-z0-9_\\])(?:\d+(?:,\d{3})*(?:\.\d+)?(?:%|[xX]|[kKmM]\b)?)")
DISPLAY_TEXT_REF_RE = re.compile(
    r"\b(?:Fig(?:ure)?\.?|Table|Tab\.?|Eq(?:uation)?\.?|Section|Sec\.?)\s*~?\s*(?:\\ref\{[^}]+\}|S?\d+[a-z]?)",
    re.I,
)
NEGATION_RE = re.compile(
    r"\b(?:not|no|never|neither|nor|without|cannot|can't|did not|do not|does not|fails? to)\b", re.I
)
DIRECTION_RE = re.compile(
    r"\b(?:increase[sd]?|increasing|decrease[sd]?|decreasing|higher|lower|faster|slower|"
    r"improve[sd]?|degrade[sd]?|drop(?:s|ped)?|gain[sd]?|reduce[sd]?|outperforms?|underperforms?)\b",
    re.I,
)
HEDGE_RE = re.compile(
    r"\b(?:may|might|could|possibly|likely|suggest(?:s|ed|ing)?|appear(?:s|ed)?|consistent with|partially)\b",
    re.I,
)
ASSERTIVE_RE = re.compile(
    r"\b(?:prove[sd]?|establish(?:es|ed)?|confirm(?:s|ed)?|demonstrate[sd]?|guarantee[sd]?|always|conclusively)\b",
    re.I,
)


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    severity: str  # "error" | "warn"
    kind: str
    detail: str


def _blank(match: re.Match[str]) -> str:
    return "".join("\n" if ch == "\n" else " " for ch in match.group(0))


def _dummy_ref(match: re.Match[str]) -> str:
    s = match.group(0)
    return "REF" + " " * max(0, len(s) - 3)


def mask_prose(text: str, is_tex: bool) -> str:
    """Mask code, preamble, comments, math, tables, and raw commands while preserving exact line numbers."""
    out = text
    if is_tex:
        m = re.search(r"\\begin\{document\}", out)
        if m:
            out = "".join("\n" if ch == "\n" else " " for ch in out[:m.end()]) + out[m.end():]
        for pat in (LATEX_VERBATIM_ENV, LATEX_TABLE_BIB_ENV, LATEX_COMMENT, LATEX_META_CMD):
            out = pat.sub(_blank, out)
    for pat in (FENCE_BLOCK, LATEX_MATH_ENV, DISPLAY_DOLLAR, DISPLAY_BRACKET, INLINE_CODE, INLINE_DOLLAR, INLINE_PAREN_MATH, URL_TOKEN):
        out = pat.sub(_blank, out)
    if is_tex:
        out = LATEX_REF_CMD.sub(_dummy_ref, out)
    return out


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def iter_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    files: list[Path] = []
    for p in sorted(target.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in SUPPORTED_EXTS:
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.name.upper() in {"PAPER-STATE.MD", "README.MD", "AGENTS.MD", "CLAUDE.MD"}:
            continue
        files.append(p)
    return files


def load_superseded_terms(state_path: Path) -> list[str]:
    """Extract backticked or quoted superseded terms from a project PAPER-STATE.md."""
    if not state_path.is_file():
        return []
    text = state_path.read_text(encoding="utf-8", errors="replace")
    terms: list[str] = []
    in_superseded = False
    for line in text.splitlines():
        if re.match(r"^##\s+.*(?:Superseded|Do Not Reintroduce|回归防线|禁用旧词)", line, re.I):
            in_superseded = True
            continue
        if in_superseded and line.startswith("## "):
            break
        if in_superseded:
            # Match `- `old term` -> ...` or `- [superseded] `old term``
            m = re.search(r"`([^`]{2,60})`", line)
            if m:
                terms.append(m.group(1).strip())
    return terms


def lint_file(
    path: Path,
    style_audit: bool,
    forbid_terms: list[str],
    findings: list[Finding],
    word_counter: Counter[str],
) -> tuple[set[str], set[str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    is_tex = path.suffix.lower() == ".tex"
    masked = mask_prose(raw, is_tex=is_tex)
    rel = str(path)

    # Extract labels & refs from uncommented text (for project-level ref checks)
    no_comments = LATEX_COMMENT.sub(_blank, raw) if is_tex else raw
    labels = {m.group(1).strip() for m in LABEL_RE.finditer(no_comments)}
    refs = {k.strip() for m in REF_RE.finditer(no_comments) for k in m.group(1).split(",") if k.strip()}

    # 1. Mechanical checks (always on)
    for m in LOCAL_PATH_RE.finditer(masked):
        findings.append(Finding(rel, line_of(masked, m.start()), "error", "local_path", f"Leaked local path: {m.group(0)}"))

    for pat in PLACEHOLDER_PATTERNS:
        for m in pat.finditer(masked):
            findings.append(Finding(rel, line_of(masked, m.start()), "error", "placeholder", f"Unresolved marker: {m.group(0)}"))

    for m in INFORMAL_TILDE_RE.finditer(masked):
        # Ignore LaTeX non-breaking space ties like Table~1 / Figure~2 / Section~3 / Eq.~(1) / B~=~4K
        prefix = masked[max(0, m.start() - 12):m.start()]
        if re.search(r"(?:Fig(?:ure)?\.?|Table|Tab\.?|Sec(?:tion)?\.?|Eq\.?|§|\\ref|Appendix|Alg\.?)\s*$", prefix, re.I):
            continue
        findings.append(Finding(rel, line_of(masked, m.start()), "warn", "informal_tilde", f"Informal approximation '{m.group(0).strip()}' (consider 'approximately' or '$\\approx$')"))

    # Regression / forbidden terms guard
    for term in forbid_terms:
        if not term:
            continue
        pat = re.compile(re.escape(term), re.I)
        for m in pat.finditer(masked):
            findings.append(Finding(rel, line_of(masked, m.start()), "error", "superseded_term", f"Superseded/forbidden term re-entered draft: '{m.group(0)}'"))

    # Collect words for US/UK mix & Tier-2 density
    words = re.findall(r"\b[A-Za-z]{3,}\b", masked.lower())
    word_counter.update(words)

    if not style_audit:
        return labels, refs

    # 2. Tiered Style & Section-Scale Rhythm Audit (--style-audit)
    for label, regex in TIER1_HYPE:
        for m in re.finditer(regex, masked, re.I):
            findings.append(Finding(rel, line_of(masked, m.start()), "warn", "tier1_hype", f"High-signal hype/AI word '{m.group(0)}' ({label})"))

    for label, regex in TIER1_DEFENSIVE:
        for m in re.finditer(regex, masked, re.I):
            findings.append(Finding(rel, line_of(masked, m.start()), "warn", "tier1_defensive", f"Self-weakening hedge '{m.group(0)}' ({label})"))

    for label, regex in EMPTY_PREFACE_RE:
        for m in re.finditer(regex, masked, re.I):
            findings.append(Finding(rel, line_of(masked, m.start()), "warn", "empty_preface", f"Empty rhetorical preface '{m.group(0)}'"))

    # Paragraph-level checks (dash clusters, parenthetical overload, trailing participles, ordinal mold)
    paragraphs = re.split(r"\n\s*\n", masked)
    offset = 0
    prev_had_ordinal = False
    for para in paragraphs:
        p_line = line_of(masked, offset)
        offset += len(para) + 2
        stripped = para.strip()
        if len(stripped.split()) < 15:
            prev_had_ordinal = False
            continue

        dashes = list(EM_DASH_RE.finditer(stripped))
        if len(dashes) >= 3:
            findings.append(Finding(rel, p_line, "warn", "dash_cluster", f"{len(dashes)} em-dashes in one paragraph; prefer commas, parentheses, or split sentences"))

        participles = list(TRAILING_PARTICIPLE_RE.finditer(stripped))
        if len(participles) >= 2:
            findings.append(Finding(rel, p_line, "warn", "participle_cluster", f"{len(participles)} trailing commentary participles in one paragraph ({', '.join(m.group(0).strip() for m in participles[:3])})"))

        openers = STOCK_OPENERS_RE.findall(stripped)
        if len(openers) >= 3:
            findings.append(Finding(rel, p_line, "warn", "connector_cluster", f"{len(openers)} stock sentence-initial connectors in one paragraph ({', '.join(openers[:4])})"))

        ordinals = {w.lower()[:5] for w in ORDINAL_SCAFFOLD_RE.findall(stripped)}
        has_ordinal_scaffold = ("first" in ordinals and "secon" in ordinals)
        if has_ordinal_scaffold and prev_had_ordinal:
            findings.append(Finding(rel, p_line, "warn", "rhythm_scaffold", "Consecutive paragraphs repeat First/Second/(Third) ordinal mold; check if causal chain or contrast reads cleaner"))
        prev_had_ordinal = has_ordinal_scaffold

        # Tier-2 clustering inside one paragraph (>= 3 hits in a single paragraph)
        t2_hits = [m.group(0) for _, rx in TIER2_CLUSTER for m in re.finditer(rx, stripped, re.I)]
        if len(t2_hits) >= 3:
            findings.append(Finding(rel, p_line, "warn", "tier2_cluster", f"Cluster of {len(t2_hits)} Tier-2 academic intensifiers in one paragraph: {', '.join(t2_hits[:5])}"))

    return labels, refs


def run_lint(args: argparse.Namespace) -> int:
    target = Path(args.target)
    if not target.exists():
        print(f"ERROR: path not found: {target}", file=sys.stderr)
        return 2

    files = iter_files(target)
    if not files:
        print(f"No supported .tex/.md files found under {target}")
        return 0

    forbid_terms = list(args.forbid or [])
    state_file = Path(args.state) if args.state else (target / "PAPER-STATE.md" if target.is_dir() else target.parent / "PAPER-STATE.md")
    if state_file.is_file():
        loaded = load_superseded_terms(state_file)
        if loaded:
            forbid_terms.extend(loaded)
            print(f"[state] Loaded {len(loaded)} regression-guard term(s) from {state_file}")

    findings: list[Finding] = []
    word_counter: Counter[str] = Counter()
    all_labels: set[str] = set()
    all_refs: set[str] = set()

    for f in files:
        lbls, rfs = lint_file(f, args.style_audit, forbid_terms, findings, word_counter)
        all_labels |= lbls
        all_refs |= rfs

    # Cross-file checks: report hard error only when scanning a full manuscript root (contains \begin{document})
    has_root_doc = any("\\begin{document}" in f.read_text(encoding="utf-8", errors="replace") for f in files if f.suffix.lower() == ".tex")
    if target.is_dir() and all_labels:
        missing_refs = sorted(r for r in all_refs if r not in all_labels)
        sev = "error" if has_root_doc else "warn"
        suffix = "" if has_root_doc else " (scanned subdirectory only; check sibling fig/tab folders)"
        for r in missing_refs:
            findings.append(Finding(str(target), 1, sev, "broken_ref", f"Reference '\\ref{{{r}}}' has no matching '\\label{{{r}}}' in scanned files{suffix}"))

    # US/UK spelling mix check across scanned scope
    for us, uk in US_UK_PAIRS:
        if word_counter[us] > 0 and word_counter[uk] > 0:
            findings.append(Finding(str(target), 1, "warn", "spelling_mix", f"Mixed US/UK spelling: '{us}' ({word_counter[us]}x) vs '{uk}' ({word_counter[uk]}x)"))

    # Document-level Tier-2 density advisory
    if args.style_audit:
        total_words = max(sum(word_counter.values()), 1)
        if total_words >= 400:
            t2_total = 0
            t2_top: Counter[str] = Counter()
            for f in files:
                masked = mask_prose(f.read_text(encoding="utf-8", errors="replace"), is_tex=f.suffix.lower() == ".tex")
                for label, rx in TIER2_CLUSTER:
                    hits = len(re.findall(rx, masked, re.I))
                    if hits:
                        t2_total += hits
                        t2_top[label] += hits
            rate = t2_total / (total_words / 1000.0)
            if rate >= 6.0:
                top_str = ", ".join(f"{k}:{v}" for k, v in t2_top.most_common(5))
                findings.append(Finding(str(target), 1, "warn", "tier2_density", f"High Tier-2 intensifier density ({t2_total} hits, {rate:.1f}/1k words): {top_str}"))

    errors = [x for x in findings if x.severity == "error"]
    warns = [x for x in findings if x.severity == "warn"]

    print(f"Scanned {len(files)} file(s): {len(errors)} error(s), {len(warns)} warning(s)")
    for item in findings:
        print(f"  [{item.severity.upper():5s}] {item.path}:{item.line} ({item.kind}) {item.detail}")

    return 1 if errors else 0


def extract_fidelity_signals(path: Path) -> dict[str, Counter[str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    is_tex = path.suffix.lower() == ".tex"
    no_comments = LATEX_COMMENT.sub(_blank, raw) if is_tex else raw
    masked = mask_prose(raw, is_tex=is_tex)

    cites = Counter(k.strip() for m in CITE_RE.finditer(no_comments) for k in m.group(1).split(",") if k.strip())
    refs = Counter(k.strip() for m in REF_RE.finditer(no_comments) for k in m.group(1).split(",") if k.strip())
    disp_refs = Counter(re.sub(r"\s+", " ", m.group(0).strip()) for m in DISPLAY_TEXT_REF_RE.finditer(no_comments))
    numbers = Counter(m.group(0) for m in NUMBER_RE.finditer(no_comments))
    negations = Counter(m.group(0).lower() for m in NEGATION_RE.finditer(masked))
    directions = Counter(m.group(0).lower() for m in DIRECTION_RE.finditer(masked))
    hedges = Counter(m.group(0).lower() for m in HEDGE_RE.finditer(masked))
    assertives = Counter(m.group(0).lower() for m in ASSERTIVE_RE.finditer(masked))

    return {
        "cites": cites,
        "refs": refs,
        "disp_refs": disp_refs,
        "numbers": numbers,
        "negations": negations,
        "directions": directions,
        "hedges": hedges,
        "assertives": assertives,
    }


def _diff_counter(before: Counter[str], after: Counter[str]) -> tuple[list[str], list[str]]:
    removed = []
    added = []
    for k in sorted(set(before) | set(after)):
        if before[k] > after[k]:
            removed.append(f"{k} (-{before[k] - after[k]})")
        elif after[k] > before[k]:
            added.append(f"{k} (+{after[k] - before[k]})")
    return removed, added


def run_compare(args: argparse.Namespace) -> int:
    p_before = Path(args.before)
    p_after = Path(args.after)
    if not p_before.is_file() or not p_after.is_file():
        print("ERROR: both <before> and <after> must be existing files.", file=sys.stderr)
        return 2

    b = extract_fidelity_signals(p_before)
    a = extract_fidelity_signals(p_after)

    print(f"Fidelity Compare: {p_before} -> {p_after}")
    hard_flags = 0

    for key, title in (("numbers", "Numbers/Metrics"), ("cites", "LaTeX Citations"), ("refs", "LaTeX \\ref Keys")):
        rem, add = _diff_counter(b[key], a[key])
        if rem or add:
            hard_flags += 1
            print(f"  [CHECK] {title} changed:")
            if rem:
                print(f"          removed: {', '.join(rem[:15])}")
            if add:
                print(f"          added  : {', '.join(add[:15])}")
        else:
            print(f"  [OK   ] {title}: identical ({sum(b[key].values())} tokens)")

    # Advisory modality / negation / direction shifts
    for key, title in (
        ("negations", "Negations"),
        ("directions", "Direction words"),
        ("hedges", "Hedging/modality"),
        ("assertives", "Assertive verbs"),
    ):
        b_tot, a_tot = sum(b[key].values()), sum(a[key].values())
        rem, add = _diff_counter(b[key], a[key])
        if rem or add:
            print(f"  [WARN ] {title} shifted ({b_tot} -> {a_tot}):")
            if rem:
                print(f"          removed: {', '.join(rem[:10])}")
            if add:
                print(f"          added  : {', '.join(add[:10])}")

    if sum(b["assertives"].values()) < sum(a["assertives"].values()) and sum(b["hedges"].values()) > sum(a["hedges"].values()):
        print("  [ALERT] Possible claim-strength upgrade detected (fewer hedges + more assertive verbs) — verify evidence boundary!")

    return 0 if hard_flags == 0 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="LaTeX/Markdown manuscript hygiene scanner & post-edit fidelity gate.")
    sub = parser.add_subparsers(dest="cmd")

    cmp_p = sub.add_parser("compare", help="Compare <before> and <after> files for number/citation/ref/modality drift")
    cmp_p.add_argument("before", help="Original manuscript file before edit")
    cmp_p.add_argument("after", help="Edited manuscript file after edit")

    # Default lint mode when first arg is not 'compare'
    if len(sys.argv) >= 2 and sys.argv[1] == "compare":
        return run_compare(parser.parse_args())

    lint_p = argparse.ArgumentParser(description="LaTeX/Markdown manuscript hygiene & style scanner.")
    lint_p.add_argument("target", help="Manuscript file (.tex/.md) or directory to scan")
    lint_p.add_argument("--style-audit", action="store_true", help="Enable Tier-1/Tier-2 AI-style, hedge, and section rhythm scan")
    lint_p.add_argument("--state", help="Optional path to PAPER-STATE.md for superseded-term regression checks")
    lint_p.add_argument("--forbid", action="append", default=[], help="Additional superseded/forbidden phrase to flag (repeatable)")
    return run_lint(lint_p.parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
