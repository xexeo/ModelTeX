# ModelTeX-gpss

<p align="center">
  <img src="logo.svg" alt="ModelTeX-gpss logo" width="260">
</p>

**GPSS (General Purpose Simulation System) Block Diagrams** in LaTeX & TikZ on top of `modeltex-base` (OMG Diagram Definition 1.1, v0.7.1+).

- **Web page (EN):** https://xexeo.github.io/ModelTeX-gpss/
- **Página web (PT-BR):** https://xexeo.github.io/ModelTeX-gpss/pt/
- **Manual (PDF):** [docs/manual.pdf](docs/manual.pdf)
- **Version:** `0.1.0` (Released, dual-engine verified on `pdfLaTeX` and `LuaLaTeX`)
- **Author:** Geraldo Xexéo — Programa de Engenharia de Sistemas e Computação, COPPE, Universidade Federal do Rio de Janeiro
- **License:** LPPL 1.3c or later

## Highlights

- **15 Canonical GPSS Block Shapes:** `\GPSSGenerate`, `\GPSSTerminate`, `\GPSSQueue`, `\GPSSDepart`, `\GPSSSeize`, `\GPSSRelease`, `\GPSSAdvance`, `\GPSSEnter`, `\GPSSLeave`, `\GPSSTransfer`, `\GPSSTest`, `\GPSSGate`, `\GPSSSplit`, `\GPSSAssign`, and `\GPSSTabulate`.
- **Symbolic Location Tags & Side Comments:** `loc={LABEL}` attaches a classic GPSS symbolic location tag to the left of any block; `comment={...}` annotates the right side.
- **Flows & Chains:** `\GPSSFlow[route=straight|hv|vh,label=...]{from}{to}` and `\GPSSChain{id1,id2,...}` with deferred endpoint validation via `modeltex-base`.
- **Strict `[monochrome]` print mode** verified on both `pdfLaTeX` and `LuaLaTeX`.
