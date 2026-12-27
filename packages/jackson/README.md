<p align="center">
  <img src="logo.svg" alt="ModelTeX-jackson logo" width="440">
</p>

# ModelTeX-jackson

**Jackson Structured Programming (JSP, 1975) and Jackson System Development (JSD, 1983) diagrams for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-jackson/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-jackson/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX-jackson/manual.pdf
- **Version:** `0.2.0`

## Features Across All 4 Jackson Diagram Families

- **Data Structure Diagrams (`dsddiagram` / `jspdiagram`):** `\JSPNode` (with `root`, `cond=`, `op=`, `op-pos=`), `\JSPIter` (`*`), `\JSPSelect` (`°`), `\JSPNull` (optional `plain` without `°`), orthogonal buses (`\JSPChildren`, `\JSPLink` with `cond=`), and dashed correspondences (`\JSPCorrespond` with optional `label=`).
- **Program Structure Diagrams (`psddiagram` / `jspdiagram`):** Full backtracking support via `\JSPPosit` (`?`), `\JSPAdmit` (`!`), `\JSPQuit` (`Q`), and reusable substructures (`\JSPSubtree`), plus multi-operation badges (`op={1,3}`, `op-pos=sw|se|e|w`).
- **Entity-Structure Diagrams (`esddiagram`):** Warm amber JSD entity lifecycle trees with `\JSDEntity` and `\JSDAction` supporting `shared` action pills and `marsupial` dashed double borders.
- **System Specification & Network Diagrams (`ssddiagram` / `jsdsnddiagram`):** `\SSDProcess` (`type=model|function|io|external`), circular `\SSDStream` (`merge=rough|fixed`), diamond `\SSDStateVector`, SID companion nodes (`\SIDDatabase`, `\SIDScheduler`), `\SSDRoughMerge` fan-ins, and connectors (`\SSDConnect`, `\SSDStreamLink`, `\SSDSVLink`) with `||` multiplicity bars (`multiplicity=src|dst|both`).
- **OMG DD 1.1 & Monochrome:** Full ID/endpoint validation via `modeltex-base`, global/scoped `\ModelTeXSetStyle`, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-jackson.dtx` / `modeltex-jackson.ins` — Single literate source (4-phase manual, package, and 7-test executable suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
