<p align="center"><img src="logo.svg" alt="ModelTeX-serviceblueprint logo" width="460"></p>

# ModelTeX-serviceblueprint

**Version:** 0.1.0

`modeltex-serviceblueprint` draws **Service Blueprints** (G. Lynn Shostack, 1984; Bitner, Ostrom & Morgan, 2008) and **Customer Journey Maps** in LaTeX/TikZ on top of the OMG Diagram Definition 1.1 core of `modeltex-base`. Model all five Service Blueprint swimlanes (**Physical Evidence**, **Customer Actions**, **Frontstage**, **Backstage**, and **Support Processes**) separated by the **Line of Interaction**, **Line of Visibility**, and **Line of Internal Interaction**, with **Fail Points** (`failpoint`) and **Wait Times** (`wait=`), plus **Customer Journey Maps** with plotted **Emotion Curves**, **Thoughts**, **Pain Points**, and **Opportunities**, and strict `[monochrome]` print-ready output.

## Build & Verify

```sh
latex modeltex-serviceblueprint.ins
pdflatex -halt-on-error modeltex-serviceblueprint-tests.tex
lualatex -halt-on-error modeltex-serviceblueprint-tests.tex
pdflatex -halt-on-error modeltex-serviceblueprint.dtx
pdflatex -halt-on-error modeltex-serviceblueprint.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-serviceblueprint/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-serviceblueprint/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
