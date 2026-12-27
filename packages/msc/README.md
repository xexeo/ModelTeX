<p align="center"><img src="logo.svg" alt="ModelTeX-msc logo" width="440"></p>

# ModelTeX-msc

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **ITU-T Z.120 Message Sequence Charts (MSC)** — outer `msc <name>` frames with top-left pentagon tabs, solid instance lifelines with termination foot bars and `X` stop markers, horizontal/sloped messages, environment frame gates (`left`/`right`), spanning hexagonal conditions, local actions, hourglass timers (`\MSCTimerSet`/`\MSCTimerTimeout`/`\MSCTimerReset`), dashed bracketed coregions, and inline expressions (`alt`/`opt`/`loop`/`par`/`exc`) — built on `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/msc/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/msc/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/msc

## Features

- **Normative Z.120 Instances & Messages:** `\MSCInstance` (auto-spaced by `colsep` or custom `x=`, solid lifelines, and bottom termination foot bars), `\MSCStop` (`X`-cross termination), `\MSCStep`, and `\MSCMessage` (horizontal, sloped via `drop=`, self-loops, gap-centered labels across crossed axes, and `left`/`right` frame gates).
- **Signature Z.120 Constructs:** Spanning hexagonal `\MSCCondition`, local `\MSCAction` boxes, hourglass timers (`\MSCTimerSet`, `\MSCTimerTimeout`, `\MSCTimerReset`), dashed bracketed coregions (`\MSCCoregionStart`/`\MSCCoregionEnd` and `\MSCCoregion`), and framed `\begin{MSCInline}...\MSCDivider...\end{MSCInline}` expressions.
- **OMG DD 1.1 Styling & Monochrome:** Scoped `\ModelTeXSetStyle` across twelve `msc/*` style roles, `\diagramfit` integration, and print-ready pure black-and-white `[monochrome]` output.
- **Dual-Engine Verified:** Tested with `-halt-on-error` under both `pdflatex` and `lualatex`.

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-msc;D:/GitHub/ModelTeX-base;"
latex modeltex-msc.ins
pdflatex -halt-on-error modeltex-msc-tests.tex
lualatex -halt-on-error modeltex-msc-tests.tex
lualatex -jobname=manual modeltex-msc.dtx
lualatex -jobname=manual modeltex-msc.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
