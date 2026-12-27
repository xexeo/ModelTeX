# `examples/` — Standalone Bond Graph Examples

Each `.tex` file compiles standalone (`\documentclass[tikz,border=8pt]{standalone}`) using `modeltex-bondgraph` and `modeltex-base`.

| File | Description | Rendered PNG |
| --- | --- | --- |
| [`ex-oscillator.tex`](ex-oscillator.tex) | Driven Mass–Spring–Damper Oscillator (`S_e: F(t)`, `1`-junction, `0`-junction, `I: m`, `C: 1/k`, `R: b`, numbered bonds `1`–`5` with effort/flow labels and causal strokes) | [`../docs/ex-oscillator.png`](../docs/ex-oscillator.png) |
| [`ex-dcmotor.tex`](ex-dcmotor.tex) | Electromechanical DC Motor & Gearbox (`S_e: V_a`, `1`-junctions, `GY: K_t`, `TF: n`, `R`/`I` elements, and tachometer `\BGSignal`) | [`../docs/ex-dcmotor.png`](../docs/ex-dcmotor.png) |
| [`ex-monochrome.tex`](ex-monochrome.tex) | Strict pure black-and-white `[monochrome]` Hydraulic–Mechanical Actuator (`S_f`, `0`/`1`-junctions, `TF`, `MTF`, active `\BGSignal`, and causal strokes) | [`../docs/ex-monochrome.png`](../docs/ex-monochrome.png) |

## Build

```sh
pdflatex -interaction=nonstopmode -halt-on-error ex-oscillator.tex
pdftoppm -png -r 180 -singlefile ex-oscillator.pdf ../docs/ex-oscillator
```
