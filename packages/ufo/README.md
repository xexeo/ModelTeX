<p align="center"><img src="logo.svg" alt="ModelTeX-ufo logo" width="440"></p>

# ModelTeX-ufo

> **Status:** `v0.1.0` — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family.

LaTeX / TikZ package for **OntoUML** class diagrams, the UML profile grounded in the **Unified Foundational Ontology (UFO)**. It is a thin profile over `modeltex-uml`: one command per class stereotype and per association stereotype, colours by ontological nature, reading direction, conformance checks against the OntoUML specification, association names in the vocabulary of Tonto, of the specification or of gUFO, an optional listing style for Tonto, and print-ready `[monochrome]` output.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/ufo/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/ufo/pt/
- **Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **Quick reference (PDF):** [`docs/quickref.pdf`](docs/quickref.pdf)
- **Standalone examples:** [`examples/`](examples/)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/ufo

```latex
\usepackage{modeltex-ufo}
\begin{ufodiagram}
  \Relator{Loan}{Loan}
  \Role{Reader}{Reader}
  \Mediation[mult 1=1..*,mult 2=1]{Loan -> |madeBy| Reader}
\end{ufodiagram}
```

## Build & Verify

Requires `modeltex-base` and `modeltex-uml` (2026/12/20 or later) on `TEXINPUTS`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error modeltex-ufo.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-ufo-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-ufo-tests.tex
pdflatex -interaction=nonstopmode -halt-on-error modeltex-ufo.dtx
pdflatex -interaction=nonstopmode -halt-on-error modeltex-ufo.dtx
pdflatex -interaction=nonstopmode -halt-on-error modeltex-ufo-quickref.tex
```

The three `modeltex-ufo-negative-*.tex` files must fail with a package error.

## References

- G. Guizzardi et al., "UFO: Unified Foundational Ontology", *Applied Ontology*, 17(1), 2022. DOI: [`10.3233/AO-210256`](https://doi.org/10.3233/AO-210256).
- G. Guizzardi et al., "Types and taxonomic structures in conceptual modeling", *Data & Knowledge Engineering*, 134, 2021. DOI: [`10.1016/j.datak.2021.101891`](https://doi.org/10.1016/j.datak.2021.101891).
- M. L. Coutinho et al., "A Textual Syntax and Toolset for Well-Founded Ontologies", FOIS 2024. DOI: [`10.3233/FAIA241308`](https://doi.org/10.3233/FAIA241308).
- J. P. A. Almeida et al., "gUFO: A Gentle Foundational Ontology for Semantic Web Knowledge Graphs", *Transactions on Graph Data and Knowledge*, 4(3), 2026. DOI: [`10.4230/TGDK.4.3.5`](https://doi.org/10.4230/TGDK.4.3.5).
- [ISO/IEC 21838-5](https://www.iso.org/standard/89915.html), *Top level ontologies (TLO) — Part 5: Unified Foundational Ontology (UFO)*, under publication in December 2026 (no DOI; text not consulted).
- [OntoUML specification](https://ontouml.readthedocs.io/en/latest/), online documentation (no DOI).

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
