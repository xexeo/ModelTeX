# `examples/` — Standalone Examples for ModelTeX-threat

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and converted to PNGs for the web gallery in `../docs/`:

- `ex-attack-tree.tex` — Attack–Defense Tree with disjunctive (`\AttackOR`), conjunctive curved-arc (`\AttackAND`), and sequential left-to-right (`\AttackSAND`) refinements, `cost=`/`diff=`/`prob=` attribute pills, `\DefenseNode` countermeasures, and dashed inhibitory `\AttackCounter` links.
- `ex-stride.tex` — STRIDE Trust-Boundary Data-Flow Diagram combining `\STRIDEExternal`, `\STRIDEProcess`, open-sided `\STRIDEStore` nodes, dashed `\TrustBoundary` containers, and `[S,T,R,I,D,E]` threat badges on boundary-crossing `\STRIDEFlow` edges.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready Attack–Defense Tree with zero color fills.
