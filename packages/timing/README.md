<p align="center"><img src="logo.svg" alt="ModelTeX-timing logo" width="440"></p>

# ModelTeX-timing (`v0.1.0`)

`modeltex-timing` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Digital Timing Diagrams** (IEEE 1164 / IEEE 1800 / WaveDrom), built over `modeltex-base` (OMG Diagram Definition 1.1).

## Features

1. **Waveforms & Logic States**: Periodic clocks (`\TimingClock`) with rising/falling edge arrowheads, multivalue logic signals (`\TimingSignal`) with sloped transitions, mid-rail High-Z (`z`), cross-hatched Unknown (`x`), compact `val/dur` spans, and labeled hexagonal multi-bit data buses (`\TimingBus`).
2. **Timing Constraints & Causality**: Vertical tick guides (`\TimingGuide`), setup/hold/propagation (`t_su`, `t_h`, `t_pd`) witness brackets (`\TimingMeasure`), and curved or straight causal trigger arrows (`\TimingTrigger`).
3. **OMG DD 1.1 & Print-Ready Monochrome**: Phase-1 validation, domain binding (`model=`), semantic ports (`\ModelTeXViewPort`), scoped `\ModelTeXSetStyle`, strict `[monochrome]` pure black-and-white output, and dual-engine compatibility (`pdfLaTeX` & `LuaLaTeX`).

## Build & Verify

```bash
latex -interaction=nonstopmode -halt-on-error modeltex-timing.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-timing-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-timing-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-timing.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-timing/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-timing/pt/
- Manual (PDF): [docs/manual.pdf](docs/manual.pdf)

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
