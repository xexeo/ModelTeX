<p align="center"><img src="logo.svg" alt="ModelTeX-block logo" width="440"></p>

# ModelTeX-block

> **Status:** `v0.2.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Control Systems Block Diagrams** (Ogata, *Modern Control Engineering*; Åström & Murray, *Feedback Systems*; MathWorks Simulink), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/block/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/block/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/block

## Features

- **Control Blocks (`\begin{blockdiagram}[options]`, kind `block/control`):**
  - Transfer Function rectangles (`\BlockTF` supporting fractions like `\dfrac{K}{\tau s + 1}`, `bounds=`, and optional external captions `label=`).
  - Directional Gain triangles (`\BlockGain` with `dir=right` or `dir=left` for feedback paths).
  - Nonlinear characteristic blocks (`\BlockNonlinear` with `kind=sat|deadzone|relay` drawn via TikZ `path picture` over `path picture bounding box`, plus optional caption).
  - Dashed/rounded background subsystem containers (`\BlockSubsystem` via `\ModelTeXStageGroup`).
- **Simulation Blocks (Simulink / Xcos style, drawing only):** `\BlockSource` (`kind=constant|step|ramp|sine|pulse`), `\BlockIntegrator`, `\BlockDelay` (`steps=`), `\BlockMux` / `\BlockDemux` with ports `.in1`, `.out1`, `\BlockScope` and `\BlockLookup` (`points={x/y,...}`).
- **Junctions, Terminals & Feedback Loops:**
  - Summing junctions (`\BlockSum` $7\,\mathrm{mm}$ circle with `west=`, `east=`, `north=`, `south=` signs and `style=perimeter|quadrant`).
  - Take-off branch points (`\BlockBranch` $3.2\,\mathrm{pt}$ dot) and signal terminals (`\BlockTerminal` with `label pos=`).
  - Directed signal arrows (`\BlockSignal` with `route=straight|hv|vh|hvh|vhv|curved`) and orthogonal feedback loops (`\BlockFeedback` with positive or negative `drop=`).
- **OMG DD 1.1 & Print Readiness:**
  - Phase-1 validation, domain binding (`\ModelTeXModelElement` / `model=`), scoped restyling (`\ModelTeXSetStyle`), strict pure black-and-white `[monochrome]` mode, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-block.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-block-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-block-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-block.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-block.dtx
```

## References

- K. Ogata, *Modern Control Engineering*, 5th ed., Prentice Hall / Pearson, 2010, ISBN 978-0-13-615673-4 (no DOI assigned).
- K. J. Åström and R. M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, Princeton University Press, 2008. DOI: [`10.1515/9781400828739`](https://doi.org/10.1515/9781400828739).
- S. J. Mason, "Feedback Theory—Some Properties of Signal Flow Graphs," *Proceedings of the IRE*, vol. 41, no. 9, pp. 1144–1156, 1953. DOI: [`10.1109/JRPROC.1953.274449`](https://doi.org/10.1109/JRPROC.1953.274449).
- MathWorks Simulink — Model-Based Design & Block Diagram Simulation. https://www.mathworks.com/products/simulink.html.
- Object Management Group, *Diagram Definition (DD)*, Version 1.1 (`formal/2015-06-01`), 2015. https://www.omg.org/spec/DD/1.1/.

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
