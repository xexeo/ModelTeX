<p align="center">
  <img src="logo.svg" alt="ModelTeX-nassi logo" width="440">
</p>

# ModelTeX-nassi

**Nassi–Shneiderman structograms (DIN 66261) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family. Because a structogram is a recursive top-down tiled layout rather than a node-and-edge graph, `nassidiagram` renders directly on `tikzpicture` while reusing `modeltex-base` for the shared `DG::Style` registry (`\ModelTeXDeclareStyle` / `\ModelTeXSetStyle`) and `\diagramfit`.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/nassi/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX/nassi/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX/nassi/manual.pdf
- **Version:** `0.1.0`

## Features

- **Complete DIN 66261 constructs:** `\NSHeader`, `\NSProcess` (`\NSStmt`), `\NSCall` (vertical sidebars), `\NSExit` (left exit arrow), `\NSIf` / `\NSIfThen` (diagonal condition triangle), `\NSSwitch` / `\NSCase` (multi-way selection), `\NSWhile` / `\NSFor` (L-shaped pre-test loop), `\NSRepeat` (inverted-L post-test loop), `\NSForever` (C-shaped endless loop), and `\NSParallel` / `\NSBranch` (parallel execution).
- **Arbitrary recursive nesting:** Automatic text-height measurement and flush column-bottom alignment across nested selections, switches, loops, and parallel blocks.
- **Global & local restyling + monochrome:** Full support for `\ModelTeXSetStyle`, local `color=` / TikZ options, and strict black-and-white `[monochrome]` output.
- **Dual-engine verified:** Tested on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-nassi.dtx` / `modeltex-nassi.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
