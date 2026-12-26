<p align="center"><img src="logo.svg" alt="ModelTeX-storymap logo" width="440"></p>

# ModelTeX-storymap

**Version:** 0.1.0

`modeltex-storymap` draws declarative **User Story Maps** (Jeff Patton, *User Story Mapping*, 2014) and **Kanban Boards** (David J. Anderson, *Kanban*, 2010) in pure native LaTeX over `modeltex-table-basic` (zero TikZ views). Declare backbone activities, user steps, release slices, swimlanes, WIP-limited columns with automatic over-WIP alerts, and styled story/work cards with strict `[monochrome]` print support.

## Build & Verify

```sh
latex modeltex-storymap.ins
pdflatex -halt-on-error modeltex-storymap-tests.tex
lualatex -halt-on-error modeltex-storymap-tests.tex
pdflatex -halt-on-error modeltex-storymap.dtx
pdflatex -halt-on-error modeltex-storymap.dtx
```

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Distributed under the LaTeX Project Public License (LPPL) 1.3c or later.
