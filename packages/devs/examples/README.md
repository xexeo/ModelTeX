# `examples/` — Standalone Examples for ModelTeX-devs

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and converted to PNGs at 180 DPI for the web gallery in `../docs/`:

- `ex-atomic.tex` — Parallel DEVS Atomic Processor with Queue (`passive` and `busy` states, `ta(s)` / `\sigma`, `\DEVSExt`, `\DEVSInt`, `\DEVSCon`, and `\DEVSLoop` self-loops).
- `ex-coupled.tex` — Experimental Frame + Processor (`EF-P`) Coupled DEVS model with an outer `\DEVSCoupledFrame`, `Generator`, `Processor`, and `Transducer` atomic blocks, directional `\DEVSPort` markers, and EIC, IC, and EOC couplings.
- `ex-monochrome.tex` — Strict pure black-and-white (`[monochrome]`) Coupled DEVS diagram featuring a nested `\DEVSCoupledBlock` sub-model and port-to-port couplings.
