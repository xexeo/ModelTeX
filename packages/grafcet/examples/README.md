# `examples/` — Standalone GRAFCET Examples

Each `.tex` file compiles standalone (`\documentclass[tikz,border=8pt]{standalone}`) using `modeltex-grafcet` and `modeltex-base`.

| File | Description | Rendered PNG |
| --- | --- | --- |
| [`ex-sequential.tex`](ex-sequential.tex) | Batch Mixing Tank sequential GRAFCET (`active` Initial Step, `N`/`S`/`R` qualified & conditional actions, timed receptivity `5s/X2`, left `\GrafcetReturn`) | [`../docs/ex-sequential.png`](../docs/ex-sequential.png) |
| [`ex-parallel-or.tex`](ex-parallel-or.tex) | Automated Packaging Cell combining `\GrafcetAndSplit`/`\GrafcetAndJoin`, `\GrafcetOrSplit`/`\GrafcetOrJoin`, chained actions, and Macro-Step `M1` | [`../docs/ex-parallel-or.png`](../docs/ex-parallel-or.png) |
| [`ex-monochrome.tex`](ex-monochrome.tex) | Strict pure black-and-white `[monochrome]` Thermal Reactor Control chart with AND divergence/convergence, qualified actions, and return rail | [`../docs/ex-monochrome.png`](../docs/ex-monochrome.png) |

## Build

```sh
pdflatex -interaction=nonstopmode -halt-on-error ex-sequential.tex
pdftoppm -png -r 180 -singlefile ex-sequential.pdf ../docs/ex-sequential
```
