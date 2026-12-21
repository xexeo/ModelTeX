# `examples/` — Standalone Examples for ModelTeX-trace

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and converted to PNGs for the web gallery in `../docs/`:

- `ex-lamport.tex` — Three-process Lamport logical clock space-time diagram with scalar clocks (`clock=`), causal messages (`\TraceMsg`), a mid-flight lost message (`\TraceLostMsg`), and a time axis (`\TraceTimeAxis`).
- `ex-vector-cuts.tex` — Three-process Vector Clock (`vclock=`) and Chandy–Lamport global snapshot diagram with snapshot markers (`kind=snapshot`, `\TraceMarker`) and both consistent (`consistent`) and inconsistent (`inconsistent`) global cuts (`\TraceCut`).
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready space-time diagram with a critical-section interval (`\TraceInterval`), a consistent global cut (`\TraceCut`), and a crash-stop marker (`\TraceCrash`).
