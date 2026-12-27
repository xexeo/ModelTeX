# `examples/` — Standalone Examples for ModelTeX-faulttree

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rasterized to PNG at 180 DPI for the web gallery in `../docs/`:

- `ex-power.tex` — Loss of Backup Power fault tree featuring `\FTTopEvent`, `\FTIntermediate`, `\FTAnd`, `\FTOr`, `\FTBasic`, `\FTUndeveloped`, `\FTHouse`, quantitative `prob=` / `rate=` pills, and `\FTConnect` bus routing.
- `ex-aerospace.tex` — Aerospace Propulsion & Avionics Anomaly showcasing `\FTPand`, `\FTXor`, `\FTVote` (`2/3`), `\FTInhibit` with `\FTCondition` and `\FTConditionLink`, `\FTBasic[box]`, `\FTHouse`, and `\FTTransferIn` / `\FTTransferOut` (`T1`).
- `ex-monochrome.tex` — Strict pure black-and-white (`[monochrome]`) Fault Tree featuring `\FTAnd`, `\FTOr`, `\FTInhibit` + `\FTCondition`, `\FTBasic`, and `\FTTransferIn`.
