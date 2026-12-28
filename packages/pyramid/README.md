<p align="center"><img src="logo.svg" alt="ModelTeX-pyramid logo" width="440"></p>

# modeltex-pyramid

**Layered conceptual pyramids, frustums, and inverted funnels in LaTeX & TikZ over OMG Diagram Definition 1.1 (`modeltex-base`).**

`modeltex-pyramid` (v0.1.0) models ordered horizontal conceptual strata—such as DIKW hierarchies, Maslow's hierarchy of needs, Pressman's software engineering frustum, Bain's Elements of Value with subdivided multi-cell tiers, and inverted conversion funnels—from a single literate source (`modeltex-pyramid.dtx`).

## Features

- **Flexible Pyramid Geometry:** Pointed apex (`top width=0cm`) or truncated frustum (`frustum` / `top width=<dim>`), upright or inverted (`inverted` / `funnel`), `bottom-to-top` or `top-to-bottom` tier ordering, proportional `weight=` heights, and contiguous (`gap=0pt`, with `solid`/`dashed`/`dotted`/`none` dividers) or separated (`gap=<dim>`) tiers.
- **Intra-Tier Subdivisions:** `\PyramidCell` splits any tier horizontally into weighted sub-trapezoids with individual OMG DD 1.1 identifiers and anchors.
- **External Callouts, Side Axes & Legends:** `\PyramidCallout` aligns left/right annotations along unified vertical columns; `\PyramidAxis` renders block or line side arrows (including `sloped`); `\PyramidLegend` renders color or monochrome swatch legends.
- **OMG DD 1.1 & Monochrome:** Built on `modeltex-base` with Phase 1 validation, `model=` binding, `\ModelTeXSetStyle` scoped restyling, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Verification

```bash
latex -interaction=nonstopmode -halt-on-error modeltex-pyramid.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-pyramid-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-pyramid-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-pyramid.dtx
```

## Documentation & Links

- **Web Page (EN):** [docs/index.html](docs/index.html)
- **Web Page (PT-BR):** [docs/pt/index.html](docs/pt/index.html)
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Quick Reference (PDF):** [docs/quickref.pdf](docs/quickref.pdf)

## Author & License

**Geraldo Xexéo** — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.  
Distributed under the LaTeX Project Public License (LPPL), version 1.3c or later.
