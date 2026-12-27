![ModelTeX-automata](logo.svg)

# ModelTeX-automata

Draw finite automata, Harel Statecharts, and MathWorks-style Stateflow charts in LaTeX/TikZ on [ModelTeX-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) 0.6.5 or later.

- Finite automata (`modeltexautomaton`) use initial arrows, accepting rings, labelled transitions, and loops.
- Harel Statecharts (`modeltexstatechart`) draw composite states, orthogonal regions, default entry, and shallow or deep history.
- Stateflow (`modeltexstateflow`, v0.2.0) adds connective junctions, `en:`/`du:`/`ex:` state action compartments, priority-numbered `event[cond]{cond_action}/trans_action` transitions, dashed parallel-AND states with execution order badges, and atomic subcharts.

[Site and quick reference](https://xexeo.github.io/ModelTeX/automata/) · [Português](https://xexeo.github.io/ModelTeX/automata/pt/) · [PDF manual](docs/manual.pdf)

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
