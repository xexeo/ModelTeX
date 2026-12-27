<p align="center"><img src="logo.svg" alt="ModelTeX-kg logo" width="440"></p>

# ModelTeX-kg

> **Status:** Released (`v0.1.0`, OMG DD 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **Knowledge Graphs** in two canonical profiles — **W3C RDF 1.1 / RDF-star (RDF 1.2)** (IRI ovals, typed/language-tagged literal boxes, blank nodes, Named Graphs, and quoted-triple annotations) and **Labeled Property Graphs (LPG / Neo4j Arrows / ISO/IEC 39075 GQL)** (two-compartment `:Label` cards with `{key: value}` node and edge properties) — built on `modeltex-base` (`v0.6.5+`, OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/kg/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/kg/pt/
- **Manual:** [docs/manual.pdf](docs/manual.pdf)
- **Examples:** [examples/](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/kg

## Quick Start

```latex
\usepackage{modeltex-kg}

\begin{kgdiagram}
  \RDFResource[at={(-3.5,0)}]{a}{\texttt{ex:Alice}}
  \RDFResource[at={(2.0,0)}]{u}{\texttt{ex:UFRJ}}
  \RDFPredicate{a}{u}{\texttt{schema:affiliation}}
  \RDFQuotedTriple{qt}{\texttt{ex:Alice schema:affiliation ex:UFRJ}}{a,u}
  \RDFResource[at={(0,2.6)}]{src}{\texttt{ex:HRRecord}}
  \RDFAnnotates{qt.north}{src}{\texttt{prov:wasDerivedFrom}}
\end{kgdiagram}
```

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-kg;D:/GitHub/ModelTeX-base;"
latex modeltex-kg.ins
pdflatex -halt-on-error modeltex-kg-tests.tex
lualatex -halt-on-error modeltex-kg-tests.tex
lualatex modeltex-kg.dtx
lualatex modeltex-kg.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
