<p align="center"><img src="logo.svg" alt="ModelTeX-trace logo" width="440"></p>

# ModelTeX-trace (`v0.1.0`)

`modeltex-trace` is a LaTeX/TikZ package in the [ModelTeX](https://xexeo.github.io/ModelTeX/) family for **Distributed Systems Space-Time Diagrams**, built over `modeltex-base` (OMG Diagram Definition 1.1).

## Features

1. **Lamport Space-Time Diagrams** (Lamport, *CACM* 1978): Horizontal process timelines (`\TraceProcess`), discrete local/send/receive/snapshot events (`\TraceEvent`), scalar Lamport clocks (`clock=`), Vector Clocks (`vclock=`), execution/critical-section intervals (`\TraceInterval`), crash markers (`\TraceCrash`), and diagonal causal arrows (`\TraceMsg`, `\TraceLostMsg`).
2. **Chandy–Lamport Global Snapshots & Cuts** (Chandy & Lamport, *ACM TOCS* 1985): Consistent and inconsistent global cuts (`\TraceCut`), snapshot marker arrows (`\TraceMarker`), and optional time axis (`\TraceTimeAxis`).
3. **OMG DD 1.1 & Print-Ready Monochrome**: Phase-1 validation, domain binding (`model=`), semantic ports, scoped `\ModelTeXSetStyle`, strict `[monochrome]` black-and-white output, and dual-engine verification (`pdfLaTeX` & `LuaLaTeX`).

## Build & Verify

```bash
latex -interaction=nonstopmode -halt-on-error modeltex-trace.ins
pdflatex -interaction=nonstopmode -halt-on-error modeltex-trace-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-trace-tests.tex
lualatex -interaction=nonstopmode -halt-on-error modeltex-trace.dtx
```

## Documentation

- Website (EN): https://xexeo.github.io/ModelTeX-trace/
- Website (PT-BR): https://xexeo.github.io/ModelTeX-trace/pt/
- Manual (PDF): [docs/manual.pdf](docs/manual.pdf)

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c.
