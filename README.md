<p align="center"><img src="logo.svg" alt="ModelTeX-timing logo" width="440"></p>

# ModelTeX-timing

**Status:** In development (`v0.1.0-dev`)

`modeltex-timing` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Digital Timing Diagrams** (IEEE 1164 / IEEE 1800 / WaveDrom), built over `modeltex-base` (OMG Diagram Definition 1.1).

## Planned Scope

1. **Waveforms & Logic States**: Periodic Clock waves (`p`/`n`), Binary `0`/`1` signals with sloped transitions, High-Impedance (`z`), Unknown/Don't-Care hatched regions (`x`), and Multi-bit Hexagonal Data Buses (`=`).
2. **Timing Constraints & Causality**: Vertical tick guides, Setup/Hold/Propagation (`t_su`, `t_h`, `t_pd`) double-headed measurement arrows, and curved/straight causal trigger arrows between signal edges.
3. **Academic Print Support**: Strict `[monochrome]` pure black-and-white mode and dual-engine compatibility (`pdfLaTeX` & `LuaLaTeX`).

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-timing/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-timing/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
