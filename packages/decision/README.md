<p align="center"><img src="logo.svg" alt="ModelTeX-decision logo" width="440"></p>

# ModelTeX-decision

**Decision Trees (Raiffa, 1968) & Influence Diagrams (Howard & Matheson, 1984/2005) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core. Distinct from OMG DMN (`ModelTeX-dmn`).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/decision/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/decision/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX/decision/manual.pdf
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/decision
- **Version:** `0.1.0`

## Features

- **Decision Trees (Raiffa, 1968):** `\DecisionNode` (steel-blue square with optional `emv=`/`tag=` label), `\ChanceNode` (amber circle), `\TerminalNode` (left- or right-pointing 60° isosceles triangle with non-overflowing beside or `inside` payoff display), `\DecisionBranch` (undirected or `directed` branch with centered white-pill label), and `\PrunedBranch` (dominated branch marked with double-slash `//` decoration).
- **Influence Diagrams (Howard & Matheson, 1984/2005):** `\IDDecision` (rectangle), `\IDChance` (ellipse), `\IDDeterministic` (double-bordered ellipse), `\IDValue` (chamfered octagon or `diamond`), `\IDInfoArc` (dashed informational arc entering a decision node), and `\IDRelevanceArc` (solid relevance arc entering a chance, deterministic, or value node).
- **OMG DD 1.1 & Monochrome:** ID/endpoint validation via `modeltex-base`, global or scoped `\ModelTeXSetStyle`, and pure black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Verify

```sh
latex modeltex-decision.ins
pdflatex -halt-on-error modeltex-decision-tests.tex
lualatex -halt-on-error modeltex-decision-tests.tex
lualatex modeltex-decision.dtx
```

## Repository Structure

- `modeltex-decision.dtx` / `modeltex-decision.ins` — Single literate source (4-phase manual, package, and 5-test executable suite).
- `modeltex-decision.sty` / `modeltex-decision-tests.tex` — Extracted package and dual-engine verification suite.
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual (`docs/manual.pdf`), and 180 DPI PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Licensed under the LaTeX Project Public License (LPPL), version 1.3c or later.
