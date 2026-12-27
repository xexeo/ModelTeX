<p align="center"><img src="logo.svg" alt="ModelTeX-cmmn logo" width="440"></p>

# ModelTeX-cmmn

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **OMG Case Management Model and Notation (CMMN 1.1)** diagrams — cases (`\CMMNCase`), expanded and collapsed stages (`\CMMNStage`, `\CMMNCollapsedStage`), tasks (`\CMMNTask`, including `discretionary`), milestones (`\CMMNMilestone`), event listeners (`\CMMNEvent`), case file items (`\CMMNCaseFileItem`), entry and exit criteria (`\CMMNEntry`, `\CMMNExit`), OnPart connectors (`\CMMNOnPart`), and associations (`\CMMNAssociation`) — built natively on [ModelTeX-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG Diagram Definition 1.1), with built-in pure black-and-white `[monochrome]` output.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/cmmn/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/cmmn/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Norma de referência:** [OMG CMMN 1.1](https://www.omg.org/spec/CMMN/1.1/) · [OMG DD 1.1](https://www.omg.org/spec/DD/1.1/)

## Build and Verify

Requires `modeltex-base` v0.6.5+ on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-cmmn.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-cmmn-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-cmmn-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-cmmn.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro  

License: LPPL 1.3c or later.
