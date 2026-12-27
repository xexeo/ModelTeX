<p align="center"><img src="logo.svg" alt="ModelTeX-ontology logo" width="440"></p>

# ModelTeX-ontology

> **Status:** Released (`v0.1.0`, OMG DD 1.1) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **W3C OWL 2 & VOWL 2.0 Ontology Diagrams** (TBox schemas with class circles, `owl:Thing`, equivalent/external/deprecated classes, yellow datatype/literal rectangles, blue object-property and green datatype-property label boxes, `rdfs:subClassOf` hollow-triangle arrows, disjointness and set-operator circles, cardinality badges, and strict `[monochrome]` B&W print support), built on `modeltex-base` (`v0.6.5+`, OMG Diagram Definition 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/ontology/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/ontology/pt/
- **Manual:** [docs/manual.pdf](docs/manual.pdf)
- **Examples:** [examples/](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/ontology

## Quick Start

```latex
\usepackage{modeltex-ontology}

\begin{ontologydiagram}
  \OWLThing[at={(0,4.2)}]{thing}{}
  \OWLClass[at={(0,1.5)}]{person}{Person}
  \OWLClass[at={(-3.6,-1.4)}]{prof}{Professor}
  \OWLClass[at={(3.6,-1.4)}]{stud}{Student}
  \OWLDatatype[at={(-4.8,1.5)}]{xsdstr}{xsd:string}
  \OWLSubClassOf[label]{person}{thing}
  \OWLSubClassOf{prof}{person}
  \OWLSubClassOf{stud}{person}
  \OWLDisjoint{prof}{stud}
  \OWLDatatypeProp{person}{xsdstr}{name}
  \OWLObjectProp[route=curved,bend=24,card={0..*}]{prof}{stud}{advises}
\end{ontologydiagram}
```

## Build & Verify

```powershell
$env:TEXINPUTS = ".;D:/GitHub/ModelTeX-ontology;D:/GitHub/ModelTeX-base;"
latex modeltex-ontology.ins
pdflatex -halt-on-error modeltex-ontology-tests.tex
lualatex -halt-on-error modeltex-ontology-tests.tex
lualatex -output-directory=docs -jobname=manual modeltex-ontology.dtx
lualatex -output-directory=docs -jobname=manual modeltex-ontology.dtx
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
