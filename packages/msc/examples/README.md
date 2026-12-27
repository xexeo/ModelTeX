# `examples/` — Standalone Examples for ModelTeX-msc

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-handshake-timers.tex` — Telecom connection handshake (`msc Handshake`) across three instances (`UE`, `BS`, `Core`), featuring an environment `left` frame gate, hourglass `\MSCTimerSet`, `\MSCTimerReset` (crossed hourglass), `\MSCTimerTimeout` (returning timeout arrow), local `\MSCAction`, and a spanning hexagonal `\MSCCondition`.
- `ex-inline-coregion.tex` — Concurrent packet dispatch (`msc ConcurrentDispatch`) combining a dashed bracketed `\MSCCoregionStart`/`\MSCCoregionEnd` segment, an `alt` `\begin{MSCInline}` expression with `\MSCDivider` and a nested `opt` block, a sloped message (`drop=1`), and early instance termination via `\MSCStop`.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready ITU-T Z.120 MSC combining outer `msc` frame, frame gates, hourglass timers, coregion, inline expression, action, and spanning condition with zero colored inks.
