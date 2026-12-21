<p align="center"><img src="logo.svg" alt="ModelTeX-sankey logo" width="440"></p>

# ModelTeX-sankey

**Status:** In development (`v0.1.0-dev`)

`modeltex-sankey` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Sankey Proportional Flow Diagrams** (Kennedy & Sankey 1898; Schmidt 2008; SankeyMATIC), built over `modeltex-base` (OMG Diagram Definition 1.1).

## Planned Scope

1. **Proportional Node Bars & Stages**: Vertical node bars automatically sized proportionally to total incoming/outgoing flow magnitude, with stage alignment and total value labels.
2. **Smooth Bézier Flow Ribbons**: Stacked non-overlapping port slices along node edges, smooth cubic Bézier ribbons whose thickness encodes magnitude, conservation checks, and downward loss/waste branches.
3. **Academic Print Support**: Strict `[monochrome]` pure black-and-white mode (outlined/hatched ribbons) and dual-engine compatibility (`pdfLaTeX` & `LuaLaTeX`).

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-sankey/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-sankey/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
