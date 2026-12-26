<p align="center"><img src="logo.svg" alt="ModelTeX-wardley logo" width="440"></p>

# ModelTeX-wardley

**Version:** 0.1.0

`modeltex-wardley` draws **Wardley Maps** (Simon Wardley) in LaTeX/TikZ on top of the OMG Diagram Definition 1.1 core of `modeltex-base`. Position **Anchors** and **Components** directly in normalized `(vis, evo)` Value Chain × Evolution coordinates across *Genesis*, *Custom-Built*, *Product (+rental)*, and *Commodity (+utility)*, with **Value-Chain Dependencies**, **Evolutionary Movement arrows**, **Inertia bars**, **Build/Buy/Outsource** rings, **Pipelines**, numbered **Strategic Annotations**, and strict `[monochrome]` print-ready output.

## Build & Verify

```sh
latex modeltex-wardley.ins
pdflatex -halt-on-error modeltex-wardley-tests.tex
lualatex -halt-on-error modeltex-wardley-tests.tex
pdflatex -halt-on-error modeltex-wardley.dtx
pdflatex -halt-on-error modeltex-wardley.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-wardley/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-wardley/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
