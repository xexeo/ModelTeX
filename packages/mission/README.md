# ModelTeX-mission

<p align="center">
  <img src="logo.svg" alt="ModelTeX-mission logo" width="260">
</p>

**Mission and Lock-and-Key Graphs for Level Design** (Joris Dormans, 2010, DOI `10.1145/1814256.1814257`; Ernest Adams & Joris Dormans, 2012, *Game Mechanics: Advanced Game Design*) in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX-mission/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX-mission/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Elements & Macros

- **Mission Nodes:** `\MissionEntrance`, `\MissionGoal`, `\MissionKey` (`kind=key|item|lever|multi`), `\MissionLock` (`kind=lock|bosslock|multi|valve`), `\MissionTest` (`kind=test|puzzle|combat|boss`), `\MissionReward` (`kind=reward|secret|hook`), `\MissionRoom`.
- **Progression & Unlock Edges:** `\MissionPath` (`kind=tight|loose|oneway|shortcut`), `\MissionUnlocks` (dashed key-to-lock dependency).
- **Spatial Grouping:** `\MissionZone[fit=...,label=...]`.
- **Print-ready Monochrome:** `\begin{missiongraph}[monochrome]` renders strict black ink on white background preserving all codes, shapes, and edge styles.

## Building from Source

```powershell
$env:TEXINPUTS = ".;..\ModelTeX-base;"
latex -interaction=nonstopmode -halt-on-error modeltex-mission.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-mission-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-mission-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-mission.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-mission.dtx
```
