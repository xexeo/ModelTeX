<p align="center"><img src="logo.svg" alt="ModelTeX-gantt logo" width="440"></p>

# ModelTeX-gantt

**Version:** 0.1.0

`modeltex-gantt` draws declarative **Gantt charts** (Henry L. Gantt; Wilson 2003, doi:10.1016/S0377-2217(02)00769-5; PMI PMBOK Guide) in LaTeX/TikZ on top of the `modeltex-table-basic` declarative grid core and `modeltex-base` (OMG Diagram Definition 1.1). Declare hierarchical time headers, summary groups, tasks with completion progress and critical-path emphasis, milestones, status-date markers, and typed dependencies (`fs`, `ss`, `ff`, `sf`) with full `[monochrome]` print support.

## Build & Verify

```sh
latex modeltex-gantt.ins
pdflatex -halt-on-error modeltex-gantt-tests.tex
lualatex -halt-on-error modeltex-gantt-tests.tex
pdflatex -halt-on-error modeltex-gantt.dtx
pdflatex -halt-on-error modeltex-gantt.dtx
```

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
