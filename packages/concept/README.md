<p align="center"><img src="logo.svg" alt="ModelTeX-concept logo" width="440"></p>

# ModelTeX-concept

> **Status:** Released (`v0.1.0`, OMG DD 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Concept Maps** following **Novak, Gowin, and Kahle (1984)** and **IHMC CmapTools** (focus questions, hierarchical concept nodes, borderless propositional linking phrases, domain clusters, undirected links, and dashed curved cross-links), built on `modeltex-base` (`v0.6.5+`, OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/concept/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/concept/pt/
- **Manual:** [docs/manual.pdf](docs/manual.pdf)
- **Examples:** [examples/](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/concept

## Quick Start

```latex
\usepackage{modeltex-concept}

\begin{conceptdiagram}
  \FocusQuestion[at={(0,3.8)}]{fq}{Focus Question: What makes a concept map effective?}
  \ConceptRoot[at={(0,2.1)}]{cm}{Concept\\Map}
  \ConceptNode[at={(-3.5,0)}]{p}{Propositions}
  \ConceptNode[at={(3.5,0)}]{h}{Hierarchy}
  \ConceptLink{cm}{p}{expresses}
  \ConceptLink{cm}{h}{follows}
  \ConceptCrossLink[bend=-22]{p}{h}{clarify}
\end{conceptdiagram}
```

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-concept;D:/GitHub/ModelTeX-base;"
latex modeltex-concept.ins
pdflatex -halt-on-error modeltex-concept-tests.tex
lualatex -halt-on-error modeltex-concept-tests.tex
lualatex modeltex-concept.dtx
lualatex modeltex-concept.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
