<p align="center"><img src="logo.svg" alt="ModelTeX-oohistory logo" width="440"></p>

# ModelTeX-oohistory (`v0.1.0`)

Pre-UML historical object-oriented modeling notations in LaTeX and TikZ built on `modeltex-base` (**OMG Diagram Definition 1.1**).

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LaTeX Project Public License (LPPL), version 1.3c or later
- **Engines:** `pdfLaTeX` and `LuaLaTeX`
- **Documentation:** [`docs/manual.pdf`](docs/manual.pdf) · [`docs/quickref.pdf`](docs/quickref.pdf) · [Web Page (EN)](https://xexeo.github.io/ModelTeX/oohistory/) · [Página Web (PT-BR)](https://xexeo.github.io/ModelTeX/oohistory/pt/)

## Supported Pre-UML Notations

1. **OMT (Rumbaugh et al., 1991):** three-compartment class boxes, rounded/dashed object instances, generalization triangles with optional discriminators, hollow aggregation diamonds, multiplicity balls (`many`, `optional`, `1+`), qualifiers, and looped link attributes.
2. **Booch Method (Grady Booch, 1991 / 1994):** dashed class clouds (`abstract` `A`, `metaclass` `M`, `utility`, parameterized `template=`), solid object clouds, Class Category folder groups, using (`o`), has (`•`) with `V`/`R` containment squares, inheritance arrows, and dashed instantiation arrows.
3. **OOSE / Objectory (Jacobson et al., 1992):** stick-figure actors, use-case ovals, `«uses»`/`«extends»`, and Boundary–Control–Entity (BCE) robustness icons.
4. **Coad–Yourdon (1990 / 1991):** double rounded-rectangle Class-&-Object boxes (`class only` option), Subject containers, Gen-Spec semicircles, Whole-Part triangles, instance connections, and thick message-connection arrows.
5. **Shlaer–Mellor (1988 / 1992):** Information Model object boxes with key letters and `*`/`(I)`/`(R)` attributes, plus numbered relationships (`R1`, `R2`, ...) with single/double arrowheads and conditional (`c`) markers.
6. **CRC Cards (Beck & Cunningham, 1989):** two-column Class-Responsibility-Collaborator index cards with optional superclass/subclass headers and collaboration arrows.

## Build and Verification

```bash
latex -interaction=nonstopmode -halt-on-error modeltex-oohistory.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-oohistory-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-oohistory-tests.tex
pdflatex -interaction=nonstopmode -halt-on-error modeltex-oohistory-quickref.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-oohistory.dtx
```
