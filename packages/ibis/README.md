<p align="center">
  <img src="logo.svg" alt="ModelTeX-ibis logo" width="440">
</p>

# ModelTeX-ibis

**IBIS, gIBIS, Compendium & QOC Design Rationale Diagrams (Kunz & Rittel 1970; Conklin & Begeman 1988; MacLean et al. 1991) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-ibis/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-ibis/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX-ibis/manual.pdf
- **Version:** `0.1.0`

## Features

- **IBIS & Compendium Nodes:** `\IBISIssue` (`?`), `\IBISPosition` (`P`), `\IBISPro` (`+`), `\IBISCon` (`−`), `\IBISDecision` (`D`), and `\IBISNote` (`N`).
- **QOC Profile:** `\QOCQuestion` (`Q`), `\QOCOption` (`O`), `\QOCCriterion` (`C`), `\QOCPositive` (solid `+`), and `\QOCNegative` (dashed `−`).
- **Typed Deliberation Links:** `\IBISRespondsTo`, `\IBISSupport`, `\IBISObject`, `\IBISQuestions`, `\IBISDecides`, and generic `\IBISLink`.
- **OMG DD 1.1 & Monochrome:** Full ID and endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-ibis.dtx` / `modeltex-ibis.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
