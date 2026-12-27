<p align="center">
  <img src="logo.svg" alt="ModelTeX-petri logo" width="440">
</p>

# ModelTeX-petri

**Place/Transition (P/T) Petri Nets and Colored Petri Nets (CPN) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-petri/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-petri/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX-petri/manual.pdf
- **Version:** `0.1.0`

## Features

- **P/T Petri Nets (ISO/IEC 15909-1; Murata 1989):** Places with 0–5 graphical dots or numeric counts, capacities (`cap=`), timed/immediate/substitution transitions, weighted arcs, inhibitor arcs, reset arcs, and read arcs.
- **Colored Petri Nets / CPN (Jensen & Kristensen 2009):** Color set inscriptions (`colorset=`), initial markings (`init=`), current markings (`marking=`), transition guards (`guard=`), actions (`action=`), and arc expressions.
- **OMG DD 1.1 guarantees:** Unique ID checks, endpoint validation, scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-petri.dtx` / `modeltex-petri.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
