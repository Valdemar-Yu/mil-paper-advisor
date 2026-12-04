#!/usr/bin/env bash
# render_and_check.sh — Compile standalone XeLaTeX TikZ/PGFPlots (.tex) or take an existing .pdf
# and rasterize page 1 to a crisp PNG so the agent can visually inspect rendered pixels via read_file.
#
# Usage:
#   bash render_and_check.sh path/to/fig.tex [out_dir]
#   bash render_and_check.sh path/to/fig.pdf [out_dir]
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <figure.tex|figure.pdf> [preview_out_dir]" >&2
  exit 1
fi

INPUT="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
OUT_DIR="${2:-/tmp/mil_fig_previews}"
mkdir -p "${OUT_DIR}"

BASE="$(basename "${INPUT}")"
STEM="${BASE%.*}"
EXT="${BASE##*.}"
PDF_PATH=""

if [[ "${EXT}" == "tex" ]]; then
  XELATEX="${XELATEX:-$(command -v xelatex || echo /Library/TeX/texbin/xelatex)}"
  if [[ ! -x "${XELATEX}" ]]; then
    echo "ERROR: xelatex not found. Install TeX Live / MacTeX or set XELATEX." >&2
    exit 1
  fi
  BUILD_DIR="${OUT_DIR}/_build_${STEM}"
  mkdir -p "${BUILD_DIR}"
  SRC_DIR="$(dirname "${INPUT}")"
  echo "Compiling ${INPUT} with ${XELATEX}..."
  (
    cd "${SRC_DIR}"
    "${XELATEX}" -interaction=nonstopmode -output-directory="${BUILD_DIR}" "${BASE}" \
      > "${BUILD_DIR}/${STEM}.stdout.log" 2>&1
  ) || {
    echo "ERROR: XeLaTeX failed for ${INPUT}. Tail of log:" >&2
    tail -n 40 "${BUILD_DIR}/${STEM}.stdout.log" >&2
    exit 1
  }
  PDF_PATH="${BUILD_DIR}/${STEM}.pdf"
  cp "${PDF_PATH}" "${OUT_DIR}/${STEM}.pdf"
  PDF_PATH="${OUT_DIR}/${STEM}.pdf"
elif [[ "${EXT}" == "pdf" ]]; then
  PDF_PATH="${INPUT}"
else
  echo "ERROR: Unsupported extension '.${EXT}'. Provide .tex or .pdf." >&2
  exit 1
fi

PNG_PATH="${OUT_DIR}/${STEM}.png"

# Rasterize PDF -> PNG using best available tool (pdftoppm -> gs -> macOS sips -> python fitz)
if command -v pdftoppm >/dev/null 2>&1; then
  pdftoppm -png -r 220 -singlefile "${PDF_PATH}" "${OUT_DIR}/${STEM}"
elif command -v gs >/dev/null 2>&1; then
  gs -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r220 -dFirstPage=1 -dLastPage=1 \
     -sOutputFile="${PNG_PATH}" "${PDF_PATH}" >/dev/null 2>&1
elif command -v sips >/dev/null 2>&1; then
  sips -s format png "${PDF_PATH}" --out "${PNG_PATH}" >/dev/null 2>&1
elif python3 -c "import fitz" >/dev/null 2>&1; then
  python3 -c "import fitz; d=fitz.open('${PDF_PATH}'); d[0].get_pixmap(dpi=220).save('${PNG_PATH}')"
else
  echo "ERROR: No PDF->PNG rasterizer found (tried pdftoppm, gs, sips, PyMuPDF)." >&2
  exit 1
fi

echo "PDF: ${PDF_PATH}"
echo "PNG: ${PNG_PATH}"
ls -lh "${PDF_PATH}" "${PNG_PATH}"
