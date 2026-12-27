<p align="center"><img src="logo.svg" alt="ModelTeX-gameflow logo" width="440"></p>

# ModelTeX-gameflow

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Game Design Loops, Progression Maps, and Game State / Screen Flows** (core and meta gameplay loops, hubs, levels, unlock gates, boss milestones, and UI screen transitions), built natively on `modeltex-base` (`v0.6.5+`, OMG Diagram Definition 1.1). Strictly distinct from `modeltex-machinations` (internal token economies) and `modeltex-fluxogram` (ISO 5807 algorithmic flowcharts).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/gameflow/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/gameflow/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/gameflow

## Vocabulary (`v0.1.0`)

- **Environment:** `\begin{gameflowdiagram}[<options>] ... \end{gameflowdiagram}` (supports `name=`, `monochrome`, and standard TikZ options)
- **Core & Meta Gameplay Loops:** `\GFAction`, `\GFSystem`, `\GFReward`, `\GFLoop` (nestable dashed container)
- **Progression Maps:** `\GFHub`, `\GFLevel`, `\GFGate`, `\GFMilestone`
- **Screen Flow:** `\GFScreen`
- **Connectors:** `\GFFlow`, `\GFLoopFlow` (curved feedback arc), `\GFUnlock` (dashed gate requirement), `\GFTrigger` (open-tip screen transition)
- **Styling:** `\ModelTeXSetStyle`, `shared style=`, and strict black-and-white `[monochrome]`

## Build & Verification

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-gameflow;D:/GitHub/ModelTeX-base;"
latex modeltex-gameflow.ins
pdflatex -halt-on-error modeltex-gameflow-tests.tex
lualatex -halt-on-error modeltex-gameflow-tests.tex
lualatex -halt-on-error modeltex-gameflow.dtx
lualatex -halt-on-error modeltex-gameflow.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
