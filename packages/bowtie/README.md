<p align="center"><img src="logo.svg" alt="ModelTeX-bowtie logo" width="440"></p>

# ModelTeX-bowtie

**Version:** 0.1.0

`modeltex-bowtie` draws **Bowtie risk analysis diagrams** (IEC 31010 / CCPS & Energy Institute) in LaTeX/TikZ over the OMG Diagram Definition 1.1 core of `modeltex-base`. Declare the **Hazard**, central **Top Event**, left-side **Threats** and **Prevention Barriers**, right-side **Recovery/Mitigation Barriers** and **Consequences**, plus **Degradation Factors** and **Degradation Controls** with optional effectiveness, owner, and criticality tags.

## Build & Verify

```sh
latex modeltex-bowtie.ins
pdflatex -halt-on-error modeltex-bowtie-tests.tex
lualatex -halt-on-error modeltex-bowtie-tests.tex
lualatex -halt-on-error modeltex-bowtie.dtx
lualatex -halt-on-error modeltex-bowtie.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX/bowtie/
- Website (PT-BR): https://xexeo.github.io/ModelTeX/bowtie/pt/

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
