# `examples/` — Standalone Examples for ModelTeX-opm

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rasterized at 180 DPI to PNGs in `../docs/`:

- `ex-sd.tex` — System Diagram (`SD: Water Boiling & Coffee Making`) with a `physical` `environmental` `Person` agent (`\OPMAgent`), `physical` `Kettle` instrument (`\OPMInstrument`), `physical` `Water` object with `initial` `cold` and `final` `hot` states (`\OPMObjectWithStates`), `physical` `Heating` process, `\OPMConsume`/`\OPMResult` links, and an `\OPMOPL` block.
- `ex-sd1-inzoom.tex` — In-Zoomed System Diagram (`SD1: Automated Braking`) combining `\OPMInZoom[process]`, `\OPMAggregate` and `\OPMExhibit` structural hubs, `event`/`condition` (`e`/`c`) procedural modifiers, lightning-bolt `\OPMInvoke` links, `\OPMEffect`, and `\OPMOPL`.
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) OPM diagram showcasing `\OPMGeneralize`, `\OPMInstantiate`, `\OPMAgent`, `\OPMInstrument`, and `\OPMResult` with zero color fills.
