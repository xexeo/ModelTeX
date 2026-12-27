<p align="center"><img src="logo.svg" alt="ModelTeX-hasse logo" width="440"></p>

# ModelTeX-hasse

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Hasse Diagrams** of partially ordered sets (posets), lattices, and Boolean algebras (Davey & Priestley, *Introduction to Lattices and Order*; Grätzer, *Lattice Theory: Foundation*; Stanley, *Enumerative Combinatorics*), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/hasse/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/hasse/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/hasse

## Features

- **Poset & Lattice Elements (`\begin{hassediagram}[options]`, kind `hasse/poset`):**
  - Bottom-up rank/column coordinate placement (`rank sep=`, `col sep=`, `rank=`, `x=`, or explicit `at={(x,y)}` / `bounds={x,y,w,h}`).
  - Three node geometries (`node style=dot|circle|pill`) and five semantic roles (`role=normal|top|bottom|joinirr|meetirr`) with automatic or explicit `label pos=`.
- **Covering Relations & Order-Theoretic Substructures:**
  - Undirected covering edges (`\HasseCovers`, `\HasseCover` with optional `highlight`, `dashed`, and `label=`; no arrowheads per canonical Hasse convention).
  - Highlighted chains (`\HasseChain`), rounded background subregions (`\HasseSubregion` with `kind=antichain|ideal|filter|sublattice`), and horizontal rank guides (`\HasseRankLabel`).
- **OMG DD 1.1 & Print Readiness:**
  - Two-phase Phase-1 validation, domain binding (`\ModelTeXModelElement` / `model=`), scoped restyling (`\ModelTeXSetStyle`), strict pure black-and-white `[monochrome]` mode, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-hasse.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-hasse-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-hasse-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-hasse.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-hasse.dtx
```

## References

- B. A. Davey and H. A. Priestley, *Introduction to Lattices and Order*, 2nd ed., Cambridge University Press, 2002. DOI: [`10.1017/CBO9780511809088`](https://doi.org/10.1017/CBO9780511809088).
- G. Grätzer, *Lattice Theory: Foundation*, Springer Basel, 2011. DOI: [`10.1007/978-3-0348-0018-1`](https://doi.org/10.1007/978-3-0348-0018-1).
- R. P. Stanley, *Enumerative Combinatorics*, Volume 1, 2nd ed., Cambridge University Press, 2011. DOI: [`10.1017/CBO9781139058520`](https://doi.org/10.1017/CBO9781139058520).
- SageMath, *Posets and Hasse Diagrams Reference Documentation*. https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/hasse_diagram.html.
- Object Management Group, *Diagram Definition (DD)*, Version 1.1 (`formal/2015-06-01`), 2015. https://www.omg.org/spec/DD/1.1/.

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
