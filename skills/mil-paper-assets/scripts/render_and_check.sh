#!/usr/bin/env bash
# render_and_check.sh — Compile standalone XeLaTeX TikZ/PGFPlots (.tex) or take an existing .pdf
# and rasterize page 1 to a crisp high-DPI PNG so the agent can visually inspect rendered pixels.
#
# Usage:
#   bash render_and_check.sh path/to/fig.tex [out_dir] [dpi]
#   bash render_and_check.sh path/to/fig.pdf [out_dir] [dpi]
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <figure.tex|figure.pdf> [preview_out_dir] [dpi]" >&2
  exit 1
fi

INPUT="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
OUT_DIR="${2:-/tmp/mil_fig_previews}"
DPI="${3:-240}"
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
    tail -n 45 "${BUILD_DIR}/${STEM}.stdout.log" >&2
    exit 1
  }
  cp "${BUILD_DIR}/${STEM}.pdf" "${OUT_DIR}/${STEM}.pdf"
  PDF_PATH="${OUT_DIR}/${STEM}.pdf"
elif [[ "${EXT}" == "pdf" ]]; then
  PDF_PATH="${INPUT}"
else
  echo "ERROR: Unsupported extension '.${EXT}'. Provide .tex or .pdf." >&2
  exit 1
fi

PNG_PATH="${OUT_DIR}/${STEM}.png"

render_macos_swift() {
  local pdf="$1" png="$2" dpi="$3"
  swift - "${pdf}" "${png}" "${dpi}" <<'SWIFT'
import Foundation
import PDFKit
import AppKit

let args = CommandLine.arguments
let pdfURL = URL(fileURLWithPath: args[1])
let pngURL = URL(fileURLWithPath: args[2])
let dpi = CGFloat(Double(args[3]) ?? 240.0)
let scale = dpi / 72.0

guard let doc = PDFDocument(url: pdfURL), let page = doc.page(at: 0) else {
    fputs("Swift PDFKit error: cannot open \(pdfURL.path)\n", stderr)
    exit(1)
}
let bounds = page.bounds(for: .mediaBox)
let width = max(1, Int(ceil(bounds.width * scale)))
let height = max(1, Int(ceil(bounds.height * scale)))

guard let rep = NSBitmapImageRep(
    bitmapDataPlanes: nil,
    pixelsWide: width,
    pixelsHigh: height,
    bitsPerSample: 8,
    samplesPerPixel: 4,
    hasAlpha: true,
    isPlanar: false,
    colorSpaceName: .deviceRGB,
    bytesPerRow: 0,
    bitsPerPixel: 0
) else {
    fputs("Swift PDFKit error: cannot allocate bitmap\n", stderr)
    exit(1)
}

guard let ctx = NSGraphicsContext(bitmapImageRep: rep) else {
    fputs("Swift PDFKit error: cannot create context\n", stderr)
    exit(1)
}
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = ctx
let cg = ctx.cgContext
cg.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
cg.fill(CGRect(x: 0, y: 0, width: width, height: height))
cg.scaleBy(x: scale, y: scale)
cg.translateBy(x: -bounds.origin.x, y: -bounds.origin.y)
page.draw(with: .mediaBox, to: cg)
NSGraphicsContext.restoreGraphicsState()

guard let data = rep.representation(using: .png, properties: [:]) else {
    fputs("Swift PDFKit error: cannot encode PNG\n", stderr)
    exit(1)
}
try data.write(to: pngURL)
SWIFT
}

# Rasterize PDF -> high-DPI PNG (pdftoppm -> gs -> macOS native Swift PDFKit -> PyMuPDF -> sips fallback)
if command -v pdftoppm >/dev/null 2>&1; then
  pdftoppm -png -r "${DPI}" -singlefile "${PDF_PATH}" "${OUT_DIR}/${STEM}"
elif command -v gs >/dev/null 2>&1; then
  gs -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r"${DPI}" -dFirstPage=1 -dLastPage=1 \
     -sOutputFile="${PNG_PATH}" "${PDF_PATH}" >/dev/null 2>&1
elif [[ "$(uname -s)" == "Darwin" ]] && command -v swift >/dev/null 2>&1; then
  render_macos_swift "${PDF_PATH}" "${PNG_PATH}" "${DPI}"
elif python3 -c "import fitz" >/dev/null 2>&1; then
  python3 -c "import fitz; d=fitz.open('${PDF_PATH}'); d[0].get_pixmap(dpi=${DPI}).save('${PNG_PATH}')"
elif command -v sips >/dev/null 2>&1; then
  echo "WARN: falling back to 72-DPI sips rasterization." >&2
  sips -s format png "${PDF_PATH}" --out "${PNG_PATH}" >/dev/null 2>&1
else
  echo "ERROR: No PDF->PNG rasterizer found (tried pdftoppm, gs, swift/PDFKit, PyMuPDF, sips)." >&2
  exit 1
fi

echo "PDF: ${PDF_PATH}"
echo "PNG: ${PNG_PATH}"
ls -lh "${PDF_PATH}" "${PNG_PATH}"
