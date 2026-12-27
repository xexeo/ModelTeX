# ModelTeX-behaviortree

<p align="center">
  <img src="logo.svg" alt="ModelTeX-behaviortree logo" width="260">
</p>

**Behavior Trees for Robotics and Game AI** (Colledanchise & Ögren, 2018, DOI `10.1201/9780429489105`) in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX-behaviortree/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX-behaviortree/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Elements & Macros

- **Control Flow Nodes:** `\BTRoot`, `\BTSequence` (`→` / `memory` `→*`), `\BTFallback` / `\BTSelector` (`?` / `memory` `?*`), `\BTParallel` (`⇉`, `threshold=M`), `\BTDecorator` (diamond `◇`).
- **Execution Leaf Nodes & Subtrees:** `\BTCondition` (ellipse), `\BTAction` (rectangle), `\BTSubtree` (double-bordered module), optional `status=success|failure|running` badges.
- **Edges & Grouping:** `\BTEdge[route=straight|vhv,label=...]`, `\BTChildren[route=vhv]{parent}{c1,c2,...}`, `\BTGroup[fit=...,label=...]`.
- **Print-ready Monochrome:** `\begin{behaviortree}[monochrome]` renders strict black ink on white background while preserving all shape semantics.

## Building from Source

```powershell
$env:TEXINPUTS = ".;..\ModelTeX-base;"
latex -interaction=nonstopmode -halt-on-error modeltex-behaviortree.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-behaviortree-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-behaviortree-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-behaviortree.dtx
lualatex -interaction=nonstopmode -halt-on-error modeltex-behaviortree.dtx
```
