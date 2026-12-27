# `examples/` — Standalone Examples for ModelTeX-sdl

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-protocol-efsm.tex` — Complete ITU-T Z.100 protocol EFSM (`TransportEndpoint`) inside `\SDLProcess`, featuring `\SDLStart`, `\SDLState`, concave `\SDLInput`, `\SDLTask` (`SET(T1)` / `RESET(T1)`), convex `\SDLOutput`, slanted `\SDLSave` queue deferral, timeout recovery, `\SDLBranch`, and `\SDLFlow`.
- `ex-procedure-create.tex` — SDL process (`CallDispatcher`) demonstrating `\SDLDecision` diamonds with white-pill guards, double-sidebar `\SDLCall` procedure invocation, dashed-inset `\SDLCreate` worker instantiation, and the normative `\SDLStop` `X`-cross terminator.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready SDL/GR diagram combining process frame, states, input, save, decision, procedure call, output, task, and stop cross with zero colored inks.
