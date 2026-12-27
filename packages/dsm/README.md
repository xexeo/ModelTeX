<p align="center"><img src="logo.svg" alt="ModelTeX-dsm logo" width="440"></p>

# ModelTeX-dsm

**Version:** 0.1.0

`modeltex-dsm` draws declarative **Design Structure Matrices (DSM)** (Steward 1981, doi:10.1109/TEM.1981.6448589; Browning 2001/2016; Eppinger & Browning 2012, doi:10.7551/mitpress/8896.001.0001) and **$N^2$ Charts** (Lano 1977) in LaTeX/TikZ on top of `modeltex-table-basic` and `modeltex-base`. Declare elements, directed semantic dependencies (`\DSMDep{from}{to}`), and architectural/coupled clusters (`\DSMCluster`), and project the same model in Inputs-in-Rows (`convention=ir`), Inputs-in-Columns (`convention=ic`), or $N^2$ (`mode=n2`) views with automatic feedback highlighting and strict `[monochrome]` print support.

## Build & Verify

```sh
latex modeltex-dsm.ins
pdflatex -halt-on-error modeltex-dsm-tests.tex
lualatex -halt-on-error modeltex-dsm-tests.tex
pdflatex -halt-on-error modeltex-dsm.dtx
pdflatex -halt-on-error modeltex-dsm.dtx
```

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
