<p align="center"><img src="logo.svg" alt="ModelTeX-structurechart logo" width="440"></p>

# ModelTeX-structurechart

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Constantine & Yourdon Structure Charts** (Stevens, Myers & Constantine, 1974; Yourdon & Constantine, 1979) — program modules (`\SCModule`), predefined/library modules with vertical sidebars (`\SCLibrary`), data stores (`\SCDataStore`), conditional diamonds (`\SCDiamond`), directed call arrows (`\SCCall`), parallel descending/ascending **data couples (`o→`)** and **control couples (`●→`)**, and curved loop arcs (`\SCLoop`) — built on `modeltex-base` (v0.6.5+, OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/structurechart/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/structurechart/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Examples:** [examples/](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/structurechart

## Build & Verification

```sh
latex modeltex-structurechart.ins
pdflatex -halt-on-error modeltex-structurechart-tests.tex
lualatex -halt-on-error modeltex-structurechart-tests.tex
lualatex modeltex-structurechart.dtx
lualatex modeltex-structurechart.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
