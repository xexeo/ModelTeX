<p align="center">
  <img src="logo.svg" alt="ModelTeX-provenance logo" width="440">
</p>

# ModelTeX-provenance

**W3C PROV-DM / PROV-N data provenance diagrams (Moreau & Missier 2013; Moreau et al. 2015) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/provenance/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX/provenance/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX/provenance/manual.pdf
- **Version:** `0.1.0`

## Features

- **Canonical W3C PROV Visual Triad:** `\ProvEntity` (yellow oval), `\ProvActivity` (blue rectangle), `\ProvAgent` (orange house-shaped pentagon), and `\ProvBundle` (labeled dashed bundle staged via `\ModelTeXStageGroup`).
- **Normative PROV-DM Relations:** `\ProvWasGeneratedBy`, `\ProvUsed`, `\ProvWasDerivedFrom`, `\ProvWasInformedBy`, `\ProvWasAttributedTo`, `\ProvWasAssociatedWith`, `\ProvActedOnBehalfOf`, `\ProvWasStartedBy`, `\ProvWasEndedBy`, `\ProvHadMember`, `\ProvSpecializationOf`, `\ProvAlternateOf`, and generic `\ProvRel`.
- **OMG DD 1.1 & Monochrome:** Full ID, bundle membership, and relation endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-provenance.dtx` / `modeltex-provenance.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
