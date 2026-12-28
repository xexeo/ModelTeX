<p align="center"><img src="logo.svg" alt="ModelTeX-spc logo" width="440"></p>

# ModelTeX-spc

Statistical Process Control (SPC) and Pareto charts for LaTeX/TikZ built on Layer 2 (`modeltex-charts`) and Layer 1 (`modeltex-base`, OMG DD 1.1).

## Capabilities

- **Dual-Scale Pareto Charts (`\ParetoChart`):** automatic stable descending sort (preserving declaration order on ties) or fixed order (`sort=none`), frequency/cost bars anchored at zero, cumulative `%` curve on secondary right Y-axis, dashed `80%` vital-few threshold, and direct labels.
- **Shewhart Control Charts (`\ControlChart`, `\XbarRChart`):** $\bar{X}$, $R$, $s$, $p$, $c$, $u$, and median Run charts with explicit or $\sigma$-computed `UCL`/`CL`/`LCL`, optional $\pm 1\sigma / 2\sigma / 3\sigma$ control zones, and automated Western Electric Rule~1 (outside $3\sigma$) and Rule~2 ($\ge 7$ consecutive points on one side of CL) markers.
- **Process Capability Histograms (`\CapabilityHistogram`):** zero-base frequency bins overlaid with vertical **LSL** / **USL** / **Target** lines, optional normal curve fit, and automatic $C_p / C_{pk}$ capability reporting.
- **Dual-Engine & Academic Print Ready:** compiles identically on `pdfLaTeX` and `LuaLaTeX` with strict black-and-white `[monochrome]` output.

## Quick Build

```sh
latex modeltex-spc.ins
pdflatex modeltex-spc-tests.tex
lualatex modeltex-spc-tests.tex
pdflatex modeltex-spc.dtx
pdflatex modeltex-spc.dtx
pdflatex modeltex-spc-quickref.tex
```
