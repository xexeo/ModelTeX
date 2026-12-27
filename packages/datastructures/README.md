<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-datastructures logo" width="120">
</p>

# ModelTeX-datastructures

Classic computer-science **data structure diagrams** (arrays, singly and doubly linked lists, hash tables with chaining, stacks, queues, and pointer-cursor invariants) in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) and complementing [`ModelTeX-trees`](https://github.com/xexeo/ModelTeX/tree/main/packages/trees).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/datastructures/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/datastructures/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Arrays (`\DSArray`):** Horizontal or `vertical` indexed arrays (`start=0|1`, `highlight={...}`, named cells `id@0`, `id@1`, ...).
- **Linked Lists (`\DSNode`, `\DSPtrVar`, `\DSPtr`):** Singly and `doubly` linked nodes with pointer-origin dots, `null next` / `null prev` slashes, and curved bidirectional pointers.
- **Stacks & Queues (`\DSStack`, `\DSIndexPtr`):** Open-top LIFO stacks with automatic `top` arrows and FIFO queues / partition arrays with `head`/`tail`/`i`/`j`/`pivot` cursors.
- **Hash Tables:** Vertical bucket arrays (`\DSArray[vertical]`) combined with horizontal linked chains (`\DSNode` + `\DSPtr`).
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-datastructures}` or `\begin{dsdiagram}[monochrome]`.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-datastructures.ins
pdflatex modeltex-datastructures.dtx
pdflatex modeltex-datastructures.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all five standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
