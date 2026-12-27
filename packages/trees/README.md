<p align="center"><img src="logo.svg" alt="ModelTeX-trees logo" width="440"></p>

# ModelTeX-trees

> **Status:** Released (`v0.1.0`) — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family (OMG Diagram Definition 1.1).

LaTeX / TikZ package for **Data Structure & Algorithm Trees** (BST, AVL with balance-factor/height badges, Red-Black Trees with monochrome-safe double-ring encoding, `NIL` sentinels, rotation subtrees, multi-key B-Trees with indexed child pointers, Binary Heaps with synchronized 1-indexed arrays, and Tries with terminal double-circles), built on `modeltex-base` (v0.6.5+, OMG DD 1.1).

- **Web page (EN):** https://xexeo.github.io/ModelTeX/trees/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/trees/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/trees

## Build & Verify

Requires `modeltex-base` v0.6.5+. Extract `modeltex-trees.sty` and `modeltex-trees-tests.tex` from the single literate source `modeltex-trees.dtx`:

```bash
latex modeltex-trees.ins
pdflatex -halt-on-error modeltex-trees-tests.tex
lualatex -halt-on-error modeltex-trees-tests.tex
lualatex -halt-on-error modeltex-trees.dtx
```

## License

Distributed under the LaTeX Project Public License (LPPL), version 1.3c or later.

## Author

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro
