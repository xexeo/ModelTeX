![ModelTeX-automata](logo.svg)

# ModelTeX-automata

Draw finite automata and Harel Statecharts in LaTeX/TikZ on [ModelTeX-base](https://github.com/xexeo/ModelTeX-base) 0.6.5 or later.

- Finite automata use initial arrows, accepting rings, labelled transitions, and loops. The gallery includes a parity DFA and an NFA with epsilon transitions.
- The separate Statechart profile draws composite states, orthogonal regions, default entry and shallow or deep history. It supports transitions to nested states and composite boundaries.

[Site and quick reference](https://xexeo.github.io/ModelTeX-automata/) · [Português](https://xexeo.github.io/ModelTeX-automata/pt/) · [PDF manual](docs/manual.pdf)

## Build and verify

Keep the generated styles and the ModelTeX-base distribution on your TeX search path. The DocStrip source contains the implementation, tests, and illustrated manual.

```sh
latex modeltex-automata.ins
pdflatex -halt-on-error modeltex-automata-tests.tex
lualatex -halt-on-error modeltex-automata-tests.tex
pdflatex -halt-on-error modeltex-automata.dtx
lualatex -halt-on-error modeltex-automata.dtx
```

License LPPL 1.3c or later.
