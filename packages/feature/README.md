<p align="center">
  <img src="logo.svg" alt="ModelTeX-feature logo" width="440">
</p>

# ModelTeX-feature

**FODA Feature Models (Kang et al. 1990; FeatureIDE, Thüm et al. 2014) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/feature/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX/feature/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX/feature/manual.pdf
- **Version:** `0.1.0`

## Features

- **Feature Nodes:** `\Feature` supporting `root`, `abstract` (dashed/italic), `card=[m..n]`, and local `color=` overrides.
- **Variability & Decomposition:** `\FMandatory` (filled circle `●`), `\FOptional` (open circle `○`), `\FXorGroup` (open alternative arc), `\FOrGroup` (filled inclusive-or sector), and `\FCardGroup` (cardinality-annotated arc).
- **Cross-Tree Constraints:** `\FRequires` (dashed arrow), `\FExcludes` (bidirectional dashed arrow), and `\FConstraints` (propositional constraints box).
- **OMG DD 1.1 & Monochrome:** Full ID/endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-feature.dtx` / `modeltex-feature.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
