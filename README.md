<p align="center">
  <img src="logo.svg" alt="ModelTeX-nassi logo" width="440">
</p>

# ModelTeX-nassi

> **Status:** In development (WIP)

**Nassi–Shneiderman structograms (DIN 66261) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX-nassi/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-nassi/pt/

## Planned Scope

- Sequential blocks: `\NSHeader`, `\NSProcess`, `\NSCall` (DIN 66261 vertical sidebars), and `\NSExit`.
- Binary selection (`\NSIf`, `\NSIfThen`) with diagonal condition triangles (DIN 66261).
- Multi-way selection (`\NSSwitch` / `\NSCase`) with diagonal header and automatic column alignment.
- Pre-test (`\NSWhile` / `\NSFor`), post-test (`\NSRepeat`), and endless (`\NSForever`) loop blocks.
- Parallel execution (`\NSParallel` / `\NSBranch`), scoped restyling via `\ModelTeXSetStyle`, and pure black-and-white `[monochrome]` mode.

## Repository Structure

- `modeltex-nassi.dtx` / `modeltex-nassi.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
