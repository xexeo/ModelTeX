![ModelTeX-tables](logo.svg)

# ModelTeX-tables

SWOT, GUT, RACI, CRUD, risk matrices and QFD with native LaTeX tables.

[Português](README-pt-br.md) · [Manual](docs/manual.pdf) · [Example](docs/demo.pdf)

```latex
\usepackage{modeltex-tables}
\GUTMatrix[Problema]{\GUTRow{Backup ausente}{5}{5}{4}}
```

Install version 0.6.4 or later of [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base). Run `latex modeltex-tables.ins` to generate the package, `lualatex modeltex-tables.dtx` twice for the manual and `pdflatex examples/demo.tex` for the example. Edit `modeltex-tables.dtx` as the single package source.

Use [canvaskit](https://github.com/xexeo/latex-canvas) for the books' canvases. A model-specific canvas belongs in an optional extension built with the public canvas declaration primitives.

Initial implementation prepared with Codex for Geraldo Xexéo under the LPPL 1.3c or later.
