<p align="center"><img src="logo.svg" alt="ModelTeX-devs logo" width="440"></p>

# ModelTeX-devs

**Status:** In development (`v0.1.0-dev`)

`modeltex-devs` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Discrete Event System Specification (DEVS)** diagrams (Classic & Parallel DEVS, Zeigler et al.), built over `modeltex-base` (OMG Diagram Definition 1.1).

## Planned Scope

1. **Atomic DEVS State-Transition Diagrams**: Sequential states with time advance $ta(s)$ / $\sigma$, initial markers, internal transitions ($\delta_{\text{int}}$, solid, `!y`), external transitions ($\delta_{\text{ext}}$, dashed, `?x, e`), confluent transitions ($\delta_{\text{con}}$, dash-dotted), and self-loops.
2. **Coupled DEVS Block-and-Port Diagrams**: Outer coupled model frame with external input/output ports (`X`, `Y`), inner atomic and nested coupled component blocks, component ports, and External Input (EIC), Internal (IC), and External Output (EOC) couplings.
3. **Academic Print Support**: Full `[monochrome]` pure black-and-white mode and dual-engine compatibility (`pdfLaTeX` & `LuaLaTeX`).

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-devs/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-devs/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
