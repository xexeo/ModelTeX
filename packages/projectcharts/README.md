<p align="center"><img src="logo.svg" alt="ModelTeX-projectcharts logo" width="440"></p>

# ModelTeX-projectcharts

Earned Value Management (EVM) and Agile project analytics charts in LaTeX/TikZ built on Layer 2 (`modeltex-charts`) and Layer 1 (`modeltex-base`, OMG DD 1.1).

## Capabilities

- **Earned Value Management (`evmchart`):** plots Planned Value (`PV`), Earned Value (`EV`), and Actual Cost (`AC`) across explicit periods/units with vertical Status Date (`cut=`), `BAC` line, variance brackets (`SV`, `CV`), forecast extension (`EAC`), and automated `CPI`/`SPI` readout (`\EVMSeries`, `\EVMMetric`).
- **Sprint Burndown (`\BurndownChart`):** ideal zero-slope guideline vs. actual remaining work (`remaining=`), optional forecast trajectory, and unit/sprint axis preservation.
- **Release Burnup (`\BurnupChart`):** completed work vs. step-function variable scope (`scope=`) and horizon line.
- **Agile Velocity (`\VelocityChart`):** committed vs. completed zero-baseline paired bars with trailing average line (`\ChartRefLine`).
- **Cumulative Flow Diagram (`\CFDChart`):** stacked workflow stage bands (`Done`, `QA`, `In Progress`, `Backlog`) highlighting WIP bulges and bottlenecks.
- **Dual-Engine & Academic Print Ready:** compiles identically on `pdfLaTeX` and `LuaLaTeX` with strict `[monochrome]` print output.

## Quick Build

```sh
latex modeltex-projectcharts.ins
pdflatex modeltex-projectcharts-tests.tex
lualatex modeltex-projectcharts-tests.tex
pdflatex modeltex-projectcharts.dtx
pdflatex modeltex-projectcharts.dtx
pdflatex modeltex-projectcharts-quickref.tex
```
