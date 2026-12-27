#!/usr/bin/env bash
# Extract, exercise both engines, reject known-invalid models and compare legacy figures.
# Run in a TeX installation with modeltex-base, modeltex-basic, modeltex-petri and poppler.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .build/verification
pdflatex -interaction=nonstopmode -halt-on-error modeltex-multiview.ins > .build/verification/extract.txt
for engine in pdflatex lualatex; do
  out=".build/verification/$engine"
  mkdir -p "$out"
  for f in minimal complex petri tests; do
    "$engine" -interaction=nonstopmode -halt-on-error "modeltex-multiview-$f.tex" > "$out/$f.txt" 2>&1
    cp "modeltex-multiview-$f.pdf" "$out/$f.pdf"
    echo "PASS $engine $f"
  done
  for f in duplicate endpoint hidden interval panel anchor; do
    if "$engine" -interaction=nonstopmode -halt-on-error "modeltex-multiview-negative-$f.tex" > "$out/negative-$f.txt" 2>&1; then
      echo "FAIL $engine accepted negative-$f" >&2; exit 1
    fi
    grep -q 'Package multiview Error:' "$out/negative-$f.txt"
    echo "PASS $engine rejected negative-$f"
  done
  for mode in legacy legacyloaded; do
    input=modeltex-multiview-legacy.tex
    if [[ $mode == legacyloaded ]]; then input='\def\MVLoadExtension{1}\input{modeltex-multiview-legacy.tex}'; fi
    "$engine" -jobname="$mode" -interaction=nonstopmode -halt-on-error "$input" > "$out/$mode.txt" 2>&1
    pdftoppm -r 150 -singlefile "$mode.pdf" "$out/$mode"
  done
  cmp "$out/legacy.ppm" "$out/legacyloaded.ppm"
  echo "PASS $engine identical legacy rendering"
  if [[ $engine == lualatex ]]; then
    for f in minimal complex petri; do cp ".build/verification/pdflatex/$f.pdf" "modeltex-multiview-$f.pdf"; done
  fi
  for pass in 1 2; do
    "$engine" -interaction=nonstopmode -halt-on-error modeltex-multiview.dtx > "$out/manual-$pass.txt" 2>&1
  done
  cp modeltex-multiview.pdf "$out/manual.pdf"
  echo "PASS $engine manual"
done
# Publish only the pdfLaTeX reference output; both engines were tested.
cp .build/verification/pdflatex/manual.pdf docs/manual.pdf
for f in minimal complex petri; do
  cp "modeltex-multiview-$f.tex" "docs/gallery/$f.tex"
  pdftoppm -scale-to 1400 -png -singlefile ".build/verification/pdflatex/$f.pdf" "docs/gallery/$f"
done
