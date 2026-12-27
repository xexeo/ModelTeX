<p align="center"><img src="logo.svg" alt="ModelTeX-faulttree logo" width="440"></p>

# ModelTeX-faulttree

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Fault Tree Analysis (FTA)** following **IEC 61025:2006** and the **NASA / NRC Fault Tree Handbooks**, built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/faulttree/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/faulttree/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/faulttree

## Features

- **Standard FTA Events (`faulttree`, kind `faulttree/fta`):**
  - `\FTTopEvent` and `\FTIntermediate` rectangles with optional top-left `code=` pill and bottom-right `prob=` / `rate=` pills.
  - `\FTBasic` initiating failure circle (clean circle with text inside and optional `prob=` below, or `[box]` attached description rectangle above the circle).
  - `\FTUndeveloped` diamond, `\FTHouse` five-sided pentagon, `\FTCondition` oval, and `\FTTransferIn` / `\FTTransferOut` upright triangles.
- **Normative IEC 61025 Logic Gates (Custom PGF Shapes):**
  - `\FTAnd` (flat bottom, vertical sides, semicircular arched top) and `\FTOr` (concave upward bottom, curved sides meeting at pointed apex).
  - `\FTPand` (Priority AND with internal lower horizontal bar) and `\FTXor` (Exclusive OR with parallel lower concave arc and `=1` mark).
  - `\FTVote{id}{k/n}` (OR-style voting gate with explicit `k/n` threshold) and `\FTInhibit` (hexagon with top/bottom vertices and side conditioning port).
- **Bus Connectors, OMG DD 1.1 & Print Readiness:**
  - `\FTConnect` orthogonal fan-out bus routing (`bus sep=`, single-child straight vertical drop), `\FTLink` (direct / Transfer-Out side attachment), and `\FTConditionLink` (`side=auto|left|right`).
  - Two-phase Phase-1 validation, domain binding (`\ModelTeXModelElement` / `model=`), explicit DC `bounds=` and `waypoints=`, scoped restyling (`\ModelTeXSetStyle`), strict pure black-and-white `[monochrome]` mode, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-faulttree.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-faulttree-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-faulttree-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-faulttree.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-faulttree.dtx
```

## References

- IEC 61025:2006, *Fault tree analysis (FTA)*, 2nd ed., International Electrotechnical Commission, 2006 ([IEC Webstore](https://webstore.iec.ch/en/publication/4311), no DOI assigned).
- W. E. Vesely, F. F. Goldberg, N. H. Roberts, and D. F. Haasl, *Fault Tree Handbook* (NUREG-0492), U.S. Nuclear Regulatory Commission, 1981 (no DOI assigned).
- M. Stamatelatos, W. Vesely, J. Dugan, J. Fragola, J. Minarick, and J. Railsback, *Fault Tree Handbook with Aerospace Applications*, Version 1.1, NASA, 2002 ([NASA NTRS](https://ntrs.nasa.gov/), no DOI assigned).
- E. Ruijters and M. Stoelinga, "Fault tree analysis: A survey of the state-of-the-art in modeling, analysis and tools," *Computer Science Review*, vol. 15–16, pp. 29–62, 2015. DOI: [`10.1016/j.cosrev.2015.03.001`](https://doi.org/10.1016/j.cosrev.2015.03.001).
- W. S. Lee, D. L. Grosh, F. A. Tillman, and C. H. Lie, "Fault Tree Analysis, Methods, and Applications — A Review," *IEEE Transactions on Reliability*, vol. R-34, no. 3, pp. 194–203, 1985. DOI: [`10.1109/TR.1985.5222114`](https://doi.org/10.1109/TR.1985.5222114).
- Object Management Group, *Diagram Definition (DD)*, Version 1.1 (`formal/2015-06-01`), 2015. https://www.omg.org/spec/DD/1.1/.

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
