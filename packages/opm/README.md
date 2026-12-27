<p align="center"><img src="logo.svg" alt="ModelTeX-opm logo" width="440"></p>

# ModelTeX-opm

> **Status:** `v0.1.0` (OMG Diagram Definition 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Object-Process Methodology (OPM / ISO 19450)** diagrams (Dori 2002, 2016), built on `modeltex-base` (`v0.6.5+`, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/opm/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/opm/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/opm

## Features

- **Diagram Environment (`opmdiagram`):**
  - Registers `opm/sd` (`kind=sd`, default), `opm/sd1` (`kind=sd1`), and `opm/unfold` (`kind=unfold`), with optional `title=` OPD header badge and `[monochrome]` print mode.
- **Things, States, and In-Zooming:**
  - `\OPMObject` (green sharp box) and `\OPMProcess` (blue ellipse) with `physical` (crisp offset drop shadow) vs. `informatical` (flat) essence and `systemic` (solid) vs. `environmental` (dashed) affiliation.
  - `\OPMState` (`initial`, `final`, `default`), `\OPMObjectWithStates`, and `\OPMStateGroup` (ochre/warm-tint rounded states nested inside objects).
  - `\OPMInZoom` using `\ModelTeXViewGroup` for canonical SD→SD1 process and object in-zooming.
- **Structural & Procedural Links + OPL:**
  - Structural hubs with apexes pointing toward the parent: `\OPMAggregate` (solid triangle), `\OPMExhibit` (solid-in-hollow triangle), `\OPMGeneralize` (hollow triangle), `\OPMInstantiate` (dot-in-hollow triangle), and `\OPMTaggedLink` (`uni`/`bi`/`reciprocal` harpoons).
  - Procedural links: `\OPMConsume`, `\OPMResult`, `\OPMEffect`, `\OPMAgent` (filled lollipop), `\OPMInstrument` (hollow lollipop), `event`/`condition` (`e`/`c`) modifiers, and lightning-bolt `\OPMInvoke`.
  - `\OPMOPL` Object-Process Language callout blocks and strict pure black-and-white `[monochrome]` mode.

## Build & Verify

Requires `modeltex-base` (`v0.6.5+`) on `TEXINPUTS`:

```sh
latex -interaction=nonstopmode -halt-on-error modeltex-opm.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-opm-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-opm-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-opm.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-opm.dtx
```

## References

- D. Dori, *Object-Process Methodology: A Holistic Systems Paradigm*, Springer Berlin Heidelberg, 2002. DOI: [`10.1007/978-3-642-56209-9`](https://doi.org/10.1007/978-3-642-56209-9).
- D. Dori, *Model-Based Systems Engineering with OPM and SysML*, Springer New York, 2016. DOI: [`10.1007/978-1-4939-3295-5`](https://doi.org/10.1007/978-1-4939-3295-5).
- ISO/PAS 19450:2015 and ISO 19450:2024 — *Automation systems and integration — Object-Process Methodology*.
- OPCloud — Collaborative OPM Modeling Environment (https://www.opcloud.tech/).
- OMG Diagram Definition (DD) 1.1 Specification (https://www.omg.org/spec/DD/1.1/).

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

Distributed under the LaTeX Project Public License (LPPL) 1.3c.
