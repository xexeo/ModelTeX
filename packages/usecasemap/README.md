<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-usecasemap logo" width="120">
</p>

# ModelTeX-usecasemap

**ITU-T Z.151 Use Case Maps (UCM)** scenario diagrams in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1) and complementing [`ModelTeX-goals`](https://github.com/xexeo/ModelTeX/tree/main/packages/goals) (GRL).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/usecasemap/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/usecasemap/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Path Elements:** Start Points (`\UCMStart`), End Bars (`\UCMEnd`), bold `X` Responsibilities (`\UCMResp`), Static & Dynamic Stubs (`\UCMStub`), AND-Fork / AND-Join bars (`\UCMAndBar`), OR-Fork / OR-Join branches (`\UCMOr`), Waiting Places (`\UCMWait`), and Timers (`\UCMTimer`).
- **Architectural Components:** `\UCMComponent` (`team`, `object`, `process`, `agent`, `actor` with `fit=` or explicit sizing).
- **Paths:** `\UCMPath` (`normal`, `timeout`, `trigger`, `guard=`, `label=`, `arrow`, `bend=`, `route=`).
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-usecasemap}` or `\begin{ucmdiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-usecasemap.ins
pdflatex modeltex-usecasemap.dtx
pdflatex modeltex-usecasemap.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all five standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
