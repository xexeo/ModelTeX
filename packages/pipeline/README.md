<p align="center">
  <img src="docs/logo.svg" alt="ModelTeX-pipeline logo" width="120">
</p>

# ModelTeX-pipeline

Processor **pipeline timing diagrams** (`IF/ID/EX/MEM/WB`, stall bubbles, branch flushes, data forwarding, superscalar issue) and **pipelined datapath diagrams** (`IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB` stage registers) in LaTeX/TikZ, built on [`modeltex-base`](https://github.com/xexeo/ModelTeX/tree/main/packages/base) (OMG DD 1.1).

- **Documentation (EN):** https://xexeo.github.io/ModelTeX/pipeline/
- **Documentação (PT):** https://xexeo.github.io/ModelTeX/pipeline/pt/
- **Reference Manual (PDF):** [`docs/manual.pdf`](docs/manual.pdf)
- **ModelTeX Hub:** https://xexeo.github.io/ModelTeX/

## Coverage

- **Pipeline Timing (`pipelinediagram`):** Automatic cycle headers `CC 1..N`, `\PipeInst` with color-coded stage cells (`IF`, `ID`, `EX`, `MEM`, `WB`, `STALL`, `FLUSH`), `\PipeForward` bypassing arrows, and `\PipeHazard` dependency arrows.
- **Pipelined Datapath (`datapathdiagram`):** Vertical stage registers (`\DPReg`), functional units (`\DPUnit` — `pc`, `mem`, `regfile`, `alu`, `mux`, `ctrl`), and typed buses (`\DPWire` — `data`, `ctrl`, `fwd`).
- **Monochrome Print Mode:** `\usepackage[monochrome]{modeltex-pipeline}` or `[monochrome]` on either environment.
- **Dual-Engine Verified:** Compiles cleanly on both `pdfLaTeX` and `LuaLaTeX`.

## Build & Installation

```bash
tex modeltex-pipeline.ins
pdflatex modeltex-pipeline.dtx
pdflatex modeltex-pipeline.dtx
```

## Examples

See [`examples/README.md`](examples/README.md) for all five standalone examples.

## Author & License

- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro.
- **License:** LaTeX Project Public License (LPPL) 1.3c or later.
