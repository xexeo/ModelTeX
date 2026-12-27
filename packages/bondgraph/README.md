<p align="center"><img src="logo.svg" alt="ModelTeX-bondgraph logo" width="440"></p>

# ModelTeX-bondgraph

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Bond Graphs** of multi-domain mechatronic and physical systems (Paynter; Karnopp, Margolis & Rosenberg; Borutzky), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/bondgraph/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/bondgraph/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/bondgraph

## Features

- **Multiport Elements (`bondgraph`, kind `bondgraph/bg`):**
  - `\BGSource` (`kind=effort|flow`) for Effort ($S_e$) and Flow ($S_f$) sources, with optional `param=` suffix and automatic default symbols.
  - `\BGElement` (`kind=R|C|I`) for 1-port passive Resistor ($R$), Capacitor ($C$), and Inertia ($I$) elements.
  - `\BGJunction` (`kind=0|1`) for common-effort `0`-junctions and common-flow `1`-junctions (subtle ring/background in color, crisp bold `0`/`1` in `[monochrome]`).
  - `\BGTransducer` (`kind=TF|GY|MTF|MGY`, `modulus=`, `modulus pos=`) for 2-port transformers, gyrators, and modulated transducers.
- **Power & Signal Bonds:**
  - `\BGBond` draws solid half-arrow harpoon power bonds (`half=left|right`) with angle-aware perpendicular **causal strokes** (`causal=none|start|end`), bond index (`num=`), and opposite-side `effort=` / `flow=` labels (`swap` supported).
  - `\BGSignal` draws full-arrow active/signal bonds (`kind=effort|flow`, dashed by default) for modulation and sensor feedback (`bend left=`, `bend right=`, `waypoints=`).
- **OMG DD 1.1 & Print Readiness:**
  - Phase-1 validation, domain binding (`\ModelTeXModelElement` / `model=`), explicit DC `bounds=` and `waypoints=`, semantic `\ModelTeXViewPort` aliases, scoped `\ModelTeXSetStyle`, strict pure black-and-white `[monochrome]` textbook typography, and dual-engine compatibility (`pdfLaTeX` and `LuaLaTeX`).

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-bondgraph.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-bondgraph-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-bondgraph-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-bondgraph.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-bondgraph.dtx
```

## References

- D. C. Karnopp, D. L. Margolis, and R. C. Rosenberg, *System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems*, 5th ed., Wiley, 2012. DOI: [`10.1002/9781118152812`](https://doi.org/10.1002/9781118152812).
- W. Borutzky, *Bond Graph Methodology*, Springer London, 2010. DOI: [`10.1007/978-1-84882-882-7`](https://doi.org/10.1007/978-1-84882-882-7).
- P. J. Gawthrop and G. P. Bevan, "Bond-graph modeling," *IEEE Control Systems*, vol. 27, no. 2, pp. 24–45, Apr. 2007. DOI: [`10.1109/MCS.2007.338279`](https://doi.org/10.1109/MCS.2007.338279).
- 20-sim — Bond Graph Modeling & Simulation Environment: https://www.20sim.com/.
- Object Management Group, *Diagram Definition (DD)*, Version 1.1 (`formal/2015-06-01`), 2015. https://www.omg.org/spec/DD/1.1/.

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
