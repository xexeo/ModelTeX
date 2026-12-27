# ModelTeX-gametree

<p align="center">
  <img src="logo.svg" alt="ModelTeX-gametree logo" width="260">
</p>

**Extensive-Form Game Trees (Kuhn 1953) & Conway Left/Right Trees** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/gametree/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/gametree/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Highlights

- **Extensive-Form Nodes:** `\GTDecision` (player-colored decision nodes), `\GTChance` (hollow circle Nature/chance nodes), and `\GTTerminal` (leaf nodes with payoff vectors and optional outcome labels).
- **Relative Branching & Continuous Action Spaces:** `\GTChild` and `\GTMove` with action + probability labels, backward-induction equilibrium highlighting (`eq` / `equilibrium`), and `\GTContinuum` for continuous action fans (Ultimatum, Cournot, Stackelberg).
- **Information Sets & Proper Subgames:** `\GTInfoset` (dashed oval enclosure or curved dashed/dotted connector across non-adjacent nodes) and `\GTSubgame` (shaded dashed subgame bounding box).
- **Conway Left/Right Trees (`conwaytree`):** Slanted Left (blue) and Right (red) option trees for combinatorial game values ($G = \{G^L \mid G^R\}$).
- **Strict `[monochrome]` print mode:** Pure black-and-white output on both `pdfLaTeX` and `LuaLaTeX`.
