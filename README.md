<p align="center"><img src="logo.svg" alt="ModelTeX-eventstorming logo" width="460"></p>

# ModelTeX-eventstorming

**Version:** 0.1.0

`modeltex-eventstorming` draws **Event Storming** diagrams (Alberto Brandolini — Big Picture & Process/Design-Level Modeling for Domain-Driven Design) in LaTeX/TikZ on top of the OMG Diagram Definition 1.1 core of `modeltex-base`. Model **Domain Events**, **Pivotal Events**, **Commands**, **Actors**, **Aggregates**, **Policies**, **Read Models**, **External Systems**, **Hotspots**, **Bounded Contexts**, and causal **Timelines** with full `[monochrome]` print-ready support.

## Build & Verify

```sh
latex modeltex-eventstorming.ins
pdflatex -halt-on-error modeltex-eventstorming-tests.tex
lualatex -halt-on-error modeltex-eventstorming-tests.tex
lualatex -halt-on-error modeltex-eventstorming.dtx
lualatex -halt-on-error modeltex-eventstorming.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-eventstorming/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-eventstorming/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
