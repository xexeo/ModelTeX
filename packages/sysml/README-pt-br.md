![ModelTeX-sysml](logo.svg)

# ModelTeX-sysml

Diagramas SysML 1.7 em LaTeX/TikZ: definição de blocos, blocos internos, requisitos e paramétricos, sobre o [modeltex-uml](https://github.com/xexeo/ModelTeX-uml).

[English](README.md) · [Manual](docs/manual.pdf) · [Site](https://xexeo.github.io/ModelTeX-sysml/pt/)

```latex
\usepackage[T1]{fontenc}
\usepackage[colors]{modeltex-sysml}
\begin{sysmldiagram}[kind=bdd,name=Irrigacao]
  \SysBlock[at={(0,0)},values={capacidade : Litros}]{sys}{SistemaDeIrrigacao}
  \SysBlock[at={(0,-3.5)}]{ctl}{Controlador}
  \SysComposition[uml vertical]{sys.south}{ctl.north}{controlador}{1}
\end{sysmldiagram}
```

## Cobertura da SysML 1.7

Os nove diagramas da SysML 1.7: definição de blocos, blocos internos (portas, interfaces fornecida e requerida, conectores, fluxos de item), paramétrico, requisitos (satisfy, verify, refine, deriveReqt, trace, copy, contenção, allocate), pacotes (modelo, biblioteca, perfil, view, viewpoint, estereótipos), atividade, máquina de estados, sequência e casos de uso. Os quatro últimos usam os comandos do `modeltex-uml` dentro de `sysmldiagram`, que escolhe o ambiente e o cabeçalho pela chave `kind=`. Anotações (rationale, problem, comentários) e alocação incluídas.

## Compilação

Requer `modeltex-uml` (que carrega o `modeltex-base`) e a codificação T1. Execute `latex modeltex-sysml.ins` para gerar o pacote e `lualatex modeltex-sysml.dtx` duas vezes para o manual. Funciona com pdfLaTeX e LuaLaTeX. A fonte única é o `.dtx`.

Licença: LPPL 1.3c ou posterior. Copyright 2026 Geraldo Xexéo.
