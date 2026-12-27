<p align="center"><img src="logo.svg" alt="ModelTeX-bayes logo" width="440"></p>

# ModelTeX-bayes

> **Status:** Released (`v0.1.0`, OMG DD 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Probabilistic Graphical Models (PGMs)** — **Bayesian Networks (DAGs)**, **Markov Random Fields**, **Factor Graphs**, and **Nested Plate Notation** (Koller & Friedman, 2009; Buntine, 1994; Kschischang, Frey & Loeliger, 2001) — built on `modeltex-base` (`v0.6.5+`, OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/bayes/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/bayes/pt/
- **Manual:** [docs/manual.pdf](docs/manual.pdf)
- **Examples:** [examples/](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/bayes

## Quick Start

```latex
\usepackage{modeltex-bayes}

\begin{bayesdiagram}
  \BayesConstant[at={(-4.8,0.4)}]{alpha}{$\alpha$}
  \BayesLatent[at={(-2.7,0.4)}]{theta}{$\theta_d$}
  \BayesLatent[at={(-0.4,0.4)}]{z}{$z_{d,n}$}
  \BayesObserved[at={(2.1,0.4)}]{w}{$w_{d,n}$}
  \BayesEdge{alpha}{theta}{}
  \BayesEdge{theta}{z}{}
  \BayesEdge{z}{w}{}
  \BayesPlate{plateN}{$N_d$}{z,w}
  \BayesPlate{plateM}{$M$}{theta,plateN}
\end{bayesdiagram}
```

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-bayes;D:/GitHub/ModelTeX-base;"
latex modeltex-bayes.ins
pdflatex -halt-on-error modeltex-bayes-tests.tex
lualatex -halt-on-error modeltex-bayes-tests.tex
lualatex modeltex-bayes.dtx
lualatex modeltex-bayes.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
