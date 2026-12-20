<p align="center">
  <img src="logo.svg" alt="ModelTeX-feature logo" width="440">
</p>

# ModelTeX-feature

> **Status:** In development (WIP)

**FODA Feature Models (Kang et al. 1990 / FeatureIDE) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-feature/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-feature/pt/

## Planned Scope

- **Feature Nodes:** `\Feature` (root, concrete, and `abstract` italic/dashed features, plus optional `card=[m..n]` annotations).
- **Hierarchical Decomposition:** `\FMandatory` (filled circle `●`), `\FOptional` (open circle `○`), `\FXorGroup` (open alternative arc between children), `\FOrGroup` (filled inclusive-or arc between children), and `\FCardGroup` (cardinality `[m..n]` arc).
- **Cross-Tree Constraints:** `\FRequires` (dashed single arrow) and `\FExcludes` (dashed bidirectional arrow), plus an optional legend/constraint box (`\FConstraints`).
- **OMG DD 1.1 & Monochrome:** Full ID/endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-feature.dtx` / `modeltex-feature.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
