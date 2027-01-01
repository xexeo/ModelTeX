<p align="center"><img src="logo.svg" alt="ModelTeX-iching logo" width="440"></p>

# ModelTeX-iching

I Ching (*Yijing*, Book of Changes) structural diagrams, changing-line transformations (`6/7/8/9`), complete King Wen 1–64 table, circular Bagua (Fu Xi & King Wen), Shao Yong $8\times 8$ binary square, Lo Shu, He Tu, and three-coin vs. yarrow-stalk casting diagrams for LaTeX and TikZ over `modeltex-base` (OMG DD 1.1).

- **Website:** https://xexeo.github.io/ModelTeX/iching/ (EN) · https://xexeo.github.io/ModelTeX/iching/pt/ (PT-BR)
- **Manual:** [`docs/manual.pdf`](docs/manual.pdf)
- **Quick Reference:** [`docs/quickref.pdf`](docs/quickref.pdf)
- **License:** LPPL 1.3c

## Quick Start

```latex
\usepackage{modeltex-iching}
\begin{ichingdiagram}
  \IChingCast[at={(0,0)}]{c1}{798678}
  \IChingBagua[at={(6,0)},order=fuxi]{bg1}
\end{ichingdiagram}
```

## Build & Verify

```bash
pdflatex -interaction=nonstopmode -halt-on-error modeltex-iching.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-iching-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-iching-tests.tex
pdflatex -interaction=nonstopmode -halt-on-error modeltex-iching.dtx
```
