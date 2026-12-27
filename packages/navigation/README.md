<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-navigation logo" width="120">
</p>

# ModelTeX-navigation

Site maps and screen-to-screen navigation diagrams in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG Diagram Definition 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/navigation/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/navigation/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Supported Profiles

1. **Garrett's *Visual Vocabulary* (2002):** `\NavPage` (with `stack`), `\NavFile`, `\NavDecision`, `\NavArea`, `\NavConnector` (`basic`, `conditional`, `cross`).
2. **Dialog Flow Diagrams (Information Engineering / CA Gen):** `\NavScreen` (`screen`, `window`, `server`, `code=`), `\NavDialogFlow` (`link` vs. `transfer`, `exit=`, `cmd=`).
3. **Wasserman (1985) Extended State Transition Diagrams (USE):** `\NavState` (`start`, `final`, `subdiagram`), `\NavTransition` (`input=`, `action=`).
4. **Dialog Flow Notation (DFN — Book & Gruhn, 2004):** `\NavMask`, `\NavAction`, `\NavModule`, `\NavEventEdge`.
5. **OOHDM (Schwabe & Rossi, 1998) & UWE (Koch et al., 2008):** `\NavNode` (`navclass`, `index`, `guidedtour`, `query`, `menu`, `process`, `attrs=`), `\NavLink` (`nav`, `tour`, `context`, `mult=`).
6. **Constantine & Lockwood (1999) Navigation Maps:** `\NavContext` (`workspace`, `dialog`, `tool`, `external`, `contents=`), `\NavMapLink` (`bidir`).
7. **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-navigation}` or `\begin{navdiagram}[monochrome]`.

## Build & Installation

```bash
tex modeltex-navigation.ins
pdflatex modeltex-navigation.dtx
pdflatex modeltex-navigation.dtx
```

Dual-engine verified on `pdfLaTeX` and `LuaLaTeX`.

## Examples

See [`examples/README.md`](examples/README.md) for all seven standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
