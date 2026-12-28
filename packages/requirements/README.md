<p align="center"><img src="logo.svg" alt="ModelTeX-requirements logo" width="440"></p>

# ModelTeX-requirements (v0.1.0)

`modeltex-requirements` provides native LaTeX/TikZ visual modeling for **Requirements Modeling Language (RML)** (Objective Chain, Feature Tree, Ecosystem Map, Roles & Permissions Matrix, Event–Response), **Impact Mapping** (Goal $\to$ Actor $\to$ Impact $\to$ Deliverable), and **Volere Snow Card traceability** on top of `modeltex-base` (OMG DD 1.1).

## Documentation & Files

- [Manual (PDF)](docs/manual.pdf)
- [Quick Reference (PDF)](docs/quickref.pdf)
- [Web Documentation (EN)](docs/index.html)
- [Web Documentation (PT-BR)](docs/pt/index.html)
- [Standalone Examples](examples/README.md)

## Build Commands

```powershell
latex modeltex-requirements.ins
pdflatex modeltex-requirements-tests.tex
lualatex modeltex-requirements-tests.tex
pdflatex modeltex-requirements.dtx
pdflatex modeltex-requirements.dtx
pdflatex modeltex-requirements-quickref.tex
```

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro

## License

Released under the [LaTeX Project Public License (LPPL) 1.3c](https://www.latex-project.org/lppl/).
