<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-uaf logo" width="120">
</p>

# ModelTeX-uaf

**OMG Unified Architecture Framework (UAF 1.2)**, **DoDAF 2.02** (including **OV-1 High-Level Operational Concept Graphic**), and **NATO Architecture Framework (NAF v4)** diagrams in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/uaf/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/uaf/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **UAF 1.2 Domains:** Strategic, Operational, Services, Personnel, Resources, Security, Projects, and Standards (`\UAFElement`, `\UAFExchange`, `\UAFPhase`) with optional SysML/UAF pentagon diagram frames (`frame={...}`).
- **DoDAF 2.02 OV-1:** Multi-domain operational theater zones (`\UAFZone` — `space`, `air`, `maritime`, `land`, `cyber`), friendly/hostile/neutral platform assets (`\UAFAsset`), and typed links (`\UAFLink` — `satcom`, `datalink`, `sensor`, `fires`, `cyber`).
- **NAF v4 Compatibility:** Maps directly to NAF v4 Concept (C1/C3), Logical (L3), Service (S1), and Resource viewpoints.
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-uaf}` or `\begin{uafdiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-uaf.ins
pdflatex modeltex-uaf.dtx
pdflatex modeltex-uaf.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all six standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
