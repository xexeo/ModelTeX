<p align="center"><img src="logo.svg" alt="ModelTeX-threat logo" width="440"></p>

# ModelTeX-threat

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Attack & Attack–Defense Trees** (Schneier 1999; Mauw & Oostdijk 2006; Kordy et al. 2014; Jhawar et al. 2015) and **STRIDE Trust-Boundary Diagrams** (Shostack 2014), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/threat/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/threat/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/threat

## Features

- **Profile 1 — Attack & Attack–Defense Trees (`attacktree`):**
  - `\AttackGoal`, `\AttackLeaf`, and double-bordered `\DefenseNode` shapes with optional `cost=`, `diff=`, and `prob=` attribute pills.
  - Refinement gates: `\AttackOR` (disjunction), `\AttackAND` (conjunction bridged by a curved arc), `\AttackSAND` (Sequential AND bridged by a left-to-right curved arrow), and dashed inhibitory `\AttackCounter` links.
- **Profile 2 — STRIDE Trust-Boundary Diagrams (`stridediagram`):**
  - `\STRIDEExternal`, `\STRIDEProcess` (rounded box or `circle`), and open-sided parallel-bar `\STRIDEStore` nodes.
  - Dashed `\TrustBoundary` containers (`\ModelTeXStageGroup`) and directed `\STRIDEFlow` edges with compact `stride=<S,T,R,I,D,E>` threat badges.
- **OMG DD 1.1 & Print Readiness:**
  - Two-phase validation, domain binding (`\ModelTeXModelElement` / `model=`), semantic ports (`\ModelTeXViewPort`), scoped restyling (`\ModelTeXSetStyle`), strict pure black-and-white `[monochrome]` mode, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-threat.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-threat-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-threat-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-threat.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-threat.dtx
```

## References

- B. Schneier, "Attack Trees: Modeling security threats," *Dr. Dobb's Journal*, vol. 24, no. 12, pp. 21–29, 1999 (no DOI assigned).
- S. Mauw and M. Oostdijk, "Foundations of Attack Trees," in *Information Security and Cryptology - ICISC 2005*, Springer Berlin Heidelberg, 2006, pp. 186–198. DOI: [`10.1007/11734727_17`](https://doi.org/10.1007/11734727_17).
- B. Kordy, S. Mauw, S. Radomirovic, and P. Schweitzer, "Attack-defense trees," *Journal of Logic and Computation*, vol. 24, no. 1, pp. 55–87, 2014 (published online 2012). DOI: [`10.1093/logcom/exs029`](https://doi.org/10.1093/logcom/exs029).
- R. Jhawar, B. Kordy, S. Mauw, S. Radomirović, and R. Trujillo-Rasua, "Attack Trees with Sequential Conjunction," in *ICT Systems Security and Privacy Protection*, Springer International Publishing, 2015, pp. 339–353. DOI: [`10.1007/978-3-319-18467-8_23`](https://doi.org/10.1007/978-3-319-18467-8_23).
- A. Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014 (no DOI assigned).

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
