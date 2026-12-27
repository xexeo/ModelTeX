<p align="center"><img src="logo.svg" alt="ModelTeX-sd logo" width="440"></p>

# ModelTeX-sd

**v0.1.0.** System Dynamics diagrams for LaTeX/TikZ on [ModelTeX-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1). Draw Causal Loop Diagrams (`sdcld`) and Stock-and-Flow Diagrams (`sdsfd`). Switch between `notation=vensim` (default) and `notation=stella` for the same model declarations, and use `monochrome` for pure black-and-white academic figures.

- [Project site](https://xexeo.github.io/ModelTeX/sd/) · [Português](https://xexeo.github.io/ModelTeX/sd/pt/)
- [Manual and reference](docs/manual.pdf)
- [Standalone examples](examples/)
- [OASIS XMILE 1.0](https://docs.oasis-open.org/xmile/xmile/v1.0/xmile-v1.0.html) (sections 4–6) informs the SFD vocabulary (`\SDStock`, `\SDAux`, `\SDFlow`, `\SDInfluence`, clouds).

## Specialized stock types

Use `stock type=queue`, `stock type=oven`, or `stock type=conveyor` on `\SDStock`. The same declarations render distinct Stella/iThink symbols (`notation=stella`) or labelled levels (`notation=vensim`). See [sd-sfd-specialized.tex](sd-sfd-specialized.tex).

## Build and verify

Keep the generated `modeltex-sd.sty` and the `ModelTeX-base` distribution on your TeX search path (`TEXINPUTS`). `modeltex-sd.dtx` is the single literate source for the package, manual, tests, and embedded examples.

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-sd.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-sd-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-sd-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-sd.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-sd.dtx
```

## License

Geraldo Xexéo. LaTeX Project Public License 1.3c or later.
