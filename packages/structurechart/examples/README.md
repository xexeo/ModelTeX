# `examples/` — Standalone Examples for ModelTeX-structurechart

Standalone LaTeX/TikZ example sources compiled with `pdflatex` and rendered to 180 DPI PNGs for the web gallery in `../docs/`:

- `ex-loan-requests.tex` — Classic "Manage Loan Requests" Structure Chart featuring a root coordinator (`\SCModule`), predefined library modules with vertical sidebars (`\SCLibrary`), simultaneous descending and ascending data couples (`\SCDataDown`, `\SCDataUp`), a conditional diamond (`\SCDiamond`), and a curved loop arc (`\SCLoop`).
- `ex-transform-analysis.tex` — Three-level Yourdon/Constantine Transform-Centered Structure Chart with afferent (input), central transform, and efferent (output) branches, a shared data store (`\SCDataStore`), data couples (`o→`), and ascending/descending control flags (`●→`).
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready Structure Chart combining all four shape types, a loop arc, and bidirectional data and control couples.
