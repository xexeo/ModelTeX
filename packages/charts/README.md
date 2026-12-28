<p align="center"><img src="logo.svg" alt="ModelTeX-charts logo" width="440"></p>

# ModelTeX-charts (v0.1.0 — Layer 2)

`modeltex-charts` is ModelTeX's **Layer 2** shared quantitative and qualitative visualization engine over `modeltex-base` (OMG Diagram Definition 1.1), designed to power quantitative analytics, Stephen Few dashboards, Edward Tufte range-frames & sparklines, Kuipers QSIM (`qualchart`) / System Dynamics reference modes, and downstream Layer 3 domain packages (`spc`, `projectcharts`, `cgt`, `sd`, `circuits`, `queueing`, `neural`, `research`, `ir`).

## Highlights

- **Stephen Few Standards (`palette=light|medium|dark`):** Colorblind-safe categorical palettes, mandatory zero-baseline bars, bullet charts (`\BulletChart`), direct data labels, subtle gridlines, reference bands (`\ChartRefBand`), and small multiples.
- **Edward Tufte Standards:** `rangeframe` axes trimmed strictly to observed data extents and compact inline/panel `\Sparkline` plots.
- **Declarative `qualchart` Environment:** Kuipers QSIM qualitative landmarks (`\QAxisX`, `\QAxisY`), 15 built-in system dynamics / behavior archetypes (`\QCurve`: `linear`, `exp-growth`, `exp-decay`, `goal-seeking`, `s-curve`, `bathtub`, `bell`, `hockey-stick`, `overshoot-collapse`, `oscillation`, `damped`, `step`, `j-curve`, `spikes`, `waypoints`), `\QZone`, `\QGap`, `\QThreshold`, `\QCrossing`, and `\QShift`.
- **Dual-Engine & Monochrome:** Compiles natively on `pdfLaTeX` and `LuaLaTeX` with zero external plotting dependencies and strict `[monochrome]` print output.

## Documentation & Files

- [Manual (PDF)](docs/manual.pdf)
- [Quick Reference (PDF)](docs/quickref.pdf)
- [Web Documentation (EN)](docs/index.html)
- [Web Documentation (PT-BR)](docs/pt/index.html)
- [Standalone Examples](examples/README.md)

## Author & License

**Geraldo Xexéo** — Programa de Engenharia de Sistemas e Computação, COPPE — Universidade Federal do Rio de Janeiro.  
Released under the [LaTeX Project Public License (LPPL) 1.3c](https://www.latex-project.org/lppl/).
