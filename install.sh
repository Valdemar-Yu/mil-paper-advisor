#!/usr/bin/env bash
# install.sh — Install the 6 modular `mil-paper-advisor` skills
# (`mil-paper-story`, `mil-paper-exp`, `mil-paper-review`,
#  `mil-paper-diagram`, `mil-paper-chart`, `mil-paper-assets`)
# via safe idempotent symlinks for Antigravity, Claude Code, and Codex.
#
# Usage:
#   ./install.sh             Install all 6 skills to Antigravity, Claude Code, and Codex (default)
#   ./install.sh --all       Same as default
#   ./install.sh --agy       Install only to Antigravity (~/.gemini/config/skills)
#   ./install.sh --claude    Install only to Claude Code (~/.claude/skills)
#   ./install.sh --codex     Install only to Codex (~/.codex/skills)
#   ./install.sh --uninstall Remove symlinks pointing to this repo across selected targets
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS=(
  mil-paper-story
  mil-paper-exp
  mil-paper-review
  mil-paper-diagram
  mil-paper-chart
  mil-paper-assets
)
LEGACY_SKILLS=(
  mil-paper-advisor
  mil-paper-figure
  mil-paper-writer
  mil-paper-writing
  mil-paper-drawing
)

AGY_DIR="${AGY_SKILLS_DIR:-${HOME}/.gemini/config/skills}"
CLAUDE_DIR="${CLAUDE_SKILLS_DIR:-${HOME}/.claude/skills}"
CODEX_DIR="${CODEX_SKILLS_DIR:-${HOME}/.codex/skills}"

DO_AGY=0
DO_CLAUDE=0
DO_CODEX=0
UNINSTALL=0

if [[ $# -eq 0 ]]; then
  DO_AGY=1; DO_CLAUDE=1; DO_CODEX=1
else
  for arg in "$@"; do
    case "${arg}" in
      --all)       DO_AGY=1; DO_CLAUDE=1; DO_CODEX=1 ;;
      --agy)       DO_AGY=1 ;;
      --claude)    DO_CLAUDE=1 ;;
      --codex)     DO_CODEX=1 ;;
      --uninstall) UNINSTALL=1 ;;
      -h|--help)
        sed -n '2,13p' "$0"
        exit 0
        ;;
      *)
        echo "Unknown option: ${arg}" >&2
        exit 1
        ;;
    esac
  done
  if [[ ${UNINSTALL} -eq 1 && ${DO_AGY} -eq 0 && ${DO_CLAUDE} -eq 0 && ${DO_CODEX} -eq 0 ]]; then
    DO_AGY=1; DO_CLAUDE=1; DO_CODEX=1
  fi
fi

STATUS=0

link_one() {
  local label="$1" target_dir="$2" skill="$3"
  local src="${REPO}/skills/${skill}"
  local dst="${target_dir}/${skill}"

  if [[ ! -f "${src}/SKILL.md" ]]; then
    echo "ERROR: missing ${src}/SKILL.md" >&2
    STATUS=1
    return
  fi

  mkdir -p "${target_dir}"

  if [[ -e "${dst}" && ! -L "${dst}" ]]; then
    echo "SKIP [${label}]: ${dst} exists and is not a symlink (move or remove it first)" >&2
    STATUS=1
    return
  fi

  if [[ -L "${dst}" ]]; then
    local cur
    cur="$(readlink "${dst}" 2>/dev/null || true)"
    if [[ "${cur}" == "${src}" ]]; then
      echo "OK   [${label}]: ${dst} -> ${src}"
      return
    fi
    echo "UPD  [${label}]: ${dst} (${cur} -> ${src})"
  else
    echo "LINK [${label}]: ${dst} -> ${src}"
  fi
  ln -sfn "${src}" "${dst}"
}

unlink_one() {
  local label="$1" target_dir="$2" skill="$3"
  local src="${REPO}/skills/${skill}"
  local dst="${target_dir}/${skill}"

  if [[ -L "${dst}" ]]; then
    local cur
    cur="$(readlink "${dst}" 2>/dev/null || true)"
    if [[ "${cur}" == "${src}" ]]; then
      rm -f "${dst}"
      echo "RM   [${label}]: ${dst}"
    else
      echo "KEEP [${label}]: ${dst} points elsewhere (${cur})"
    fi
  fi
}

cleanup_legacy_one() {
  local label="$1" target_dir="$2" old_skill="$3"
  local dst="${target_dir}/${old_skill}"
  if [[ -L "${dst}" ]]; then
    local cur
    cur="$(readlink "${dst}" 2>/dev/null || true)"
    if [[ "${cur}" == "${REPO}/skills/${old_skill}" ]]; then
      rm -f "${dst}"
      echo "CLEAN[${label}]: removed legacy symlink ${dst}"
    fi
  fi
}

chmod +x "${REPO}/skills/mil-paper-assets/scripts/render_and_check.sh" 2>/dev/null || true
chmod +x "${REPO}/skills/mil-paper-review/scripts/tex_lint.py" 2>/dev/null || true

for old_skill in "${LEGACY_SKILLS[@]}"; do
  [[ ${DO_AGY} -eq 1 ]]    && cleanup_legacy_one "Antigravity" "${AGY_DIR}" "${old_skill}"
  [[ ${DO_CLAUDE} -eq 1 ]] && cleanup_legacy_one "Claude Code" "${CLAUDE_DIR}" "${old_skill}"
  [[ ${DO_CODEX} -eq 1 ]]  && cleanup_legacy_one "Codex"       "${CODEX_DIR}" "${old_skill}"
done

for skill in "${SKILLS[@]}"; do
  if [[ ${UNINSTALL} -eq 1 ]]; then
    [[ ${DO_AGY} -eq 1 ]]    && unlink_one "Antigravity" "${AGY_DIR}" "${skill}"
    [[ ${DO_CLAUDE} -eq 1 ]] && unlink_one "Claude Code" "${CLAUDE_DIR}" "${skill}"
    [[ ${DO_CODEX} -eq 1 ]]  && unlink_one "Codex"       "${CODEX_DIR}" "${skill}"
  else
    [[ ${DO_AGY} -eq 1 ]]    && link_one "Antigravity" "${AGY_DIR}" "${skill}"
    [[ ${DO_CLAUDE} -eq 1 ]] && link_one "Claude Code" "${CLAUDE_DIR}" "${skill}"
    [[ ${DO_CODEX} -eq 1 ]]  && link_one "Codex"       "${CODEX_DIR}" "${skill}"
  fi
done

if [[ ${UNINSTALL} -eq 0 ]]; then
  echo ""
  echo "Environment check (for mil-paper-diagram / mil-paper-chart / mil-paper-assets):"
  if command -v xelatex >/dev/null 2>&1 || [[ -x /Library/TeX/texbin/xelatex ]]; then
    echo "  xelatex    : found"
  else
    echo "  xelatex    : not found (optional; needed for standalone TikZ/PGFPlots PDF builds)"
  fi
  if command -v pdftoppm >/dev/null 2>&1 || command -v gs >/dev/null 2>&1 || [[ "$(uname -s)" == "Darwin" && -x "$(command -v swift || true)" ]]; then
    echo "  rasterizer : high-DPI ready (render-and-verify QA ready)"
  elif command -v sips >/dev/null 2>&1; then
    echo "  rasterizer : sips fallback (72 DPI; install poppler or use swift/PDFKit for crisp QA)"
  else
    echo "  rasterizer : not found (install poppler/ghostscript or PyMuPDF for PNG self-inspection)"
  fi
fi

exit "${STATUS}"
