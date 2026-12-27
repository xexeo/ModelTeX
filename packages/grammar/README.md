<p align="center">
  <img src="logo.svg" alt="ModelTeX-grammar logo" width="440">
</p>

# ModelTeX-grammar

**Syntax / Railroad Diagrams (Wirth 1977 / EBNF / SQLite style) for LaTeX / TikZ** — part of the [ModelTeX](https://xexeo.github.io/ModelTeX/) family. Because syntax railroad diagrams are compositional recursive box-and-track trees rather than node-and-edge graphs, `grammardiagram` composes baseline-aligned TikZ boxes directly while reusing `modeltex-base` for `\ModelTeXDeclareStyle` / `\ModelTeXSetStyle` and `\diagramfit`.

- **Web page (EN):** https://xexeo.github.io/ModelTeX-grammar/
- **Página Web (PT-BR):** https://xexeo.github.io/ModelTeX-grammar/pt/
- **Manual (PDF):** https://xexeo.github.io/ModelTeX-grammar/manual.pdf
- **Version:** `0.1.0`

## Features

- **Terminals & Non-terminals:** Rounded stadium pills (`\GTerm`), rectangular production boxes (`\GNonTerm`), inline comments (`\GComment`), and empty pass-through tracks (`\GSkip`).
- **Compositional Railroad Combinators:** Sequences (`\GSeq`), optional bypass arcs (`\GOpt`), multi-way choices (`\GChoice` / `\GAlt`), one-or-more repetition loops with optional return-track separators (`\GLoop`), and zero-or-more repetition (`\GZeroOrMore`).
- **Arbitrary Recursive Nesting:** Every element is aligned on the horizontal track baseline (`y=0`) via LaTeX3 depth-safe boxes, preventing overlaps and register collisions.
- **Styling & Monochrome:** Global/scoped restyling via `\ModelTeXSetStyle`, local `color=` overrides, and strict black-and-white `[monochrome]` output verified on both `pdfLaTeX` and `LuaLaTeX`.

## Repository Structure

- `modeltex-grammar.dtx` / `modeltex-grammar.ins` — Single literate source (manual, package, and executable test suite).
- `examples/` — Standalone TikZ example sources (see [`examples/README.md`](examples/README.md)).
- `docs/` — GitHub Pages site, compiled PDF manual, and rendered PNG gallery (see [`docs/README.md`](docs/README.md)).

## Author & License

Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
Licensed under LPPL 1.3c or later.
