# ModelTeX-skillatoms

<p align="center">
  <img src="logo.svg" alt="ModelTeX-skillatoms logo" width="260">
</p>

**Skill Atoms and Skill Chains (Daniel Cook, *The Chemistry of Game Design*, 2007)** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/skillatoms/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/skillatoms/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Profiles

1. **`skillatom`** (`skillatoms/atom`): Four-stage player learning loop (`\SkillAction`, `\SkillSimulation`, `\SkillFeedback`, `\SkillModeling`), optional external nodes (`\SkillCue` with `kind=input|reward|burnout`), directed edges (`\SkillFlow`), and the one-line `\SkillCycle` shorthand.
2. **`skillchain`** (`skillatoms/chain`): Progression and mastery graphs (`\SkillAtom` with `state=unlearned|practicing|mastered|burnout` and `code=`, `\SkillMastery`, `\SkillLeadsTo`, `\SkillCombines`, and `\SkillDomain` background bands).

## Building from Source

```powershell
$env:TEXINPUTS = ".;..\ModelTeX-base;"
latex -interaction=nonstopmode -halt-on-error modeltex-skillatoms.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-skillatoms-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-skillatoms-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-skillatoms.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-skillatoms.dtx
```
