<p align="center">
  <img src="logo.svg" alt="ModelTeX-machinations logo" width="440">
</p>

# ModelTeX-machinations

**Machinations game economy diagrams (Dormans 2012; Adams & Dormans 2012) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-machinations/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-machinations/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX-machinations/manual.pdf
- **Version:** `0.1.0`

## Features

- **All 9 Core Nodes:** `\MSource`, `\MPool` (0–5 graphical dots or numeric counts + `cap=`), `\MDrain`, `\MConverter` (right triangle with bar), `\MTrader` (opposing triangles), `\MGate` (deterministic & `random`), `\MDelay` (hourglass mark), `\MRegister` (`formula=`), and `\MEndCondition` (double-ring stop node).
- **Activation Modes:** `passive` (default), `interactive` (double outline), `automatic` (`*` badge), and `onstart` (`s` badge).
- **All 4 Connection Types:** `\MResource` (solid resource flow), `\MState` (dashed state modifier), `\MTrigger` (`*`), and `\MActivator` (conditional gate).
- **OMG DD 1.1 & Monochrome:** Full ID/endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-machinations.dtx` / `modeltex-machinations.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
