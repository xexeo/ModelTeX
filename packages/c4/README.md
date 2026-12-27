<p align="center">
  <img src="logo.svg" alt="ModelTeX-c4 logo" width="440">
</p>

# ModelTeX-c4

**C4 software architecture diagrams for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-c4/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-c4/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX-c4/manual.pdf
- **Version:** `0.1.0`

## Features

- **All C4 abstraction levels & views:** System Context, Container (with database cylinders via `db`), Component, Dynamic (`step=<n>`), and Deployment (`\DeploymentNode`) diagrams.
- **Idiomatic commands:** `\Person`, `\SoftwareSystem`, `\Container`, `\Component`, `\Boundary`, `\DeploymentNode`, `\Rel`, `\BiRel`.
- **Internal & external distinction:** Official C4 blue hierarchy for internal elements and grey styling via `external`.
- **OMG DD 1.1 guarantees:** Node ID uniqueness, boundary member validation, and relationship endpoint checks via `modeltex-base`.
- **Global & local restyling + monochrome:** Full support for `\ModelTeXSetStyle`, local `color=` / TikZ options, and pure black-and-white `[monochrome]` output.
- **Dual-engine verified:** Tested on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-c4.dtx` / `modeltex-c4.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
