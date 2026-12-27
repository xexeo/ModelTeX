<p align="center"><img src="logo.svg" alt="ModelTeX-argument logo" width="440"></p>

# ModelTeX-argument (`v0.1.0`)

`modeltex-argument` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Argumentation Diagrams**, built over `modeltex-base` (OMG Diagram Definition 1.1).

## Features

1. **Toulmin's Model of Argument** (*The Uses of Argument*, 1958/2003): Data (Grounds), Claim, Warrant, Backing, Modal Qualifier, Rebuttal, and canonical inferential connectors (`\ArgSo`, `\ArgSince`, `\ArgOnAccountOf`, `\ArgUnless`).
2. **Dung's Abstract & Bipolar Argumentation Frameworks** (Dung, 1995; Cayrol & Lagasquie-Schiex, 2005): Circular argument nodes with extension statuses (`in`, `out`, `undec`, `neutral`), directed attack edges (`\ArgAttack`), self-loops, and bipolar support edges (`\ArgSupport`).
3. **Structured Argument Maps**: Premises, conclusions, objections, linked co-premise brackets (`\ArgLinkedSupport`), and convergent support links.
4. **OMG DD 1.1 & Print-Ready Monochrome**: Phase-1 validation, domain binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict `[monochrome]` black-and-white output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

## Build & Verify

```bash
latex -interaction=nonstopmode -halt-on-error modeltex-argument.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-argument-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-argument-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-argument.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX/argument/
- Website (PT-BR): https://xexeo.github.io/ModelTeX/argument/pt/
- Manual (PDF): [docs/manual.pdf](docs/manual.pdf)

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
