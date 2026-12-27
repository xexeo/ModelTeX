<p align="center"><img src="logo.svg" alt="ModelTeX-devs logo" width="440"></p>

# ModelTeX-devs

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Classic and Parallel DEVS** diagrams (Zeigler et al., 2019; Chow & Zeigler, 1994; Van Tendeloo & Vangheluwe, 2017), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/devs/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/devs/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/devs

## Features

- **Profile 1 — Atomic DEVS State-Transition Diagrams (`devsatomic`, kind `devs/atomic`):**
  - `\DEVSState` with rounded two-compartment `ta=` / `passive` (`ta = \infty`) rendering and incoming `initial` markers (`initial side=left|top|bottom`).
  - Transition arrows: solid `\DEVSInt` ($\delta_{\mathrm{int}}$, `!y`), dashed `\DEVSExt` ($\delta_{\mathrm{ext}}$, `?x, e`), dash-dotted `\DEVSCon` (Parallel DEVS $\delta_{\mathrm{con}}$, `?x & !y`), and `\DEVSLoop` (`kind=int|ext|con`, `side=above|below|left|right`).
- **Profile 2 — Coupled DEVS Block-and-Port Diagrams (`devscoupled`, kind `devs/coupled`):**
  - `\DEVSCoupledFrame` outer container via `\ModelTeXViewGroup` with `«coupled»` header badge.
  - `\DEVSAtomicBlock` (single border, `«atomic»`) and `\DEVSCoupledBlock` (double border, `«coupled»`).
  - Directional `\DEVSPort` (`dir=in|out`, `side=west|east|north|south`, `offset=`, `label pos=`) integrated with `\ModelTeXViewPort`.
  - `\DEVSEIC` (External Input), `\DEVSIC` (Internal), and `\DEVSEOC` (External Output) port-to-port couplings.
- **OMG DD 1.1 & Print Readiness:**
  - Two-phase Phase-1 validation, domain binding (`\ModelTeXModelElement` / `model=`), explicit DC `bounds=` and `waypoints=`, scoped restyling (`\ModelTeXSetStyle`), strict pure black-and-white `[monochrome]` mode, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-devs.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-devs-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-devs-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-devs.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-devs.dtx
```

## References

- B. P. Zeigler, A. Muzy, and E. Kofman, *Theory of Modeling and Simulation: Discrete Event & Iterative System Computational Foundations*, 3rd ed., Elsevier / Academic Press, 2019. DOI: [`10.1016/C2016-0-03987-6`](https://doi.org/10.1016/C2016-0-03987-6).
- A. C. H. Chow and B. P. Zeigler, "Parallel DEVS: a parallel, hierarchical, modular modeling formalism," in *Proceedings of Winter Simulation Conference*, IEEE, 1994, pp. 716–722. DOI: [`10.1109/WSC.1994.717419`](https://doi.org/10.1109/WSC.1994.717419).
- Y. Van Tendeloo and H. Vangheluwe, "Classic DEVS modelling and simulation," in *2017 Winter Simulation Conference (WSC)*, IEEE, 2017, pp. 644–658. DOI: [`10.1109/WSC.2017.8247822`](https://doi.org/10.1109/WSC.2017.8247822).
- F. Bergero and E. Kofman, "PowerDEVS: a tool for hybrid system modeling and real-time simulation," *SIMULATION*, vol. 87, no. 1–2, pp. 113–132, 2011. DOI: [`10.1177/0037549710368029`](https://doi.org/10.1177/0037549710368029).
- G. Wainer, "CD++: a toolkit to develop DEVS models," *Software: Practice and Experience*, vol. 32, no. 13, pp. 1261–1306, 2002. DOI: [`10.1002/spe.482`](https://doi.org/10.1002/spe.482).
- Object Management Group, *Diagram Definition (DD)*, Version 1.1 (`formal/2015-06-01`), 2015. https://www.omg.org/spec/DD/1.1/.

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
