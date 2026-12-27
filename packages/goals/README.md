<p align="center"><img src="logo.svg" alt="ModelTeX-goals logo" width="440"></p>

# ModelTeX-goals

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Goal-Oriented Requirements Engineering (GORE)** — **iStar 2.0**, **ITU-T Z.151 GRL**, and **KAOS** goal models (actors, roles, agents, dashed actor boundaries, goals, cloud softgoals/qualities, hexagon tasks, resources, beliefs, AND/OR refinements, contribution badges, `—D→` social dependencies, and KAOS goals, requirements, obstacles, agents, operations, and refinement junctions) — built natively on `modeltex-base` (OMG Diagram Definition 1.1), with built-in pure black-and-white `[monochrome]` output.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/goals/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/goals/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/goals

## Build and Verify

Requires `modeltex-base` v0.6.5+ on `TEXINPUTS`:

```bash
latex modeltex-goals.ins
pdflatex -halt-on-error modeltex-goals-tests.tex
lualatex -halt-on-error modeltex-goals-tests.tex
lualatex -halt-on-error modeltex-goals.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
