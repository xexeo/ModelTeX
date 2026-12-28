# ModelTeX-polar

Layer 2 shared polar coordinate and normalized 2D axes geometry engine for LaTeX & TikZ over `modeltex-base` (OMG DD 1.1).

## Features
- Pure structural/geometric primitives with zero domain semantics.
- `\begin{polargrid}`: concentric circular or polygonal rings, radial spokes, smart outer axis labels, optional ring tick labels, title, and automatic bottom legend.
- `\PolarSeries`: closed radial data polygons with automatic palette colors (`mtxColor1..12`), optional markers, and monochrome dash differentiation.
- `\PolarRingBand`: concentric annular bands on the background layer.
- `\PolarSector`: clean annular wedges with centered labels.
- `\PolarMarker`: labeled circular markers at polar `(angle, r)`.
- `\begin{axesframe}` and `\AxesPoint`: normalized `[0,1]x[0,1]` 2D quadrant/matrix frame with optional splits, grid, and fills.

## Build & Verify
```bash
pdflatex modeltex-polar.ins
pdflatex -halt-on-error modeltex-polar-tests.tex
lualatex -halt-on-error modeltex-polar-tests.tex
pdflatex modeltex-polar.dtx
```

## Author & License
Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
