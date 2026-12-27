# ModelTeX-quadrants

Gráficos de quatro quadrantes com eixos numéricos e cubos projetados com três critérios.

[English](README.md) · [Manual](docs/manual.pdf) · [Exemplo compilado](docs/demo.pdf)

```latex
\usepackage{modeltex-quadrants}
\begin{analysisquadrants}[x label=Interesse,y label=Poder,
  upper right=Gerenciar de perto]
  \QuadrantPoint{.75}{.8}{Patrocinador}
\end{analysisquadrants}
\begin{analysiscube}[x label=Valor,y label=Urgência,z label=Confiança]
  \CubePoint{.65}{.4}{.8}{A}
\end{analysiscube}
```

Instale `modeltex-base`. Execute `latex modeltex-quadrants.ins` para gerar o pacote, `lualatex modeltex-quadrants.dtx` duas vezes para o manual e `pdflatex examples/demo.tex` para o exemplo. A fonte principal é o `.dtx`.

Use `canvaskit` para os canvases dos livros. Um canvas específico pode ser definido em uma extensão opcional com as primitivas públicas do `canvaskit`.

Implementação inicial preparada com Codex para Geraldo Xexéo. Licença LPPL 1.3c ou posterior.
