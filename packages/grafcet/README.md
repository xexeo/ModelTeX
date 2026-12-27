<p align="center"><img src="logo.svg" alt="ModelTeX-grafcet logo" width="440"></p>

# ModelTeX-grafcet

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **IEC 60848:2013 GRAFCET** (Sequential Function Charts for industrial automation and sequential logic controllers), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/grafcet/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/grafcet/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/grafcet

## Features

- **Steps (`grafcet`, kind `grafcet/sfc`):**
  - `\GrafcetInitStep` (double-bordered `9mm x 9mm` square) and `\GrafcetStep` (single-bordered `9mm x 9mm` square) with optional `active` bottom-right token indicator.
  - `\GrafcetMacroStep` (`9mm x 9mm` square with horizontal inner bars near top and bottom).
- **Qualified & Conditional Actions:**
  - `\GrafcetAction` attaches horizontal action rectangles (`side=right|left`), optional left qualifier cells (`qualifier=<N|S|R|D|L|P|C>`), IEC 60848 top conditional assignment marks (`cond={...}`), horizontal chaining (`chain=`), and automatic vertical stacking for multiple actions on the same step.
- **Transitions, Links, Return Rails & AND/OR Structuring Bars:**
  - `\GrafcetTransition` (`6mm` bold horizontal transition bar with right receptivity and optional left `num=` index).
  - `\GrafcetLink` (top-down plain or bottom-up midpoint upward arrow; `route=auto|straight|vh|hv|vhv|hvh`) and `\GrafcetReturn` (left/right orthogonal feedback rail with `offset=1.6cm` default and upward arrowhead).
  - `\GrafcetAndSplit` / `\GrafcetAndJoin` (simultaneous parallel double horizontal bars, `1.6pt` separation) and `\GrafcetOrSplit` / `\GrafcetOrJoin` (alternative selection single horizontal bars).
- **OMG DD 1.1 & Print Readiness:**
  - Phase-1 validation, domain binding (`\ModelTeXModelElement` / `model=`), explicit DC `bounds=` and `waypoints=`, scoped restyling (`\ModelTeXSetStyle`), strict pure black-and-white `[monochrome]` mode, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-grafcet.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-grafcet-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-grafcet-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-grafcet.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-grafcet.dtx
```

## References

- IEC 60848:2013, *GRAFCET specification language for sequential function charts*, 3rd ed., International Electrotechnical Commission, 2013 ([IEC Webstore](https://webstore.iec.ch/en/publication/3702), no DOI assigned).
- R. David, "Grafcet: a powerful tool for specification of logic controllers," *IEEE Transactions on Control Systems Technology*, vol. 3, no. 3, pp. 253–268, 1995. DOI: [`10.1109/87.406973`](https://doi.org/10.1109/87.406973).
- R. David and H. Alla, *Discrete, Continuous, and Hybrid Petri Nets*, Berlin/Heidelberg: Springer-Verlag, 2005. DOI: [`10.1007/b138130`](https://doi.org/10.1007/b138130).
- Object Management Group, *Diagram Definition (DD)*, Version 1.1 (`formal/2015-06-01`), 2015. https://www.omg.org/spec/DD/1.1/.

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
