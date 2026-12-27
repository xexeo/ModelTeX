<p align="center"><img src="logo.svg" alt="ModelTeX-ssm logo" width="440"></p>

# ModelTeX-ssm

> **Version:** `v0.1.0` — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family (OMG Diagram Definition 1.1 / `modeltex-base` v0.6.5+).

LaTeX / TikZ package for **Checkland Soft Systems Methodology (SSM) Conceptual Activity Models** (Checkland 1981, 2000; Checkland & Scholes 1990; Checkland & Poulter 2006) — numbered purposeful activity bubbles, logical dependency arrows, operational system boundaries, nested 3E/5E monitoring-and-control subsystems, and pure black-and-white `[monochrome]` print output. Informal Rich Pictures lie outside the package scope.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/ssm/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/ssm/pt/
- **Reference manual:** [`docs/manual.pdf`](docs/manual.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/ssm

## Quick Start

```latex
\usepackage{modeltex-ssm}
```

```latex
\begin{ssmdiagram}
  \SSMActivity[num=1,at={(-3.2,0)}]{a1}{Appreciate\\context}
  \SSMActivity[num=2,at={(1.2,0)}]{a2}{Define\\outcomes}
  \SSMMonitor[num=3,criteria={E1, E2, E3},at={(-1.0,-2.6)}]{mon}{Monitor\\operations}
  \SSMDepend{a1}{a2}{}
  \SSMFeedback{a2.south west}{mon.north east}{metrics}
  \SSMControlSystem{cs}{Monitoring \& Control (3E)}{(mon)}
  \SSMBoundary{sys}{Purposeful Activity System}{(a1)(a2)(cs)}
\end{ssmdiagram}
```

## Build & Verification

Requires `modeltex-base` v0.6.5+ on `TEXINPUTS`:

```powershell
latex modeltex-ssm.ins
pdflatex -halt-on-error modeltex-ssm-tests.tex
lualatex -halt-on-error modeltex-ssm-tests.tex
lualatex modeltex-ssm.dtx
lualatex modeltex-ssm.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
