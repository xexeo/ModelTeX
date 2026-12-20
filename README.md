<p align="center">
  <img src="logo.svg" alt="ModelTeX-ibis logo" width="440">
</p>

# ModelTeX-ibis

> **Status:** In development (WIP)

**IBIS / gIBIS / Compendium & QOC Design Rationale Diagrams (Kunz & Rittel 1970; Conklin & Begeman 1988; MacLean et al. 1991) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-ibis/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-ibis/pt/

## Planned Scope

- **IBIS / Compendium Nodes:** `\IBISIssue` (`?` question), `\IBISPosition` (`P` / idea), `\IBISPro` (`+` supporting argument), `\IBISCon` (`−` objecting argument), `\IBISDecision` (`✓` accepted decision), `\IBISNote` (note/reference), and `\IBISMap` (Compendium map/list container).
- **QOC Profile (Questions, Options, Criteria):** `\QOCQuestion`, `\QOCOption`, `\QOCCriterion`, `\QOCPositive` (solid `+` assessment), and `\QOCNegative` (dashed `−` assessment).
- **Typed Deliberation Links:** `\IBISRespondsTo`, `\IBISSupport`, `\IBISObject`, `\IBISQuestions`, `\IBISDecides`, and generic `\IBISLink`.
- **OMG DD 1.1 & Monochrome:** Full ID/endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-ibis.dtx` / `modeltex-ibis.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
