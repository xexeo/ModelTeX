<p align="center"><img src="logo.svg" alt="ModelTeX-story logo" width="440"></p>

# ModelTeX-story

**Interactive Narrative & Branching Story Graphs (Twine, Ashwell, Ryan, Bernstein) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family, built natively on the OMG Diagram Definition 1.1 (`modeltex-base`) core.

- **Web page (EN):** https://xexeo.github.io/ModelTeX/story/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX/story/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX/story/manual.pdf
- **Repository:** https://github.com/xexeo/ModelTeX/tree/main/packages/story
- **Version:** `0.1.0`

## Features

- **Narrative Nodes:** `\StoryStart`, `\StoryPassage`, `\StoryHub`, `\StoryChoice`, `\StoryCondition`, `\StoryEvent`, and `\StoryEnding`, each with a distinct geometric signature readable in both color and monochrome print.
- **Containers:** `\StoryAct` and `\StoryChapter` background-layer frames accepting `(a)(b)` or `a,b` member lists (including nested chapters inside acts).
- **Typed Narrative Links:** `\StoryLink`, `\StoryChoiceLink` (centered white-pill labels), `\StoryCondLink` (dashed guards), `\StoryReturnLink` (curved hub loop-backs), and `\StoryHiddenLink` (dotted secret paths).
- **OMG DD 1.1 & Monochrome:** ID/endpoint/group validation via `modeltex-base`, global or scoped `\ModelTeXSetStyle`, and pure black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Verify

```sh
latex modeltex-story.ins
pdflatex -halt-on-error modeltex-story-tests.tex
lualatex -halt-on-error modeltex-story-tests.tex
lualatex modeltex-story.dtx
```

## Repository Structure

- `modeltex-story.dtx` / `modeltex-story.ins` — Single literate source (4-phase manual, package, and 5-test executable suite).
- `modeltex-story.sty` / `modeltex-story-tests.tex` — Extracted package and dual-engine verification suite.
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual (`docs/manual.pdf`), and 180 DPI PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

**Geraldo Xexéo**  
Programa de Engenharia de Sistemas e Computação, COPPE  
Universidade Federal do Rio de Janeiro  

Licensed under the LaTeX Project Public License (LPPL), version 1.3c or later.
