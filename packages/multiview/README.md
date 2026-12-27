![ModelTeX-multiview](logo.svg)

# ModelTeX-multiview

**Version 0.1.0** — reusable diagram occurrences, evolving views, manually placed panels, correspondence links and snapshot comparisons. An optional extension of [ModelTeX-base](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (0.8.1 or later). No notation package requires Multiview; no automatic graph layout.

[English](https://xexeo.github.io/ModelTeX/multiview/) · [Português](https://xexeo.github.io/ModelTeX/multiview/pt/) · [Manual (PDF)](docs/manual.pdf) · [Verification](VERIFICATION.md)

## Example

```latex
\usepackage{modeltex-basic,modeltex-multiview}
\begin{MVModel}{system}
  \MVNode{a}{A}{\BasicNode[at={(0,0)}]{a}}
  \MVNode[from=2]{b}{B}{\BasicNode[at={(2,0)}]{b}}
  \MVEdge{ab}{a}{b}{}{\BasicEdge{ab}{a}{b}}
\end{MVModel}
\begin{MVCompose}
  \MVPanel[stage=1]{before}{system}{(0,0)}
  \MVPanel[stage=2]{after}{system}{(4,0)}
  \MVCorrespond{before}{after}{same ID}
\end{MVCompose}
```

![Two views composed with explicit correspondence](docs/gallery/minimal.png)

## Installation and development

Install the distributed modeltex-multiview.sty alongside modeltex-base, or extract it and the examples/tests using `pdflatex modeltex-multiview.ins`.
The literate source is modeltex-multiview.dtx; do not modify generated files directly.
Run `bash scripts/verify.sh` with pdfLaTeX, LuaLaTeX, Poppler and the basic and petri packages installed.
See the manual for the explicit callback contract, visibility keys, deltas, composition commands and limitations.

Version 0.1.0 supports node and binary-edge occurrences.
It does not infer semantics, simulate Petri firing, inspect arbitrary drawings or support all future constructs such as ports and nested groups.
Changes in comparisons are changes of registered label/renderer tokens, not domain-level semantic equivalence.

License: LaTeX Project Public License 1.3c or later. Copyright (C) 2026 Geraldo Xexéo.
