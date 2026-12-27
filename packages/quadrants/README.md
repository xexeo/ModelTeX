![ModelTeX-quadrants](logo.svg)

# ModelTeX-quadrants

Four-quadrant charts with numeric axes and projected cubes with three criteria.

Use `collect` for named points in a ModelTeX-basic view and `monochrome` for
black-and-white printing. Existing charts draw points immediately by default.

[Português](README-pt-br.md) · [Manual](docs/manual.pdf) · [Example](docs/demo.pdf)

```latex
\usepackage{modeltex-quadrants}
\begin{analysisquadrants}[x label=Interesse,y label=Poder,
  upper right=Gerenciar de perto]
  \QuadrantPoint{.75}{.8}{Patrocinador}
\end{analysisquadrants}
\begin{analysiscube}[x label=Valor,y label=Urgência,z label=Confiança]
  \CubePoint{.65}{.4}{.8}{A}
\end{analysiscube}
```

Install version 0.6.4 or later of [modeltex-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base). Run `latex modeltex-quadrants.ins` to generate the package, `lualatex modeltex-quadrants.dtx` twice for the manual and `pdflatex examples/demo.tex` for the example. Edit `modeltex-quadrants.dtx` as the single package source.

Use [canvaskit](https://github.com/xexeo/latex-canvas) for the books' canvases. A model-specific canvas belongs in an optional extension built with the public canvas declaration primitives.

Initial implementation prepared with Codex for Geraldo Xexéo under the LPPL 1.3c or later.
