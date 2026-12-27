<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-rbd logo" width="120">
</p>

# ModelTeX-rbd

**IEC 61078:2016 Reliability Block Diagrams (RBDs)** in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/rbd/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/rbd/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Terminals & Blocks:** `\RBDStart`, `\RBDEnd`, `\RBDBlock` (`normal`, `standby`, `sub` double-bordered subsystem, `critical` SPOF, `failed`, with `rel=`, `rate=`, `mtbf=` annotations).
- **Redundancy & Topologies:** Series, parallel, $k$-out-of-$n$ voting junctions (`\RBDJunction[kofn={2/3}]`), standby changeover switches (`\RBDSwitch`), bidirectional bridge links (`\RBDWire[type=bridge]`), and minimal cut-set / subsystem frames (`\RBDGroup`).
- **System Formula Box:** `formula={...}` option on `rbddiagram` displays the closed-form system reliability equation below the diagram.
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-rbd}` or `\begin{rbddiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-rbd.ins
pdflatex modeltex-rbd.dtx
pdflatex modeltex-rbd.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all six standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
