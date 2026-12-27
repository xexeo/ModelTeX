<p align="center"><img src="logo.svg" alt="ModelTeX-sdl logo" width="440"></p>

# ModelTeX-sdl

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **ITU-T Z.100 / Z.101 SDL/GR (Specification and Description Language — Graphical Representation)** process diagrams, built on `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/sdl/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/sdl/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/sdl

## Features

- **Normative SDL/GR Shapes:** `\SDLStart` (stadium capsule), `\SDLState` (rounded state supporting `*` and state lists), `\SDLInput` (concave inward V-notch), `\SDLOutput` (convex outward V-point pentagon), `\SDLSave` (slanted parallelogram), `\SDLTask` (action/timer rectangle), `\SDLDecision` (diamond), `\SDLCall` (double-sidebar procedure call), `\SDLCreate` (dashed-inset create request), `\SDLStop` (`X`-cross terminator), and `\SDLProcess` (outer process frame).
- **Connectors & Ports:** `\SDLFlow` (directed transitions with `route=ortho`, `route=curved`, and white-pill guard labels), `\SDLBranch` (orthogonal state-to-input/save attachments), and `\SDLPort` (`\ModelTeXViewPort` semantic aliases).
- **OMG DD 1.1 & Styling:** Scoped `\ModelTeXSetStyle`, `model=` / `bounds=` / `waypoints=` support, and print-ready pure black-and-white `[monochrome]` output.
- **Dual-Engine Verified:** Tested with `-halt-on-error` under both `pdflatex` and `lualatex`.

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-sdl;D:/GitHub/ModelTeX-base;"
latex modeltex-sdl.ins
pdflatex -halt-on-error modeltex-sdl-tests.tex
lualatex -halt-on-error modeltex-sdl-tests.tex
lualatex -jobname=manual modeltex-sdl.dtx
lualatex -jobname=manual modeltex-sdl.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
