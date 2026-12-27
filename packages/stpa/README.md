<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-stpa logo" width="120">
</p>

# ModelTeX-stpa

**STAMP / STPA** (*System-Theoretic Process Analysis*) hierarchical safety control structure diagrams in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/stpa/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/stpa/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Controllers & Processes:** `\STPAController` (`automated`, `human`, `org`, with embedded `algo=` Control Algorithm and `model=` Process/Mental Model), `\STPAProcess`, `\STPAActuator`, `\STPASensor`, `\STPAExternal`, `\STPALevel`.
- **Control & Feedback Flows:** Downward `\STPAControlAction` (with `uca` red highlighting), upward dashed `\STPAFeedback`, horizontal peer `\STPACoord`, and `\STPADisturbance`.
- **UCA Callouts:** `\STPAUCA[code=..., hazard=..., attach=...]{id}{text}` for annotating Unsafe Control Actions directly on the control structure.
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-stpa}` or `\begin{stpadiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-stpa.ins
pdflatex modeltex-stpa.dtx
pdflatex modeltex-stpa.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all five standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
