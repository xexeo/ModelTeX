# ModelTeX-tables

SWOT, GUT, RACI, CRUD, matrizes de risco e QFD com tabelas nativas LaTeX.

[English](README.md) · [Manual](docs/manual.pdf) · [Exemplo compilado](docs/demo.pdf)

```latex
\usepackage{modeltex-tables}
\GUTMatrix[Problema]{\GUTRow{Backup ausente}{5}{5}{4}}
```

Instale `modeltex-base`. Execute `latex modeltex-tables.ins` para gerar o pacote, `lualatex modeltex-tables.dtx` duas vezes para o manual e `pdflatex examples/demo.tex` para o exemplo. A fonte principal é o `.dtx`.

Use `canvaskit` para os canvases dos livros. Um canvas específico pode ser definido em uma extensão opcional com as primitivas públicas do `canvaskit`.

Implementação inicial preparada com Codex para Geraldo Xexéo. Licença LPPL 1.3c ou posterior.
