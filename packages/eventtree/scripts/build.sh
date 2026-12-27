#!/bin/sh
# Generates the package, runs tests and builds manual and examples with both engines.
# Needs modeltex-base installed or cloned next to this repository.
set -e
cd "$(dirname "$0")/.."
root=$(pwd)
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) sep=';';; *) sep=':';; esac
latex -interaction=nonstopmode -halt-on-error modeltex-eventtree.ins >/dev/null
mkdir -p build
export TEXINPUTS=".$sep..$sep../../ModelTeX-base$sep../ModelTeX-base$sep"
for engine in pdflatex lualatex; do
  $engine -interaction=nonstopmode -halt-on-error modeltex-eventtree-tests.tex >build/$engine-tests.log
  echo "$engine tests: $(grep -c '^ET OK' build/$engine-tests.log) assertions OK"
  (cd examples && for f in *.tex; do
     TEXINPUTS="$root$sep$TEXINPUTS" $engine -interaction=nonstopmode -halt-on-error -output-directory=../build "$f" >/dev/null || { echo "FAIL $engine $f"; exit 1; }
   done)
  for i in 1 2; do $engine -interaction=nonstopmode -halt-on-error -output-directory=build modeltex-eventtree.dtx >/dev/null; done
  echo "$engine: examples and manual OK"
done
cp build/modeltex-eventtree.pdf docs/manual.pdf
for f in examples/*.tex; do
  n=$(basename "$f" .tex)
  pdftoppm -r 160 -png -singlefile "build/$n.pdf" "docs/ex-$n"
done
